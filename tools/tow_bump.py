#!/usr/bin/env python3
"""Set the Version of named TOW templates to a date (YYYYMMDD) and match their catalogue.json entries.

Usage: python3 tools/tow_bump.py 20261215 "Kingdom of Bretonnia" "Errantry Crusade" ...
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
date = int(sys.argv[1])
names = sys.argv[2:]
for n in names:
    p = os.path.join(ROOT, 'TOW', n + '.qmtemplate')
    s = open(p, encoding='utf-8').read()
    s, k = re.subn(r'(<key>Version</key>\s*<integer>)\d+', rf'\g<1>{date}', s, count=1)
    assert k == 1, n
    open(p, 'w', encoding='utf-8').write(s)
cp = os.path.join(ROOT, 'catalogue.json')
text = open(cp, encoding='utf-8').read()
cat = json.loads(text)
done = set()
def rec(x):
    if isinstance(x, dict):
        key = x.get('filename') or x.get('name')
        if key in names and 'version' in x and str(x.get('id', '')).startswith('TOW-'):
            x['version'] = date
            done.add(key)
        for v in x.values():
            rec(v)
    elif isinstance(x, list):
        for v in x:
            rec(v)
rec(cat)
missing = set(names) - done
indent = 4 if '\n    "' in text[:200] else 2
out = json.dumps(cat, ensure_ascii=False, indent=indent) + text[len(text.rstrip()):]
open(cp, 'w', encoding='utf-8').write(out)
json.load(open(cp))
print('bumped', len(names), 'templates; not in catalogue:', sorted(missing) or 'none')
