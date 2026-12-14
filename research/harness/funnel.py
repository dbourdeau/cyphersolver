"""The lead funnel: one resumable state file per sweep (research/harness/PLAN.md).

    python research/harness/funnel.py init    <sweep_dir> <card.json>   start a sweep from a sweep card
    python research/harness/funnel.py counts  <sweep_dir>               hit count per term (cheap, 1 request each)
    python research/harness/funnel.py harvest <sweep_dir>               run the card's adapter over its terms
    python research/harness/funnel.py next    <sweep_dir> triage [--limit 60] [--out f.json]
                                                                        a batch for a triage agent
    python research/harness/funnel.py apply   <sweep_dir> triage <verdicts.json>
                                                                        [{"n": 12, "v": "keep|drop|key", "r": "why"}]
    python research/harness/funnel.py dedup   <sweep_dir> [--redo]      known.py corpus check on every kept hit
    python research/harness/funnel.py next    <sweep_dir> new --out f.json      batch for the rank agent (stage 2b)
    python research/harness/funnel.py apply   <sweep_dir> rank <tiers.json>     [{"n": 12, "tier": "A|B|C", "when", "why"}]
    python research/harness/funnel.py queue   <sweep_dir> [--tier A | --n 931,13] [--limit 20]
                                                                        move ranked rows into stages 4-7; prints their n
    python research/harness/funnel.py show    <sweep_dir> <n>           one row in full (agents read this)
    python research/harness/funnel.py ingest  <sweep_dir>               apply stages/<stage>/<n>.json written by agents
    python research/harness/funnel.py export  <sweep_dir>               candidates.json + vetting.json
    python research/harness/funnel.py check   <sweep_dir>               research/vet.py --check rules on vetting.json
    python research/harness/funnel.py batches <sweep_dir> triage|rank [--size 56]
                                                                        batch files + the pairs list for workflows/batches.js
    python research/harness/funnel.py apply-batches <sweep_dir> triage|rank --by "<model>"
    python research/harness/funnel.py readme  <sweep_dir> --by "<who>"  README.draft.md from the state file
    python research/harness/funnel.py stats   <sweep_dir>               yield per stage
    python research/harness/funnel.py review  <sweep_dir>               review.md: kept hits, key leads, drop sample

State: <sweep_dir>/funnel.json = {"card": {...}, "log": [...], "rows": {"<source>:<id>": row}}. Each row carries
"n" (a short number agents use), "stage" and "history" (one entry per stage decision: stage, verdict, reason, by).

Stages: triage -> dedup -> new (waiting for prior art / leaf, the next harness stages) | known | dropped | key_lead.
Rules applied in code before any model sees a hit: a unit that starts after 1950 is dropped ("rule: after 1950").
Nothing here writes outside <sweep_dir>.
"""
import argparse
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, 'research', 'archive_sweep_2026-10'))

LAST_YEAR = 1950


def load(d):
    with open(os.path.join(d, 'funnel.json'), encoding='utf-8') as fh:
        return json.load(fh)


def save(d, st):
    p = os.path.join(d, 'funnel.json')
    tmp = p + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as fh:
        json.dump(st, fh, ensure_ascii=False, indent=1)
    os.replace(tmp, p)


def cmd_init(a):
    os.makedirs(a.dir, exist_ok=True)
    if os.path.exists(os.path.join(a.dir, 'funnel.json')):
        sys.exit('funnel.json exists; not overwriting')
    with open(a.card, encoding='utf-8') as fh:
        card = json.load(fh)
    save(a.dir, {'card': card, 'log': [], 'rows': {}})
    print('initialised', a.dir)


def cmd_counts(a):
    from adapters import load as load_adapter
    st = load(a.dir)
    ad = load_adapter(st['card']['source'])
    if hasattr(ad, 'configure'):
        ad.configure(st['card'])
    c = ad.counts(st['card']['terms'])
    st['card']['counts'] = c
    save(a.dir, st)
    for t, n in sorted(c.items(), key=lambda x: -x[1]):
        print(f'{n:7d}  {t}')


