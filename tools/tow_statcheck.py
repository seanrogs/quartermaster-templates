#!/usr/bin/env python3
"""Check TOW template stat lines and points against the stat tables printed in the books.

Usage:
  python3 tools/tow_statcheck.py --family "Tomb Kings"
  python3 tools/tow_statcheck.py --options --family "Tomb Kings"   # option costs
  python3 tools/tow_statcheck.py --template "Barrow Kingdoms" --show-missing

For every unit the source map marks as the template's own (all units, for a Grand Army), and for
every option with a profile (champions, crew, mounts), it looks for a book row of the form
  <name>  M WS BS S T W I A Ld [Points]
in the template's books, and compares the characteristics, and the points for units.

Book text is extracted with pdftotext (or OCR with tesseract for image-only PDFs) from the books
folder named in BOOKS_DIR, and cached in CACHE_DIR. Book text is never written into the repo.
Rows that can't be found are listed with --show-missing; check those by eye.
"""
import argparse, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import tow_lint as L

BOOKS_DIR = os.path.expanduser(os.environ.get(
    'TOW_BOOKS_DIR', '~/Library/Mobile Documents/iCloud~com~apple~iBooks/Documents'))
CACHE_DIR = os.path.expanduser(os.environ.get('TOW_BOOK_CACHE', '~/Library/Caches/tow_books'))
SOURCES = L.SOURCES
ALLOW = json.load(open(L.ALLOW_PATH))['allow'] if os.path.exists(L.ALLOW_PATH) else []

TOK = r'(?:\d+\+?|-|–|—|\(\+\d+\)|\+\d+)'
STATS = ('M', 'WS', 'BS', 'S', 'T', 'W', 'I', 'A', 'Ld')


def book_text(title):
    fn = SOURCES['books'].get(title)
    if not fn or fn.startswith('('):
        return None
    src = os.path.join(BOOKS_DIR, fn)
    if not os.path.exists(src):
        return None
    os.makedirs(CACHE_DIR, exist_ok=True)
    cache = os.path.join(CACHE_DIR, re.sub(r'[^\w.-]', '_', fn) + '.txt')
    if os.path.exists(cache) and os.path.getmtime(cache) >= os.path.getmtime(src):
        return open(cache, encoding='utf-8').read()
    if fn.endswith('.epub'):
        return None
    text = subprocess.run(['pdftotext', '-layout', src, '-'], capture_output=True, text=True).stdout
    if len(text.strip()) < 1000:  # image-only PDF: OCR it
        pages = int(re.search(r'Pages:\s+(\d+)', subprocess.run(
            ['pdfinfo', src], capture_output=True, text=True).stdout).group(1))
        out = []
        tmp = os.path.join(CACHE_DIR, 'ocr')
        os.makedirs(tmp, exist_ok=True)
        for p in range(1, pages + 1):
            png = os.path.join(tmp, f'p-{p}')
            subprocess.run(['pdftoppm', '-r', '200', '-f', str(p), '-l', str(p), '-png', '-singlefile',
                            src, png], check=True)
            out.append(subprocess.run(['tesseract', png + '.png', '-', '--psm', '6'],
                                      capture_output=True, text=True).stdout)
        text = '\n'.join(out)
    open(cache, 'w', encoding='utf-8').write(text)
    return text


def norm(v):
    v = v.replace('–', '-').replace('—', '-')
    m = re.fullmatch(r'\+(\d+)', v)
    return f'(+{m.group(1)})' if m else v


def template_stats(s):
    vals = {}
    for part in s.split('•'):
        m = re.fullmatch(r'(Ld|WS|BS|M|S|T|W|I|A)(.*)', part)
        if m:
            vals[m.group(1)] = norm(m.group(2))
    return vals


ROW = re.compile(r'^(?P<pre>.*?)(?P<stats>(?<![\w(+])(?:' + TOK + r'[ \t]+){8}' + TOK + r')'
                 r'(?:[ \t]+(?P<pts>\+?\d+|-)(?![\w"]))?')


def parse_row(line):
    """(row name, stats dict, points) for a printed stat row, or None."""
    m = ROW.match(line)
    if not m:
        return None
    pre = re.split(r'\s{3,}', m.group('pre').rstrip())[-1].strip()
    if not pre or not re.search(r'[A-Za-z]', pre):
        return None
    vals = [norm(v) for v in m.group('stats').split()]
    return pre, dict(zip(STATS, vals)), m.group('pts')


