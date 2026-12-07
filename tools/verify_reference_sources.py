"""Compare material reference amounts with exact-period official SEC facts."""
import json
from datetime import date
from pathlib import Path


def main():
    root = Path('.local/audit')
    data = json.loads((root/'companyfacts.json').read_text())['facts']['us-gaap']
    books = json.loads((root/'inventory.json').read_text())
    book = next(b for b in books if 'Final Audited Copy' in b['file'])
    mapping = {
        'Income Statement': {
            4: 'RevenueFromContractWithCustomerExcludingAssessedTax', 7: 'CostOfGoodsAndServicesSold',
            8: 'GrossProfit', 9: 'ResearchAndDevelopmentExpense', 10: 'SellingGeneralAndAdministrativeExpense',
            11: 'OperatingExpenses', 12: 'OperatingIncomeLoss',
            14: 'IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest',
            15: 'IncomeTaxExpenseBenefit', 16: 'NetIncomeLoss',
        },
        'Balance Sheet': {
            4: 'CashAndCashEquivalentsAtCarryingValue', 5: 'MarketableSecuritiesCurrent',
            6: 'AccountsReceivableNetCurrent', 8: 'InventoryNet',9: 'OtherAssetsCurrent',
            10: 'AssetsCurrent',13: 'MarketableSecuritiesNoncurrent',14: 'PropertyPlantAndEquipmentNet',
            15: 'OtherAssetsNoncurrent',17: 'Assets',19: 'AccountsPayableCurrent',
            20: 'OtherLiabilitiesCurrent',21: 'ContractWithCustomerLiabilityCurrent',
            22: 'CommercialPaper',23: 'LongTermDebtCurrent',24: 'LiabilitiesCurrent',
            27: 'LongTermDebtNoncurrent',28: 'OtherLiabilitiesNoncurrent',30: 'Liabilities',
            33: 'CommonStocksIncludingAdditionalPaidInCapital',34: 'RetainedEarningsAccumulatedDeficit',
            35: 'AccumulatedOtherComprehensiveIncomeLossNetOfTax',36: 'StockholdersEquity',
        },
        'Statements of cash flows': {
            7: 'DepreciationDepletionAndAmortization',8: 'ShareBasedCompensation',
            17: 'NetCashProvidedByUsedInOperatingActivities',25: 'NetCashProvidedByUsedInInvestingActivities',
            35: 'NetCashProvidedByUsedInFinancingActivities',
            38: 'CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents',
        },
    }
    ends = ['2023-09-30','2024-09-28','2025-09-27']
    results = []
    for sheet, rows in mapping.items():
        for row, tag in rows.items():
            for col, end in zip('BCD',ends):
                candidates = []
                for obs in data.get(tag,{}).get('units',{}).get('USD',[]):
                    if obs['end'] != end or obs['form'] not in ('10-K','10-K/A') or obs['filed'] > '2026-12-07':
                        continue
                    instant = sheet == 'Balance Sheet' or row == 38
                    if instant and 'start' in obs:
                        continue
                    if not instant and ('start' not in obs or not 330 <= (date.fromisoformat(end)-date.fromisoformat(obs['start'])).days <= 380):
                        continue
                    candidates.append(obs)
                expected = book['sheets'][sheet]['cells'][col+str(row)]['cached']
                latest = max(candidates,key=lambda x:(x['filed'],x['accn'])) if candidates else None
                # Reference audit: compare to the fiscal year's original annual filing.
                # Later comparative recasts are retained separately, never silently mixed.
                original = min(candidates,key=lambda x:(x['filed'],x['accn'])) if candidates else None
                results.append({'cell':sheet+'!'+col+str(row),'tag':tag,'end':end,'workbook':expected,
                                'source': original,'latest_source':latest,
                                'match':bool(original and abs(original['val']/1e6-expected)<1e-6)})
    (root/'source_checks.json').write_text(json.dumps(results,indent=2))
    print('Source checks:',len(results),'matched:',sum(r['match'] for r in results))
    print(json.dumps([r for r in results if not r['match']],indent=2))
    for tag in ('InterestExpense','InterestExpenseDebt','CommonStockSharesOutstanding'):
        facts = data.get(tag,{}).get('units',{})
        print(tag)
        for unit, observations in facts.items():
            unique = {(o.get('start'),o['end'],o['val']) for o in observations if o['end'] in ends and o['form']=='10-K'}
            print(unit,sorted(unique,key=str))


if __name__ == '__main__':
    main()