def cmd_harvest(a):
    from adapters import load as load_adapter
    from adapters.base import Blocked
    st = load(a.dir)
    card = st['card']
    ad = load_adapter(card['source'])
    if hasattr(ad, 'configure'):
        ad.configure(card)
    rows = st['rows']
    nxt = max([r['n'] for r in rows.values()], default=0) + 1
    terms = [t for t in card['terms'] if card.get('counts', {}).get(t, 1) > 0]
    new = 0
    from adapters.base import Fetcher
    fetcher = Fetcher(card['source'], delay=2.0, cap=card.get('budget_requests', 300))
    try:
        for h in ad.harvest(terms, fetcher=fetcher, max_per_term=card.get('max_per_term', 2000)):
            k = f"{h['source']}:{h['id']}"
            if k in rows:
                if h['term'] not in rows[k]['terms']:
                    rows[k]['terms'].append(h['term'])
                continue
            h['terms'] = [h.pop('term')]
            h['n'] = nxt
            nxt += 1
            h['history'] = []
            if hasattr(ad, 'enrich'):
                ad.enrich(h, fetcher)
            y = h.get('year_from')
            if h.get('rule_drop'):          # an adapter rule settled by the metadata (e.g. a printed book)
                h['stage'] = 'dropped'
                h['history'].append({'stage': 'rules', 'verdict': 'drop', 'reason': 'rule: ' + h.pop('rule_drop'),
                                     'by': f"adapters/{card['source']}.py"})
            elif isinstance(y, int) and y > LAST_YEAR:
                h['stage'] = 'dropped'
                h['history'].append({'stage': 'rules', 'verdict': 'drop', 'reason': f'rule: after {LAST_YEAR}',
                                     'by': 'funnel.py'})
            else:
                h['stage'] = 'triage'
            rows[k] = h
            new += 1
    except Blocked as e:
        st['log'].append({'event': 'blocked', 'detail': str(e)})
        print('BLOCKED:', e, '-> Chrome lane or stop; recorded in the log')
    st['log'].append({'event': 'harvest', 'terms': terms, 'new_rows': new})
    save(a.dir, st)
    print(f'{new} new rows; {len(rows)} in all')


def compact(r):
    yrs = '-'.join(str(x) for x in [r.get('year_from'), r.get('year_to')] if x) or 'undated'
    # 1,500 characters: adapters put the matched passage ("context: ...") after the record head, and a 400-character
    # cut hid it from triage and rank on the Leiden run (30 Nov 2026)
    return {'n': r['n'], 'title': r.get('title'), 'desc': (r.get('desc') or '')[:1500], 'path': r.get('path'),
            'years': yrs, 'level': r.get('level'), 'digitized': r.get('digitized'), 'inst': r.get('institution'),
            'terms': r['terms']}


def cmd_next(a):
    st = load(a.dir)
    batch = [compact(r) for r in sorted(st['rows'].values(), key=lambda r: r['n']) if r['stage'] == a.stage]
    batch = batch[a.offset:a.offset + a.limit]
    out = json.dumps(batch, ensure_ascii=False, indent=0)
    if a.out:
        with open(a.out, 'w', encoding='utf-8') as fh:
            fh.write(out)
        print(f'{len(batch)} rows -> {a.out}')
    else:
        print(out)


TRIAGE_NEXT = {'keep': 'dedup', 'drop': 'dropped', 'key': 'key_lead'}


def cmd_apply(a):
    st = load(a.dir)
    by_n = {r['n']: r for r in st['rows'].values()}
    with open(a.file, encoding='utf-8') as fh:
        verdicts = json.load(fh)
    if isinstance(verdicts, dict):
        verdicts = verdicts.get('verdicts', [])
    done = bad = 0
    if a.stage == 'rank':   # stage 2b: tier the 'new' rows (A named ciphertext, B likely, C about cipher)
        for v in verdicts:
            r = by_n.get(int(v['n']))
            if not r or r['stage'] != 'new' or v.get('tier') not in ('A', 'B', 'C'):
                bad += 1
                continue
            r['rank'] = {'tier': v['tier'], 'when': v.get('when', ''), 'why': v.get('why', ''), 'by': a.by}
            r['history'].append({'stage': 'rank', 'verdict': v['tier'], 'reason': v.get('why', ''), 'by': a.by})
            done += 1
        save(a.dir, st)
        print(f'ranked {done}, skipped {bad}')
        return
    for v in verdicts:
        r = by_n.get(int(v['n']))
        if not r or r['stage'] != a.stage or v.get('v') not in TRIAGE_NEXT:
            bad += 1
            continue
        r['history'].append({'stage': a.stage, 'verdict': v['v'], 'reason': v.get('r', ''), 'by': a.by})
        r['stage'] = TRIAGE_NEXT[v['v']]
        done += 1
    save(a.dir, st)
    print(f'applied {done}, skipped {bad}')


def norm(s):
    return re.sub(r'\s+', ' ', (s or '')).strip()



# ---- deterministic prior-art checks (B. Dudout's review of PR #1128): run in code at dedup, cannot be skipped ----

def _tomokiyo_text():
    p = os.path.join(ROOT, 'unsolved.htm')
    if not os.path.exists(p):
        return ''
    raw = open(p, 'rb').read()
    for enc in ('utf-8', 'cp932', 'shift_jis'):
        try:
            t = raw.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    else:
        t = raw.decode('utf-8', 'replace')
    t = re.sub(r'<a\s[^>]*href="([^"]+)"[^>]*>', lambda m: ' ' + m.group(1) + ' ', t, flags=re.I)   # link targets carry record numbers
    # entries start at a heading (<H2>-<H4>; the "Solved" label sits in it): keep the boundary as ENTRY so a label
    # is read from this entry only, never the one above (B. Dudout, PR #1128 review 2)
    t = re.sub(r'<h[1-4]\b', ' ' + ENTRY + ' <h', t, flags=re.I)
    t = re.sub(r'<[^>]+>', ' ', t)
    return re.sub(r'\s+', ' ', t)