def key(name):
    n = name.lower().replace('’', "'").replace(',', '')
    n = re.sub(r'\(x\d+\)|\(champion\)', '', n)  # "Skeleton Crew (x2)" 
    n = re.sub(r'\s+', ' ', n).strip()
    n = re.sub(r'ii\b', 'us', n)  # Pegasii
    return re.sub(r's\b', '', n)  # crude singular, so "Men-at-Arms" meets "Man-at-Arms" below


def loose(a, b):
    a, b = key(a), key(b)
    a, b = (re.sub(r'\btrooper\b', 'troop', x) for x in (a, b))  # "State Trooper" rows under "State Troops"
    return a == b or a.replace('men', 'man') == b.replace('men', 'man')


def unit_tables(texts, unit_name):
    """Stat tables printed under a heading that names the unit: lists of rows."""
    tables = []
    # the heading may be the plural ("State Troops") and may share its line with the column header
    head = re.compile(r'(?:^\s*|\s{3,})' + r'\s+'.join(map(re.escape, unit_name.split())) + r's?(?:\s{3,}|\s*$)',
                      re.IGNORECASE)
    for title, text in texts:
        lines = text.split('\n')
        for i, line in enumerate(lines):
            if not head.search(line) or parse_row(line):
                continue
            rows = []
            for nxt in lines[i + 1:i + 14]:
                r = parse_row(nxt)
                if r:
                    rows.append(r)
                elif rows and re.search(r'Troop Type|Unit Size|Equipment', nxt):
                    break
            if rows:
                tables.append((title, rows))
    return tables


def named_rows(texts, name):
    out = []
    for title, text in texts:
        for line in text.split('\n'):
            r = parse_row(line)
            if r and loose(r[0], name):
                out.append((title, r[1], r[2]))
    return out


def points_str(p):
    return None if p is None else (f'{p:g}' if isinstance(p, float) else str(p))


