"""Sweep ledger: every sweep folder in research/ and every holding archive, for docs/coverage.html.

    python tools/build_sweeps.py            print the counts and what could not be placed
    python tools/build_sweeps.py --json     print the ledger as JSON

Nothing here is typed in by hand. A sweep is a folder of research/ that research/_index.py files under an area (or as
a contributed batch): its title, date and row count come from that index, its finds from its candidates.json. Each
find is given a holding archive by the patterns of repositories.json (docs/_repositories.py), the same way the
catalogue's entries are. An archive's depth is the deepest search recorded for it:

    volumes     it has rows on the coverage page (tools/build_coverage.py): searched volume by volume
    paged       a sweep went through volumes or images page by page (its folder name or title says so)
    catalogue   a sweep searched a catalogue, a portal or a printed finding aid
    none        no sweep is recorded: the archive is known from the catalogue alone

The open gaps are the first four tables of research/COVERAGE.md, row for row. A catalogue search does not show that an
archive holds no cipher, so no depth here says "nothing there".
"""
import collections, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
R = ROOT / 'research'
sys.path[:0] = [str(R), str(ROOT / 'docs')]
import _index as IX
import _repositories as RP

DEPTHS = ['volumes', 'paged', 'catalogue', 'none']
PAGED = re.compile(r'paging|page[- ]by[- ]page|page by page|sheeted|image screen|_screen|whole-filza', re.I)
GAP_TABLES = {'Never swept': 'never', 'Tried and blocked': 'blocked', 'Not looked at, though reachable': 'reachable',
              'Started and not finished': 'unfinished'}
COVERAGE_ARCHIVES = {'bnf': 'bnf', 'riksarkivet': 'riksarkivet'}       # coverage page archive -> repositories.json id
_NAMES = sorted(((n, r['id']) for r in RP.REG for n in {r['name'], r.get('short') or r['name']} if len(n) > 5),
                key=lambda x: -len(x[0]))


def plain(md):
    """A table cell or a title as text: no backticks, bold marks or link targets."""
    s = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', md)
    return re.sub(r'\s+', ' ', re.sub(r'[`*]', '', s)).strip()


def named(text):
    """Archives a line of prose names: by their registry name, then by a shelfmark pattern."""
    out, low = [], text.lower()
    for n, rid in _NAMES:
        if n.lower() in low and rid not in out: out.append(rid)
    g = RP._best(text, False)
    if g and g not in out: out.append(g)
    return out


def rows_of(folder):
    p = R / folder / 'candidates.json'
    if not p.is_file(): return None
    try: d = json.loads(p.read_text(encoding='utf-8'))
    except ValueError: return None
    return [r for r in d if isinstance(r, dict)] if isinstance(d, list) else None


def gaps():
    out, sec = [], None
    for line in (R / 'COVERAGE.md').read_text(encoding='utf-8').splitlines():
        if line.startswith('## '):
            sec = GAP_TABLES.get(line[3:].strip()); continue
        if not sec or not line.startswith('|') or re.match(r'\|\s*-', line): continue
        cells = [c.strip() for c in re.split(r'(?<!\\)\|', line.strip().strip('|'))]
        if cells[0] in ('Area', 'Source', 'Run') or len(cells) < 2: continue
        folders = sorted(set(f for f in re.findall(r'`([A-Za-z0-9_.-]+)`', line) if (R / f).is_dir()))
        note = cells[1:] if sec == 'never' else cells[1:-1]
        out.append(dict(kind=sec, source=plain(cells[0]), note=plain(' · '.join(c for c in note if c)) if note else '', sweeps=folders,
                        repos=named(plain(cells[0]))))
    return out


