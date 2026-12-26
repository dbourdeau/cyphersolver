"""One count of the results ledger, for every page that shows a total.

Three units appear on the site and in the README, and they are not the same number:
  entry     one row of ../results.json (homepage chart, README table, contributors' progress chart)
  write-up  one page listed on writeups.html (glossary, "Browse the write-ups", the collections)
  solve     one successful recovery of a key from ciphertext alone whose text was read (homepage headline; _progress.py)
A page that shows a total names its unit. The totals of entries come from summary() below.

How much of an entry was read comes from the target's profile.json, not from the wording of the ledger's Extent cell.
The cell is used where the profile cannot say: a target with several entries (its class covers them all together), a
target classed "already solved" (the class does not say how much is transcribed here), or one with no profile (famous
targets, folios of LJS 51).

problems() lists what would make two totals disagree. `python docs/_check_writeup.py --gate` fails on it, and
  python docs/_counts.py        prints the totals, the bridge from entries to solves, and any problem.
"""
import functools, json, pathlib, re, sys
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import _methods as M

READ_KEYS = tuple(M.KEY[m] for m in M.METHODS if m not in (M.NOT, M.NA))     # the entries that can carry a reading
CT = M.KEY[M.CT]
# Entries filed under another method than their profile's on purpose: folder -> why. Remove the line when it is settled.
HELD = {
    'caprile1519': 'the contributed partial reading is held until the archivists\' key sheet has been tried (NOTES.md, Status)',
    'kaliningrad': 'the contributed key and text are not yet checked against the lyrics (NOTES.md, Status)',
}


@functools.lru_cache(maxsize=None)
def profiles():
    paths = M.profile_paths()
    with ThreadPoolExecutor(16) as pool:                 # some 2,300 small files: reading them one by one is slow on a cold disk
        return {f: p for f, p in zip(paths, pool.map(M.load, paths.values())) if p}


def folders_of(row):
    return list(dict.fromkeys(f.lower() for f in row['folders']))


def combine(extents):
    """One extent for several: complete or none only when all are."""
    s = set(extents)
    return s.pop() if len(s) == 1 else 'partial' if s else None


def cell_extent(cell):
    """What the ledger's Extent cell says in so many words, or None when it only gives a figure."""
    m = re.match(r'(complete|partial|none|read in part)\b', cell.strip().lower())
    return {'read in part': 'partial'}.get(m.group(1), m.group(1)) if m else None


def extent_of(row, profs, n_rows):
    """'complete', 'partial' or 'none' (key obtained, text not read) for an entry with a reading method, else None.
    n_rows: {folder: number of ledger entries}, which tells a split target from one entry with several parts."""
    if row['key'] not in READ_KEYS: return None
    pages = [M.PAGE_METHOD[s] for s in row['slugs'] if s in M.PAGE_METHOD]
    if pages: return combine(e for _, e, _ in pages)
    got = []
    for f in folders_of(row):
        prof = profs.get(f)
        if not prof: continue
        parts = [x['extent'] for x in (prof.get('outcome') or {}).get('parts') or [] if x.get('method') == row['method']]
        said = cell_extent(row.get('extent', ''))
        if said and (n_rows[f] > 1 or (prof.get('outcome') or {}).get('class') == 'already solved'): got.append(said)
        else: got.append(combine(parts) if parts and n_rows[f] > 1 else M.extent(prof))
    got = [e for e in got if e in ('complete', 'partial', 'none')]
    return combine(got) if got else cell_extent(row.get('extent', ''))


def entries(rows=None, profs=None):
    """The ledger's records (_results.rows) with 'read': how much of the entry's text was read (extent_of)."""
    if rows is None:
        import _results as R
        rows = R.rows()
    profs = profiles() if profs is None else profs
    n_rows = Counter(f for r in rows for f in folders_of(r))
    return [dict(r, read=extent_of(r, profs, n_rows)) for r in rows]


def summary(ents=None):
    """{'total', 'read', 'unread', 'methods': {key: {'entries', 'complete', 'partial', 'none'}}}. 'read' is the entries
    whose text was read in full or in part; 'unread' those with a key whose text does not read."""
    ents = entries() if ents is None else ents
    out = {k: dict(entries=0, complete=0, partial=0, none=0) for k in [*(M.KEY[m] for m in M.METHODS), 'active']}
    for e in ents:
        out[e['key']]['entries'] += 1
        if e['read']: out[e['key']][e['read']] += 1
    return dict(total=len(ents), read=sum(c['complete'] + c['partial'] for c in out.values()),
                unread=sum(c['none'] for c in out.values()), methods=out)


def bridge(ents, progress):
    """How the ciphertext-only entries become the ciphertext-only solves (progress: _progress.measure's result)."""
    solved = lambda e: [s for f in folders_of(e) for s in progress['profiles'].get(f, {}).get('solutions', [])]
    ct = [e for e in ents if e['key'] == CT]
    unread = [e for e in ct if e['read'] == 'none']
    left = [e for e in ct if e['read'] != 'none' and not solved(e)]
    return dict(entries=len(ct), unread=len(unread), excluded=len(left), counted=len(ct) - len(unread) - len(left),
                solves=progress['totals']['solutions'], excluded_folders=sorted(f for e in left for f in folders_of(e)))


