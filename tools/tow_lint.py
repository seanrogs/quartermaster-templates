#!/usr/bin/env python3
"""Lint the Warhammer: The Old World templates against _notes/TOW/Conventions.md.

Usage:
  python3 tools/tow_lint.py                      # every finding, grouped by template
  python3 tools/tow_lint.py --summary            # counts by check and by family
  python3 tools/tow_lint.py --family Empire      # one family (as named in tools/tow_sources.json)
  python3 tools/tow_lint.py --template "Jade Fleet"
  python3 tools/tow_lint.py --check US-MOUNT     # one check (prefix match, e.g. DRIFT)
  python3 tools/tow_lint.py --warn               # include warnings (peer drift, options missing)

Findings listed in tools/tow_lint_allow.json are suppressed. Each allowance cites the
Conventions.md entry, book or decision that settles it. Exit status is 1 if any error remains.
"""
import argparse, glob, json, os, plistlib, re, sys
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOW = os.path.join(ROOT, 'TOW')
SOURCES = json.load(open(os.path.join(ROOT, 'tools', 'tow_sources.json')))
ALLOW_PATH = os.path.join(ROOT, 'tools', 'tow_lint_allow.json')

OPT_GROUPS = ('Equipment', 'Command', 'Mount', 'Magic')
UNIT_KEYS = ('Points', 'Stats', 'Special Rules', 'Minimum Size', 'Maximum Size', 'Tallies')
OPT_KEYS = ('Points', 'Stats', 'Special Rules', 'Tallies', 'Prerequisite', 'Maximum', 'Default',
            'Equipped', 'Magic Items', 'Count')
ITEM_KEYS = ('Points', 'Stats', 'Special Rules', 'Multiple', 'Prerequisite', 'Category')

# Conventions §3: troop types, lower case after the first word.
TROOP_TYPES = {
    'Regular infantry': 1, 'Heavy infantry': 1, 'Light infantry': 1, 'Monstrous infantry': 3,
    'Swarms': 3, 'War beasts': 1, 'Light cavalry': 2, 'Heavy cavalry': 2, 'Monstrous cavalry': 3,
    'Light chariot': 3, 'Heavy chariot': 5, 'Monstrous creature': 'W', 'Behemoth': 'W',
    'War machine': 'W',
}
CAVALRY = {'Light cavalry': 2, 'Heavy cavalry': 2, 'Monstrous cavalry': 3}
CHARIOT = {'Light chariot': 3, 'Heavy chariot': 5}
MONSTER = {'Monstrous creature', 'Behemoth'}
# Conventions §6: "*" items the book limits to one per model, so no Multiple.
STAR_SINGLE = {'The Fires of Nan-Gau*', 'Seal of Xing Po*', 'Wizard’s Staff*', 'Scroll of Invocation*',
               'Mantle of Stone*', 'Horned One*', 'The Armour of Jet*', '’Eadbuttin’ ’At*'}

# Conventions §6: the "*" convention covers magic items only, not Path to Glory abilities.
MAGIC_ITEM_CATEGORIES = {'Magic Weapon', 'Magic Armour', 'Talisman', 'Enchanted Item', 'Arcane Item',
                         'Magic Standard'}

findings = []


def add(level, code, tmpl, path, msg, values=None):
    findings.append({'level': level, 'code': code, 'template': tmpl, 'path': path, 'msg': msg,
                     'values': values})


def rule_set(sr):
    """Split Special Rules into (troop type head, set of rules), splitting on commas outside brackets."""
    if not isinstance(sr, str):
        return None, set()
    head, _, rest = sr.rpartition(';') if ';' in sr else ('', '', sr)
    parts, depth, cur = [], 0, ''
    for ch in rest:
        depth += ch == '('
        depth -= ch == ')'
        if ch == ',' and depth == 0:
            parts.append(cur.strip())
            cur = ''
        else:
            cur += ch
    if cur.strip():
        parts.append(cur.strip())
    return head.strip(), set(parts)


