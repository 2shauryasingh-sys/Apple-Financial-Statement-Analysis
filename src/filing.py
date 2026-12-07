"""Read company-specific consolidated inline XBRL facts missing from Company Facts."""
import hashlib
import json
import os
import time
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from decimal import Decimal
from urllib.request import Request, urlopen


def retrieve_filing(period, config, cache, offline=False):
    path = cache / (period['accn'] + '.html')
    meta_path = path.with_suffix('.meta.json')
    if path.exists() and meta_path.exists():
        payload = path.read_bytes()
        meta = json.loads(meta_path.read_text())
        if hashlib.sha256(payload).hexdigest() != meta['sha256']:
            raise ValueError('Filing cache hash mismatch')
        return payload, meta
    if offline:
        raise ValueError('Missing verified filing cache: ' + period['accn'])
    url = period['source_url']
    time.sleep(max(.5, config.get('request_interval_seconds', .5)))
    request = Request(url, headers={'User-Agent': config['sec_user_agent'], 'Accept': 'text/html'})
    with urlopen(request, timeout=config.get('timeout_seconds', 30)) as response:
        payload = response.read()
    ET.fromstring(payload)  # Reject error pages before caching.
    meta = {'url': url, 'retrieved_at': datetime.now(timezone.utc).isoformat(),
            'sha256': hashlib.sha256(payload).hexdigest()}
    temp = path.with_suffix('.pending')
    temp.write_bytes(payload)
    os.replace(temp, path)
    meta_path.write_text(json.dumps(meta, indent=2))
    return payload, meta


def custom_facts(payload, period, metadata):
    root = ET.fromstring(payload)
    ns = {'x': 'http://www.xbrl.org/2003/instance'}
    contexts = {c.attrib['id']: c for c in root.findall('.//x:context', ns)}
    units = {u.attrib['id']: u.findtext('x:measure', namespaces=ns) for u in root.findall('.//x:unit', ns)}
    rows = {}
    for element in root.iter():
        if not element.tag.endswith('}nonFraction') or not element.attrib.get('name', '').startswith('aapl:'):
            continue
        context = contexts[element.attrib['contextRef']]
        if any(x.tag.endswith(('}segment', '}scenario')) for x in context.iter()):
            continue  # Dimensional disclosures are not consolidated statement facts.
        if context.findtext('x:entity/x:identifier', namespaces=ns) != '0000320193':
            raise ValueError('Unexpected inline XBRL company')
        instant = context.findtext('x:period/x:instant', namespaces=ns)
        if not instant or not (units.get(element.attrib.get('unitRef')) or '').endswith(':USD'):
            continue
        text = ''.join(element.itertext()).strip().replace(',', '')
        if text in ('-', '—', '–'):
            value = 0
        else:
            value = float(Decimal(text) * Decimal(10) ** int(element.attrib.get('scale', 0)))
        if element.attrib.get('sign') == '-':
            value = -value
        tag = element.attrib['name'].split(':', 1)[1]
        row = {'namespace': 'aapl', 'tag': tag, 'unit': 'USD', 'start': '', 'end': instant,
               'value': value, 'accn': period['accn'], 'form': period['form'], 'filed': period['filed'],
               'fy': period['year'], 'fp': 'FY', 'kind': 'instant',
               'source_url': metadata['url'], 'retrieved_at': metadata['retrieved_at']}
        key = (tag, instant)
        if key in rows and rows[key]['value'] != value:
            raise ValueError('Conflicting consolidated custom fact: ' + tag)
        rows[key] = row
    return list(rows.values())