def bridge_text(b):
    s = lambda n, one, many: f'{n:,} {one if n == 1 else many}'
    out = (f'The ledger has {s(b["entries"], "ciphertext-only entry", "ciphertext-only entries")}. In {b["unread"]:,} the key was '
           f'recovered but the text does not read, and in {b["excluded"]:,} part of the key came from another source')
    if b['solves'] == b['counted']: return out + f'. That leaves {b["solves"]:,} solves.'
    return out + f'. The other {b["counted"]:,} entries hold {b["solves"]:,} separate solves.'


# ---------------------------------------------------------------------------
# what would make two totals disagree

def problems(ents=None, profs=None, rules=None):
    """{folder: [problem]}: an entry filed under a method its profile does not give, an Extent cell that contradicts the
    profile, and a ciphertext-only reading nobody has ruled in or out of the solves."""
    profs = profiles() if profs is None else profs
    ents = entries(profs=profs) if ents is None else ents
    rules = json.loads((HERE / '_progress_rules.json').read_text(encoding='utf-8')) if rules is None else rules
    out = defaultdict(list)
    filed = defaultdict(set)                    # folder -> the methods its entries are filed under
    for e in ents:
        for f in folders_of(e): filed[f].add(e['method'])
    for e in ents:
        name = re.sub(r'[*`]', '', e.get('target', ''))[:60]
        for f in folders_of(e):
            o = (profs.get(f) or {}).get('outcome') or {}
            if not o or not e['method']: continue
            methods = {o.get('method')} | {x.get('method') for x in o.get('parts') or []}
            if e['method'] not in methods:
                # a folder of several items (napoleon: a letter read, two not attacked) passes when one entry has its method
                if f not in HELD and o.get('method') not in filed[f]:
                    out[f].append(f'results.json files "{name}" under "{e["method"]}", profile.json says "{o.get("method")}": move the entry '
                                  '(python docs/_results.py --add) or correct the profile')
                continue
            if f in HELD: out[f].append('listed in HELD (docs/_counts.py) but entry and profile now agree: remove it there')
            if e['key'] == CT and e['read'] in ('complete', 'partial') and methods != {M.CT} and 'solutions' not in rules.get(f, {}):
                out[f].append('a ciphertext-only entry whose profile also gives another method: say in docs/_progress_rules.json whether it '
                              'counts as a solve ("solutions": ["' + f + '"] or []), with the reason (PROGRESS.md)')
        said = cell_extent(e.get('extent', ''))
        if e['read'] and said and said != e['read']:
            out[(folders_of(e) or [name])[0]].append(f'the Extent cell of "{name}" says {said}, the profile gives {e["read"]}')
        if e['key'] in READ_KEYS and not e['read']:
            out[(folders_of(e) or [name])[0]].append(f'"{name}" has no profile and an Extent cell that starts with none of complete, partial, none')
    return dict(out)


SHOWN = {     # total -> [(file, pattern)]: the same figure wherever the built pages show it
    'write-ups': [('docs/writeups.html', r'Index &middot; ([\d,]+) write-ups'), ('docs/index.html', r'All ([\d,]+) write-ups'),
                  ('README.md', r'\*\*([\d,]+)\*\* \[write-ups\]')],
    'open ciphers': [('docs/index.html', r'<b>([\d,]+)</b> open ciphers'), ('README.md', r'\*\*([\d,]+)\*\* \[open targets\]')],
    'entries read': [('README.md', r'\*\*([\d,]+)\*\* entries'), ('docs/index.html', r'<b>([\d,]+)</b> of [\d,]+ (?:entries|taken on)')],
}


def shown_problems(root=ROOT):
    """Totals that differ between the built pages. One build writes them all, so a difference means a page was built or
    edited apart from the others."""
    out = []
    for what, places in SHOWN.items():
        seen = defaultdict(set)
        for name, rx in places:
            p = root / name
            for v in re.findall(rx, p.read_text(encoding='utf-8')) if p.exists() else []: seen[int(v.replace(',', ''))].add(name)
        if len(seen) > 1:
            out.append(f'{what}: ' + ', '.join(f'{n:,} in {" and ".join(sorted(f))}' for n, f in sorted(seen.items())) + ' (rebuild the site)')
    return out


if __name__ == '__main__':
    try: sys.stdout.reconfigure(encoding='utf-8')
    except Exception: pass
    ents = entries(); s = summary(ents)
    print(f'{s["total"]} entries: {s["read"]} read in full or in part, {s["unread"]} with a key whose text does not read')
    for k, c in s['methods'].items(): print(f'  {k:10s} {c["entries"]:5d}  complete {c["complete"]:4d}  partial {c["partial"]:4d}  text not read {c["none"]:3d}')
    pr = problems(ents)
    for f, xs in sorted(pr.items()):
        for x in xs: print(f'  {f}: {x}')
    import _build_stats, _progress
    data = _progress.measure(_build_stats.load(), profiles(), json.loads((ROOT / 'docs/_progress_rules.json').read_text(encoding='utf-8')))
    print(bridge_text(bridge(ents, data)))
    shown = shown_problems()
    for x in shown: print(f'  pages disagree: {x}')
    print(f'result: {"consistent" if not pr and not shown else f"{len(pr)} target(s) and {len(shown)} page total(s) to settle"}')
    sys.exit(1 if pr or shown else 0)
