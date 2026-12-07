import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from valuation import (mean_growth, forecast_components, income_subtotals, operating_nwc,
                       fcff, cost_of_capital, discounted_value, recommendation)


class ValuationTests(unittest.TestCase):
    def test_forecast_reconciles_instead_of_growing_subtotals(self):
        history = {2024: {'revenue': 100, 'cost_of_sales': 60},
                   2025: {'revenue': 110, 'cost_of_sales': 72}}
        forecasts, assumptions = forecast_components(history, ['revenue', 'cost_of_sales'])
        row = income_subtotals(dict(forecasts[2026], research_development=5,
                                   selling_general_admin=4, other_income=1, tax_expense=6))
        self.assertAlmostEqual(row['revenue'], 121)
        self.assertAlmostEqual(row['gross_profit'], 34.6)
        self.assertAlmostEqual(row['operating_income'], 25.6)
        self.assertAlmostEqual(row['net_income'], 20.6)
        self.assertEqual(len(forecasts), 5)
        self.assertEqual(len(assumptions), 2)

    def test_growth_does_not_invent_missing_or_sign_changing_assumption(self):
        for history in [[1, None], [0, 1], [-1, 1], [1]]:
            self.assertIsNone(mean_growth(history))
        self.assertAlmostEqual(mean_growth([100, 110, 121]), .1)
        with self.assertRaises(ValueError):
            forecast_components({2023: {}, 2025: {}}, ['revenue'])
        self.assertIsNone(income_subtotals({'revenue': 10})['gross_profit'])

    def test_operating_cash_flow_and_bridge_do_not_double_count(self):
        values = dict(current_assets=150, cash=30, current_securities=20,
                      current_liabilities=100, commercial_paper=5, current_debt=15)
        self.assertEqual(operating_nwc(values), 20)
        self.assertEqual(fcff(100, .2, 10, 15, 20, 18), 73)
        value = discounted_value([110], .1, 0, 20, 30, 40, 10)
        self.assertAlmostEqual(value['pv_cash_flows'], 100)
        self.assertAlmostEqual(value['enterprise_value'], 1100)
        self.assertAlmostEqual(value['equity_value'], 1110)
        self.assertAlmostEqual(value['intrinsic_value'], 111)

    def test_missing_essential_input_blocks_signal(self):
        value = discounted_value([100], None, .02, 10, 20, 30, 10)
        self.assertIsNone(value['intrinsic_value'])
        self.assertEqual(recommendation(value['intrinsic_value'], 100)['recommendation'], 'unavailable')
        self.assertIsNone(cost_of_capital(.04, 1, .05, None, .2, 900, 100))
        with self.assertRaises(ValueError):
            discounted_value([100], .02, .02, 10, 20, 30, 10)

    def test_market_weighted_wacc_and_approved_thresholds(self):
        self.assertAlmostEqual(cost_of_capital(.04, 1, .05, .05, .2, 900, 100), .085)
        for price, expected in [(115,'BUY'), (114.99,'HOLD'), (85.01,'HOLD'), (85,'SELL')]:
            self.assertEqual(recommendation(price,100)['recommendation'], expected)


if __name__ == '__main__':
    unittest.main()
