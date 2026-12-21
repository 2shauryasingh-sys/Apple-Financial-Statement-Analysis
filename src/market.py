"""Dated observable price and Treasury inputs; unavailable sources stay explicit."""
import csv
import io
import json
import math
import os
import re
import time
from datetime import datetime, timedelta, timezone
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


def parse_beta(payload):
    page = payload.decode('utf-8')
    if not re.search(r'<title[^>]*>\s*Apple Inc\. \(AAPL\)', page):
        raise ValueError('Unexpected Yahoo instrument')
    values = set()
    for item in re.findall(r'<li\b[^>]*>(.*?)</li>', page, re.S):
        label = re.sub(r'<[^>]+>', ' ', item)
        match = re.fullmatch(r'\s*Beta \(5Y Monthly\)\s+([+-]?\d+(?:\.\d+)?)\s*', label)
        if match:
            values.add(float(match[1]))
    if len(values) != 1 or not math.isfinite(next(iter(values))):
        raise ValueError('Missing or conflicting five-year monthly beta')
    return values.pop()


def parse_price(payload):
    result = json.loads(payload)['chart']['result'][0]['meta']
    if result['symbol'] != 'AAPL' or result['currency'] != 'USD':
        raise ValueError('Unexpected quote instrument or currency')
    value = float(result['regularMarketPrice'])
    if not math.isfinite(value) or value <= 0:
        raise ValueError('Invalid observed price')
    return value, datetime.fromtimestamp(result['regularMarketTime'], timezone.utc).isoformat()


def parse_treasury(payload, as_of):
    rows = list(csv.DictReader(io.StringIO(payload.decode('utf-8-sig'))))
    if rows and "10 Yr" in rows[0]:
        rows = [dict(observation_date=datetime.strptime(r["Date"], "%m/%d/%Y").date().isoformat(),
                     DGS10=r["10 Yr"]) for r in rows]
    usable = [r for r in rows if r.get('DGS10') not in (None, '', '.')
              and r['observation_date'] < as_of.date().isoformat()]
    if not usable:
        raise ValueError('No completed dated Treasury observation')
    row = max(usable, key=lambda r:r['observation_date'])
    value = float(row['DGS10']) / 100
    if not math.isfinite(value):
        raise ValueError('Invalid Treasury observation')
    return value, row['observation_date'] + 'T00:00:00+00:00'


def observation_status(observed_at, as_of, max_days):
    observed = datetime.fromisoformat(observed_at)
    if observed > as_of:
        return 'unavailable: observation is in the future'
    return 'stale' if as_of - observed > timedelta(days=max_days) else 'available'


def market_inputs(config, cache, offline=False):
    as_of = datetime.now(timezone.utc)
    year = as_of.year
    units = {'market_price':'USD/share', 'risk_free_rate':'decimal annual rate', 'beta':'5Y monthly'}
    urls = {
        'beta':'https://finance.yahoo.com/quote/AAPL/',
        'market_price':'https://query1.finance.yahoo.com/v8/finance/chart/AAPL?interval=1d&range=5d',
        'risk_free_rate':f'https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/{year}/all?type=daily_treasury_yield_curve&field_tdr_date_value={year}&page&_format=csv',
    }
    output = []
    for metric, url in urls.items():
        saved = cache / (metric + '.verified.json')
        failure = None
        record = None
        if not offline:
            try:
                for attempt in range(3):
                    try:
                        request = Request(url, headers={'User-Agent':'AppleFinancialAnalysis/2.0'})
                        with urlopen(request, timeout=config.get('timeout_seconds',30)) as response:
                            payload = response.read()
                        break
                    except HTTPError as exc:
                        if exc.code not in (429,500,502,503,504) or attempt == 2:
                            raise
                        time.sleep(2 ** (attempt + 1))
                as_of = datetime.now(timezone.utc)
                if metric == 'beta':
                    # Yahoo displays a rolling estimate without a separate calculation timestamp.
                    value, observed = parse_beta(payload), as_of.isoformat()
                elif metric == 'market_price':
                    value, observed = parse_price(payload)
                else:
                    value, observed = parse_treasury(payload, as_of)
                if observation_status(observed, as_of, config.get('market_max_age_days',7)).startswith('unavailable'):
                    raise ValueError('Future market observation rejected')
                record = {'metric':metric, 'value':value, 'unit':units[metric],
                          'observed_at':observed, 'retrieved_at':as_of.isoformat(), 'source_url':url}
                temporary = saved.with_suffix('.pending')
                temporary.write_text(json.dumps(record,indent=2))
                os.replace(temporary,saved)
            except (HTTPError,URLError,TimeoutError,ValueError,KeyError,TypeError,IndexError) as exc:
                failure = type(exc).__name__
        if record is None and saved.exists():
            record = json.loads(saved.read_text())
        if record is None:
            record = {'metric':metric,'value':None,'unit':units[metric],
                      'observed_at':None,'retrieved_at':None,'source_url':url}
            status = 'unavailable: no verified observation'
        else:
            status = observation_status(record['observed_at'],as_of,config.get('market_max_age_days',7))
        output.append(dict(record,status=status,refresh_status=('cached' if offline else 'failed: '+failure if failure else 'retrieved')))
    return output