def check_template(name, T, show_missing):
    meta = SOURCES['templates'][name]
    texts = [(b, book_text(b)) for b in meta['books']]
    texts = [(b, t) for b, t in texts if t]
    if meta['kind'] == 'Army of Infamy' and meta['base']:
        # borrowed units are linted against their source; units that are the AoI's own may be
        # printed in its own journal, or in the Grand Army's books
        texts += [(b, t) for b, t in ((b, book_text(b)) for b in SOURCES['templates'][meta['base']]['books']) if t]
    out, missing = [], []
    seen = set()

    def same(s, t, b, mount):
        # a mount's Wounds are written as a bonus, W(+5), where its own entry prints W 5
        return t == b or (mount and s == 'W' and t == f'(+{b})')

    def compare(where, stats, pts, candidates, mount=False):
        tv = template_stats(stats)
        best = None
        for title, bv, bp in candidates:
            diffs = [f'{s}: {tv.get(s)} | book {bv.get(s)}' for s in STATS if not same(s, tv.get(s), bv.get(s), mount)]
            if pts is not None and bp and bp != '-' and points_str(pts) != bp.lstrip('+'):
                diffs.append(f'Points: {points_str(pts)} | book {bp}')
            if best is None or len(diffs) < len(best[1]):
                best = (title, diffs)
        if best is None:
            missing.append(where)
        elif best[1] and not L.allowed({'code': 'STAT', 'template': name, 'path': where,
                                        'msg': '; '.join(best[1])}, ALLOW):
            out.append((where, best[0], best[1]))

    for u, path in L.all_units(T[name]):
        if meta['units'].get(u['Name']) != 'own' and meta['kind'] != 'Grand Army':
            continue
        k = (u['Name'], u.get('Stats'), u.get('Points'))
        if k in seen:
            continue
        seen.add(k)
        tables = unit_tables(texts, u['Name']) or unit_tables(texts, re.sub(r' Detachment$', '', u['Name']))
        opts = [(o, op, kk) for o, op, kk in L.walk_opts(u) if o.get('Stats') and not o['Stats'].startswith('R')]
        if u.get('Stats'):
            # the unit's own row: the first row of a table under its heading, or a row of its name
            cands = [(t, rows[0][1], rows[0][2]) for t, rows in tables] + named_rows(texts, u['Name'])
            cands += named_rows(texts, re.sub(r's? Detachment$', '', u['Name']))
            compare(u['Name'], u['Stats'], u.get('Points'), cands)
        for o, op, k in opts:
            where = ' > '.join([u['Name']] + op)
            nm = re.sub(r'^(\d+|additional) ', '', o['Name'])
            cands = [(t, r[1], r[2]) for t, rows in tables for r in rows if loose(r[0], nm)]
            if not cands:  # a mount or chariot printed as its own entry: the first row under its heading
                cands = [(t, rows[0][1], rows[0][2]) for t, rows in unit_tables(texts, nm)]
            compare(where, o['Stats'], None, cands or named_rows(texts, nm), mount=op and k == 'Mount')
    print(f'== {name}: {len(out)} with differences, {len(missing)} not found')
    for where, title, diffs in out:
        print(f'  {where} ({title}): ' + '; '.join(diffs))
    if show_missing and missing:
        print('  not found: ' + '; '.join(missing))
    return len(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--family')
    ap.add_argument('--template')
    ap.add_argument('--show-missing', action='store_true')
    a = ap.parse_args()
    T = L.load_all()
    names = [n for n, m in SOURCES['templates'].items() if m['kind'] != 'System'
             and (not a.family or m['family'] == a.family) and (not a.template or n == a.template)]
    total = sum(check_template(n, T, a.show_missing) for n in names)
    sys.exit(1 if total else 0)




# ---------------------------------------------------------------- option costs

OPT_LINE = re.compile(r'^\s*[-•]\s+(?P<text>.+?)\s*\.{3,}\s*(?P<pts>\+?\d+|Free)\s*(?:points?)?(?P<per>[^.\n]{0,22})',
                      re.IGNORECASE)


def unit_option_lines(texts, unit_name):
    """Option lines printed in the entries headed by the unit's name: (book, text, points)."""
    out = []
    head = re.compile(r'(?:^\s*|\s{3,})' + r'\s+'.join(map(re.escape, unit_name.split())) + r'(?:\s{3,}|\s*$)',
                      re.IGNORECASE)
    for title, text in texts:
        lines = text.split('\n')
        for i, line in enumerate(lines):
            if not head.search(line) or parse_row(line):
                continue
            # only headings followed by a stat table are unit entries
            if not any(parse_row(x) for x in lines[i + 1:i + 8]):
                continue
            for nxt in lines[i + 1:i + 90]:
                for col in re.split(r'\s{4,}(?=[-•]\s)', nxt):
                    m = OPT_LINE.match(' ' + col.strip())
                    if m:
                        pts = 0 if m.group('pts').lower() == 'free' else int(m.group('pts').lstrip('+'))
                        out.append((title, m.group('text'), pts))
                if re.match(r'\s*Special Rules:', nxt):
                    break
    return out


def row_option_lines(texts, unit_name):
    """Option lines after a stat row naming the unit, for characters printed in shared tables."""
    out = []
    for title, text in texts:
        lines = text.split('\n')
        for i, line in enumerate(lines):
            r = parse_row(line)
            if not r or not loose(r[0], unit_name):
                continue
            for nxt in lines[i + 1:i + 60]:
                for col in re.split(r'\s{4,}(?=[-•]\s)', nxt):
                    m = OPT_LINE.match(' ' + col.strip())
                    if m:
                        pts = 0 if m.group('pts').lower() == 'free' else int(m.group('pts').lstrip('+'))
                        out.append((title, m.group('text'), pts))
                if re.match(r'\s*Special Rules:', nxt):
                    break
    return out


def mount_lines(texts, unit_name):
    """Mount costs from "A Duke, Baron or Paladin may be mounted on a:" lists naming the unit."""
    out = []
    word = re.compile(r'\b' + re.escape(unit_name) + r'\b', re.IGNORECASE)
    for title, text in texts:
        lines = text.split('\n')
        for i, line in enumerate(lines):
            m = re.search(r'([A-Z][^:•]{0,80}?) may be mounted on', line)
            if not m or not word.search(m.group(1)):
                continue
            for nxt in lines[i + 1:i + 12]:
                mm = OPT_LINE.match(' ' + nxt.strip()) or OPT_LINE.match(nxt)
                if mm:
                    pts = 0 if mm.group('pts').lower() == 'free' else int(mm.group('pts').lstrip('+'))
                    out.append((title, mm.group('text'), pts))
                elif nxt.strip() and not nxt.strip().startswith(('•', '-')):
                    break
    return out


def allowance_lines(texts, unit_name):
    """(kind, points) from "may purchase magic items / a magic standard up to (a total of) N points"."""
    out = []
    word = re.compile(r'\b' + re.escape(unit_name) + r'\b', re.IGNORECASE)
    for title, text in texts:
        for m in re.finditer(r'([^\n•]{0,60}?)may purchase (magic items|a magic standard) (?:worth )?up to[^\d\n]*(\d+)',
                             text):
            # "A Priest of Ulric may…", not "A High Priest of Ulric may…"
            if re.search(r'(?:^|[•\s]An? |^\s*)' + re.escape(unit_name) + r's?\s*$', m.group(1), re.IGNORECASE):
                out.append(('Magic Items' if 'items' in m.group(2) else 'Magic Standard', int(m.group(3))))
    return out


def check_options(name, T):
    meta = SOURCES['templates'][name]
    texts = [(b, t) for b, t in ((b, book_text(b)) for b in meta['books']) if t]
    if meta['kind'] == 'Army of Infamy' and meta['base']:
        texts += [(b, t) for b, t in ((b, book_text(b)) for b in SOURCES['templates'][meta['base']]['books']) if t]
    diffs, unmatched, seen, checked = [], [], set(), [0]
    for u, path in L.all_units(T[name]):
        if meta['units'].get(u['Name']) != 'own' and meta['kind'] != 'Grand Army':
            continue
        if u['Name'] in seen:
            continue
        seen.add(u['Name'])
        lines = unit_option_lines(texts, u['Name']) or unit_option_lines(texts, re.sub(r' Detachment$', '', u['Name']))
        lines = lines + row_option_lines(texts, u['Name']) + mount_lines(texts, u['Name'])
        for kind, limit in allowance_lines(texts, u['Name']):
            have = [a.get('Limit') for a in u.get('Magic Items', []) if a.get('Name') == kind]
            if have and limit not in have:
                diffs.append({'code': 'STAT-OPT', 'template': name, 'path': f"{u['Name']} > {kind} allowance",
                              'msg': f'{have} | book {limit}'})
        if not lines:
            unmatched.append(u['Name'] + ' (no option list found)')
            continue
        for o, op, k in L.walk_opts(u):
            pts = o.get('Points')
            if not pts or len(op) > 1 and k != 'Mount':
                continue
            nm = re.sub(r'^\d+ ', '', o['Name']).lower()
            hits = [(t, txt, p) for t, txt, p in lines if re.search(r'\b' + re.escape(nm) + r'\b', txt.lower())
                    and 'may purchase' not in txt]
            if not hits:
                unmatched.append(' > '.join([u['Name']] + op))
            else:
                checked[0] += 1
            if hits and not any(p == pts for t, txt, p in hits):
                f = {'code': 'STAT-OPT', 'template': name, 'path': ' > '.join([u['Name']] + op),
                     'msg': f'{pts:g} | book ' + ', '.join(f'{p} ({txt[:50]})' for t, txt, p in hits[:3])}
                if not L.allowed(f, ALLOW):
                    diffs.append(f)
    print(f'== {name}: {checked[0]} option costs found in the book, {len(diffs)} differ, {len(unmatched)} not matched')
    for f in diffs:
        print(f"  {f['path']}: {f['msg']}")
    return diffs, unmatched


def main_options():
    ap = argparse.ArgumentParser()
    ap.add_argument('--options', action='store_true')
    ap.add_argument('--family')
    ap.add_argument('--template')
    ap.add_argument('--show-missing', action='store_true')
    a = ap.parse_args()
    T = L.load_all()
    for n, m in SOURCES['templates'].items():
        if m['kind'] == 'System' or (a.family and m['family'] != a.family) or (a.template and n != a.template):
            continue
        d, um = check_options(n, T)
        if a.show_missing and um:
            print('  not matched: ' + '; '.join(um))


if __name__ == '__main__':
    main_options() if '--options' in sys.argv else main()
