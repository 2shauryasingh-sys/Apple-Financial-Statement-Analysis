import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import duckdb
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from filing import custom_facts
from reconcile import reconcile, statement_detail
from pipeline import forecast_tables, build_database, observations, run, wacc_estimate


class PipelineTests(unittest.TestCase):
    def test_missing_statement_detail_blocks_publication(self):
        with self.assertRaisesRegex(ValueError, "Missing consolidated"):
            reconcile([], [dict(fiscal_year=2026,metric="equity",value=10)])

    def test_signed_first_column_and_year_check(self):
        xml = b"""<html><table><tr><td>September 26,2026</td><td>September 27,2025</td></tr>
        <tr><td>Operating activities:</td></tr><tr><td>Other</td><td>(1,001)</td><td>25</td></tr>
        <tr><td>Financing activities:</td></tr><tr><td>Other</td><td>&#8212;</td><td>5</td></tr></table></html>"""
        rows = statement_detail(xml, dict(year=2026, accn="example"))
        self.assertEqual([r["millions"] for r in rows], [-1001, 0])
        with self.assertRaisesRegex(ValueError, "fiscal year"):
            statement_detail(xml, dict(year=2025, accn="example"))

    def test_cash_forecast_uses_opening_balance_and_keeps_investment_gap(self):
        data = []
        for year in range(2022, 2027):
            amounts = dict(current_assets=100, cash=10, current_securities=10,
                           current_liabilities=105, commercial_paper=3, current_debt=2,
                           tax_expense=10, pretax_income=50, da=5, capex=8,
                           revenue=100, cost_of_sales=30, research_development=10, selling_general_admin=10)
            data.extend(dict(fiscal_year=year, metric=k, value=v) for k,v in amounts.items())
        _, rows = forecast_tables(data)
        first = {r['metric']:r['value'] for r in rows if r['fiscal_year']==2027}
        self.assertEqual(first['operating_nwc'], -20)
        self.assertEqual(first['change_operating_nwc'], 0)
        self.assertEqual(first['after_tax_ebit'], 40)
        self.assertEqual(first['ppe_purchases'], 8)
        self.assertIsNone(first['fcff'])
        data.extend(dict(fiscal_year=y, metric='ppe_depreciation', value=3) for y in range(2022,2027))
        _, rows = forecast_tables(data)
        self.assertEqual([r['value'] for r in rows if r['metric']=='fcff'], [35]*5)

        data.extend(dict(fiscal_year=y, metric='other_income', value=v)
                    for y,v in zip(range(2022,2027), [-334,-565,269,-321,1174]))
        _, rows = forecast_tables(data)
        self.assertEqual([r['value'] for r in rows if r['metric']=='net_income'], [979.2]*5)
        self.assertEqual([r['value'] for r in rows if r['metric']=='fcff'], [35]*5)

    def test_cost_shares_and_tax_follow_their_bases(self):
        data = []
        for y in range(2022,2027):
            facts = dict(revenue=100*1.1**(y-2022), cost_of_sales=35, research_development=8,
                         selling_general_admin=7, other_income=4, pretax_income=60, tax_expense=12,
                         current_assets=50, cash=5, current_securities=4, current_liabilities=40,
                         commercial_paper=2, current_debt=1, ppe_depreciation=5, capex=6)
            data.extend(dict(fiscal_year=y, metric=k, value=v) for k,v in facts.items())
        _, rows = forecast_tables(data)
        for year in range(2027,2032):
            f = {r['metric']:r['value'] for r in rows if r['fiscal_year']==year}
            for name in ('cost_of_sales','research_development','selling_general_admin'):
                self.assertAlmostEqual(f[name], facts[name]*1.1**(year-2026))
            self.assertAlmostEqual(f['tax_expense'], f['pretax_income']*.2)
            self.assertAlmostEqual(f['net_income'], f['after_tax_ebit'] + 4*.8)

    def test_debt_proxy_is_dated_and_wacc_requires_current_inputs(self):
        period = dict(end='2026-09-26', accn='0000320193-26-000026', source_url='10-K')
        rows = [dict(period_end=period['end'], metric=k, value=v) for k,v in
                [('commercial_paper',1997000000), ('shares',1000000000)]]
        rates = [dict(metric='debt_yield', value=.05), dict(metric='operating_tax_rate', value=.2)]
        market = [dict(metric=k,value=v,status='available') for k,v in
                  [('market_price',65.997), ('risk_free_rate',.04), ('beta',1), ('implied_erp',.06)]]
        self.assertAlmostEqual(wacc_estimate(rows, rates, market, period), .07)
        self.assertIsNone(wacc_estimate(rows, [], market, dict(period, end='2027-09-25')))
        market[1]['status'] = 'stale'
        self.assertIsNone(wacc_estimate(rows, rates, market, period))

    def test_inline_custom_fact_scaling_and_dimensions(self):
        xml = b'''<root xmlns:x="http://www.xbrl.org/2003/instance" xmlns:ix="http://www.xbrl.org/2013/inlineXBRL">
        <x:context id="c"><x:entity><x:identifier>0000320193</x:identifier></x:entity><x:period><x:instant>2026-09-26</x:instant></x:period></x:context>
        <x:context id="segment"><x:entity><x:identifier>0000320193</x:identifier><x:segment/></x:entity><x:period><x:instant>2026-09-26</x:instant></x:period></x:context>
        <x:unit id="usd"><x:measure>iso4217:USD</x:measure></x:unit>
        <ix:nonFraction name="aapl:Example" contextRef="c" unitRef="usd" scale="6">20,278</ix:nonFraction>
        <ix:nonFraction name="aapl:Example" contextRef="segment" unitRef="usd" scale="6">99</ix:nonFraction></root>'''
        rows = custom_facts(xml, {'accn':'a','form':'10-K','filed':'2026-11-03','year':2026},
                            {'url':'https://www.sec.gov/example','retrieved_at':'2026-12-07'})
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]['value'], 20278000000)

    def test_duplicate_facts_are_not_double_counted(self):
        fact = dict(form='10-K',end='2025-09-27',start='2024-09-29',val=100,
                    accn='a',filed='2025-10-31',fy=2025,fp='FY')
        source = {'facts':{'us-gaap':{'Revenue':{'units':{'USD':[fact,dict(fact)]}}}}}
        meta = {'url':'source','retrieved_at':'today'}
        self.assertEqual(len(observations(source,meta)),1)
        source['facts']['us-gaap']['Revenue']['units']['USD'].append(dict(fact,val=101))
        with self.assertRaises(ValueError):
            observations(source,meta)

    def test_failed_refresh_keeps_previous_output_and_releases_lock(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            current = root/'data'/'processed'/'current.json'
            current.parent.mkdir(parents=True)
            current.write_text('{"run_id":"prior"}')
            with patch('pipeline.retrieve',side_effect=RuntimeError('unavailable')):
                with self.assertRaises(RuntimeError):
                    run({},root=root)
            self.assertEqual(json.loads(current.read_text()), {'run_id':'prior'})
            self.assertFalse((root/'data'/'refresh.lock').exists())

    def test_database_refresh_is_idempotent_and_asset_view_excludes_revenue(self):
        with tempfile.TemporaryDirectory() as folder:
            db = Path(folder)/'test.duckdb'
            statements = [dict(fiscal_year=2026,period_end='2026-09-26',metric=k,value=v,
                               accession='a',source_url='source') for k,v in [('assets',400),('revenue',500)]]
            rows=[{'example':1}]
            beta = dict(metric='beta', unit='5Y monthly', source_url='source', status='available')
            for day, value in [(1,1.07),(1,1.07),(2,1.08)]:
                record = dict(beta, retrieved_at=f'2026-12-0{day}T10:00:00+00:00', value=value)
                build_database(db,rows,rows,statements,rows,rows,rows,rows,[record])
            with duckdb.connect(str(db)) as con:
                self.assertEqual(con.execute('select beta from beta_history order by retrieved_at').fetchall(),
                                 [(1.07,), (1.08,)])
                self.assertEqual(con.execute('select count(*) from normalized_statements').fetchone()[0],2)
                self.assertEqual(con.execute('select total_assets_usd from historical_assets').fetchall(),[(400,)])


if __name__ == '__main__':
    unittest.main()
