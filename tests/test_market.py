import json
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from market import parse_beta, parse_price, parse_treasury, observation_status


class MarketTests(unittest.TestCase):
    def test_nonfinite_observations_are_rejected(self):
        for value in ('NaN', 'Infinity', '-Infinity'):
            obj={'chart':{'result':[{'meta':{'symbol':'AAPL','currency':'USD','regularMarketPrice':value,'regularMarketTime':1796677201}}]}}
            with self.assertRaises(ValueError):
                parse_price(json.dumps(obj))
            with self.assertRaises(ValueError):
                parse_treasury(('observation_date,DGS10\n2026-12-04,'+value+'\n').encode(),datetime(2026,12,7,tzinfo=timezone.utc))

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
