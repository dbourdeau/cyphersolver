"""Align the raw sign transcription of f. 145 (f145_signs_raw.txt) with its 1597 copy (f145_copy1597.md) and write
f145_tokens.tsv, f145_signs.txt and f145_work.txt. Each sign may take only a value it has at least twice elsewhere in
the series (crib_fill.sign_values) or the null; the alignment is the global one of crib_fill.align with every token
open. A token counts as read when its value spells the copy's letters exactly and the two tokens on one side of it, or
the one token on each side, also align exactly (one exact neighbour suffices for the sign's commonest value
or a value of two letters or more); a sign that is a null in most of its uses elsewhere is a null where
the alignment skips it (no edit, no letter of the copy skipped); otherwise it stays [..]. Values are marked {c} (settled against the copy).
usage: python f145_align.py"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import crib_fill as cf
HERE = os.path.dirname(os.path.abspath(__file__))
rows = []
for line in open(os.path.join(HERE, 'f145_signs_raw.txt'), encoding='utf-8'):
    m = re.match(r'(L\d+) (.*)', line.strip())
    if m: rows += [(m.group(1), s) for s in m.group(2).split()]
t = open(os.path.join(HERE, 'f145_copy1597.md'), encoding='utf-8').read()
body = t[t.index('Heri zonse'):t.index('(Readings to check')]
C = cf.norm(body.replace('etc.', 'et cetera'))
sv = cf.sign_values()
# Values the key gives (key.md syllable table; peer/working_key.md word signs) that the other slips do not show twice:
# gr = QUE (q with r-hook, working_key no. 9), ‖ı = g+i written as one group, ꭓ̶/ꭓ- = ub (crossed xo), ɱo = us (ɱ°),
# φ = ux (ϕ), and g = am: the key's am sign is a barred q, which this transcription did not tell from g (every g that
# the alignment skips stands where the copy has am or m, 17 of 23).
KEYV = {'gr': ['que'], '‖ı': ['gi'], '‖3': ['gi'], 'ꭓ̶': ['ub'], 'ꭓ-': ['ub'], 'ɱo': ['us'], 'φ': ['ux'], 'g': ['am', 'qu'],
        'gıo': ['qui'], '9+': ['perche'], 'ꝗo': ['per'], 'gtt': ['af', 'c'], 'bʒ': ['ib'], '5°': ['az'], 'p-': ['og'], '∂o': ['id'], 'ʒ': ['an'], 'tt': ['g']}
# second pass on the image (20 Dec 2026, strips of each unread run at 3x): gıo = key "gto" QUI (L1); 9+ = q with + above,
# PERCHE (working_key no. 9; L1, first read as ʒ̶); ꝗo = barred q + o, PER (L2, first read as go); g before ꝑ = the
# q of a 9ρ QUA group (L1 "el quale"); gtt = af (key syllable table, L1 "ne ha facto"); bʒ = b3, ib (key, L3 "posibile");
# q with a cross-stroke on the stem = a (key "q with cross below", written ♀ here; L4 "festa", "la nostra", first read
# as ꝗ); 5° = az (key +z/a, L5 "faza", first read as ħ̊); L6 "bisogna" = o+ 2p p- σ- σ- (b is og n a; key o+ = b, p- = og; first read as ꝑ 2p ꝗ ꝗ);
# L7 "evidente": ∂o = id (key +d/i; first read as ∂e). The key's o## = c was not told from g## (gtt) in the first
# transcription (L9 "alcuna", seen on the image as o##); gtt may take c. q with a stem cross = a also L7, L9; L9
# "que lo" is gr (first read as g÷). ʒ = an where the image shows the key's barred z (L11 "mandare", L13); L12
# "perchè gli" = 9+ tt ħ- ⊢ (tt = g, key; first read as g ‡); L12 b, L13 8 (first read as b-, 8̶); L14 9+ PERCHE
# (first read as g), ♀ = a ("sia"); L10, L14 the o with a tail = n (σ-, first read as ꝗ); L15 plain q = p; L15 "lengua" has
# a tt (g) the first pass missed, "oltramontana mandere" ends c ♀ σ- (first read as c ꝗ ꝗ); L17 "negare perchè"
# = σ- b+ ħ̄ ·‖· 9+ (first read as g- ... ħ̊); L18 "decembris" has o+ = b (first read as ꝑ).
for k_, vs_ in KEYV.items():
    for v_ in vs_: sv[k_][v_] += cf.MINC
R = [(ln, s, '[..]') for ln, s in rows]
al = cf.align(R, [None] * len(R), sv, C)
out = []
for k, (ln, s) in enumerate(rows):
    c, seg, cum, _ = al[k]
    def cost(a, b):
        a, b = max(0, a), min(len(rows) - 1, b)
        return al[b][2] - (al[a - 1][2] if a > 0 else 0)
    exact = cost(k - 2, k) == 0 or cost(k, k + 2) == 0 or cost(k - 1, k + 1) == 0
    if not exact and c == 0 and (cost(k - 1, k) == 0 or cost(k, k + 1) == 0):
        # one exact neighbour is enough when the value is the sign's commonest one elsewhere, or two letters or more
        top = max((x for x in sv.get(s, {}).items() if x[0] != '{null}'), key=lambda x: x[1], default=('', 0))[0]
        exact = seg == top or len(seg) >= 2
    nullish = sum(sv.get(s, {}).values()) and sv[s].get('{null}', 0) / sum(sv[s].values()) >= 0.5
    if seg == '{null}' and c <= 0.3 and nullish:
        v = '{null}'
    elif not seg.startswith('?') and c == 0 and seg != '{null}' and exact:
        v = seg + '{c}'
    else:
        v = '[..]'
    out.append((ln, s, v))
with open(os.path.join(HERE, 'f145_tokens.tsv'), 'w', encoding='utf-8') as o:
    o.write('line\tsign\tvalue\n')
    for r in out: o.write('\t'.join(r) + '\n')
open(os.path.join(HERE, 'f145_signs.txt'), 'w', encoding='utf-8').write(' '.join(s for _, s in rows) + '\n')
with open(os.path.join(HERE, 'f145_work.txt'), 'w', encoding='utf-8') as o:
    o.write('# f. 145 (DECODE R7909), signs = values after alignment with the 1597 copy (f145_align.py); {c} = value of the sign that spells the copy\n')
    cur = None
    for ln, s, v in out:
        if ln != cur: o.write(('\n' if cur else '') + ln + ':'); cur = ln
        o.write(f' {s}={v}')
    o.write('\n')
n = len(out); nul = sum(v.startswith('{null') for _, _, v in out); unr = sum(v == '[..]' for _, _, v in out)
print(f'f145: {n} tokens, {nul} nulls, {unr} unread, read {n - nul - unr} = {(n - nul - unr) / (n - nul):.1%} of non-null')
for ln, s, v in out[:0]: pass

# reading: the copy's words, a word kept when every letter of it is spelled by read signs, else marked [..]
flag = [False] * len(C)
for k, (ln, s, v) in enumerate(out):
    seg, start = al[k][1], al[k][3]
    if v != '[..]' and seg != '{null}':
        for q in range(start, start + len(seg)): flag[q] = True
words = re.findall(r"[A-Za-zÀ-ÿ']+|[^A-Za-zÀ-ÿ'\s]+", body.replace('/', ' '))
p, txt, nw, holes = 0, [], 0, 0
for w in words:
    nn = len(cf.norm(w))
    if nn == 0: txt.append(w); continue
    ok = all(flag[p:p + nn]); p += nn; nw += 1
    if not ok: holes += 1
    txt.append(w if ok else '[..]')
s = ' '.join(txt)
s = re.sub(r' ([,.;:])', r'\1', s)
open(os.path.join(HERE, 'f145_reading.md'), 'w', encoding='utf-8').write(
    '# BnF italien 1583 f. 145: cipher slip, Filippo Maria Visconti to Francesco Sforza, Milan 1 Dec 1446: reading\n\n'
    'Made 20 Dec 2026 by `f145_align.py`: the words of the 19th-c. copy (ital. 1597 canvas 160, `f145_copy1597.md`) that '
    'the cipher signs spell with their key values; [..] = a word with at least one letter not spelled by a read sign '
    '(unread sign, a sign transcribed wrongly here, or a spelling the copy changed). The copy was made by deciphering the '
    'slip, so this is a check of that decipherment, not an independent reading.\n\n' + s + '\n')
print(f'words {nw}, holes {holes}, read {nw - holes} ({(nw - holes) / nw:.1%})')
