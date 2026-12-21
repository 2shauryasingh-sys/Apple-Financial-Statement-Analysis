"""Local SEC refresh. Run from the repository root with the project interpreter."""
import argparse
import sys
import csv
import hashlib
import json
import logging
import os
import shutil
import subprocess
import time
from datetime import date, datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from uuid import uuid4

import duckdb
from reconcile import statement_detail, reconcile

from filing import retrieve_filing, custom_facts
from market import market_inputs, historical_erp
from valuation import forecast_components, income_subtotals, cost_of_capital, fcff, discounted_value, recommendation
from financials import BALANCE, TAGS, period_kind, ratios, select_fact, validate_year

FIXED_NOTES = json.loads(Path(__file__).with_name('fixed_notes.json').read_text())


def borrowing_cost():
    notes = FIXED_NOTES['notes']
    values = [n['principal_m'] * n['price_per_100'] / 100 for n in notes]
    return sum(v * n['yield_pct'] / 100 for v, n in zip(values, notes)) / sum(values)


IMPLIED_ERP = 0.0462
ERP_DATE = '2026-12-01'
ERP_SOURCE = 'https://pages.stern.nyu.edu/~adamodar/New_Home_Page/home.htm'
TERMINAL_GROWTH = 0.02  # Nominal FCFF keeps pace with the long-run PCE inflation objective.
ROOT = Path(__file__).resolve().parents[1]
URLS = {
    'companyfacts':'https://data.sec.gov/api/xbrl/companyfacts/CIK0000320193.json',
    'submissions':'https://data.sec.gov/submissions/CIK0000320193.json',
}


def now():
    return datetime.now(timezone.utc).isoformat()


def retrieve(name, config, cache, offline=False, force=False):
    """Cache successful responses only; retries never bypass HTTP restrictions."""
    path, meta = cache/f'{name}.json', cache/f'{name}.meta.json'
    if path.exists() and meta.exists():
        metadata = json.loads(meta.read_text())
        age = time.time()-datetime.fromisoformat(metadata['retrieved_at']).timestamp()
        if offline or (not force and age < config.get('cache_hours',24)*3600):
            payload = path.read_bytes()
            if hashlib.sha256(payload).hexdigest()!=metadata['sha256']:
                raise ValueError(f'Cache hash mismatch: {name}')
            return json.loads(payload), metadata
    if offline:
        raise ValueError(f'No verified local cache for {name}')
    agent = config.get('sec_user_agent','')
    if '@' not in agent or 'example.com' in agent:
        raise ValueError('Set a real SEC contact User-Agent in config.local.json')
    for attempt in range(3):
        time.sleep(max(.5,config.get('request_interval_seconds',.5)))
        try:
            request = Request(URLS[name],headers={'User-Agent':agent,'Accept':'application/json'})
            with urlopen(request,timeout=config.get('timeout_seconds',30)) as response:
                payload = response.read()
            parsed = json.loads(payload)
            if int(parsed.get('cik',0))!=320193:
                raise ValueError('Unexpected company in SEC response')
            metadata = {'url':URLS[name],'retrieved_at':now(),'sha256':hashlib.sha256(payload).hexdigest()}
            temp = path.with_suffix('.download')
            temp.write_bytes(payload)
            os.replace(temp,path)
            meta.write_text(json.dumps(metadata,indent=2))
            return parsed, metadata
        except HTTPError as exc:
            if exc.code not in (429,500,502,503,504) or attempt==2:
                raise RuntimeError(f'SEC request failed: HTTP {exc.code} ({name})') from None
            time.sleep(2**(attempt+1))
        except (URLError,TimeoutError):
            if attempt==2:
                raise RuntimeError(f'SEC connection failed ({name}); prior outputs retained') from None
            time.sleep(2**(attempt+1))


def observations(facts, metadata):
    rows = {}
    for namespace, concepts in facts['facts'].items():
        for tag, definition in concepts.items():
            for unit, items in definition['units'].items():
                for item in items:
                    if item.get('form') not in ('10-K','10-K/A','10-Q','10-Q/A'):
                        continue
                    row = {'namespace':namespace,'tag':tag,'unit':unit,'start':item.get('start',''),
                           'end':item['end'],'value':item['val'],'accn':item['accn'],
                           'form':item['form'],'filed':item['filed'],'fy':item.get('fy'),
                           'fp':item.get('fp'),'kind':period_kind(item.get('start'),item['end']),
                           'source_url':metadata['url'],'retrieved_at':metadata['retrieved_at']}
                    key = (namespace,tag,unit,row['start'],row['end'],row['accn'])
                    if key in rows and rows[key]['value']!=row['value']:
                        raise ValueError(f'Conflicting SEC fact: {tag}, {row["accn"]}')
                    rows[key]=row
    return list(rows.values())


