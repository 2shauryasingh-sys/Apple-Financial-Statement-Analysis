"""Small financial calculations and SEC concept mapping; amounts stay in USD."""
from datetime import date

# A concept alias is selected within one filing, period and unit, never across filings.
TAGS = {
    'revenue': ['RevenueFromContractWithCustomerExcludingAssessedTax','SalesRevenueNet'],
    'cost_of_sales': ['CostOfGoodsAndServicesSold'],
    'gross_profit': ['GrossProfit'],
    'research_development': ['ResearchAndDevelopmentExpense'],
    'selling_general_admin': ['SellingGeneralAndAdministrativeExpense'],
    'operating_expenses': ['OperatingExpenses'],
    'operating_income': ['OperatingIncomeLoss'],
    'other_income': ['NonoperatingIncomeExpense'],
    'pretax_income': ['IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest'],
    'tax_expense': ['IncomeTaxExpenseBenefit'], 'net_income': ['NetIncomeLoss'],
    'eps_basic': ['EarningsPerShareBasic'], 'eps_diluted': ['EarningsPerShareDiluted'],
    'cash': ['CashAndCashEquivalentsAtCarryingValue'],
    'current_securities': ['MarketableSecuritiesCurrent','AvailableForSaleSecuritiesCurrent'],
    'receivables': ['AccountsReceivableNetCurrent'],
    'vendor_receivables': ['NontradeReceivablesCurrent'], 'inventory': ['InventoryNet'],
    'other_current_assets': ['OtherAssetsCurrent'], 'current_assets': ['AssetsCurrent'],
    'noncurrent_securities': ['MarketableSecuritiesNoncurrent','AvailableForSaleSecuritiesNoncurrent'],
    'noncurrent_intangibles': ['IntangibleAssetExcludingGoodwillAfterAccumulatedAmortizationNoncurrent'],
    'ppe': ['PropertyPlantAndEquipmentNet'], 'other_noncurrent_assets': ['OtherAssetsNoncurrent'],
    'lease_assets': ['OperatingLeaseRightOfUseAsset'], 'assets': ['Assets'],
    'payables': ['AccountsPayableCurrent'], 'other_current_liabilities': ['OtherLiabilitiesCurrent'],
    'deferred_revenue': ['ContractWithCustomerLiabilityCurrent','DeferredRevenueCurrent'],
    'commercial_paper': ['CommercialPaper'], 'current_debt': ['LongTermDebtCurrent'],
    'current_liabilities': ['LiabilitiesCurrent'], 'noncurrent_debt': ['LongTermDebtNoncurrent'],
    'other_noncurrent_liabilities': ['OtherLiabilitiesNoncurrent'],
    'liabilities': ['Liabilities'], 'equity': ['StockholdersEquity'],
    'paid_in_capital': ['CommonStocksIncludingAdditionalPaidInCapital'],
    'retained_earnings': ['RetainedEarningsAccumulatedDeficit'],
    'accumulated_oci': ['AccumulatedOtherComprehensiveIncomeLossNetOfTax'],
    'shares': ['CommonStockSharesOutstanding'],
    'ppe_depreciation': ['Depreciation'],
    'da': ['DepreciationDepletionAndAmortization'], 'sbc': ['ShareBasedCompensation'],
    'operating_cash_flow': ['NetCashProvidedByUsedInOperatingActivities'],
    'investing_cash_flow': ['NetCashProvidedByUsedInInvestingActivities'],
    'financing_cash_flow': ['NetCashProvidedByUsedInFinancingActivities'],
    'capex': ['PaymentsToAcquirePropertyPlantAndEquipment'],
    'cash_including_restricted': ['CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents'],
    'cash_change': ['CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalentsPeriodIncreaseDecreaseIncludingExchangeRateEffect'],
    'interest_expense': ['InterestExpense'],
    'repurchases': ['PaymentsForRepurchaseOfCommonStock'],
    'dividends': ['PaymentsOfDividends'],
}
BALANCE = {'cash','current_securities','receivables','vendor_receivables','inventory',
           'other_current_assets','current_assets','noncurrent_securities','ppe',
           'other_noncurrent_assets','noncurrent_intangibles','lease_assets','assets','payables','other_current_liabilities',
           'deferred_revenue','commercial_paper','current_debt','current_liabilities','noncurrent_debt',
           'other_noncurrent_liabilities','liabilities','equity','paid_in_capital',
           'retained_earnings','accumulated_oci','shares','cash_including_restricted'}
