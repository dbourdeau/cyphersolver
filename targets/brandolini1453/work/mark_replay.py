# Mark in reading_<REC>.md every word the key replay (docs/_replay.py) finds read otherwise than the key gives, without a mark:
# such a word becomes a conjecture <reading: key output>, and a sign with a key value that the reading leaves out between
# words gets "[·]" (a sign not read). Writes work/marked_letters.json: letters of plain words turned into conjectures.
# usage: python work/mark_replay.py   (from targets/brandolini1453; then rerun python docs/_replay.py brandolini1453)
import os, re, sys, json, inspect, importlib.util, collections
HERE = os.path.dirname(os.path.abspath(__file__)); T = os.path.dirname(HERE); ROOT = os.path.dirname(os.path.dirname(T))
spec = importlib.util.spec_from_file_location('rp', os.path.join(ROOT, 'docs', '_replay.py')); rp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rp)
src = inspect.getsource(rp.compare)
src = src.replace("rows.append((label, show(ids, ' '), mech[k:j], '', 'dropped'))",
                  "rows.append((label, show(ids, ' '), mech[k:j], '', 'dropped')); EV.append((label, 'drop', pw, nw, ''))")
src = src.replace("rows.append((label, show(ids, ' '), val(ids), rwords[wi], st))",
                  "rows.append((label, show(ids, ' '), val(ids), rwords[wi], st)); EV.append((label, st, wi, None, span(ms, dels.get(wi, []), ids)))")
# the key output shown in a mark covers the whole cipher stretch of the word, with the signs the reading skipped
# inside it (their letters in capitals), so "<rimaneria: rimanecria>" and not "<rimaneria: rimaneria>"
src = src.replace("    mk = [kind(i) for i in range(len(mech))]",
                  "    mk = [kind(i) for i in range(len(mech))]\n"
                  "    def span(ms, dl, ids):\n"
                  "        dl = set(dl)\n"
                  "        if not ms or len(dl) > 4: return val(ids) + ('…' if dl else '')\n"
                  "        a, b = min(list(ms) + list(dl)), max(list(ms) + list(dl))\n"
                  "        return ''.join(mech[k].upper() if k in dl else mech[k] for k in range(a, b + 1))\n", 1)
assert 'def span' in src and 'span(ms' in src
EV = []
rp.EV = EV
exec(src, rp.__dict__)
spec2 = importlib.util.spec_from_file_location('ad', os.path.join(T, 'replay.py')); ad = importlib.util.module_from_spec(spec2)
spec2.loader.exec_module(ad)
R = ad.reading(); poly = ad.POLYPHONY
for label, words in ad.mechanical():
    rp.compare(label, words, R[label], poly, ad.DIVIDED)

SEG = re.compile(r'\{[^}]*\}|«[^»]*»|\([^)]*\)|\[[^\]]*\]|<[^>]*>|\s+|[^\s{«(\[<]+')
LET = re.compile(r'[a-zàèéìòù]', re.I)


def tr(seg):  # the replay adapter's transformation, segment by segment (same order of rules)
    if seg.startswith('{'): return ' '
    if seg.startswith('«'): return ''
    if seg.startswith('('): return ''
    if seg.startswith('['): return ' # '
    if seg.startswith('<'):
        m = re.match(r'<([^:>]*):[^>]*>', seg)
        return '[' + (m.group(1) if m else seg[1:-1]) + ']'
    return seg


marked_letters = collections.Counter()
for r in ad.RECS:
    path = os.path.join(T, f'reading_{r}.md'); full = open(path, encoding='utf-8').read()
    head, body = full.split('\n', 1)
    segs = [(m.start(), m.end(), m.group(0)) for m in SEG.finditer(body)]
    # transformed text with, per char, the index of its source segment
    chars, owner = [], []
    for i, (a, b, s) in enumerate(segs):
        t = tr(s); chars.extend(t); owner.extend([i] * len(t))
    tokens, cur = [], []
    for c, o in zip(chars, owner):
        if c.isspace():
            if cur: tokens.append(cur); cur = []
        else:
            cur.append((c, o))
    if cur: tokens.append(cur)
    # words as parse_reading counts them: tokens with at least one letter after folding (brackets do not count)
    words = [tk for tk in tokens if any(rp.fold(c) for c, _ in tk if c not in '[]')]
    ev = [e for e in EV if e[0] == r]
    wrap, ins_after, ins_before = {}, set(), set()
    for _, st, a, b, val in ev:
        if st == 'silent':
            wrap[a] = val
        elif st == 'drop':
            if a is not None: ins_after.add(a)
            elif b is not None: ins_before.add(b)
    edits = []  # (start, end, replacement) on body
    for wi, tk in enumerate(words):
        segi = sorted({o for _, o in tk})
        a, b = segs[segi[0]][0], segs[segi[-1]][1]
        if wi in wrap:
            span = body[a:b]
            if not any(segs[i][2][0] in '[<' for i in segi):
                marked_letters[r] += len(LET.findall(span))
                edits.append((a, b, f'<{span}: {wrap[wi]}>'))
        if wi in ins_after: edits.append((b, b, ' [·]'))
        if wi in ins_before: edits.append((a, a, '[·] '))
    for a, b, rep in sorted(edits, key=lambda e: (e[0], e[1]), reverse=True):
        body = body[:a] + rep + body[b:]
    open(path, 'w', encoding='utf-8', newline='\n').write(head + '\n' + body)
    print(r, 'wrapped', sum(1 for e in ev if e[1] == 'silent'), 'dropped marks', sum(1 for e in ev if e[1] == 'drop'), 'letters', marked_letters[r])
prev = {}
p = os.path.join(HERE, 'marked_letters.json')
if os.path.exists(p): prev = json.load(open(p))
for k, v in marked_letters.items(): prev[k] = prev.get(k, 0) + v
json.dump(prev, open(p, 'w'), indent=1)
print('total letters turned into conjectures', sum(prev.values()))