RETURN_SOURCE = 'https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/histretSP.html'


def annual_returns(payload, current_year):
    """Read the published annual percentages, excluding incomplete calendar years."""
    from html import unescape
    page = payload.decode('latin1')
    rows = []
    header = False
    for tr in re.findall(r'<tr\b[^>]*>(.*?)</tr>', page, re.I | re.S):
        cells = [' '.join(unescape(re.sub('<[^>]*>', '', cell)).split())
                 for cell in re.findall(r'<t[dh]\b[^>]*>(.*?)</t[dh]>', tr, re.I | re.S)]
        if not cells:
            continue
        if cells[0] == 'Year':
            header = (len(cells) >= 5 and cells[1] == 'S&P 500 (includes dividends)'
                      and cells[4] == 'US T. Bond (10-year)')
        if not cells[0].isdigit() or int(cells[0]) >= current_year:
            continue
        if not header or len(cells) < 5 or int(cells[0]) != 1928 + len(rows):
            raise ValueError('Invalid annual return header, gap or duplicate year')
        if not all(re.fullmatch(r'[+-]?\d+(?:\.\d+)?%', cells[i]) for i in (1, 4)):
            raise ValueError('Missing annual percentage')
        stock, bond = (float(cells[i][:-1]) / 100 for i in (1, 4))
        rows.append(dict(year=int(cells[0]), stock_return=stock, treasury_return=bond,
                         premium=stock-bond))
    if not rows:
        raise ValueError('Missing annual return history')
    return rows


def historical_erp(cache, offline, timeout):
    now = datetime.now(timezone.utc)
    saved = cache / 'annual_returns.verified.json'
    data = json.loads(saved.read_text()) if saved.exists() else None
    refresh = 'cached'
    if not offline and (not data or data['rows'][-1]['year'] < now.year - 1):
        try:
            with urlopen(RETURN_SOURCE, timeout=timeout) as response:
                rows = annual_returns(response.read(), now.year)
            if rows[-1]['year'] < max(2025, data['rows'][-1]['year'] if data else 0):
                raise ValueError('Incomplete history')
            data = dict(rows=rows, retrieved_at=now.isoformat())
            temporary = saved.with_suffix('.pending')
            temporary.write_text(json.dumps(data))
            os.replace(temporary, saved)
            refresh = 'retrieved'
        except (OSError, ValueError) as exc:
            refresh = 'failed: ' + type(exc).__name__
    rows = data['rows'] if data else []
    end = rows[-1]['year'] if rows else None
    status = 'available' if end == now.year - 1 else 'stale' if rows else 'unavailable'
    return rows, dict(metric='equity_risk_premium',
                      value=math.fsum(r['premium'] for r in rows)/len(rows) if rows else None,
                      unit='decimal annual rate', observed_at=f'{end}-12-31T00:00:00+00:00' if end else None,
                      retrieved_at=data['retrieved_at'] if data else None, source_url=RETURN_SOURCE,
                      status=status, refresh_status=refresh)
