#!/usr/bin/env python3
"""Refresh labs/data/openfda.json from the public openFDA device event API. Run by hand; the live site never calls it.
  python3 editorial/labs/fetch_openfda.py            write the snapshot, then run build.py
  python3 editorial/labs/fetch_openfda.py --compare  print the differences only
Counts are unchecked reports, not failure rates. Change PERIOD to move the window."""
import json, re, sys, time, urllib.error, urllib.parse, urllib.request
from datetime import date
from pathlib import Path

FILE = Path(__file__).resolve().parents[2] / 'labs' / 'data' / 'openfda.json'
PERIOD = ('2021-01-01', '2025-12-31')
API = 'https://api.fda.gov/device/event.json?'
SKIP = re.compile('Adverse Event Without|No Apparent|Insufficient Device Problem|Appropriate Device Problem|Use of Device Problem')


def get(codes, count=False):
    either = ' OR '.join(f'device.device_report_product_code:"{c}"' for c in codes)
    q = {'search': f'({either}) AND date_received:[{PERIOD[0]} TO {PERIOD[1]}]', 'limit': 12 if count else 1}
    if count:
        q['count'] = 'product_problems.exact'
    for wait in (2, 8, 0):
        try:
            with urllib.request.urlopen(API + urllib.parse.urlencode(q), timeout=40) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 503) or not wait:
                raise
            time.sleep(wait)


snap = json.loads(FILE.read_text(encoding='utf-8'))
for slug, d in snap['devices'].items():
    head = get(d['codes'])
    new = {'total': head['meta']['results']['total'], 'codes': d['codes'], 'updated': head['meta']['last_updated'],
           'top': [{'term': t['term'], 'count': t['count']} for t in get(d['codes'], True)['results'] if not SKIP.search(t['term'])][:5]}
    print(f"{slug}: {d['total']:,} -> {new['total']:,}", 'same terms' if new['top'] == d['top'] else 'terms changed')
    snap['devices'][slug] = new
    time.sleep(.4)
if '--compare' not in sys.argv:
    snap.update(period=' to '.join(PERIOD), fetched=date.today().isoformat())
    FILE.write_text(json.dumps(snap, indent=1, ensure_ascii=False), encoding='utf-8')
    print('Written. Now run build.py.')
