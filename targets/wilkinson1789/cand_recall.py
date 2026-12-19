"""Candidate recall of decode.py's candidate window, before and after the sigma change of 13 Dec 2026.

Held-out data: Chu et al.'s LoC 3044-3045 excerpt (data/eval/ciphertext.txt, plaintext.txt in
https://github.com/c2huc2hu/wilkinson; set CHU to its folder). For every code of the excerpt that is NOT in the
wordbanks (so decode.py has no exact value for it), the gold word is looked up among the top-k candidates
of Key.candidates(), once with the old spread (sigma = max(1.5 x ranks per position, 2.0)) and once with the
new one (plus 0.25 x span). Vocabulary: Chu's dict.modern plus the anchor words; no language model.
A candidate counts as a hit when it equals the gold word, or when candidate + the code's suffix (+y, +ing,
...) equals it. Lines of the two files are aligned slot for slot; lines whose counts differ are skipped.

    CHU=/path/to/wilkinson python cand_recall.py [k]
"""
import os, re, sys
import decode as D

K = int(sys.argv[1]) if len(sys.argv) > 1 else 40


class OldKey(D.Key):
    def candidates(self, code, k=40):
        p = self.pos(code)
        if p in self.exact:
            return [(w, -0.5 * i) for i, w in enumerate(self.exact[p])]
        ps = [a[0] for a in self.anc]
        i = D.bisect.bisect_left(ps, p)
        lo = self.anc[i - 1] if i > 0 else (0, 0)
        hi = self.anc[i] if i < len(self.anc) else (p + 1, len(self.vocab) - 1)
        est = lo[1] if hi[0] == lo[0] else lo[1] + (hi[1] - lo[1]) * (p - lo[0]) / (hi[0] - lo[0])
        span = max(hi[1] - lo[1], 1)
        sigma = max(span / max(hi[0] - lo[0], 1) * 1.5, 2.0)
        a, b = max(lo[1], int(est - 3 * sigma)), min(hi[1], int(est + 3 * sigma) + 1)
        out = [(self.vocab[r], -((r - est) / sigma) ** 2 / 2) for r in range(a, b + 1)]
        out.sort(key=lambda x: -x[1])
        return out[:k]


def keys(cls, dict_id='1078'):
    wb = [os.path.join(D.CHU, 'wordbanks', f) for f in ('wordbank', 'wordbank.clean2', 'wordbank.miro')]
    anchors = D.load_wordbank(wb)
    table, extras, chains = D.split_anchors(anchors)
    words = {w.strip().lower() for w in open(os.path.join(D.CHU, 'dict.modern'), encoding='utf-8') if w.strip()}
    words |= {w for _, w in table} | {w for _, w in chains[dict_id]}
    vocab = sorted(words)
    tkey = cls([(n, w) for n, w in table], vocab, lambda c: c[1])
    dchain = sorted((D.dict_line(c, dict_id), w) for c, w in chains[dict_id])
    dkey = cls(dchain, vocab, lambda c: D.dict_line(c, dict_id))
    return tkey, dkey, {c for c, _ in anchors}


def main():
    ct = open(os.path.join(D.CHU, 'data', 'eval', 'ciphertext.txt'), encoding='utf-8').read().splitlines()
    gold = open(os.path.join(D.CHU, 'data', 'eval', 'plaintext.txt'), encoding='utf-8').read().splitlines()
    items, skipped = [], 0
    for cl, gl in zip(ct, gold):
        sl = D.slots(cl)
        gw = re.findall(r"[A-Za-z?']+", gl.lower())
        if len(sl) != len(gw):
            skipped += 1
            continue
        for (kind, c, suf), g in zip(sl, gw):
            if kind == 'C' and g != '?':
                items.append((c, suf.lower(), g))
    res = {}
    for name, cls in (('before', OldKey), ('after', D.Key)):
        tkey, dkey, known = keys(cls)
        hit = {'T': [0, 0], 'D': [0, 0]}
        for c, suf, g in items:
            if c in known:
                continue
            key = tkey if c[0] == 'T' else dkey
            cands = [w for w, _ in key.candidates(c, K)]
            ok = any(w == g or w + suf == g for w in cands)
            hit[c[0]][0] += ok; hit[c[0]][1] += 1
        res[name] = hit
    print('aligned lines: %d, skipped (slot count differs): %d, top-%d candidates' % (len(ct) - skipped, skipped, K))
    for name in ('before', 'after'):
        h = res[name]
        print('%-6s dictionary codes not in the wordbanks: %d of %d; table codes: %d of %d'
              % (name, h['D'][0], h['D'][1], h['T'][0], h['T'][1]))


if __name__ == '__main__':
    main()
