"""Build quad.bin (float32 table of 26^4 English quadgram log10 probabilities) for pfsa.c from quadgrams.json:
python3 build_quadbin.py quadgrams.json quad.bin"""
import json, sys, array
D = json.load(open(sys.argv[1])); A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
T = array.array('f', [D['floor']] * 26**4)
for g, v in D['q'].items():
    if len(g) == 4 and g.isalpha() and g.isupper():
        a, b, c, d = (A.index(x) for x in g); T[((a*26+b)*26+c)*26+d] = v
open(sys.argv[2], 'wb').write(T.tobytes())
