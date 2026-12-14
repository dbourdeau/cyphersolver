# AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person.
# test_build.py v1.0 5Dec2026: the single blind test of PREREG_H1 s4, after readers A and B have transcribed the held-out crops.
#  1. Consensus: for each crop line read by both readers, the groups are aligned (difflib, exact token match); a group counts
#     only where A and B agree; every group where they disagree, or that one reader lacks, becomes 'N?' (shown '?', judged N).
#     A line only one reader gives is all 'N?'.
#  2. Decode: the block's consensus groups, in crop and line order, decoded once as one stream by the frozen dec.py and key.
#  3. Window: the first 120 decoded entries that are not null and not a stop mark ('.', '¶', ','), from the block's first line.
#  4. Writes, per block: CONSENSUS_<b>.txt (side TAB line TAB groups), WIN_<b>_codes.tsv, JUDGE_<b>.txt (number TAB value).
# Run: python -I -B -X utf8 test_build.py FREEZE_DIR TX_A_DIR TX_B_DIR OUT_DIR
import sys, os, re, difflib, collections
FZ, A, B, OUT = sys.argv[1:5]; os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, FZ)
from dec import load_key, decode_rows
K = load_key(os.path.join(FZ, 'KEY_FR_v1.tsv'))
def read_tx(d):
    L = collections.OrderedDict()
    for f in sorted(os.listdir(d)):
        if not (f.startswith('TX_') and f.endswith('.txt')): continue
        for ln in open(os.path.join(d, f), encoding='utf-8'):
            m = re.match(r'(s\d+[LR])_c(\d+) L(\d+):\s*(.*)', ln.strip())
            if not m: continue
            toks = [t.replace('?', '') if t.replace('?', '').isdigit() else t for t in m.group(4).replace('|', ' ').split()]
            # a group the reader marked doubtful keeps its digits; consensus decides
            L[(m.group(1), int(m.group(2)), int(m.group(3)))] = toks
    return L
TA, TB = read_tx(A), read_tx(B)
blocks = sorted({k[0] for k in list(TA) + list(TB)})
for b in blocks:
    keys = sorted({k for k in list(TA) + list(TB) if k[0] == b}, key=lambda k: (k[1], k[2]))
    rows = []; agree = dis = 0
    for k in keys:
        a, c = TA.get(k), TB.get(k)
        if a is None or c is None:
            g = ['N?'] * len(a or c); dis += len(g)
        else:
            g = []; sm = difflib.SequenceMatcher(a=a, b=c, autojunk=False)
            for op, i1, i2, j1, j2 in sm.get_opcodes():
                if op == 'equal': g += a[i1:i2]; agree += i2 - i1
                else: n = max(i2 - i1, j2 - j1); g += ['N?'] * n; dis += n
        rows.append((b, f'{k[1]}.{k[2]}', g))
    with open(f'{OUT}/CONSENSUS_{b}.txt', 'w', encoding='utf-8', newline='\n') as f:
        for s, l, g in rows: f.write(f'{s}\t{l}\t' + ' '.join(g) + '\n')
    ents = [e for e in decode_rows(rows, K) if e[2] not in ('.', '¶', ',')][:120]
    with open(f'{OUT}/WIN_{b}_codes.tsv', 'w', encoding='utf-8', newline='\n') as f:
        for i, (tg, code, v) in enumerate(ents, 1): f.write(f'{i}\t{tg[0]}\t{tg[1]}\t{code}\t{v}\n')
    with open(f'{OUT}/JUDGE_{b}.txt', 'w', encoding='utf-8', newline='\n') as f:
        for i, (tg, code, v) in enumerate(ents, 1): f.write(f'{i}\t{v}\n')
    print(b, 'lines', len(rows), 'agreed groups', agree, 'disagreed', dis, 'window', len(ents),
          'unvalued', sum(v.startswith('[') for *_, v in ents), 'not agreed', sum(v == '?' for *_, v in ents))