def annual_periods(raw, submissions, earliest):
    """Use each year's own annual filing, avoiding mixed later comparative recasts."""
    recent = submissions['filings']['recent']
    metadata = {a:{k:recent[k][i] for k in ['form','reportDate','filingDate','primaryDocument']}
                for i,a in enumerate(recent['accessionNumber'])}
    candidates = {}
    for row in raw:
        if row['tag'] not in TAGS['revenue'] or row['namespace']!='us-gaap' or row['kind']!='annual':
            continue
        year = int(row['end'][:4])
        if year<earliest or row['fy']!=year or row['form'] not in ('10-K','10-K/A'):
            continue
        if row['filed']>date.today().isoformat():
            continue
        filing = metadata.get(row['accn'])
        if filing and filing['reportDate']!=row['end']:
            continue
        if not filing:
            continue
        candidate = {'year':year,'start':row['start'],'end':row['end'],'accn':row['accn'],'filed':row['filed'],
                     'form':row['form'], 'source_url':f"https://www.sec.gov/Archives/edgar/data/320193/{row['accn'].replace('-','')}/{filing['primaryDocument']}"}
        old=candidates.get(year)
        if old is None or (row['filed'],row['accn'])>(old['filed'],old['accn']):
            candidates[year]=candidate
    if not candidates:
        raise ValueError('No usable annual periods')
    return sorted(candidates.values(),key=lambda p:p['year'])


def normalize(raw, periods):
    normalized, checks, ratio_rows = [], [], []
    previous_year = None
    for period in periods:
        values={}
        source_rows=[r for r in raw if r['namespace'] in ('us-gaap','aapl') and r['accn']==period['accn']]
        for metric in TAGS:
            fact=select_fact(source_rows,metric,period['accn'],period['end'],period['start'])
            if fact:
                values[metric]=fact['value']
                normalized.append({'fiscal_year':period['year'],'period_start':period['start'] if metric not in BALANCE else '',
                    'period_end':period['end'],'metric':metric,'value':fact['value'],'unit':fact['unit'],
                    'tag':fact['tag'],'accession':fact['accn'],'filed':fact['filed'],
                    'source_url':fact['source_url'],'retrieved_at':fact['retrieved_at']})
        year_checks=validate_year(values)
        # Opening balances come from the SAME filing's comparative presentation.
        opening={}
        if previous_year==period['year']-1:
            prior_end=periods[[p['year'] for p in periods].index(previous_year)]['end']
            for metric in BALANCE:
                fact=select_fact(source_rows,metric,period['accn'],prior_end)
                if fact:
                    opening[metric]=fact['value']
                    normalized.append({'fiscal_year':previous_year,'period_start':'','period_end':prior_end,
                        'metric':'opening_'+metric,'value':fact['value'],'unit':fact['unit'],'tag':fact['tag'],
                        'accession':fact['accn'],'filed':fact['filed'],'source_url':fact['source_url'],
                        'retrieved_at':fact['retrieved_at']})
            if 'cash_including_restricted' in opening and 'cash_change' in values:
                residual=values['cash_including_restricted']-opening['cash_including_restricted']-values['cash_change']
                year_checks.append(('cash_continuity',abs(residual)<=1e6,f'USD residual {residual:g}'))
        for name,passed,message in year_checks:
            checks.append({'fiscal_year':period['year'],'check':name,'passed':passed,'detail':message})
        for metric,value in ratios(values,opening).items():
            ratio_rows.append({'fiscal_year':period['year'],'metric':metric,'value':value,
                               'status':'available' if value is not None else 'missing input or zero denominator',
                               'accession':period['accn']})
        previous_year=period['year']
    failed=[c for c in checks if not c['passed']]
    if failed:
        raise ValueError('Annual validation failed: '+json.dumps(failed))
    return normalized,checks,ratio_rows