# ---------------------------------------------------------------- loading

def load_all():
    t = {}
    for f in sorted(glob.glob(os.path.join(TOW, '*.qmtemplate'))):
        t[os.path.basename(f)[:-11]] = plistlib.load(open(f, 'rb'))
    t['TOW.qmsystem'] = plistlib.load(open(os.path.join(TOW, 'TOW.qmsystem'), 'rb'))
    return t


def all_units(t):
    def rec(u, path):
        p = path + [u['Name']]
        yield u, p
        for a in u.get('Attached Units', []):
            yield from rec(a, p)
    for role in t.get('Organisation', []):
        for u in role.get('Units', []):
            yield from rec(u, [])


def walk_opts(u):
    """Yield (option, path of names, group key) for every option, through nested Options."""
    def rec(groups, path, key):
        for g in groups:
            for o in (g if isinstance(g, list) else [g]):
                p = path + [o.get('Name', '?')]
                yield o, p, key
                yield from rec(o.get('Options', []), p, key)
    for k in OPT_GROUPS:
        yield from rec(u.get(k, []), [], k)


def items(t):
    for c in t.get('Items', []):
        for i in c.get('Items', []):
            yield i


def strings(x, path=''):
    if isinstance(x, str):
        yield path, x
    elif isinstance(x, dict):
        for k, v in x.items():
            yield from strings(v, f'{path}/{k}' if k != 'Name' else path + '/Name')
    elif isinstance(x, list):
        for i, v in enumerate(x):
            name = v.get('Name') if isinstance(v, dict) else None
            yield from strings(v, f'{path}/{name}' if name else path)


def troop(sr):
    """Return (base type, character flag, raw head) from a Special Rules string."""
    if not sr:
        return None, False, ''
    head = sr.split(';')[0].strip()
    if ';' not in sr and head.split(' (')[0] not in TROOP_TYPES:
        return None, False, sr.split(',')[0].strip()
    char = '(character)' in head or '(named character)' in head
    base = head.split(' (')[0].strip()
    return base, char, head


def wounds(stats):
    if not stats:
        return None
    m = re.search(r'•W(?!S)([^•]*)', stats)
    return m.group(1) if m else None


def us(u):
    for tl in u.get('Tallies', []) or []:
        if tl.get('Name') == 'Unit Strength':
            return tl
    return None


# ---------------------------------------------------------------- checks

def check_text(name, t):
    for path, s in strings(t):
        where = path.strip('/')
        if "'" in s:
            add('error', 'TEXT-APOS', name, where, f'straight apostrophe: {s!r}')
        if '...' in s:
            add('error', 'TEXT-ELLIPSIS', name, where, f'"..." for "…": {s!r}')
        if ' ' in s or '​' in s:
            add('error', 'TEXT-SPACE', name, where, f'non-breaking or zero-width space: {s!r}')
        if '  ' in s or s != s.strip():
            add('error', 'TEXT-SPACE', name, where, f'double, leading or trailing space: {s!r}')
        if re.search('Ã|â€|Â', s):
            add('error', 'TEXT-MOJIBAKE', name, where, f'mojibake: {s!r}')


def check_rules_text(name, where, s):
    if not s:
        return
    if 'Hatred (All Enemies)' in s:
        add('error', 'RULE-HATRED', name, where, 'Hatred (All Enemies) for (all enemies)')
    for m in re.finditer(r'Extra Attacks \(([^)+][^)]*)\)', s):
        add('error', 'RULE-EXTRA-ATTACKS', name, where, f'Extra Attacks ({m.group(1)}) for (+{m.group(1)})')
    if 'Armour Save' in s:
        add('error', 'RULE-ARMOUR-SAVE', name, where, 'Armour Save for Armour Value')
    if re.search(r'Notes \(', s):
        add('error', 'RULE-NOTES-REF', name, where, 'book reference after Notes')