ENTRY = '[[ENTRY]]'


def _entry_span(tomo, pos):
    """Start and end of the Tomokiyo entry holding position pos."""
    a = tomo.rfind(ENTRY, 0, pos)
    b = tomo.find(ENTRY, pos)
    return (0 if a < 0 else a), (len(tomo) if b < 0 else b)


def _open_prs():
    """Open pull requests of the repository as searchable text: number, title, branch, changed files."""
    import subprocess
    try:
        out = subprocess.run(['gh', 'pr', 'list', '--repo', 'dbourdeau/cyphersolver', '--state', 'open', '--limit',
                              '300', '--json', 'number,title,headRefName,files'], capture_output=True, text=True,
                             timeout=120, encoding='utf-8')
        if out.returncode != 0:                  # not logged in, rate-limited: unchecked, not "no open PRs"
            print('open-PR check skipped: gh exited', out.returncode, (out.stderr or '').strip()[:200])
            return None
        prs = json.loads(out.stdout or '[]')
    except Exception as e:                       # gh missing or offline: record it, do not fail the dedup
        print('open-PR check skipped:', e)
        return None
    res = []
    for p in prs:
        paths = [f.get('path', '') for f in p.get('files') or []]
        if len(paths) >= 100:                    # `gh pr list --json files` stops at 100 files: page the full list
            full = subprocess.run(['gh', 'api', '--paginate', f"repos/dbourdeau/cyphersolver/pulls/{p['number']}/files",
                                   '--jq', '.[].filename'], capture_output=True, text=True, timeout=300,
                                  encoding='utf-8')
            if full.returncode == 0:
                paths = full.stdout.split()
            else:
                print(f"open-PR check: PR #{p['number']} has 100+ files and the full list failed; only the first 100 searched")
        res.append((p['number'], f"PR #{p['number']} {p['title']} {p['headRefName']} " + ' '.join(paths)))
    return res


def _tokens(r):
    """Distinctive strings for a row: shelfmark-shaped tokens (letters + digits, 6-30 chars, e.g. LEG,54,DOC.13,
    Or. 944, RA-EA-5965), long record numbers and DECODE R-numbers. Whole long shelfmark strings and month-year
    fragments are left out (they matched nothing or the wrong entry on the gold rows)."""
    path = norm(r.get('path'))
    toks = set()
    if 6 <= len(path) <= 40:
        toks.add(path)
    for m in re.findall(r'[A-Z][A-Za-z]*[.,]?\s?[\w.,/-]*\d[\w.,/-]*', path):
        m = m.strip(' ,;.')
        month = re.match(r'(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\w*\s\d{4}$', m)
        punct = any(c in m for c in ',.-/')
        if 6 <= len(m) <= 30 and punct and not month:
            toks.add(m)
    for src in (path, r.get('url') or '', str(r.get('id') or ''), r.get('desc') or ''):
        toks.update(re.findall(r'\b\d{6,}\b', src))
        toks.update(re.findall(r'\bR\d{3,5}\b', src))
    return sorted(t for t in toks if t and len(t) >= 6)


def auto_prior(rows, tomo, prs):
    for r in rows:
        hits = []
        for t in _tokens(r):
            for m in re.finditer(re.escape(t), tomo):
                a, b = _entry_span(tomo, m.start())
                ctx = tomo[max(a, m.start() - 500): min(b, m.end() + 400)].replace(ENTRY, '').strip()
                hits.append({'token': t, 'solved_label': bool(re.search(r'\bSolved\b', tomo[a:b])),
                             'context': ctx})
                break
        pr = [n for n, text in (prs or []) if any(t in text for t in _tokens(r))]
        r['auto_prior'] = {'tomokiyo': hits[:3], 'open_prs': pr,
                           'open_prs_checked': prs is not None}


