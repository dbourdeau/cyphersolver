#!/usr/bin/env python3
"""prep.py — LJS 51 f. 30v.7, free decipherment (piste 7b). Builds the frozen inputs of the solver.

usage: python3 -I prep.py <hilli_JK007639> <LEXIQUE.tsv> <T_30v7.txt> <T_30r4.txt> <daniel_30v7.json> <outdir>

Writes into <outdir>:
  lm4.bin        float32 log10 P(c | 3 previous symbols), 29^4 cells, symbols 0..27 = letters, 28 = word boundary.
                 Trained ONLY on the hemistichs of Safi al-Din al-Hilli's Diwan (OpenITI JK007639), all meters.
                 Interpolated absolute discounting (D=0.75), orders 1-4, floor 1e-7.
  lex.txt        attestation lexicon (forms of LEXIQUE.tsv, already frozen on 27/11, 34 098 forms, freq >= 2), one form
                 per line in symbol indices.
  ct_30v7.txt    cipher text of 30v.7 (our arbitrated transcription, 21 classes): one line of class ids, groups split by '|'.
  ct_30v7_db.txt the same block in Daniel's 19-class transcription (keys_eye/30v.7.json) — secondary, non-decisive.
  ct_30r4.txt    calibration block 30r.4 (known plaintext, 30r.4 is NOT a measured block).
  wafir.txt / other.txt   scanner check: hemistichs of al-Hilli's wafir poems / of tawil+kamil+basit poems (sample).
Normalisation: 28-letter skeleton, ة->ه, ى->ي, hamza forms -> seat, bare hamza dropped, لا = two letters.
"""
import sys, re, json, collections, random
import array, math

L28 = 'ابتثجحخدذرزسشصضطظعغفقكلمنهوي'
IDX = {c: i for i, c in enumerate(L28)}
MAP = {'أ': 'ا', 'إ': 'ا', 'آ': 'ا', 'ٱ': 'ا', 'ة': 'ه', 'ى': 'ي', 'ؤ': 'و', 'ئ': 'ي'}
SP = 28
NS = 29


def norm_word(t):
    t = ''.join(MAP.get(c, c) for c in t)
    return ''.join(c for c in t if c in IDX)


def words(s):
    out = []
    for tok in re.findall(r'[ء-يٰٱ]+', s):
        w = norm_word(tok)
        if w:
            out.append(w)
    return out


def hemistichs(path):
    """(meter, [words]) for each hemistich of an OpenITI JK diwan."""
    meter = None
    res = []
    for line in open(path, encoding='utf-8', errors='replace'):
        m = re.search(r'البحر\s*:\s*([^\s0-9~#%]+(?:\s+(?:تام|مجزوء))?)', line)
        if m:
            meter = m.group(1)
            continue
        if not line.startswith('#') or '%' not in line or line.startswith('#META'):
            continue
        for f in line.split('%')[1:]:
            ws = words(f)
            if len(ws) >= 2:
                res.append((meter, ws))
    return res


def build_lm(hems, out):
    """Interpolated absolute discounting, pure Python (no numpy under python3 -I)."""
    cnt = [collections.Counter() for _ in range(5)]
    for _, ws in hems:
        seq = [SP, SP, SP]
        for w in ws:
            seq += [IDX[c] for c in w] + [SP]
        for i in range(3, len(seq)):
            for n in range(1, 5):
                cnt[n][tuple(seq[i - n + 1:i + 1])] += 1
    D = 0.75
    tot1 = sum(cnt[1].values())
    p1 = [(cnt[1].get((c,), 0) + 1e-3) / (tot1 + NS * 1e-3) for c in range(NS)]
    ctx_tot = [None, None] + [collections.Counter() for _ in range(3)]
    ctx_typ = [None, None] + [collections.Counter() for _ in range(3)]
    for n in range(2, 5):
        for g, k in cnt[n].items():
            ctx_tot[n][g[:-1]] += k
            ctx_typ[n][g[:-1]] += 1
    memo = {}

    def prob(ctx, c):
        n = len(ctx) + 1
        if n == 1:
            return p1[c]
        key = (ctx, c)
        if key in memo:
            return memo[key]
        low = prob(ctx[1:], c)
        tot = ctx_tot[n].get(ctx, 0)
        if tot == 0:
            r = low
        else:
            r = max(cnt[n].get(ctx + (c,), 0) - D, 0) / tot + D * ctx_typ[n][ctx] / tot * low
        if n < 4:
            memo[key] = r
        return r
    vals = array.array('f')
    for a in range(NS):
        for b in range(NS):
            for c in range(NS):
                ctx = (a, b, c)
                for d in range(NS):
                    vals.append(math.log10(max(prob(ctx, d), 1e-7)))
    with open(out, 'wb') as f:
        vals.tofile(f)


def enc(w):
    return ' '.join(str(IDX[c]) for c in w)


def parse_T(path):
    toks = []
    for line in open(path, encoding='utf-8'):
        if line.startswith('#') or ':' not in line:
            continue
        toks += line.split(':', 1)[1].split()
    groups, cur = [], []
    for t in toks:
        if t == 'DIV':
            if cur:
                groups.append(cur)
            cur = []
        else:
            cur.append(t)
    if cur:
        groups.append(cur)
    return groups


def write_ct(groups, path):
    classes = sorted({t for g in groups for t in g})
    cid = {c: i for i, c in enumerate(classes)}
    with open(path, 'w') as f:
        f.write('# classes: ' + ' '.join(f'{i}={c}' for c, i in cid.items()) + '\n')
        f.write(' | '.join(' '.join(str(cid[t]) for t in g) for g in groups) + '\n')
    return classes


def main():
    hilli, lexf, t30v7, t30r4, djson, outd = sys.argv[1:7]
    hems = hemistichs(hilli)
    build_lm(hems, f'{outd}/lm4.bin')
    with open(f'{outd}/lex.txt', 'w') as f:
        for line in open(lexf, encoding='utf-8'):
            w = line.split('\t')[0].strip()
            if w and all(c in IDX for c in w):
                f.write(enc(w) + '\n')
    g = parse_T(t30v7)
    cl = write_ct(g, f'{outd}/ct_30v7.txt')
    print('30v7 groups', len(g), 'signs', sum(map(len, g)), 'classes', len(cl))
    d = json.load(open(djson, encoding='utf-8'))
    dg = [grp['signs'] for grp in d['groups']]
    cl = write_ct(dg, f'{outd}/ct_30v7_db.txt')
    print('30v7 Daniel groups', len(dg), 'signs', sum(map(len, dg)), 'classes', len(cl))
    g4 = parse_T(t30r4)
    write_ct(g4, f'{outd}/ct_30r4.txt')
    print('30r4 groups', len(g4), 'signs', sum(map(len, g4)))
    rnd = random.Random(3007)
    waf = [ws for m, ws in hems if m and m.startswith('وافر')]
    oth = [ws for m, ws in hems if m and m.split()[0] in ('طويل', 'كامل', 'بسيط', 'خفيف')]
    rnd.shuffle(waf); rnd.shuffle(oth)
    for name, lst in (('wafir', waf[:400]), ('other', oth[:400])):
        with open(f'{outd}/{name}.txt', 'w') as f:
            for ws in lst:
                f.write(' | '.join(enc(w) for w in ws) + '\n')
    print('hemistichs', len(hems), 'wafir', len(waf), 'other', len(oth))


if __name__ == '__main__':
    main()
