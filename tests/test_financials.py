import sys
import unittest
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from financials import period_kind, ratios, select_fact, validate_year


class FinancialTests(unittest.TestCase):
    def test_periods_include_53_week_year(self):
        self.assertEqual(period_kind('2022-09-25','2023-09-30'),'annual')
        self.assertEqual(period_kind('2025-09-28','2025-12-27'),'quarter')
        self.assertEqual(period_kind('2025-09-28','2026-03-28'),'year_to_date')
        self.assertEqual(period_kind(None,'2025-09-27'),'instant')

    def test_no_mixed_filing_or_duration(self):
        rows=[dict(tag='NetIncomeLoss',accn='A',end='2025-09-27',start='2024-09-29',unit='USD',kind='annual',value=100),
              dict(tag='NetIncomeLoss',accn='B',end='2025-09-27',start='2024-09-29',unit='USD',kind='annual',value=200),
              dict(tag='NetIncomeLoss',accn='A',end='2025-09-27',start='2025-06-29',unit='USD',kind='quarter',value=40)]
        self.assertEqual(select_fact(rows,'net_income','A','2025-09-27','2024-09-29')['value'],100)
        self.assertIsNone(select_fact(rows,'net_income','C','2025-09-27','2024-09-29'))
        rows.append(dict(rows[0],value=101))
        with self.assertRaises(ValueError):
            select_fact(rows,'net_income','A','2025-09-27','2024-09-29')

    def test_average_balances_and_debt_definition(self):
        current={'assets':200,'equity':40,'net_income':30,'revenue':300,'cost_of_sales':120,
                 'inventory':20,'liabilities':160,'commercial_paper':3,'current_debt':7,'noncurrent_debt':10,
                 'operating_cash_flow':50,'capex':20}
        result=ratios(current,{'assets':100,'equity':20,'inventory':10})
        self.assertEqual(result['return_on_equity'],1)
        self.assertEqual(result['debt_to_equity'],.5)
        self.assertEqual(result['asset_turnover'],2)
        self.assertEqual(result['net_margin'],.1)
        self.assertEqual(set(result),{'current_ratio','net_margin','return_on_equity','debt_to_equity','asset_turnover'})

    def test_missing_inputs_are_not_zero(self):
        self.assertIsNone(ratios({'revenue':0}, {})['net_margin'])
        self.assertFalse(validate_year({})[0][1])
        checks=validate_year({'assets':100e6,'liabilities':70e6,'equity':40e6})
        self.assertFalse(next(c[1] for c in checks if c[0]=='accounting_equation'))


if __name__=='__main__':
    unittest.main()
