"""Word judge for the Villahermosa readings (condestable1675, monterrey1674, monterrey1675; strict count of 22 Dec 2026).
The reading's items (plain words, words with a departure «...», unread stretches [?: ...]; clear text in braces ignored),
line by line (`**<img><side> l<n>** ...`), are aligned in order to the settled groups of those manuscript lines, decoded with
a given key. A word is STRICT under the key when the run of consecutive groups it takes gives, by key values alone, exactly
the word (compared after one spelling normalisation: lower case, accents dropped, v/b -> u, y -> i, z/ç -> c, j -> i,
ll -> l, m -> n before a consonant (also at the end of the first half of a word broken at a line end, "im-"), qu -> cu before a or o, non-letters dropped; "V.E." = ue). The alignment
chooses the run boundaries that make the most words strict (ties: the one whose strict words spell most groups); a word
whose letters the key does not give takes any run of groups (or none) and is a hole. Unread stretches are holes and take
any run. Groups not in the key, lost groups and groups whose two readings differ spell nothing a word can match.
Every group of a judged line belongs to an item: a letter is aligned as one stream. A word takes groups of its own line
only, except that the last word of a line and the first word of the next line may share the groups around that line end
(a word broken across the line end, whether the reading writes it in halves or whole on one line); this applies only when
the two lines follow each other in the transcription with no clear text between them. Before 22 Dec 2026 the judge
aligned each line on its own and let groups at the start and end of a line stay outside every item, so a word could count
as given by the key with a group of its own dropped. Brackets in the reading are punctuation (no group, or one
bracket-like sign).
Usage: python3 -I judge.py KEY.tsv SETTLED.tsv READING.md [--list] [--rewrite OUT.md]
Prints strict words, holes (words not given by the key + unread stretches), the share, and with --list each word judged
with the groups it takes (" / " marks a line end inside a word's run)."""
import os, re, sys, unicodedata
def nz(s, cont=False):
    """Spelling normalisation; cont: the word goes on after a line end (its last letter stands before the next half)."""
    s = s.replace('V.E.', 'ue').replace('V. E.', 'ue')
    s = ''.join(ch for ch in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(ch) != 'Mn')
    s = s.replace('ç', 'c')
    s = re.sub(r'[^a-zñ]', '', s).replace('ñ', 'n')
    s = s.replace('v', 'u').replace('b', 'u').replace('y', 'i').replace('z', 'c').replace('j', 'i').replace('ll', 'l')
    s = re.sub(r'm(?=[^aeiou])', 'n', s)
    if cont: s = re.sub(r'm$', 'n', s)   # a half such as "im-": its m stands before the next half's consonant
    s = re.sub(r'qu(?=[ao])', 'cu', s)
    return s
def load_key(p):
    k = {}
    for l in open(p, encoding='utf-8'):
        if l.startswith('#') or not l.strip() or l.startswith('code\t'): continue
        c, v = (l.rstrip('\n').split('\t') + [''])[:2]
        k[c] = v
    return k
def prep(t):
    if re.fullmatch(r'~\?+', t): return None   # a struck group nobody can read under the strokes; until late on 26 Dec 2026 it was taken for an unread sign
    if re.fullmatch(r'~\d+\?', t): t = t[:-1]   # a struck number with a doubtful figure is struck all the same
    if t in ('.', ',', '=', '-', ':', ';', '(', ')', '#lpar', '#rpar', '#paren', '\\(/', '\\)/'): return None
    if t.startswith('~') and t[1:].isdigit() and not os.environ.get('KEEP_TILDE'): return None
    if t in ('[cancelled]', '#insert', '~') or re.fullmatch(r'~[a-z]{1,2}', t) and t not in ('~x', '~z', '~e', '~o', '~t', '~al', '~ar'): return None   # a passage struck out by the writer; the mark that places an insertion
    if t.startswith('~(') and t.endswith(')'): return None   # ~(g): the group g, cancelled by a blank sign written above it (verification/KEY_V9C.md)
    t = t.replace('?', '') if t != '??' else t
    if t in ('[lost]', '??', ''): return '?'
    if t == '0': t = 'o'
    t = re.sub(r'^\\(.*)/$', r'\1', t)
    return t.replace('#', 'sg_')
def val_of(key, t):
    """Key value of a settled token; a|b (two readings kept, '+' joining groups, '_' = no group) has a value only if both
    readings give the same letters (a reading that is punctuation or a dropped struck group gives none)."""
    if t == '?': return None
    if '|' in t:
        vs = []
        for alt in t.split('|'):
            parts = [] if alt == '_' else [prep(p) for p in alt.split('+')]
            parts = [p for p in parts if p]   # punctuation and dropped struck groups give no letters, as on their own
            if any(p == '?' or p not in key for p in parts): return None
            vs.append(''.join(key[p] for p in parts))
        return vs[0] if len(set(vs)) == 1 else None
    return key.get(t)