def export_csv(path, rows):
    if not rows:
        raise ValueError(f'Cannot export empty required table: {path.name}')
    with path.open('w',newline='',encoding='utf-8') as stream:
        writer=csv.DictWriter(stream,fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def forecast_tables(normalized):
    history = {}
    for row in normalized:
        if not row['metric'].startswith('opening_'):
            history.setdefault(row['fiscal_year'], {})[row['metric']] = row['value']
    components = ['revenue']
    history = {year: history[year] for year in sorted(history)[-5:]}
    for h in history.values():
        h['operating_current_assets'] = h['current_assets'] - h['cash'] - h['current_securities']
        h['operating_current_liabilities'] = h['current_liabilities'] - h['commercial_paper'] - h['current_debt']
    components.extend(['ppe_depreciation', 'capex', 'operating_current_assets', 'operating_current_liabilities'])
    forecast, assumptions = forecast_components(history, components)
    latest = history[max(history)]
    cost_shares = {}
    for metric in ('cost_of_sales', 'research_development', 'selling_general_admin'):
        share = latest[metric] / latest['revenue'] if latest['revenue'] > 0 else None
        cost_shares[metric] = share
        assumptions.append(dict(metric=metric + '_share_of_sales', value=share,
                                source=f'FY{max(history)} {metric} divided by revenue',
                                status='available' if share is not None else 'unavailable'))
    assumptions.append(dict(metric='other_income', value=0.0,
                            source='Zero growth from latest reported annual other income',
                            status='override' if latest.get('other_income') is not None else 'unavailable'))
    opening = latest['operating_current_assets'] - latest['operating_current_liabilities']
    rate = latest['tax_expense'] / latest['pretax_income'] if latest['pretax_income'] > 0 else None
    rows = []
    for year, values in forecast.items():
        for metric, share in cost_shares.items():
            values[metric] = values['revenue'] * share if None not in (values['revenue'], share) else None
        values['other_income'] = latest.get('other_income')
        values = income_subtotals(values)
        pretax = values['pretax_income']
        if None not in (pretax, rate):
            values['tax_expense'] = pretax * rate
            values['net_income'] = pretax - values['tax_expense']
        else:
            values['tax_expense'] = None
        assets, liabilities = values['operating_current_assets'], values['operating_current_liabilities']
        nwc = assets - liabilities if None not in (assets, liabilities) else None
        values['operating_nwc'] = nwc
        values['change_operating_nwc'] = nwc - opening if None not in (nwc, opening) else None
        ebit = values['operating_income']
        values['after_tax_ebit'] = ebit * (1 - rate) if None not in (ebit, rate) else None
        values['ppe_purchases'] = values.pop('capex')
        values['fcff'] = fcff(ebit, rate, values['ppe_depreciation'], values['ppe_purchases'], nwc, opening)
        opening = nwc
        for metric, value in values.items():
            rows.append({'scenario': 'base', 'fiscal_year': year, 'metric': metric, 'value': value,
                         'status': 'available' if value is not None else 'unavailable: dependent on unsupported growth input'})
    assumptions = [dict(scenario='base', **a) for a in assumptions]
    assumptions.append(dict(scenario='base', metric='terminal_growth', value=TERMINAL_GROWTH,
                            source='https://www.federalreserve.gov/faqs/economy_14400.htm',
                            status='assumption: flat real FCFF after year five'))
    assumptions.append(dict(scenario='base', metric='debt_yield', value=borrowing_cost(),
                            source=FIXED_NOTES['source'],
                            status='fixed issue proxy dated ' + FIXED_NOTES['pricing_date']))
    year = max(history)
    assumptions.append(dict(scenario='base', metric='operating_tax_rate', value=rate,
                            source=f'FY{year} tax expense / pretax income',
                            status='approved for FCFF and WACC' if rate is not None else 'unavailable'))
    return assumptions, rows


def wacc_estimate(normalized, assumptions, market, period):
    # The FY2026 note fair value is a dated disclosure, not a rolling default.
    if period['end'] != '2026-09-26' or period['accn'] != '0000320193-26-000026':
        return None
    balances = {r['metric']: r['value'] for r in normalized if r['period_end'] == period['end']}
    debt = 64_000_000_000 + balances['commercial_paper']
    assumptions.append(dict(scenario='base', metric='debt_market_value_usd', value=debt,
                            source=period['source_url'], status='2026-09-26 notes fair value plus commercial paper at carrying value'))
    inputs = {r['metric']: r['value'] for r in market if r['status'] == 'available'}
    rates = {r['metric']: r['value'] for r in assumptions}
    if not inputs.get('market_price'):
        return None
    wacc = cost_of_capital(inputs.get('risk_free_rate'), inputs.get('beta'),
                           inputs.get('implied_erp'), rates['debt_yield'],
                           rates['operating_tax_rate'], balances['shares'] * inputs['market_price'], debt)
    if wacc is not None:
        assumptions.append(dict(scenario='base', metric='indicative_wacc', value=wacc,
                                source='CAPM and market weights', status='mixed dates, pending financing review'))
    return wacc


def build_database(path, raw, periods, normalized, checks, ratio_rows, assumptions, forecasts, market_rows=None, returns=None):
    con=duckdb.connect(str(path))
    load_file=path.parent/'load.pending.json'
    try:
        con.execute('BEGIN TRANSACTION')
        # Replacing source-derived tables makes repeated runs idempotent. Raw data retains all accessions.
        for name,rows in [('raw_observations',raw),('filings',periods),('normalized_statements',normalized),
                          ('validation_results',checks),('historical_ratios',ratio_rows),
                          ('forecast_assumptions',assumptions),('financial_forecasts',forecasts)]:
            load_file.write_text(json.dumps(rows),encoding='utf-8')
            con.execute(f'CREATE OR REPLACE TABLE {name} AS SELECT * FROM read_json_auto(?)', [str(load_file)])
        con.execute("""CREATE OR REPLACE VIEW historical_assets AS
            SELECT fiscal_year, period_end, value AS total_assets_usd, accession, source_url
            FROM normalized_statements WHERE metric='assets'""")
        con.execute('''CREATE TABLE IF NOT EXISTS beta_history (
            retrieved_at TIMESTAMPTZ PRIMARY KEY, beta DOUBLE, basis VARCHAR, source_url VARCHAR)''')
        if returns:
            load_file.write_text(json.dumps(returns), encoding='utf-8')
            con.execute('CREATE OR REPLACE TABLE annual_returns AS SELECT * FROM read_json_auto(?)', [str(load_file)])
        if market_rows:
            for record in market_rows:
                if record['metric'] == 'beta' and record['value'] is not None and record['status'] == 'available':
                    con.execute('INSERT INTO beta_history VALUES (?, ?, ?, ?) ON CONFLICT DO NOTHING',
                                [record['retrieved_at'], record['value'], record['unit'], record['source_url']])
            load_file.write_text(json.dumps(market_rows),encoding='utf-8')
            con.execute('CREATE OR REPLACE TABLE market_data AS SELECT * FROM read_json_auto(?)',[str(load_file)])
        for statement in [
            'CREATE TABLE IF NOT EXISTS market_data (metric VARCHAR, value DOUBLE, unit VARCHAR, observed_at VARCHAR, retrieved_at VARCHAR, source_url VARCHAR)',
            'CREATE TABLE IF NOT EXISTS forecast_assumptions (scenario VARCHAR, metric VARCHAR, value DOUBLE, source VARCHAR)',
            'CREATE TABLE IF NOT EXISTS financial_forecasts (scenario VARCHAR, fiscal_year INTEGER, metric VARCHAR, value DOUBLE)',
            'CREATE TABLE IF NOT EXISTS valuation_results (scenario VARCHAR, metric VARCHAR, value DOUBLE, status VARCHAR)',
            'CREATE TABLE IF NOT EXISTS valuation_snapshots (snapshot_id VARCHAR PRIMARY KEY, valuation_date VARCHAR, scenario VARCHAR, intrinsic_value DOUBLE, input_hash VARCHAR)',
        ]:
            con.execute(statement)
        con.execute('COMMIT')
    finally:
        con.close()
        load_file.unlink(missing_ok=True)


def run(config, offline=False, force=False, root=ROOT, reports=False):
    data=root/'data'
    raw_dir=data/'raw'
    raw_dir.mkdir(parents=True,exist_ok=True)
    processed=data/'processed'
    runs=processed/'runs'
    runs.mkdir(parents=True,exist_ok=True)
    lock=data/'refresh.lock'
    descriptor=os.open(lock,os.O_CREAT|os.O_EXCL|os.O_WRONLY)
    os.write(descriptor,str(os.getpid()).encode())
    os.close(descriptor)
    try:
        facts,facts_meta=retrieve('companyfacts',config,raw_dir,offline,force)
        submissions,submissions_meta=retrieve('submissions',config,raw_dir,offline,force)
        raw=observations(facts,facts_meta)
        periods=annual_periods(raw,submissions,config.get('earliest_fiscal_year',2022))
        filing_hashes = []
        detail = []
        for period in periods:
            payload, metadata = retrieve_filing(period,config,raw_dir,offline)
            detail.extend(statement_detail(payload, period))
            filing_hashes.append(metadata['sha256'])
            raw.extend(custom_facts(payload,period,metadata))
        normalized,checks,ratio_rows=normalize(raw,periods)
        checks.extend(reconcile(detail, normalized))
        assumptions, forecasts = forecast_tables(normalized)
        market_rows = market_inputs(config,raw_dir,offline)
        returns, erp = historical_erp(raw_dir, offline, config.get('timeout_seconds', 30))
        market_rows.append(erp)
        quote = next(r for r in market_rows if r['metric'] == 'market_price')
        quote_date = (quote['observed_at'] or '')[:10]
        current = ERP_DATE <= quote_date and quote_date[:7] == ERP_DATE[:7]
        market_rows.append(dict(metric='implied_erp', value=IMPLIED_ERP, unit='decimal annual rate',
                                observed_at=ERP_DATE+'T00:00:00+00:00', retrieved_at=None,
                                source_url=ERP_SOURCE, status='available' if current else 'requires monthly review',
                                refresh_status='published monthly input, trailing 12 months adjusted payout'))
        wacc = wacc_estimate(normalized, assumptions, market_rows, periods[-1])
        indicative = None
        if wacc is not None:
            last = {r['metric']:r['value'] for r in normalized if r['period_end']==periods[-1]['end']}
            flows = [r['value'] for r in forecasts if r['metric']=='fcff']
            if len(flows)==5:
                indicative = discounted_value(flows, wacc, TERMINAL_GROWTH, last['cash'],
                    last['current_securities'] + last['noncurrent_securities'],
                    last['commercial_paper'] + last['current_debt'] + last['noncurrent_debt'], last['shares'])
                indicative['status'] = ('indicative only: post-issuance cash and debt balances unconfirmed'
                                        if indicative['intrinsic_value'] is not None else indicative['status'])
        signal = recommendation(indicative and indicative["intrinsic_value"], quote["value"])
        market_hash_inputs = [{k:r[k] for k in ('metric','value','observed_at','status')} for r in market_rows]
        input_hash=hashlib.sha256((facts_meta['sha256']+submissions_meta['sha256']+''.join(filing_hashes)+json.dumps(config.get('earliest_fiscal_year',2022))+json.dumps([market_hash_inputs, returns, TERMINAL_GROWTH, FIXED_NOTES],sort_keys=True)).encode()).hexdigest()
        run_id=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S')+'-'+uuid4().hex[:8]
        staging=runs/(run_id+'.pending')
        staging.mkdir(exist_ok=False)
        previous_manifest=processed/'current.json'
        if previous_manifest.exists():
            prior=json.loads(previous_manifest.read_text())
            previous_db=runs/prior['run_id']/'financials.duckdb'
            if previous_db.exists():
                shutil.copy2(previous_db,staging/'financials.duckdb')
        build_database(staging/'financials.duckdb',raw,periods,normalized,checks,ratio_rows,assumptions,forecasts,market_rows,returns)
        export_csv(staging/'statement_detail.csv',detail)
        with duckdb.connect(str(staging/'financials.duckdb')) as db:
            db.execute("CREATE OR REPLACE TABLE statement_detail AS SELECT * FROM read_csv_auto(?)",
                       [str(staging/'statement_detail.csv')])
            db.execute("DELETE FROM valuation_results")
            for metric, number in {**(indicative or {}), "wacc":wacc, "valuation_gap":signal["valuation_gap"]}.items():
                if isinstance(number, (int,float)):
                    db.execute("INSERT INTO valuation_results VALUES ('base', ?, ?, 'indicative')", [metric, number])
            if indicative and indicative['intrinsic_value'] is not None:
                db.execute("INSERT OR REPLACE INTO valuation_snapshots VALUES (?, ?, ?, ?, ?)",
                           [input_hash, quote_date, 'indicative', indicative['intrinsic_value'], input_hash])
        export_csv(staging/'statements.csv',normalized)
        export_csv(staging/'ratios.csv',ratio_rows)
        export_csv(staging/'validation.csv',checks)
        export_csv(staging/'filings.csv',periods)
        export_csv(staging/'forecast_assumptions.csv',assumptions)
        export_csv(staging/'forecasts.csv',forecasts)
        assets=[{'fiscal_year':r['fiscal_year'],'period_end':r['period_end'],'total_assets_usd':r['value'],
                 'accession':r['accession'],'source_url':r['source_url']}
                for r in normalized if r['metric']=='assets']
        export_csv(staging/'historical_assets.csv',assets)
        export_csv(staging/'market_data.csv',market_rows)
        if returns:
            export_csv(staging/'annual_returns.csv',returns)
        summary={'quote_date':quote_date,'quote':quote['value'],'signal':signal,'run_id':run_id,'completed_at':now(),'latest_fiscal_year':periods[-1]['year'],
                 'input_hash':input_hash,'raw_observations':len(raw),'normalized_observations':len(normalized),
                 'checks_passed':len(checks),'source_retrieved_at':facts_meta['retrieved_at'],
                 'indicative_wacc':wacc,
                 'indicative_dcf':indicative,
                 'valuation_status':'unavailable for release: post-issuance cash and debt balances unconfirmed',
                 'forecast_status':'Latest cost shares and effective tax rate; PPE depreciation only; flat other income',
                 'debt_yield':borrowing_cost(), 'terminal_growth':TERMINAL_GROWTH, 'recommendation_threshold':0.15,
                 'history_policy':'Each fiscal year original annual filing, amended annual filing when available; opening balances from same filing.'}
        summary['reports'] = reports
        (staging/'manifest.json').write_text(json.dumps(summary,indent=2))
        final=runs/run_id
        if reports:
            if not indicative or not indicative.get("intrinsic_value"):
                raise ValueError("Workbook refresh withheld: missing or stale valuation inputs")
            subprocess.run(["powershell.exe", "-NoProfile", "-File", str(ROOT/"tools/refresh_excel.ps1"),
                            "-RunFolder", str(staging)], check=True, timeout=300)
            subprocess.run([sys.executable, str(ROOT/"tools/build_powerbi.py"), "--run-folder",
                            str(staging)], check=True, timeout=120)
            summary['completed_at'] = now()
            (staging/'manifest.json').write_text(json.dumps(summary,indent=2))
        os.replace(staging,final)
        temporary=processed/'current.pending.json'
        temporary.write_text(json.dumps(summary,indent=2))
        os.replace(temporary,previous_manifest)
        logging.info('Validated run %s; latest FY%s',run_id,summary['latest_fiscal_year'])
        return summary
    finally:
        lock.unlink(missing_ok=True)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--update-erp', action='store_true', help='Update the Excel premium and sample period from verified history')
    parser.add_argument('--reports',action='store_true')
    parser.add_argument('--offline',action='store_true')
    parser.add_argument('--force',action='store_true')
    parser.add_argument('--config',type=Path,default=ROOT/'config.local.json')
    args=parser.parse_args()
    logs=ROOT/'data'/'logs'
    logs.mkdir(parents=True,exist_ok=True)
    logging.basicConfig(filename=logs/'refresh.log',level=logging.INFO,format='%(asctime)s %(levelname)s %(message)s')
    try:
        config=json.loads(args.config.read_text())
        result = run(config,args.offline,args.force,reports=args.reports)
        if args.update_erp:
            folder = ROOT/'data'/'processed'/'runs'/result['run_id']
            subprocess.run(['powershell.exe', '-NoProfile', '-File', str(ROOT/'tools'/'update_erp.ps1'),
                            '-RunFolder', str(folder)], check=True)
        print(json.dumps(result,indent=2))
    except Exception as exc:
        logging.error('%s',exc)
        raise SystemExit(str(exc)) from None


if __name__=='__main__':
    main()
