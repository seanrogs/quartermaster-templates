#!/usr/bin/env python3
"""Apply the mechanical Conventions.md rewrites to named TOW templates, editing the plist text in place.

Usage: python3 tools/tow_fix.py "Kingdom of Bretonnia" "Errantry Crusade" ...
Prints the number of changes per rule. Versions are not bumped here.

Besides the text rewrites, free crew and beast sub-options (no points, a profile, default, nested
in another option) get Count equal to their Maximum (Conventions §7).
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, '.claude', 'skills', 'build-codex-template'))
import qmtemplate as q


def crew_counts(path):
    t = q.load(path)
    n = 0

    def rec(groups, depth):
        nonlocal n
        for g in groups:
            for o in (g if isinstance(g, list) else [g]):
                if (depth > 0 and o.get('Stats') and not o.get('Points') and o.get('Default')
                        and o.get('Maximum') is not None):
                    want = int(abs(o['Maximum']))
                    if o.get('Count') != want:
                        o['Count'] = want
                        n += 1
                rec(o.get('Options', []), depth + 1)

    def units(us):
        for u in us:
            for k in ('Equipment', 'Command', 'Mount', 'Magic'):
                rec(u.get(k, []), 0)
            units(u.get('Attached Units', []))
    for role in t.get('Organisation', []):
        units(role.get('Units', []))
    if n:
        q.write(t, path)
    return n
RULES = [
    ('S:S+N to S+N', re.compile(r'S:S(?=[+-]\d)'), 'S'),
    ('Extra Attacks (+N)', re.compile(r'Extra Attacks \((?!\+)'), 'Extra Attacks (+'),
    ('Hatred (all enemies)', re.compile(r'Hatred \(All Enemies\)'), 'Hatred (all enemies)'),
    ('Armour Value', re.compile(r'Armour Save (?=\d\+)'), 'Armour Value '),
]
for name in sys.argv[1:]:
    path = os.path.join(ROOT, 'TOW', name if name.endswith('.qmsystem') else name + '.qmtemplate')
    text = open(path, encoding='utf-8').read()
    counts = []
    for label, rx, rep in RULES:
        text, n = rx.subn(rep, text)
        if n:
            counts.append(f'{label} {n}')
    open(path, 'w', encoding='utf-8').write(text)
    if path.endswith('.qmtemplate'):
        n = crew_counts(path)
        if n:
            counts.append(f'crew Count {n}')
    print(f'{name}: {", ".join(counts) or "no changes"}')