REQUIRED = {'revenue','cost_of_sales','operating_income','pretax_income','tax_expense','net_income',
            'assets','liabilities','equity','current_assets','current_liabilities',
            'cash','current_securities','noncurrent_securities','commercial_paper','current_debt',
            'noncurrent_debt','shares','da','capex','operating_cash_flow','investing_cash_flow',
            'financing_cash_flow','cash_including_restricted','cash_change'}


def period_kind(start, end):
    if not start:
        return 'instant'
    days = (date.fromisoformat(end)-date.fromisoformat(start)).days + 1
    if 330 <= days <= 380:
        return 'annual'
    if 75 <= days <= 105:
        return 'quarter'
    if 150 <= days <= 300:
        return 'year_to_date'
    return 'other'


def select_fact(observations, metric, accession, end, start=None):
    unit = 'shares' if metric == 'shares' else 'USD/shares' if metric.startswith('eps_') else 'USD'
    kind = 'instant' if metric in BALANCE else 'annual'
    for tag in TAGS[metric]:
        candidates = [o for o in observations if o['tag']==tag and o['accn']==accession
                      and o['end']==end and o['unit']==unit and o['kind']==kind
                      and (kind=='instant' or o['start']==start)]
        values = {o['value'] for o in candidates}
        if len(values)>1:
            raise ValueError(f'Conflicting observations: {metric}, {accession}, {end}')
        if candidates:
            return candidates[0]
    return None


def validate_year(values):
    missing = sorted(REQUIRED-set(values))
    checks = [('required_inputs', not missing, ', '.join(missing))]
    for name, keys, calc in [
        ('accounting_equation', ['assets','liabilities','equity'], lambda v:v['assets']-v['liabilities']-v['equity']),
        ('gross_profit', ['revenue','cost_of_sales','gross_profit'], lambda v:v['revenue']-v['cost_of_sales']-v['gross_profit']),
        ('net_income', ['pretax_income','tax_expense','net_income'], lambda v:v['pretax_income']-v['tax_expense']-v['net_income']),
        ('cash_flow_total', ['operating_cash_flow','investing_cash_flow','financing_cash_flow','cash_change'],
         lambda v:v['operating_cash_flow']+v['investing_cash_flow']+v['financing_cash_flow']-v['cash_change']),
        ('equity_components',['equity','paid_in_capital','retained_earnings','accumulated_oci'],
         lambda v:v['equity']-v['paid_in_capital']-v['retained_earnings']-v['accumulated_oci']),
    ]:
        if all(k in values for k in keys):
            difference = calc(values)
            checks.append((name,abs(difference)<=1_000_000,f'USD residual {difference:g}'))
        else:
            checks.append((name,False,'Missing component'))
    for name, total_key, component_keys in [
        ('current_asset_components','current_assets',['cash','current_securities','receivables','vendor_receivables','inventory','other_current_assets']),
        ('asset_components','assets',['current_assets','noncurrent_securities','ppe','other_noncurrent_assets'] + (['noncurrent_intangibles'] if 'noncurrent_intangibles' in values else [])),
        ('current_liability_components','current_liabilities',['payables','other_current_liabilities','deferred_revenue','commercial_paper','current_debt']),
        ('liability_components','liabilities',['current_liabilities','noncurrent_debt','other_noncurrent_liabilities']),
        ('operating_expenses','operating_expenses',['research_development','selling_general_admin']),
    ]:
        if total_key in values and all(k in values for k in component_keys):
            residual = values[total_key] - sum(values[k] for k in component_keys)
            checks.append((name,abs(residual)<=1e6,f'USD residual {residual:g}'))
        else:
            checks.append((name,False,'Missing component'))
    checks.append(('positive_shares',values.get('shares',0)>0,'Whole shares required'))
    return checks


def ratios(current, previous):
    def divide(a,b):
        return None if a is None or b in (None,0) else a/b
    def average(key):
        return (current[key]+previous[key])/2 if key in current and key in previous else None
    def total(keys):
        return sum(current[k] for k in keys) if all(k in current for k in keys) else None
    rev = current.get('revenue')
    return {
        'current_ratio':divide(current.get('current_assets'),current.get('current_liabilities')),
        'net_margin':divide(current.get('net_income'),rev),
        'return_on_equity':divide(current.get('net_income'),average('equity')),
        'debt_to_equity':divide(total(['commercial_paper','current_debt','noncurrent_debt']),current.get('equity')),
        'asset_turnover':divide(rev,average('assets')),
    }
