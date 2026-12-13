"""Calibration before the freeze (no real-key decode of any letter): shuffled-key nulls on the helper's
transcriptions at two minimum word lengths, and a positive control: an Italian passage written for this purpose,
enciphered with the settled key (random homophones, nulls inserted) and measured the same way."""
import sys, random, statistics
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import measure
from decode import load_key, permuted
key, lexf = 'key_settled.tsv', 'lex_italian.txt'
lex = {w.strip().lower().replace('j','i').replace('v','u') for w in open(lexf) if w.strip()}
pairs, codes, punct = load_key(key)
B = ['../../blind_helper/letter_R8374_B.txt','../../blind_helper/letter_R8376_B.txt','../../blind_helper/letter_R8380_B.txt']
PASSAGE = ("hieri sera giunse il corriere di spagna con lettere per il cardinale e per il ministro e si dice che la corte "
 "abbia risoluto di mandare nuove truppe in italia ma io non ho potuto sapere altro perche il segretario non ha voluto "
 "parlare con nessuno e mi ha detto solamente che fra pochi giorni si sapra tutto quello che si desidera "
 "vostra eminenza sia certa che io faro ogni diligenza per avere notizia di quanto passa e ne daro parte con il primo ordinario "
 "il papa sta bene e la congregazione si e tenuta questa mattina senza alcuna novita").split()
enc = {}
for c, (v, st) in pairs.items(): enc.setdefault(v, []).append(c)
def encipher(words, rng):
    out = []
    for w in words:
        i = 0
        while i < len(w):
            for L in (3, 2, 1):
                if w[i:i+L] in enc and (L == 1 or rng.random() < 0.7):
                    out.append(rng.choice(enc[w[i:i+L]])); i += L; break
            else:
                i += 1
        if rng.random() < 0.2: out.append('4')
    return ''.join(out)
import os, tempfile
for minlen in (3, 4):
    def cov(trans, p, c): return measure.coverage(measure.segments(trans, p, c, punct), lex, minlen)[0]
    nulls = sorted(cov(B, *permuted(pairs, codes, s)) for s in range(1, 201))
    rng = random.Random(7)
    pos = []
    for rep in range(5):
        fd, path = tempfile.mkstemp(suffix='.txt'); os.write(fd, encipher(PASSAGE, rng).encode()); os.close(fd)
        pos.append(cov([path], pairs, codes)); 
        pnull = sorted(cov([path], *permuted(pairs, codes, s)) for s in range(1, 101))
        os.unlink(path)
    print(f'minlen {minlen}: null on helper transcriptions mean {statistics.mean(nulls):.3f} p99 {nulls[197]:.3f} max {nulls[-1]:.3f};'
          f' positive control coverage {min(pos):.3f}-{max(pos):.3f}; its own null max {pnull[-1]:.3f}')
