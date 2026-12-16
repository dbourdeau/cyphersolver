"""The SOLVED_RANKING.md composite scores, by target folder.

Each row of the "Composite ranking" table ends with a hidden tag naming the profile folders it scores,
`<!-- t:folder1,folder2 -->`, written by `python docs/_ranking.py --tag` (15 Dec 2026) and by the /writeup skill
for new rows.  scores() reads them; the points system (_points.py) weights a solution by its row's score.

  python docs/_ranking.py            # coverage: rows tagged, profiles scored, rows untagged
  python docs/_ranking.py --tag      # propose tags for untagged rows; --write puts the sure ones in the file
                                     # and lists the rest in research/ranking_tags_review.md
"""
import re, sys, json, pathlib, collections

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
RANKING = ROOT / 'SOLVED_RANKING.md'
TAG = re.compile(r'<!-- t:([A-Za-z0-9_.,-]+) -->')
ROW = re.compile(r'^\| *\d+ *†? *\|')


def table_rows(text=None):
    """(line index, line) for each row of the Composite ranking table."""
    lines = (text if text is not None else RANKING.read_text(encoding='utf-8')).split('\n')
    out, inside = [], False
    for i, l in enumerate(lines):
        if l.startswith('## '): inside = l.strip() == '## Composite ranking'
        elif inside and ROW.match(l): out.append((i, l))
    return out


def row_score(line):
    """The composite score of a row (the **x.xx** cell), or None."""
    m = re.search(r'\| \*\*(\d\.\d\d)\*\* \|', line)
    return float(m.group(1)) if m else None


def scores(text=None):
    """{folder: composite score}.  A folder on several rows takes the highest."""
    out = {}
    for _, l in table_rows(text):
        s, m = row_score(l), TAG.search(l)
        if s is None or not m: continue
        for f in m.group(1).split(','):
            out[f] = max(out.get(f, 0), s)
    return out


# --- tagging ----------------------------------------------------------------------------------------------------

STOP = set('the of to and a an in de la le du des di da del von van from with by for on at il el et no nos ff f letter letters cipher'.split())


def words(t):
    t = re.sub(r'\*\*|\[|\]|\(https?://[^)]*\)', ' ', t.lower())
    return {w for w in re.findall(r'[a-zà-ÿ0-9]+', t) if w not in STOP and len(w) > 1}


def ids(t):
    """Identifiers that pin a row to a target: DECODE R-numbers, catalogue numbers, folder and page links."""
    out = {('R', r) for r in re.findall(r'\bR ?(\d{3,5})\b', t)}
    out |= {('cat', c) for c in re.findall(r'catalogue (?:no\. |entries? |nos?\. )?(\d{1,4})\b', t)}
    out |= {('dir', d.lower()) for d in re.findall(r'targets/([A-Za-z0-9_.-]+?)/', t)}
    out |= {('slug', s.lower()) for s in re.findall(r'cyphersolver\.com/([A-Za-z0-9_-]+)\.html', t)}
    out |= {('slug', s.lower()) for s in re.findall(r'docs/([A-Za-z0-9_-]+)\.html', t)}
    return out


def candidates():
    """Results ledger rows as match candidates: (folders, words, ids)."""
    sys.path.insert(0, str(HERE))
    import _results as R
    import _methods as M
    paths = M.profile_paths()
    out = []
    for r in R.rows():
        fs = sorted({d.rstrip('/').split('/')[-1].lower() for d in r['dirs']} & set(paths))
        if not fs: continue
        out.append((fs, words(r['target']), ids(r['target'] + ' ' + r.get('where', '')) | {('slug', s) for s in r['slugs']}))
    return out, set(paths)


def propose(line, cands, folders):
    """(folders, confidence, why) for one ranking row."""
    tgt = line.split('|')[2]
    rid, rw = ids(line), words(tgt)
    direct = {v for k, v in rid if k in ('dir', 'slug') and v in folders}
    if direct: return sorted(direct), 'sure', 'link'
    best = []
    for fs, cw, ci in cands:
        hard = {x for x in rid & ci if x[0] in ('R', 'cat', 'slug', 'dir')}
        j = len(rw & cw) / max(1, len(rw | cw))
        best.append((len(hard), j, fs))
    best.sort(key=lambda b: (-b[0], -b[1]))
    if not best: return [], 'none', ''
    h, j, fs = best[0]
    second = best[1] if len(best) > 1 else (0, 0, [])
    if h and (h > second[0] or j - second[1] > 0.15): return fs, 'sure', f'ids {h}, overlap {j:.2f}'
    if not h and j >= 0.45 and j - second[1] > 0.15: return fs, 'sure', f'overlap {j:.2f}'
    if j >= 0.25 or h: return fs, 'check', f'ids {h}, overlap {j:.2f} (next {second[1]:.2f} {",".join(second[2])})'
    return [], 'none', f'best overlap {j:.2f} {",".join(fs)}'


def tag(write=False):
    text = RANKING.read_text(encoding='utf-8')
    lines = text.split('\n')
    cands, folders = candidates()
    n = collections.Counter(); review = []
    for i, l in table_rows(text):
        if TAG.search(l): n['already'] += 1; continue
        fs, conf, why = propose(l, cands, folders)
        n[conf] += 1
        label = re.sub(r'\*\*', '', l.split('|')[2]).strip()[:110]
        if conf == 'sure' and write:
            lines[i] = l.rstrip().rstrip('|').rstrip() + f' <!-- t:{",".join(fs)} --> |'
        else:
            review.append(f'| {i + 1} | {label} | {",".join(fs) or "-"} | {conf} | {why} |')
    if write:
        RANKING.write_bytes('\n'.join(lines).encode('utf-8'))
        rv = ROOT / 'research' / 'ranking_tags_review.md'
        rv.write_text('# SOLVED_RANKING rows left untagged by `_ranking.py --tag`\n\n'
                      'Proposed folder, confidence and why. Add `<!-- t:folder -->` before the last `|` of the row by hand.\n\n'
                      '| Line | Row | Proposed | Confidence | Why |\n|---|---|---|---|---|\n' + '\n'.join(review) + '\n', encoding='utf-8', newline='\n')
    print(dict(n))
    return review


def coverage():
    rows = table_rows()
    tagged = sum(1 for _, l in rows if TAG.search(l))
    print(f'rows: {len(rows)}, tagged: {tagged}, untagged: {len(rows) - tagged}, folders scored: {len(scores())}')


if __name__ == '__main__':
    if '--tag' in sys.argv:
        for r in tag('--write' in sys.argv)[:40]: print(r)
    else:
        coverage()