def check_stats(name, where, s):
    if not s:
        return
    if re.search(r'S:S[+-]', s):
        add('error', 'STATS-STRENGTH', name, where, f'S:S+N for S+N: {s}')
    if re.search(r'•\([A-Za-z]+[+-]', s):
        add('error', 'STATS-MODIFIER', name, where, f'grouped modifier, write WS(+1)•I(+1): {s}')


def check_troop(name, where, sr, is_mount=False, u_has_stats=True):
    base, char, head = troop(sr)
    if base is None:
        if not is_mount and (sr or u_has_stats):
            add('error', 'TROOP-FORMAT', name, where, f'no troop type and ";" in Special Rules: {sr!r}')
        return
    if base not in TROOP_TYPES:
        add('error', 'TROOP-TYPE', name, where, f'unknown troop type {head!r}')
    rest = head[len(base):].strip()
    if rest and rest not in ('(character)', '(named character)') and not rest.startswith('(Renegades '):
        add('error', 'TROOP-TYPE', name, where, f'troop type suffix {rest!r}')
    if base in CHARIOT and not is_mount:
        parts = [p.strip() for p in sr.split(';')]
        if len(parts) < 2 or not re.fullmatch(r'Armour Value \d\+', parts[1]):
            add('error', 'CHARIOT-AV', name, where, f'chariot without "; Armour Value N+;": {sr!r}')


def check_unit_strength(name, u, upath):
    where = ' > '.join(upath)
    sr = u.get('Special Rules', '')
    base, char, head = troop(sr)
    tl = us(u)
    if tl is None:
        if base:
            add('error', 'US-MISSING', name, where, 'no Unit Strength tally')
        return None
    if not isinstance(tl.get('Count'), float):
        add('error', 'US-REAL', name, where, f'Unit Strength Count is not a real: {tl.get("Count")!r}')
    if (u.get('Maximum Size') or 1) > 1 and not tl.get('Use Size'):
        add('error', 'US-USESIZE', name, where, 'multi-model unit without Use Size')
    exp = TROOP_TYPES.get(base)
    if char and base not in MONSTER and u.get('Mount'):
        # on foot by default: infantry 1, Ogres 3; cavalry or chariot riders are checked
        # as rider plus mount in check_mounts
        exp = TROOP_TYPES[base] if base in ('Regular infantry', 'Heavy infantry', 'Light infantry',
                                            'Monstrous infantry') else None
    if exp == 'W':
        w = wounds(u.get('Stats'))
        exp = float(w) if w and w.isdigit() else None
    if exp is not None and float(tl['Count']) != float(exp):
        add('error', 'US-UNIT', name, where, f'{head}: Unit Strength {tl["Count"]:g}, expected {exp:g}')
    return tl


def check_mounts(name, u, upath, tl):
    if tl is None:
        return
    c = float(tl['Count'])
    rw = wounds(u.get('Stats'))
    for g in u.get('Mount', []):
        for o in (g if isinstance(g, list) else [g]):
            where = ' > '.join(upath + [o.get('Name', '?')])
            mbase, _, mhead = troop(o.get('Special Rules', ''))
            mt = us(o)
            mw = wounds(o.get('Stats'))
            if mbase in CAVALRY:
                exp = CAVALRY[mbase] - c
            elif mbase in CHARIOT:
                exp = CHARIOT[mbase] - c
            elif mbase in MONSTER and rw and rw.isdigit() and mw:
                m = re.fullmatch(r'\(\+(\d+)\)|(\d+)', mw)
                if not m:
                    continue
                exp = int(rw) + int(m.group(1) or m.group(2)) - c
            else:
                continue
            got = float(mt['Count']) if mt else 0.0
            if got != exp:
                add('error', 'US-MOUNT', name, where,
                    f'{mhead} mount tally {got:g}, expected {exp:g} (character {c:g})')


