import json
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from market import annual_returns, historical_erp, parse_beta, parse_price, parse_treasury, observation_status


class MarketTests(unittest.TestCase):
    def test_treasury_excludes_incomplete_date(self):
        payload = b"Date,10 Yr\n12/21/2026,5.1\n12/18/2026,4.98\n12/17/2026,4.99"
        rate, date = parse_treasury(payload, datetime(2026,12,21,tzinfo=timezone.utc))
        self.assertAlmostEqual(rate, .0498)
        self.assertEqual(date[:10], "2026-12-18")

    def test_nonfinite_observations_are_rejected(self):
        for value in ('NaN', 'Infinity', '-Infinity'):
            obj={'chart':{'result':[{'meta':{'symbol':'AAPL','currency':'USD','regularMarketPrice':value,'regularMarketTime':1796677201}}]}}
            with self.assertRaises(ValueError):
                parse_price(json.dumps(obj))
            with self.assertRaises(ValueError):
                parse_treasury(('observation_date,DGS10\n2026-12-04,'+value+'\n').encode(),datetime(2026,12,7,tzinfo=timezone.utc))

    def test_annual_rollover_and_delayed_publication(self):
        import tempfile
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as folder, patch('market.datetime') as clock, patch('market.urlopen') as fetch:
            clock.now.return_value = datetime(2027, 1, 5, tzinfo=timezone.utc)
            prior = dict(rows=[dict(year=2025, premium=.05)], retrieved_at='2026-12-17')
            cache = Path(folder)
            (cache/'annual_returns.verified.json').write_text(json.dumps(prior))
            fetch.side_effect = OSError('publication delayed')
            self.assertEqual(historical_erp(cache, False, 5)[1]['status'], 'stale')
            fetch.side_effect = None
            with patch('market.annual_returns', return_value=prior['rows']+[dict(year=2026,premium=.09)]):
                rows, record = historical_erp(cache, False, 5)
            self.assertAlmostEqual(record['value'], .07)
            self.assertEqual(record['status'], 'available')
            self.assertEqual(historical_erp(cache, True, 5)[0], rows)

    def test_annual_return_alignment(self):
        head = b'<tr><td>Year</td><td>S&amp;P 500 (includes dividends)</td><td></td><td></td><td>US T. Bond (10-year)</td></tr>'
        row = b'<tr><td>1928</td><td>10%</td><td></td><td>5%</td><td>-2%</td></tr>'
        data = head + row + row.replace(b'1928', b'1929')
        self.assertEqual(len(annual_returns(data, 1929)), 1)
        self.assertAlmostEqual(annual_returns(data, 1930)[0]['premium'], .12)
        for bad in (data.replace(b'1929', b'1930'), data.replace(b'1929', b'1928'),
                    data.replace(b'-2%', b''), data.replace(b'10-year', b'3-month')):
            with self.assertRaises(ValueError):
                annual_returns(bad, 1931)

    def test_beta_requires_matching_instrument_and_unique_basis(self):
        page = b'<title>Apple Inc. (AAPL) Stock</title><li><span>Beta (5Y Monthly)</span><span>1.07</span></li>'
        self.assertEqual(parse_beta(page), 1.07)
        for bad in (page.replace(b'AAPL', b'MSFT'), page.replace(b'5Y', b'1Y'),
                    page.replace(b'1.07', b'N/A'), page + page.replace(b'1.07', b'1.15')):
            with self.assertRaises(ValueError):
                parse_beta(bad)

    def test_price_identity_and_timestamp(self):
        obj={'chart':{'result':[{'meta':{'symbol':'AAPL','currency':'USD','regularMarketPrice':100,'regularMarketTime':1796677201}}]}}
        value, observed=parse_price(json.dumps(obj))
        self.assertEqual(value,100)
        self.assertEqual(observed,'2026-12-07T21:00:01+00:00')
        obj['chart']['result'][0]['meta']['currency']='EUR'
        with self.assertRaises(ValueError):parse_price(json.dumps(obj))

    def test_treasury_percent_scale_and_missing_dates(self):
        payload=b'observation_date,DGS10\n2026-12-03,5.08\n2026-12-04,5.01\n2026-12-05,.\n2026-12-07,99\n'
        value, observed=parse_treasury(payload,datetime(2026,12,7,tzinfo=timezone.utc))
        self.assertEqual(value,.0501)
        self.assertTrue(observed.startswith('2026-12-04'))

    def test_stale_and_future_inputs_are_not_current(self):
        now=datetime(2026,12,7,23,tzinfo=timezone.utc)
        self.assertEqual(observation_status('2026-12-04T00:00:00+00:00',now,7),'available')
        self.assertEqual(observation_status('2026-11-01T00:00:00+00:00',now,7),'stale')
        self.assertTrue(observation_status('2026-12-08T00:00:00+00:00',now,7).startswith('unavailable'))


if __name__=='__main__':unittest.main()