def build(volume_archives=()):
    """The ledger. volume_archives: coverage-page archive keys that have volume rows."""
    sweeps, per = [], collections.defaultdict(lambda: dict(sweeps=[], rows=0))
    for f in sorted(d.name for d in R.iterdir() if d.is_dir() and d.name != '__pycache__'):
        where = IX.place(f)
        if where not in IX.AREAS and where != 'contributed': continue
        title = plain(IX.title(f)) or f
        rs = rows_of(f)
        y, m, d = IX.when(f, title)
        found = collections.Counter(RP.guess(dict(r, id=None)) or 'unidentified' for r in rs or [])
        hinted = [x for x in named(title) if x not in found] if not rs or not (set(found) - {'unidentified'}) else []
        hinted += [t for t in f.split('_') if len(t) > 2 and t in RP.BY_ID and t not in found and t not in hinted and t != 'print']
        paged = bool(PAGED.search(f + ' ' + title))
        short = re.sub(r'\s*\((?:\d{1,2}(?:-\d{1,2})? )?(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* 20\d\d(?:, cloud session)?\)$', '', title) or title
        s = dict(folder=f, title=short, date=f'{y}-{m}-{d}' if y != '0000' else '', area=where if where in IX.AREAS else 'Sent by contributors',
                 rows=len(rs) if rs is not None else None, level='paged' if paged else 'catalogue',
                 images=sum(str(r.get('seen', '')).lower().startswith(('image', 'scan', 'yes')) for r in rs or []),
                 blocked=bool(re.search(r'\bblocked\b', title, re.I)), found=dict(found.most_common()), named=hinted)
        sweeps.append(s)
        for rid, n in found.items():
            if rid != 'unidentified': per[rid]['sweeps'].append(f); per[rid]['rows'] += n
        for rid in hinted: per[rid]['sweeps'].append(f)
    by = {s['folder']: s for s in sweeps}
    cat = collections.Counter(RP.of(e) for e in json.loads((ROOT / 'catalogue.json').read_text(encoding='utf-8'))['entries'])
    leads = collections.Counter(RP.of(dict(e, id=None)) for e in json.loads((R / 'leads.json').read_text(encoding='utf-8'))['leads'])
    G = gaps()
    vol = {COVERAGE_ARCHIVES[a] for a in volume_archives if a in COVERAGE_ARCHIVES}
    archives = []
    for r in RP.REG:
        p = per.get(r['id'], dict(sweeps=[], rows=0))
        if not (p['sweeps'] or cat[r['id']] or leads[r['id']] or r['id'] in vol): continue
        depth = 'volumes' if r['id'] in vol else 'paged' if any(by[f]['level'] == 'paged' for f in p['sweeps']) else 'catalogue' if p['sweeps'] else 'none'
        archives.append(dict(id=r['id'], name=r['name'], short=r.get('short') or r['name'], city=r.get('city', ''), country=r.get('country', '') or 'Not placed',
                             kind=r.get('kind', ''), url=r.get('url', ''), depth=depth, sweeps=sorted(p['sweeps'], key=lambda f: by[f]['date'], reverse=True),
                             finds=p['rows'], catalogue=cat[r['id']], leads=leads[r['id']],
                             gaps=[i for i, g in enumerate(G) if r['id'] in g['repos']]))
    return dict(sweeps=sweeps, archives=archives, gaps=G, areas=IX.AREAS + ['Sent by contributors'],
                loose=dict(catalogue=cat['unidentified'], leads=leads['unidentified']))


def main():
    L = build(COVERAGE_ARCHIVES)
    if '--json' in sys.argv:
        print(json.dumps(L, ensure_ascii=False, indent=1)); return
    S, A = L['sweeps'], L['archives']
    print(f'{len(S)} sweeps, {sum(s["rows"] or 0 for s in S)} finds, {len(A)} archives, {len(L["gaps"])} open gaps')
    print('depth:', dict(collections.Counter(a['depth'] for a in A)))
    print('sweep level:', dict(collections.Counter(s['level'] for s in S)), '· no candidates.json:', sum(s['rows'] is None for s in S))
    un = sum(s['found'].get('unidentified', 0) for s in S)
    print(f'finds with no archive matched: {un}; sweeps tied to no archive: {sum(not (set(s["found"]) - {"unidentified"}) and not s["named"] for s in S)}')
    print(f'catalogue entries with no archive: {L["loose"]["catalogue"]}; leads with no archive: {L["loose"]["leads"]}')


if __name__ == '__main__':
    main()
