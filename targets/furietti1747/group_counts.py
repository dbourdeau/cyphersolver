"""Count the cipher groups of each transcription under the decoding rules (verification/test/v2/decode.py):
two-digit groups, four-digit code groups, punctuation groups, nulls. usage: python -I group_counts.py transcription_*.txt"""
import sys, collections
sys.path.insert(0, 'verification/test/v2')
from decode import runs, parse
for f in sys.argv[1:]:
    c = collections.Counter(); types = set()
    for r in runs(f):
        if r.startswith('['): continue
        for k, g in parse(r): c[k] += 1; types.add(g)
    print(f, dict(pairs=c['D'], codes=c['C'], punctuation=c['P'], nulls=c['N'], groups=sum(c.values()), distinct=len(types)))
