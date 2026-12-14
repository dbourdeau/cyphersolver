"""Map each transcriber's private X codes to shared names (decided 28 Nov 13:25 EST from the two NOTES files,
before any decoding):
  K = tall body with a stem carrying a cross, or a cross and loop, on top   (A: X4, X5; B: 'o ^o+', 'o ^+')
  V = v / nu shape                                                          (A: X2; B: X1)
  C = small open c-shape, mostly before w                                    (A: X3; B: X2)
  F = circle with a vertical stroke through it (phi)                         (A: X9; B: X3)
  H = two uprights joined top and bottom                                     (A: X10; B: X7)
  R = arrow after a cross                                                    (A: X11; B: X8)
  other private codes are prefixed with the transcriber letter (A:X1 -> AX1) so they never match by accident.
usage: normalize_codes.py A|B in.tsv out.tsv"""
import csv, sys
who, src, dst = sys.argv[1:4]
MAP = {'A': {'X4': 'K', 'X5': 'K', 'X2': 'V', 'X3': 'C', 'X9': 'F', 'X10': 'H', 'X11': 'R'},
       'B': {'X1': 'V', 'X2': 'C', 'X3': 'F', 'X7': 'H', 'X8': 'R'}}[who]
rows = list(csv.DictReader(open(src, encoding='utf8'), delimiter='\t'))
w = csv.DictWriter(open(dst, 'w', encoding='utf8'), fieldnames=rows[0].keys(), delimiter='\t'); w.writeheader()
for r in rows:
    t = r['signs'].split(); out = []; i = 0
    while i < len(t):
        if who == 'B' and t[i] == 'o' and i + 1 < len(t) and t[i + 1] in ('^o+', '^+'):
            out.append('K'); i += 2; continue
        x = t[i]
        if x in MAP: x = MAP[x]
        elif x.startswith('X'): x = who + x
        out.append(x); i += 1
    r['signs'] = ' '.join(out); w.writerow(r)