def check_unit(name, u, upath):
    where = ' > '.join(upath)
    sr = u.get('Special Rules', '')
    check_troop(name, where, sr, u_has_stats=bool(u.get('Stats')))
    check_rules_text(name, where, sr)
    check_stats(name, where, u.get('Stats'))
    if '(named character)' in sr and u.get('Upper Limit') != 1:
        add('error', 'NAMED-LIMIT', name, where, f'named character with Upper Limit {u.get("Upper Limit")!r}')
    if 'Prerequisite' in u and not isinstance(u['Prerequisite'], list):
        add('error', 'PREREQ-TYPE', name, where, 'unit Prerequisite is not an array')
    check_allowances(name, where, u.get('Magic Items', []))
    # the same option in two groups is often deliberate (choose two, or alternatives with
    # different prerequisites); an identical copy within one group is a bug
    def dup_groups(groups, path):
        for g in groups:
            g = g if isinstance(g, list) else [g]
            c = Counter(json.dumps(o, sort_keys=True, default=str) for o in g)
            for o in g:
                if c[json.dumps(o, sort_keys=True, default=str)] > 1:
                    add('error', 'DUP-OPTION', name, ' > '.join(upath + path + [o.get('Name', '?')]),
                        'identical option twice in one group')
                dup_groups(o.get('Options', []), path + [o.get('Name', '?')])
    for k in OPT_GROUPS:
        dup_groups(u.get(k, []), [])
    tl = check_unit_strength(name, u, upath)
    check_mounts(name, u, upath, tl)
    for o, opath, key in walk_opts(u):
        ow = ' > '.join(upath + opath)
        on = o.get('Name', '')
        if on.lower() == 'wicked claws' and 'Stats' in o:
            add('error', 'WICKED-CLAWS', name, ow, 'wicked claws with a profile')
        if on == 'Battle Standard':
            add('error', 'BSB-NAME', name, ow, '"Battle Standard" for "Battle Standard Bearer"')
        if on == 'Battle Standard Bearer' and o.get('Maximum') != 1:
            add('error', 'BSB-MAX', name, ow, f'Battle Standard Bearer Maximum {o.get("Maximum")!r}')
        if 'Prerequisite' in o and not isinstance(o['Prerequisite'], list):
            add('error', 'PREREQ-TYPE', name, ow, 'option Prerequisite is not an array')
        check_rules_text(name, ow, o.get('Special Rules'))
        check_stats(name, ow, o.get('Stats'))
        if key == 'Mount' and len(opath) == 1:
            check_troop(name, ow, o.get('Special Rules', ''), is_mount=True)
        if (len(opath) > 1 and o.get('Stats') and not o.get('Points') and o.get('Default')
                and o.get('Maximum') is not None and o.get('Count') != abs(o['Maximum'])):
            add('error', 'CREW-COUNT', name, ow,
                f'free crew/beast Count {o.get("Count")!r}, Maximum {o["Maximum"]!r}')
        check_allowances(name, ow, o.get('Magic Items', []))


def check_allowances(name, where, allowances):
    for a in allowances or []:
        p = a.get('Prerequisite')
        if isinstance(p, list) and len(p) == 1:
            add('error', 'PREREQ-TYPE', name, f'{where} > {a.get("Name")}',
                'one-entry allowance Prerequisite should be a string')


def check_items(name, t):
    for i in items(t):
        n = i['Name']
        where = 'Items > ' + n
        check_rules_text(name, where, i.get('Special Rules'))
        check_stats(name, where, i.get('Stats'))
        if i.get('Category') not in MAGIC_ITEM_CATEGORIES:
            continue  # runes, gifts, virtues and Path to Glory abilities: the "*" rule is for magic items
        if n.endswith('*') and not i.get('Multiple') and n not in STAR_SINGLE:
            add('error', 'ITEM-MULTIPLE', name, where, '"*" item without Multiple')
        if n in STAR_SINGLE and i.get('Multiple'):
            add('error', 'ITEM-MULTIPLE', name, where, 'item limited to one per model has Multiple')
        if not n.endswith('*') and i.get('Multiple'):
            add('error', 'ITEM-MULTIPLE', name, where, 'Multiple on an item not marked "*"')


