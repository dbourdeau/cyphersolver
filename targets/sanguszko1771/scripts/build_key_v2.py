"""v2 (19 Dec 2026): as build_key_full.py, on transcription/R7523_settled_v2.txt. Build the R7523 key from ALL 13 lines (post-test, after the held-out run): align settled cipher tokens with the period gloss letter
by letter (dynamic programming, iterated 6 times with the current key), then give each sign the letter it is most
often aligned with (ties: alphabetical). Signs aligned fewer than 2 times get no value. Writes key/key_v2.json."""
import os, sys, json
from collections import defaultdict, Counter
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.dirname(HERE); sys.path.insert(0, HERE)
from align import load_cipher, load_gloss, align
SKIP = {'[^]', '?'}
C = [[t for t in c if t not in SKIP] for c in load_cipher(os.path.join(B, 'transcription', 'R7523_settled_v2.txt'))]
G = load_gloss(os.path.join(B, 'transcription', 'gloss_A.txt'))
TRAIN = range(0, 13)  # post-test: all lines
M = None
for it in range(6):
    cnt = defaultdict(Counter)
    for k in TRAIN:
        for s, l in align(C[k], G[k], M):
            if s != '-' and l != '-': cnt[s][l] += 1
    M = {s: sorted(c.items(), key=lambda x: (-x[1], x[0]))[0][0] for s, c in cnt.items() if sum(c.values()) >= 2}
os.makedirs(os.path.join(B, 'key'), exist_ok=True)
json.dump({'_note': 'built by scripts/build_key_v2.py from all 13 lines of settled v2 (19 Dec 2026, after the held-out test; not covered by it)', 'key': M,
           'counts': {s: dict(c) for s, c in cnt.items()}}, open(os.path.join(B, 'key', 'key_v2.json'), 'w'), indent=1, ensure_ascii=False, sort_keys=True)
for s, c in sorted(cnt.items(), key=lambda x: -sum(x[1].values())): print(s, M.get(s), dict(c.most_common(4)))