def cmd_dedup(a):
    import known
    own = os.path.relpath(os.path.abspath(a.dir), ROOT).replace('\\', '/')
    corpus = [(n, t) for n, t in known.texts() if not n.replace('\\', '/').startswith(own + '/')]
    st = load(a.dir)
    if a.redo:
        for r in st['rows'].values():
            if r['stage'] in ('new', 'known'):
                r['stage'] = 'dedup'
                r['history'] = [h for h in r['history'] if h['stage'] != 'dedup']
    todo = [r for r in st['rows'].values() if r['stage'] == 'dedup']
    for r in todo:
        exact, related = [], []
        path = norm(r.get('path'))
        segs = path.split('/')
        # Notes cite a unit as "<fonds> ... <tail>" without the institution prefix (anker1814 cites
        # "RA-EA-5938" and "F/Fc/L0216/0009" apart), so: the whole path, the path without its first segment,
        # or the fonds id and the last two segments in the same file = the same item; the fonds alone = related.
        probes = [p for p in [path, '/'.join(segs[1:]), r['id']] if p and len(p) > 6]
        fonds = segs[1] if len(segs) > 2 else None
        tail = '/'.join(segs[-2:]) if len(segs) > 3 else None
        for name, txt in corpus:
            if any(p in txt for p in probes) or (fonds and tail and len(fonds) > 5 and fonds in txt and tail in txt):
                exact.append(name)
            elif fonds and len(fonds) > 5 and fonds in txt:
                related.append(name)
        r['dedup'] = {'exact': sorted(set(exact))[:10], 'related': sorted(set(related))[:10]}
        verdict = 'known' if exact else 'new'
        r['history'].append({'stage': 'dedup', 'verdict': verdict,
                             'reason': ', '.join(exact[:3]) or (('fonds seen in ' + ', '.join(related[:3]))
                                                                if related else 'no match'),
                             'by': 'known.py corpus'})
        r['stage'] = verdict
    auto_prior(todo, _tomokiyo_text(), _open_prs())
    flagged = [r for r in todo if r['auto_prior']['tomokiyo'] or r['auto_prior']['open_prs']]
    for r in flagged:
        ap = r['auto_prior']
        print(f"n{r['n']}: Tomokiyo {len(ap['tomokiyo'])} hit(s)"
              f"{' (SOLVED label)' if any(h['solved_label'] for h in ap['tomokiyo']) else ''}; open PRs {ap['open_prs']}")
    save(a.dir, st)
    print(f'deduped {len(todo)}: ' + ', '.join(f"{s} {sum(1 for r in todo if r['stage'] == s)}"
                                               for s in ('new', 'known')))


def cmd_stats(a):
    st = load(a.dir)
    from collections import Counter
    c = Counter(r['stage'] for r in st['rows'].values())
    print(f"{len(st['rows'])} rows")
    for s, n in c.most_common():
        print(f'  {s:10s} {n}')
    return c