def load_groups(p):
    """Settled lines in file order: {line key: tokens}, and the set of (line, next line) pairs a word may run across
    (consecutive rows, both with groups, no clear text at the join)."""
    g, order, edge = {}, [], {}
    for l in open(p, encoding='utf-8'):
        f = l.rstrip('\n').split('\t')
        if len(f) < 4 or not f[2].isdigit(): continue
        im = re.search(r'(\d+)$', f[0]).group(1).lstrip('0')
        raw = re.findall(r'\{[^}]*\}|\S+', f[3])
        toks = [prep(t) for t in raw if not t.startswith('{')]
        gk = (im + f[1], int(f[2]))
        if gk in g: print('line key twice in the transcription:', gk, file=sys.stderr)
        g[gk] = [t for t in toks if t]
        order.append(gk)
        edge[gk] = (bool(raw) and raw[0].startswith('{'), bool(raw) and raw[-1].startswith('{'))
    # #rep, a z or 7 with a bar through it, repeats the group before it, also across a line end (verification/KEY_V9D.md); after a lost
    # or doubtful group it has no value. Blank signs in between are passed over.
    prev = '?'
    for gk in order:
        for i, t in enumerate(g[gk]):
            if t == 'sg_rep': g[gk][i] = prev
            elif not t.startswith('sg_') or t in ('sg_fbar', 'sg_theta', 'sg_delta', 'sg_cross', 'sg_oo'): prev = t
    joins = set()
    for a, b in zip(order, order[1:]):
        if g[a] and g[b] and not edge[a][1] and not edge[b][0]: joins.add((a, b))
    return g, joins
# an unread stretch [?: ...] may hold one level of square brackets ("[?: e na ca [38] da d]"); before 22 Dec 2026 the first ]
# ended it and the rest of the note was read as words
ITEM = re.compile(r'«([^»]*)»(\[[^\]]*\])?|\[\?(?:[^\[\]]|\[[^\[\]]*\])*\]|([A-Za-zÁÉÍÓÚáéíóúñÑçÇ.\-†]+)|([()])')
PAREN = {'l', '7', 'sg_lpar', 'sg_rpar'}
def items(text):
    text = re.sub(r'\{[^}]*\}', ' ', text)
    out = []
    for m in ITEM.finditer(text):
        if m.group(1) is not None:
            ws = [w for w in re.findall(r'[A-Za-zÁÉÍÓÚáéíóúñÑçÇ.]+', m.group(1)) if nz(w)]
            for x, w in enumerate(ws):   # a departure that is the first half of a broken word keeps its hyphen
                out.append(('dep', w + '-' if x == len(ws) - 1 and m.group(1).rstrip().endswith('-') else w))
        elif m.group(0).startswith('[?'):
            out.append(('unread', m.group(0)))
        elif m.group(4):
            out.append(('paren', m.group(4)))
        else:
            w = m.group(3)
            if nz(w): out.append(('plain', w))
    return out
def judge_stream(G, V, its, lo, hi):
    """G, V: the groups of all judged lines in reading order and their key values; its: all items; lo[k], hi[k]: the
    first and last+1 group item k may take. Every group is taken by exactly one item. Returns hits and spans per item."""
    n, m = len(V), len(its)
    NEG = None
    cur = {0: (0, 0, 0)}   # groups taken -> score (strict words, groups spelled by strict words, word items given a group)
    backs = []
    for k in range(m):
        kind, w = its[k]
        cont = w.endswith('-')
        target = nz(w, cont) if kind not in ('unread', 'paren') else None
        nxt, back = {}, {}
        for i, b in cur.items():
            if i < lo[k] or i > hi[k]: continue
            if kind == 'paren':
                rng = [i] + ([i + 1] if i < hi[k] and G[i] in PAREN else [])
            else:
                rng = range(i, hi[k] + 1)
            for j in rng:
                hit = 0
                if target is not None and j > i:
                    seg = V[i:j]
                    if None not in seg and nz(''.join(seg), cont) == target: hit = 1
                sc = (b[0] + hit, b[1] + (j - i) * hit, b[2] + (1 if j > i and kind != 'paren' else 0))
                if j not in nxt or sc > nxt[j]:
                    nxt[j] = sc; back[j] = (i, hit)
        backs.append(back); cur = nxt
    if n not in cur:
        return None
    res, spans, j = [0] * m, [None] * m, n
    for k in range(m - 1, -1, -1):
        i, hit = backs[k][j]; res[k] = hit; spans[k] = (i, j); j = i
    return res, spans