def check_version(name, t, catalogue):
    v = catalogue.get(name)
    if v is not None and v != t.get('Version'):
        add('error', 'VERSION', name, '', f'Version {t.get("Version")} but catalogue {v}')


# ---------------------------------------------------------------- source drift

def unit_index(t):
    """Name -> list of (unit, parent name or None), in template order."""
    idx = {}
    for u, p in all_units(t):
        idx.setdefault(u['Name'], []).append((u, p[-2] if len(p) > 1 else None))
    return idx


def match_copy(copies, parent):
    """The source copy to compare with: same parent, else same standalone-or-attached kind."""
    for u, par in copies:
        if par == parent:
            return u
    for u, par in copies:
        if (par is None) == (parent is None):
            return u
    return None


def opt_index(u):
    idx = {}
    for o, p, k in walk_opts(u):
        idx.setdefault(' > '.join(p), o)
    return idx


def fmt(v):
    return json.dumps(v, ensure_ascii=False, default=str)


def compare_units(level, code, name, u, src_name, s, show_missing, parent=None):
    where = f'{parent} > {u["Name"]}' if parent else u['Name']
    for k in UNIT_KEYS:
        if u.get(k) != s.get(k):
            add(level, f'{code}-UNIT', name, f'{where} / {k}', f'{fmt(u.get(k))} | {src_name}: {fmt(s.get(k))}',
                (u.get(k), s.get(k)))
    a, b = opt_index(u), opt_index(s)
    for p, o in a.items():
        if p in b:
            for k in OPT_KEYS:
                if o.get(k) != b[p].get(k):
                    add(level, f'{code}-OPT', name, f'{where} > {p} / {k}',
                        f'{fmt(o.get(k))} | {src_name}: {fmt(b[p].get(k))}', (o.get(k), b[p].get(k)))
    if show_missing:
        for p in b:
            if p not in a:
                add('warn', 'OPT-MISSING', name, f'{where} > {p}', f'option in {src_name} only')


def check_drift(T, show_warn):
    idx = {n: unit_index(t) for n, t in T.items()}
    item_idx = {n: {i['Name']: i for i in items(t)} for n, t in T.items()}
    for name, meta in SOURCES['templates'].items():
        if name not in T:
            add('error', 'MAP-STALE', name, '', 'template in the source map but not on disk')
            continue
        units = meta['units']
        for un, copies in idx[name].items():
            if un not in units:
                add('error', 'MAP-UNMAPPED', name, un, 'unit missing from tools/tow_sources.json')
                continue
            src = units[un]
            if src == 'own':
                continue
            if un not in idx.get(src, {}):
                add('error', 'MAP-SOURCE', name, un, f'source {src} has no such unit')
                continue
            for u, parent in copies:
                s = match_copy(idx[src][un], parent)
                if s is not None:
                    compare_units('error', 'DRIFT', name, u, src, s, show_warn, parent)
        for un in units:
            if un not in idx[name]:
                add('error', 'MAP-STALE', name, un, 'unit in the source map but not in the template')
        for itn, src in meta.get('items', {}).items():
            i = item_idx[name].get(itn)
            if i is None:
                add('error', 'MAP-STALE', name, 'Items > ' + itn, 'item in the source map but not in the template')
                continue
            if src == 'own':
                continue
            s = item_idx.get(src, {}).get(itn)
            if s is None:
                add('error', 'MAP-SOURCE', name, 'Items > ' + itn, f'source {src} has no such item')
                continue
            for k in ITEM_KEYS:
                if i.get(k) != s.get(k):
                    add('error', 'DRIFT-ITEM', name, f'Items > {itn} / {k}', f'{fmt(i.get(k))} | {src}: {fmt(s.get(k))}')
        for itn in item_idx[name]:
            if itn not in meta.get('items', {}):
                add('error', 'MAP-UNMAPPED', name, 'Items > ' + itn, 'item missing from tools/tow_sources.json')
    sysitems = item_idx['TOW.qmsystem']
    for name in T:
        if name == 'TOW.qmsystem':
            continue
        for itn in item_idx[name]:
            if itn in sysitems:
                add('error', 'ITEM-DUPLICATE', name, 'Items > ' + itn, 'also in TOW.qmsystem')
    if show_warn:
        for peer in SOURCES.get('peers', []):
            ts = peer['templates']
            first = ts[0]
            for other in ts[1:]:
                a, b = idx[other].get(peer['unit']), idx[first].get(peer['unit'])
                u, s = (a[0][0] if a else None), (b[0][0] if b else None)
                if u and s:
                    compare_units('warn', 'PEER', other, u, first, s, False)


