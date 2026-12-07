"""Approved, deliberately simple investment calculations; no default market inputs."""
from math import isfinite


def mean_growth(values):
    """Arithmetic mean of adjacent growth rates; no invented rate for missing/zero/sign changes."""
    if len(values) < 2 or any(v is None or not isfinite(v) or v == 0 for v in values):
        return None
    if any(a * b <= 0 for a, b in zip(values, values[1:])):
        return None
    return sum(b / a - 1 for a, b in zip(values, values[1:])) / (len(values) - 1)


def forecast_components(history, components, years=5):
    """Use all supplied consecutive historical years, separately for independent components."""
    dates = sorted(history)
    if len(dates) < 2 or dates != list(range(dates[0], dates[-1] + 1)):
        raise ValueError('At least two consecutive historical years required')
    assumptions = []
    forecasts = {dates[-1] + n: {} for n in range(1, years + 1)}
    for metric in components:
        values = [history[y].get(metric) for y in dates]
        growth = mean_growth(values)
        assumptions.append({'metric': metric, 'value': growth,
                            'source': f'Arithmetic mean of annual growth, FY{dates[0]}-FY{dates[-1]}',
                            'status': 'available' if growth is not None else 'unavailable: missing, zero, or sign-changing history'})
        for n, year in enumerate(forecasts, 1):
            forecasts[year][metric] = values[-1] * (1 + growth) ** n if growth is not None else None
    return forecasts, assumptions


def income_subtotals(values):
    """Never forecast gross profit, operating income, pretax income or net income independently."""
    result = dict(values)
    for metric, terms in [
        ('gross_profit', [('revenue', 1), ('cost_of_sales', -1)]),
        ('operating_expenses', [('research_development', 1), ('selling_general_admin', 1)]),
        ('operating_income', [('gross_profit', 1), ('operating_expenses', -1)]),
        ('pretax_income', [('operating_income', 1), ('other_income', 1)]),
        ('net_income', [('pretax_income', 1), ('tax_expense', -1)]),
    ]:
        result[metric] = (sum(result[k] * sign for k, sign in terms)
                          if all(result.get(k) is not None for k, _ in terms) else None)
    return result


def operating_nwc(values):
    keys = ['current_assets', 'cash', 'current_securities', 'current_liabilities',
            'commercial_paper', 'current_debt']
    if any(values.get(k) is None for k in keys):
        return None
    return (values['current_assets'] - values['cash'] - values['current_securities']
            - values['current_liabilities'] + values['commercial_paper'] + values['current_debt'])


def fcff(ebit, tax_rate, depreciation_amortization, capital_spending, nwc, opening_nwc):
    inputs = [ebit, tax_rate, depreciation_amortization, capital_spending, nwc, opening_nwc]
    if any(x is None or not isfinite(x) for x in inputs):
        return None
    if not 0 <= tax_rate <= 1 or capital_spending < 0 or depreciation_amortization < 0:
        raise ValueError('Invalid operating tax rate, D&A or capital spending')
    return ebit * (1 - tax_rate) + depreciation_amortization - capital_spending - (nwc - opening_nwc)


def cost_of_capital(risk_free, beta, market_premium, debt_yield, tax_rate, equity_value, debt_value):
    inputs = [risk_free, beta, market_premium, debt_yield, tax_rate, equity_value, debt_value]
    if any(v is None or not isfinite(v) for v in inputs):
        return None
    if equity_value <= 0 or debt_value < 0 or not 0 <= tax_rate <= 1:
        raise ValueError('Invalid capital values or tax rate')
    equity_cost = risk_free + beta * market_premium
    total = equity_value + debt_value
    return equity_value / total * equity_cost + debt_value / total * debt_yield * (1 - tax_rate)


def discounted_value(cash_flows, discount_rate, terminal_growth, cash, securities, debt, shares):
    """Operating FCFF excludes cash/securities returns; bridge adds those assets exactly once.

    securities must include only applicable nonoperating marketable securities, debt only
    outstanding interest-bearing borrowing. Caller supplies consistent dates and units.
    """
    inputs = list(cash_flows) + [discount_rate, terminal_growth, cash, securities, debt, shares]
    if not cash_flows or any(v is None or not isfinite(v) for v in inputs):
        return {'status': 'unavailable: missing essential valuation input', 'intrinsic_value': None}
    if discount_rate <= 0 or discount_rate <= terminal_growth or terminal_growth <= -1:
        raise ValueError('Require positive discount rate greater than terminal growth, with growth > -100%')
    if shares <= 0 or min(cash, securities, debt) < 0:
        raise ValueError('Invalid shares or bridge balances')
    if cash_flows[-1] <= 0:
        return {'status': 'unavailable: nonpositive terminal cash flow requires review', 'intrinsic_value': None}
    pv_flows = sum(cf / (1 + discount_rate) ** n for n, cf in enumerate(cash_flows, 1))
    terminal = cash_flows[-1] * (1 + terminal_growth) / (discount_rate - terminal_growth)
    pv_terminal = terminal / (1 + discount_rate) ** len(cash_flows)
    enterprise = pv_flows + pv_terminal
    equity = enterprise + cash + securities - debt
    return {'status': 'available', 'pv_cash_flows': pv_flows, 'pv_terminal': pv_terminal,
            'enterprise_value': enterprise, 'equity_value': equity, 'intrinsic_value': equity / shares}


def recommendation(intrinsic_value, market_price):
    """User-approved sole numeric rule; qualitative evidence is explained without a score."""
    if any(v is None or not isfinite(v) for v in [intrinsic_value, market_price]) or market_price <= 0:
        return {'recommendation': 'unavailable', 'valuation_gap': None}
    gap = intrinsic_value / market_price - 1
    # Compare price levels so decimal division noise does not flip exact +/-15% boundaries.
    signal = 'BUY' if intrinsic_value >= market_price * 1.15 else 'SELL' if intrinsic_value <= market_price * .85 else 'HOLD'
    return {'recommendation': signal, 'valuation_gap': gap}
