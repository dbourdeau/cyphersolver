"""Independent replay of the three Irish 1921 targets (own code, not the repository's replay.py).
The script as run on 20 Dec 2026, with only the folder paths changed.
1. compares the blind transcription (irish_T3.txt) with the filed transcription letter by letter;
2. rebuilds each key from its keyword (period layout for PASTURE and MICHAEL; Playfair square for HALCYON);
3. decrypts the blind transcription and checks every word of the filed reading against it."""
import re, pathlib
H = pathlib.Path(__file__).resolve().parent; T = H.parent.parent
A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'; A25 = A.replace('J', '')

def blind():
    out = {}
    for l in (H / 'irish_T3.txt').read_text().splitlines():
        m = re.match(r'(A|B|C1|C2) L\d\t(.*)', l)
        if m: out.setdefault(m.group(1), '')
        if m: out[m.group(1)] += re.sub(r'\[struck:[^\]]*\]', '', m.group(2)).replace('%', '')
    return {k: re.sub(r'[^A-Z]', '', v) for k, v in out.items()}

def filed(t):
    txt = (T / t / 'transcription.txt').read_text().splitlines()
    rows = [l.split('\t', 1) for l in txt if l and not l.startswith('#')]
    return {r[0]: re.sub(r'[^A-Z]', '', r[1]) for r in rows}

def layout(word):  # G.H.Q. 9 Mar 1921 layout: keyword + rest to 13, remaining 12 reversed under first 12, 13th self
    top = []
    for c in word:
        if c in A25 and c not in top: top.append(c)
    for c in A25:
        if len(top) == 13: break
        if c not in top: top.append(c)
    bottom = sorted((c for c in A25 if c not in top), reverse=True)
    k = {c: c for c in A}
    for t, b in zip(top[:12], bottom): k[t], k[b] = b, t
    return k

def playfair_square(word):
    sq = []
    for c in (word + A25).replace('J', 'I'):
        if c not in sq: sq.append(c)
    return sq

def pf_dec(text, sq):
    pos = {c: divmod(i, 5) for i, c in enumerate(sq)}; out = []
    for a, b in zip(text[0::2], text[1::2]):
        (ra, ca), (rb, cb) = pos[a.replace('J', 'I')], pos[b.replace('J', 'I')]
        if ra == rb: out.append(sq[ra*5 + (ca-1) % 5] + sq[rb*5 + (cb-1) % 5])
        elif ca == cb: out.append(sq[((ra-1) % 5)*5 + ca] + sq[((rb-1) % 5)*5 + cb])
        else: out.append(sq[ra*5 + cb] + sq[rb*5 + ca])
    return out

B = blind()
pairs = [('nenagh1921', 'A', ['L1', 'L2', 'L3', 'L4', 'L5', 'L6']), ('aerial1921', 'B', ['L1', 'L2']),
         ('oxfords1921', 'C1', ['O1']), ('oxfords1921', 'C2', ['O2'])]
for t, b, lines in pairs:
    f = ''.join(filed(t)[x] for x in lines); bl = B[b]
    diffs = [(i + 1, x, y) for i, (x, y) in enumerate(zip(f, bl)) if x != y]
    print(f'{t} {b}: filed {len(f)} letters, blind {len(bl)} letters, differing positions {diffs or "none"}')

def words_check(plain_body, reading_words):
    """Greedy left-to-right match of the reading's letters against the plaintext; returns words matched literally."""
    i, ok, bad = 0, [], []
    for w in reading_words:
        lw = re.sub(r'[^a-z\[\]]', '', w.lower())
        lit = re.sub(r'\[[a-z]+\]', lambda m: '?' * len(m.group(0)[1:-1]), lw)
        seg = plain_body[i:i + len(lit)]
        good = all(c == '?' or c == s for c, s in zip(lit, seg)) and len(seg) == len(lit)
        (ok if good and '?' not in lit else bad).append((w, seg)); i += len(lit)
    return ok, bad, i

for t, b, kw, dummies in (('nenagh1921', 'A', 'PASTURE', 3), ('aerial1921', 'B', 'MICHAEL', 3)):
    k = layout(kw); p = ''.join(k[c] for c in B[b]).lower(); body = p[dummies:-dummies]
    rd = (T / t / 'reading.md').read_text()
    rep = re.search(r'<!-- replay -->\n(.*?)\n<!-- /replay -->', rd, re.S).group(1).split()
    ok, bad, used = words_check(body, rep)
    print(f'\n{t} key {kw}: dummies {p[:dummies]} ... {p[-dummies:]}; body {len(body)} letters')
    print('  plain:', body)
    print(f'  words literal {len(ok)}/{len(rep)}; not literal {bad}; letters consumed {used}/{len(body)}')

sq = playfair_square('HALCYON'); print('\nHALCYON square', ''.join(sq))
rd = (T / 'oxfords1921/reading.md').read_text()
for b, tag in (('C1', 'O1'), ('C2', 'O2')):
    txt = B[b]; txt = txt[:len(txt) // 2 * 2]
    pr = pf_dec(txt, sq); body = ''.join(pr).lower()
    rep = re.search(rf'<!-- replay {tag} -->\n(.*?)\n<!-- /replay -->', rd, re.S).group(1).split()
    ok, bad, used = words_check(body, rep)
    print(f'{tag}: pairs {" ".join(pr).lower()}')
    print(f'  words literal {len(ok)}/{len(rep)}: {[w for w, _ in ok]}')
    print(f'  not literal: {bad}')
