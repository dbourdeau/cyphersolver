"""Held-out test (PROTOCOL.md step 5). Run once, after image 95 is transcribed.
usage: python3 heldout.py key_frozen.tsv passages_heldout.tsv result_dir

For each held-out passage the gloss is divided among the groups by dynamic programming that maximises the number
of groups whose frozen value equals their gloss letters (exactly, or as a spelling variant: e/ä, o/ö, single or
doubled consonant). Groups with no frozen value take any 0-7 letters. The share of valued groups that match is
compared with 1,000 controls in which the frozen values are shuffled among the frozen groups (seed 1740)."""
import csv, random, re, sys, unicodedata
from pathlib import Path

key_file, held_file, out = sys.argv[1], sys.argv[2], Path(sys.argv[3])
out.mkdir(exist_ok=True)


def norm(s):
    s = s.lower().replace('å', 'a').replace('ä', 'a').replace('ö', 'o')
    s = re.sub(r'\[[^\]]*\]', '', s)
    s = unicodedata.normalize('NFKD', s)
    return re.sub('[^a-z]', '', s)


def canon(s):
    s = re.sub(r'(.)\1+', r'\1', s)   # single or doubled consonant
    return s.replace('e', 'a')         # e / ä (ä is already a after norm)


key = {}
for r in csv.DictReader(open(key_file, encoding='utf-8'), delimiter='\t'):
    if r['value'] != '-':
        key[r['group']] = norm(r['value'])
passages = []
for r in csv.DictReader(open(held_file, encoding='utf-8'), delimiter='\t'):
    if 'exclude' in (r.get('doubt') or ''):
        continue
    g, t = r['groups'].split(), norm(r['gloss'])
    if g and t:
        passages.append((r['id'], g, t))


def align(groups, gloss, k):
    m, n = len(gloss), len(groups)
    NEG = -1e9
    best = [[NEG] * (m + 1) for _ in range(n + 1)]
    back = [[0] * (m + 1) for _ in range(n + 1)]
    best[0][0] = 0.0
    for i in range(1, n + 1):
        v = k.get(groups[i - 1])
        cv = canon(v) if v else None
        for j in range(m + 1):
            for L in range(0, min(7, j) + 1):
                p = best[i - 1][j - L]
                if p <= NEG:
                    continue
                seg = gloss[j - L:j]
                exp = len(v) if v else 2
                s = p - 0.01 * abs(L - exp) + (1.0 if cv is not None and canon(seg) == cv else 0.0)
                if s > best[i][j]:
                    best[i][j], back[i][j] = s, L
    segs, j = [], m
    for i in range(n, 0, -1):
        L = back[i][j]
        segs.append(gloss[j - L:j])
        j -= L
    return segs[::-1]


def evaluate(k, record=None):
    valued = hits = total = 0
    for pid, groups, gloss in passages:
        segs = align(groups, gloss, k)
        for g, seg in zip(groups, segs):
            total += 1
            v = k.get(g)
            ok = v is not None and canon(seg) == canon(v)
            if v is not None:
                valued += 1
                hits += ok
            if record is not None:
                record.append((pid, g, v or '', seg, 'match' if ok else ('no value' if v is None else 'differ')))
    return hits, valued, total


rows = []
hits, valued, total = evaluate(key, rows)
share = hits / valued if valued else 0.0
rng = random.Random(1740)
groups_k, vals = list(key), list(key.values())
ctrl = []
for _ in range(1000):
    rng.shuffle(vals)
    h, v, _ = evaluate(dict(zip(groups_k, vals)))
    ctrl.append(h / v if v else 0.0)
best_ctrl = max(ctrl)
passed = share >= 0.60 and share > best_ctrl
with open(out / 'per_group.tsv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(('passage', 'group', 'frozen_value', 'gloss_letters', 'verdict'))
    w.writerows(rows)
summ = (f"held-out passages: {len(passages)}; groups: {total}; with a frozen value: {valued} (coverage {valued/total:.1%})\n"
        f"match (exact or variant): {hits} of {valued} = {share:.1%}\n"
        f"controls (1,000 shuffles of the frozen values): best {best_ctrl:.1%}, mean {sum(ctrl)/len(ctrl):.1%}\n"
        f"pass mark: >= 60% and above every control -> {'PASS' if passed else 'MISS'}\n")
(out / 'summary.txt').write_text(summ, encoding='utf-8')
print(summ)