KEYNAME = os.environ.get('KEYNAME', 'key v9d')
def rewrite_line(text, its, res, spans, toks, vals):
    """Mark plain words the key does not give; unmark departure items whose every word the key gives."""
    out, pos, idx = [], 0, 0
    body = re.sub(r'\{[^}]*\}', lambda m: '\0' * len(m.group(0)), text)
    for m in ITEM.finditer(body):
        seg = text[m.start():m.end()]
        if m.group(1) is not None:
            ws = [w for w in re.findall(r'[A-Za-zÁÉÍÓÚáéíóúñÑçÇ.]+', m.group(1)) if nz(w)]
            n = len(ws); hits = res[idx:idx + n]; idx += n
            if n and all(hits):
                seg = m.group(1)
        elif m.group(0).startswith('[?'):
            idx += 1
        elif m.group(4):
            idx += 1
        else:
            w = m.group(3)
            if nz(w):
                if not res[idx]:
                    a, b = spans[idx] if spans[idx] else (0, 0)
                    gv = ' '.join(f'{toks[j]} = {vals[j] if vals[j] is not None else ("lost" if toks[j] == "?" else "readings differ" if "|" in toks[j] else "not in key")}' for j in range(a, b)) or 'no group of this line gives it'
                    core = w.strip('-'); core = core if re.fullmatch(r'V\. ?E\.', core) else core.strip('.'); lead = '-' if w.startswith('-') else ''; tail = '-' if w.endswith('-') else ''
                    seg = f'{lead}«{core}{tail}»[emend: {gv} in {KEYNAME}; {core} by sense]'
                idx += 1
        out.append(text[pos:m.start()]); out.append(seg); pos = m.end()
    out.append(text[pos:])
    return ''.join(out)
def main():
    key = load_key(sys.argv[1]); groups, joins = load_groups(sys.argv[2])
    rw = sys.argv[sys.argv.index('--rewrite') + 1] if '--rewrite' in sys.argv else None
    lines = []   # (index in the reading file, regex match, line key, items, first group, end group)
    G, its, owner = [], [], []
    rlines = open(sys.argv[3], encoding='utf-8').readlines()
    seen = set()
    for x, l in enumerate(rlines):
        m = re.match(r'\*\*(\d+)([LR]) l(\d+)\*\*\s*(.*)', l)
        if not m: continue
        gk = (m.group(1).lstrip('0') + m.group(2), int(m.group(3)))
        li = items(m.group(4))
        if not li: continue
        if gk in seen: print('line key twice in the reading:', gk, file=sys.stderr)
        seen.add(gk)
        toks = groups.get(gk)
        if toks is None:
            print('no groups for', gk, file=sys.stderr); toks = []
        a = len(G); G.extend(toks)
        lines.append((x, m, gk, li, a, len(G)))
        for it in li: its.append(it); owner.append(len(lines) - 1)
    V = [val_of(key, t) for t in G]
    lo, hi = [], []
    for k, r in enumerate(owner):
        x, m, gk, li, a, b = lines[r]
        first = k == 0 or owner[k - 1] != r
        last = k == len(owner) - 1 or owner[k + 1] != r
        lo.append(lines[r - 1][4] if first and r > 0 and (lines[r - 1][2], gk) in joins else a)
        hi.append(lines[r + 1][5] if last and r + 1 < len(lines) and (gk, lines[r + 1][2]) in joins else b)
    out = judge_stream(G, V, its, lo, hi)
    if out is None:
        sys.exit('no alignment takes every group: a judged line has groups its items cannot take (brackets alone?)')
    res, spans = out
    ends = {e for (_, _, _, _, _, e) in lines}
    strict = holes = 0; listing = []
    for k, ((kind, w), h, (i, j)) in enumerate(zip(its, res, spans)):
        if kind == 'paren': continue
        grp = ' '.join(G[t] + (' /' if t + 1 in ends and t + 1 < j else '') for t in range(i, j))
        gk = lines[owner[k]][2]
        if kind == 'unread': holes += 1; listing.append((gk, kind, w[:30], 'hole', grp))
        elif h: strict += 1; listing.append((gk, kind, w, 'strict', grp))
        else: holes += 1; listing.append((gk, kind, w, 'hole', grp))
    if rw:
        k0 = 0
        for (x, m, gk, li, a, b) in lines:
            n = len(li)
            l = rlines[x]
            rlines[x] = l[:m.start(4)] + rewrite_line(m.group(4), li, res[k0:k0 + n], spans[k0:k0 + n], G, V) + '\n'
            k0 += n
        open(rw, 'w', encoding='utf-8').write(''.join(rlines))
    if '--list' in sys.argv:
        for x in listing: print(*x, sep='\t')
    print(f'strict {strict} holes {holes} share {strict / max(1, strict + holes):.3f}')
if __name__ == '__main__':
    main()
