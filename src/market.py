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
    start = (as_of - timedelta(days=25)).date().isoformat()
    units = {'market_price':'USD/share', 'risk_free_rate':'decimal annual rate', 'beta':'5Y monthly'}
    urls = {
        'beta':'https://finance.yahoo.com/quote/AAPL/',
        'market_price':'https://query1.finance.yahoo.com/v8/finance/chart/AAPL?interval=1d&range=5d',
        'risk_free_rate':f'https://fred.stlouisfed.org/graph/fredgraph.csv?id=DGS10&cosd={start}&coed={as_of.date().isoformat()}',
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