# ---------------------------------------------------------------- main

def family_of(name):
    return SOURCES['templates'].get(name, {}).get('family', '?')


def load_catalogue():
    out = {}
    cat = json.load(open(os.path.join(ROOT, 'catalogue.json')))

    def rec(x):
        if isinstance(x, dict):
            if 'filename' in x and 'version' in x:
                out[x['filename']] = x['version']
            for v in x.values():
                rec(v)
        elif isinstance(x, list):
            for v in x:
                rec(v)
    for g in cat['gameSystems']:
        if g.get('id') == 'TOW':
            rec(g)
    return out


def allowed(f, allow):
    for a in allow:
        if a['code'] != f['code'] and not (a['code'].endswith('*') and f['code'].startswith(a['code'][:-1])):
            continue
        if a.get('template') not in (None, f['template']):
            continue
        if 'path' in a and not f['path'].startswith(a['path']):
            continue
        if 'contains' in a and a['contains'] not in f['msg']:
            continue
        if 'rules_added' in a or 'rules_removed' in a:
            # a Special Rules difference, allowed only if it is exactly these named rules
            if not f['path'].endswith('/ Special Rules') or not f.get('values'):
                continue
            (ha, ra), (hb, rb) = rule_set(f['values'][0]), rule_set(f['values'][1])
            if ha != hb or ra - rb != set(a.get('rules_added', [])) or rb - ra != set(a.get('rules_removed', [])):
                continue
        return True
    return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--summary', action='store_true')
    ap.add_argument('--family')
    ap.add_argument('--template')
    ap.add_argument('--check')
    ap.add_argument('--warn', action='store_true')
    ap.add_argument('--no-allow', action='store_true')
    args = ap.parse_args()

    T = load_all()
    catalogue = load_catalogue()
    for name, t in T.items():
        check_text(name, t)
        check_items(name, t)
        if name != 'TOW.qmsystem':
            check_version(name, t, catalogue)
        for u, p in all_units(t):
            check_unit(name, u, p)
    check_drift(T, args.warn)

    allow = [] if args.no_allow or not os.path.exists(ALLOW_PATH) else json.load(open(ALLOW_PATH))['allow']
    out = [f for f in findings if not allowed(f, allow)]
    if not args.warn:
        out = [f for f in out if f['level'] == 'error']
    if args.family:
        out = [f for f in out if family_of(f['template']) == args.family]
    if args.template:
        out = [f for f in out if f['template'] == args.template]
    if args.check:
        out = [f for f in out if f['code'].startswith(args.check)]

    if args.summary:
        print('By check:')
        for k, v in sorted(Counter(f['code'] for f in out).items()):
            print(f'  {v:5}  {k}')
        print('By family:')
        for k, v in sorted(Counter(family_of(f['template']) for f in out).items()):
            print(f'  {v:5}  {k}')
    else:
        by = defaultdict(list)
        for f in out:
            by[f['template']].append(f)
        for t in sorted(by):
            print(f'== {t}')
            for f in by[t]:
                mark = '' if f['level'] == 'error' else ' (warn)'
                print(f"  {f['code']}{mark}  {f['path']}: {f['msg']}")
    print(f"{sum(f['level'] == 'error' for f in out)} errors, {sum(f['level'] == 'warn' for f in out)} warnings")
    sys.exit(1 if any(f['level'] == 'error' for f in out) else 0)


if __name__ == '__main__':
    main()
