"""The frozen measure.py calls coverage() with its default minimum word length 3, while the frozen PROTOCOL.md states
4 (and the calibration and pass mark were set for 4). This wrapper runs the frozen functions unchanged with minlen=4,
as the protocol text specifies. Written after the first run exposed the mismatch (see RESULT.txt)."""
import sys, statistics
sys.path.insert(0, sys.argv[1])
import measure
from decode import load_key, permuted
key, lexf, nn = sys.argv[2], sys.argv[3], int(sys.argv[4]); trans = sys.argv[5:]
lex = {w.strip().lower().replace('j','i').replace('v','u') for w in open(lexf, encoding='utf-8') if w.strip()}
pairs, codes, punct = load_key(key)
nulls = sorted(measure.coverage(measure.segments(trans, *permuted(pairs, codes, s), punct), lex, 4)[0] for s in range(1, nn+1))
real, tot = measure.coverage(measure.segments(trans, pairs, codes, punct), lex, 4)
z = (real - statistics.mean(nulls)) / statistics.pstdev(nulls)
print(f'minlen 4: null n={nn} mean={statistics.mean(nulls):.3f} p99={nulls[int(0.99*nn)-1]:.3f} max={nulls[-1]:.3f}; REAL={real:.3f} over {tot} letters; z={z:.1f}; nulls>=real: {sum(x>=real for x in nulls)}')