def cmd_review(a):
    st = load(a.dir)
    rows = sorted(st['rows'].values(), key=lambda r: (r.get('year_from') or 9999, r['n']))
    out = [f"# Funnel review: {st['card'].get('sweep')}", '']
    late = [r for r in rows if r['stage'] in ('lead_open', 'lead', 'closed', 'skeptic', 'vet', 'leaf', 'priorart')]
    if late:
        out += [f'## Stages 4-7: {len(late)}', '']
        for r in late:
            vb = (r.get('vet') or {}).get('vetting') or {}
            what = (f"closed {r['closed']['verdict']}: {r['closed']['closed'][:300]}" if r['stage'] == 'closed'
                    else 'OPEN (skeptic did not refute)' if r['stage'] == 'lead_open'
                    else f"lead, not vetted: {vb.get('unvetted', '')[:300]}" if r['stage'] == 'lead'
                    else f"waiting at {r['stage']}")
            out.append(f"- n{r['n']} {r.get('year_from') or '?'} **{r.get('title')}** [record]({r['url']}): {what}")
        out.append('')
    for stage, head in [('new', 'Kept, not known here (go to prior art + leaf)'), ('known', 'Kept, already known here'),
                        ('key_lead', 'Key leads (key or table, no ciphertext)')]:
        sel = [r for r in rows if r['stage'] == stage]
        sel.sort(key=lambda r: (r.get('rank') or {}).get('tier', 'Z'))
        out += [f'## {head}: {len(sel)}', '']
        for r in sel:
            why = next((h['reason'] for h in r['history'] if h['stage'] == 'dedup'), '')
            tri = next((h['reason'] for h in r['history'] if h['stage'] == 'triage'), '')
            rk = r.get('rank')
            if rk:
                tri = f"**{rk['tier']}** ({rk['when']}): {rk['why']}. Triage: {tri}"
            out.append(f"- n{r['n']} {r.get('year_from') or '?'}-{r.get('year_to') or ''} **{r.get('title')}** "
                       f"`{r.get('path')}` ({r.get('institution')}; {r.get('level')}; digitised {r.get('digitized')}) "
                       f"[record]({r['url']}). {tri if rk else 'Triage: ' + tri}"
                       + (f" Dedup: {why}" if stage != 'key_lead' else ''))
        out.append('')
    drops = [r for r in rows if r['stage'] == 'dropped' and r['history'][-1]['stage'] == 'triage']
    out += [f'## Dropped by triage: {len(drops)} (all listed, for the false-drop check)', '']
    for r in drops:
        out.append(f"- n{r['n']} {r.get('year_from') or '?'} {r.get('title')} — {r['history'][-1]['reason']}")
    with open(os.path.join(a.dir, 'review.md'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(out) + '\n')
    print('wrote', os.path.join(a.dir, 'review.md'))


# ---- stages 4-7 (prior art, leaf, vet, skeptic) -------------------------------------------------------------------
# Agents never write funnel.json (they may run in parallel). Each writes <sweep_dir>/stages/<stage>/<n>.json and
# `ingest` applies the files in stage order. Row stages: priorart -> leaf -> vet -> skeptic -> lead_open,
# or lead (row written, vetting blocked: "unvetted"), or closed (verdict + closed on the row).

STAGES = ('priorart', 'leaf', 'vet', 'skeptic')


def cmd_queue(a):
    st = load(a.dir)
    rows = sorted(st['rows'].values(), key=lambda r: r['n'])
    want = {int(x) for x in a.n.split(',')} if a.n else None
    sel = [r for r in rows if r['stage'] == 'new' and (
        (want and r['n'] in want) or (not want and (r.get('rank') or {}).get('tier') in a.tier.split(',')))]
    held = [r['n'] for r in sel if (r.get('auto_prior') or {}).get('open_prs') and not a.include_pr]
    if held:
        print(f'skipped (an open pull request names them; --include-pr to queue anyway): n{held}', file=sys.stderr)
    # a Tomokiyo entry labelled Solved names this row: the code already has the likely citation, so do not pay a
    # prior-art agent to find it again; the main session checks the entry (`show`) and closes or overrides
    solved = [r['n'] for r in sel if r['n'] not in held and not a.include_solved
              and any(h.get('solved_label') for h in (r.get('auto_prior') or {}).get('tomokiyo') or [])]
    if solved:
        print(f'skipped (a Tomokiyo entry marked Solved names them; check it with `show`, --include-solved to queue '
              f'anyway): n{solved}', file=sys.stderr)
    sel = [r for r in sel if r['n'] not in held and r['n'] not in solved][:a.limit]
    items = []
    # only trust "digitised 0" where the adapter says its count is reliable (LibraryCloud's finding-aid components
    # report 0 even when Houghton has scanned the folder: Harvard sweep, 30 Nov 2026)
    try:
        from adapters import load as load_adapter
        reliable = getattr(load_adapter(st['card']['source']), 'DIGITIZED_RELIABLE', True)
    except Exception:
        reliable = True
    for r in sel:
        r['stage'] = 'priorart'
        r['history'].append({'stage': 'queue', 'verdict': 'priorart', 'reason': 'queued for stages 4-7', 'by': a.by})
        # A unit with no scans and no pointer to an original elsewhere gets its leaf result from code: a vision
        # agent would only confirm "not digitised" (first run, 30 Nov 2026: 5 of 5 leaf agents did exactly that).
        text = f"{r.get('title') or ''} {r.get('desc') or ''}"
        if reliable and r.get('digitized') == 0 and not COPY_HINT.search(text):
            write_leaf_stub(a.dir, r)
            items.append({'n': r['n'], 'leaf': False})
        else:
            items.append({'n': r['n'], 'leaf': True})
    save(a.dir, st)
    print(json.dumps(items))


COPY_HINT = re.compile(r'\b(original\w*|avskrift\w*|kopi\w*|fotokopi\w*|cop(y|ie|ia)\w*|abschrift\w*)\b', re.I)


def write_leaf_stub(d, r):
    sdir = os.path.join(d, 'stages', 'leaf')
    os.makedirs(sdir, exist_ok=True)
    desc = norm(f"{r.get('title') or ''}. {r.get('desc') or ''}")[:400]
    o = {'n': r['n'], 'leaf': 'no_image',
         'seen': {'kind': 'not online', 'where': r['url'],
                  'extent': f"unknown: the unit is not digitised (digitised pages {r.get('digitized')}; "
                            f"{'restricted' if r.get('restricted') else 'open'} in the catalogue)",
                  'cipher': f'archive description: "{desc}"'},
         'needs_archive_scan': 'yes',
         'access_note': f"not digitised; {r.get('institution')} reading room or a copy order",
         'notes': 'written by funnel.py queue: no scans and no pointer to an original elsewhere, so no leaf agent ran',
         'by': 'funnel.py (no scans online)'}
    with open(os.path.join(sdir, f"{r['n']}.json"), 'w', encoding='utf-8') as fh:
        json.dump(o, fh, ensure_ascii=False, indent=1)


def cmd_show(a):
    st = load(a.dir)
    r = next((r for r in st['rows'].values() if r['n'] == a.n), None)
    if r is None:
        sys.exit(f'no row n{a.n} in {a.dir}')
    # only the harvest record and the decisions so far; stage outputs live in their own files, and an earlier run's
    # outputs ("run1") must not leak into a re-run (it did on 30 Nov 2026: the vetter copied run 1's text)
    keep = {k: v for k, v in r.items() if k not in ('history', 'parent_ids', 'run1') + STAGES}
    print(json.dumps(keep, ensure_ascii=False, indent=1))


def _close(r, verdict, closed, by):
    r['stage'] = 'closed'
    r['closed'] = {'verdict': verdict, 'closed': closed, 'by': by}


def cmd_ingest(a):
    st = load(a.dir)
    by_n = {r['n']: r for r in st['rows'].values()}
    moved = []
    for stage in STAGES:
        sdir = os.path.join(a.dir, 'stages', stage)
        if not os.path.isdir(sdir):
            continue
        for fn in sorted(os.listdir(sdir)):
            if not fn.endswith('.json'):
                continue
            with open(os.path.join(sdir, fn), 'rb') as fh:
                raw = fh.read()
            try:
                # agents on Windows sometimes write the console code page instead of UTF-8 (gold run, 30 Nov 2026)
                try:
                    o = json.loads(raw.decode('utf-8-sig'))
                except UnicodeDecodeError:
                    o = json.loads(raw.decode('cp1252'))
                    print(f'{stage}/{fn}: not UTF-8, read as cp1252')
            except json.JSONDecodeError as e:
                print(f'{stage}/{fn}: bad JSON ({e}); skipped')
                continue
            r = by_n.get(int(o.get('n', fn[:-5])))
            if not r or r['stage'] != stage:
                continue
            r[stage] = o
            by = o.get('by') or f'harness {stage}'
            if stage == 'priorart':
                v = o.get('verdict')
                if v == 'read':
                    # the same-document rule in code, not only in the prompt (B. Dudout, PR #1128 review 2): a
                    # `read` must name the date, the correspondents and an incipit or folio of the cited reading;
                    # without them it goes on to the leaf stage instead of closing the row
                    sd = o.get('same_document') or {}
                    missing = [k for k in ('date', 'correspondents', 'incipit_or_folio') if not C_text_ok(sd.get(k), 4)]
                    if missing:
                        print(f"priorart/{fn}: `read` without same_document {missing}; sent to leaf, not closed")
                        o['demoted'] = f"read without same_document {missing}"
                        v = None
                if v in ('read', 'partly_read', 'duplicate') and C_text_ok(o.get('closed')):
                    _close(r, v, o['closed'], by)
                else:
                    r['stage'] = 'leaf'
            elif stage == 'leaf':
                v = o.get('leaf')
                if v == 'glossed':
                    _close(r, 'read', 'decipherment on or with the leaf: ' + str((o.get('seen') or {}).get('cipher')), by)
                elif v == 'not_cipher':
                    _close(r, 'not_cipher', str((o.get('seen') or {}).get('cipher')), by)
                else:   # bare, no_image, partly_glossed (a multi-item row: vetted as partly read, not closed)
                    r['stage'] = 'vet'
            elif stage == 'vet':
                vb = o.get('vetting') or {}
                r['stage'] = 'skeptic' if vb.get('verdict') == 'open' else 'lead'
            elif stage == 'skeptic':
                if o.get('refuted'):
                    nv = o.get('new_verdict') or 'unvetted'
                    if nv == 'unvetted':
                        r['vet']['vetting'] = {'unvetted': 'skeptic: ' + str(o.get('evidence'))}
                        r['stage'] = 'lead'
                    else:
                        _close(r, nv, 'skeptic: ' + str(o.get('evidence')), by)
                else:
                    r['stage'] = 'lead_open'
            r['history'].append({'stage': stage, 'verdict': r['stage'], 'reason': fn, 'by': by})
            moved.append((r['n'], stage, r['stage']))
    save(a.dir, st)
    for r in st['rows'].values():
        if r['stage'] in STAGES:
            later = [s2 for s2 in STAGES[STAGES.index(r['stage']) + 1:]
                     if os.path.exists(os.path.join(a.dir, 'stages', s2, f"{r['n']}.json"))]
            if later:
                print(f"n{r['n']}: no usable {r['stage']} file, but {', '.join(later)} exist: re-run {r['stage']}")
    for m in moved:
        print('n%d %s -> %s' % m)
    print(f'{len(moved)} stage results applied')


def C_text_ok(v, n=12):
    return isinstance(v, str) and len(v.strip()) >= n


def cmd_export(a):
    """candidates.json (rows of leads, open ones with their vetting block) and vetting.json {n: block}."""
    st = load(a.dir)
    cands, vet = [], {}
    for r in sorted(st['rows'].values(), key=lambda r: r['n']):
        if r['stage'] not in ('lead', 'lead_open') or not (r.get('vet') or {}).get('row'):
            continue
        row = dict(r['vet']['row'])
        row.pop('id', None)
        vb = r['vet'].get('vetting') or {}
        if r['stage'] == 'lead_open' and vb.get('verdict') == 'open':
            row['vetting'] = {k: v for k, v in vb.items() if k != 'searches'} | {'searches': vb.get('searches')}
        elif vb.get('unvetted'):
            row['verify'] = f"Not vetted: {vb['unvetted']}. " + str(row.get('verify') or '')
        row.setdefault('harness_n', r['n'])
        cands.append(row)
        vet[str(r['n'])] = vb
    for r in st['rows'].values():
        if r['stage'] == 'closed':
            vet[str(r['n'])] = {'verdict': r['closed']['verdict'], 'closed': r['closed']['closed'],
                                'by': r['closed']['by'], 'date': st['card'].get('date', ''),
                                'seen': (r.get('leaf') or {}).get('seen') or {'kind': 'catalogue',
                                                                              'where': r['url']}}
    with open(os.path.join(a.dir, 'candidates.json'), 'w', encoding='utf-8') as fh:
        json.dump(cands, fh, ensure_ascii=False, indent=1)
    with open(os.path.join(a.dir, 'vetting.json'), 'w', encoding='utf-8') as fh:
        json.dump(vet, fh, ensure_ascii=False, indent=1)
    print(f'candidates.json: {len(cands)} rows ({sum(1 for c in cands if "vetting" in c)} with an open block); '
          f'vetting.json: {len(vet)} blocks')


def cmd_check(a):
    """research/vet.py's --check rules applied to this sweep's vetting.json, before any merge (rows have no lead id
    yet, so the funnel's rows stand in for leads.json)."""
    sys.path.insert(0, os.path.join(ROOT, 'research'))
    import vet as V
    st = load(a.dir)
    fake = []
    for r in st['rows'].values():
        row = (r.get('vet') or {}).get('row') or {}
        fake.append({'id': r['n'], 'access': 'archive' if row.get('needs_archive_scan') == 'yes' else None})
    V.leads = lambda: fake
    path = os.path.join(a.dir, 'vetting.json')
    with open(path, encoding='utf-8') as fh:
        blocks = json.load(fh)
    # closed blocks of the harness only need what vet.py asks of non-open verdicts
    sys.exit(V.check(path) if blocks else print('vetting.json is empty') or 0)


# ---- helpers for the /sweep skill ----------------------------------------------------------------------------------

BATCH_STAGE = {'triage': ('triage', 'triage'), 'rank': ('new', 'rank')}   # skill stage -> (row stage, file prefix)


def cmd_batches(a):
    """Write batch files for a stage and print the `pairs` list the batches workflow takes."""
    st = load(a.dir)
    row_stage, pre = BATCH_STAGE[a.stage]
    rows = [compact(r) for r in sorted(st['rows'].values(), key=lambda r: r['n']) if r['stage'] == row_stage
            and not (a.stage == 'rank' and r.get('rank'))]
    bdir = os.path.join(os.path.abspath(a.dir), 'batches')
    os.makedirs(bdir, exist_ok=True)
    pairs = []
    for i in range(0, len(rows), a.size):
        k = i // a.size
        pin, pout = os.path.join(bdir, f'{pre}_in_{k}.json'), os.path.join(bdir, f'{pre}_out_{k}.json')
        with open(pin, 'w', encoding='utf-8') as fh:
            json.dump(rows[i:i + a.size], fh, ensure_ascii=False, indent=0)
        pairs.append({'in': pin.replace('\\', '/'), 'out': pout.replace('\\', '/')})
    print(json.dumps(pairs))
    print(f'{len(rows)} rows in {len(pairs)} batch(es)', file=sys.stderr)


def cmd_apply_batches(a):
    """Apply every <prefix>_out_<k>.json of a stage (missing or broken files are reported, not fatal)."""
    row_stage, pre = BATCH_STAGE[a.stage]
    bdir = os.path.join(a.dir, 'batches')
    allv, missing = [], []
    for fn in sorted(os.listdir(bdir)):
        if fn.startswith(f'{pre}_in_'):
            out = os.path.join(bdir, fn.replace('_in_', '_out_'))
            try:
                with open(out, 'rb') as fh:
                    raw = fh.read()
                try:
                    v = json.loads(raw.decode('utf-8-sig'))
                except UnicodeDecodeError:
                    v = json.loads(raw.decode('cp1252'))
                allv += v if isinstance(v, list) else v.get('verdicts', [])
            except (OSError, json.JSONDecodeError) as e:
                missing.append(f'{os.path.basename(out)} ({e.__class__.__name__})')
    path = os.path.join(bdir, f'{pre}_out_all.json')
    with open(path, 'w', encoding='utf-8') as fh:
        json.dump(allv, fh, ensure_ascii=False)
    if missing:
        print('missing or broken:', ', '.join(missing), '-> re-run those batches')
    a.file = path
    cmd_apply(a)


def cmd_readme(a):
    """Draft <sweep_dir>/README.draft.md from the card, the log and the funnel; the main session edits it into
    README.md (what was blocked, what is left, the best finds in words)."""
    st = load(a.dir)
    card, rows = st['card'], list(st['rows'].values())
    from collections import Counter
    c = Counter(r['stage'] for r in rows)
    rule_drops = sum(1 for r in rows if r['stage'] == 'dropped' and r['history'] and r['history'][-1]['stage'] == 'rules')
    tri = Counter(next((h['verdict'] for h in r['history'] if h['stage'] == 'triage'), None) for r in rows)
    tiers = Counter((r.get('rank') or {}).get('tier') for r in rows if r.get('rank'))
    blocked = [e['detail'] for e in st['log'] if e.get('event') == 'blocked']
    counts = card.get('counts', {})
    late = [r for r in rows if r['stage'] in ('lead', 'lead_open', 'closed')]
    L = [f"# {card.get('sweep')}", '',
         f"Run with the lead harness (`research/harness/`, `/sweep`) by {a.by}. Planner: {card.get('planner', 'unknown')}.",
         f"Why this source: {card.get('why', 'unknown')}.", '',
         '## Route', '', f"Adapter `research/harness/adapters/{card['source']}.py`. {card.get('note', '')}",
         ('Blocked: ' + '; '.join(blocked)) if blocked else 'No block recorded.', '',
         '## Terms and hits', '',
         ', '.join(f'`{t}` {counts.get(t, "?")}' for t in card.get('terms', [])), '',
         '## Funnel', '', '| Stage | Out |', '|---|---|',
         f"| harvest | {len(rows)} distinct units |",
         f"| rules (after {LAST_YEAR}, inherited dates) | {rule_drops} dropped |",
         f"| triage | keep {tri.get('keep', 0)}, key {tri.get('key', 0)}, drop {tri.get('drop', 0)} |",
         f"| dedup | known {c.get('known', 0)} |",
         f"| rank | A {tiers.get('A', 0)}, B {tiers.get('B', 0)}, C {tiers.get('C', 0)} |",
         f"| stages 4-7 | open {c.get('lead_open', 0)}, unvetted {c.get('lead', 0)}, closed {c.get('closed', 0)} |", '',
         '`review.md` lists every kept unit, key lead and triage drop; `stages/<stage>/<n>.json` hold each agent\'s output.', '',
         '## Finds', '']
    for r in sorted(late, key=lambda r: ({'lead_open': 0, 'lead': 1, 'closed': 2}[r['stage']], r['n'])):
        vb = (r.get('vet') or {}).get('vetting') or {}
        what = ('**open**' if r['stage'] == 'lead_open' else f"not vetted: {vb.get('unvetted', '')[:200]}"
                if r['stage'] == 'lead' else f"closed {r['closed']['verdict']}: {r['closed']['closed'][:200]}")
        L.append(f"- n{r['n']} {r.get('year_from') or '?'} **{r.get('title')}** (`{r.get('path')}`): {what}")
    L += ['', '## What is left', '', '- (main session: blocked hosts, unqueued tier A/B rows, key leads, editions to open)', '']
    p = os.path.join(a.dir, 'README.draft.md')
    with open(p, 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(L) + '\n')
    print('wrote', p)


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest='cmd', required=True)
    s = sub.add_parser('init'); s.add_argument('dir'); s.add_argument('card'); s.set_defaults(f=cmd_init)
    for name, f in [('counts', cmd_counts), ('harvest', cmd_harvest), ('dedup', cmd_dedup), ('stats', cmd_stats),
                    ('review', cmd_review)]:
        s = sub.add_parser(name); s.add_argument('dir'); s.set_defaults(f=f)
        if name == 'dedup':
            s.add_argument('--redo', action='store_true', help='re-check rows already marked new/known')
    s = sub.add_parser('next'); s.add_argument('dir'); s.add_argument('stage')
    s.add_argument('--limit', type=int, default=60); s.add_argument('--offset', type=int, default=0)
    s.add_argument('--out'); s.set_defaults(f=cmd_next)
    s = sub.add_parser('queue'); s.add_argument('dir'); s.add_argument('--tier', default='A')
    s.add_argument('--n', help='comma-separated row numbers instead of a tier'); s.add_argument('--limit', type=int,
                                                                                                default=20)
    s.add_argument('--by', default='main session'); s.add_argument('--include-pr', action='store_true')
    s.add_argument('--include-solved', action='store_true')
    s.set_defaults(f=cmd_queue)
    s = sub.add_parser('show'); s.add_argument('dir'); s.add_argument('n', type=int); s.set_defaults(f=cmd_show)
    for name, f in [('ingest', cmd_ingest), ('export', cmd_export), ('check', cmd_check)]:
        s = sub.add_parser(name); s.add_argument('dir'); s.set_defaults(f=f)
    s = sub.add_parser('batches'); s.add_argument('dir'); s.add_argument('stage', choices=list(BATCH_STAGE))
    s.add_argument('--size', type=int, default=56); s.set_defaults(f=cmd_batches)
    s = sub.add_parser('apply-batches'); s.add_argument('dir'); s.add_argument('stage', choices=list(BATCH_STAGE))
    s.add_argument('--by', default='batch agent'); s.set_defaults(f=cmd_apply_batches)
    s = sub.add_parser('readme'); s.add_argument('dir'); s.add_argument('--by', default='unknown')
    s.set_defaults(f=cmd_readme)
    s = sub.add_parser('apply'); s.add_argument('dir'); s.add_argument('stage'); s.add_argument('file')
    s.add_argument('--by', default='triage agent'); s.set_defaults(f=cmd_apply)
    a = p.parse_args()
    a.f(a)


if __name__ == '__main__':
    main()
