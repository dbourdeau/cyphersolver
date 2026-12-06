"""Round 2: map each blind transcriber's private codes to shared names (decided 28 Nov 14:55 EST from the two NOTES
files only, before any decoding or comparison of sign strings):
  E  = reversed 3 / epsilon            (A: E;  B: X2)  B wrote that it swapped these against the inventory
  Y1 = upright with two short bars to the right (like a reversed 'ᴲ' / ⊧)   (A: X3; B: E)
  Y2 = short upright with one arm at the top right (r-like)               (A: X4; B: none, see adjudicator)
  Y3 = three-humped m with a long descending tail ('mſ')                 (A: X1; B: X1)
  CX1 = round body with ascender hooking/sweeping right (б / δ / 6)       (A: CX1; B: CX1 and X3)
  other private codes get the transcriber letter in front (A:X2 -> AX2) so they never match by accident.
usage: normalize_r2.py A|B in.tsv out.tsv"""
import csv, sys
who, src, dst = sys.argv[1:4]
MAP = {'A': {'X3': 'Y1', 'X4': 'Y2', 'X1': 'Y3'},
       'B': {'X2': 'E', 'E': 'Y1', 'X1': 'Y3', 'X3': 'CX1'}}[who]
rows = list(csv.DictReader(open(src, encoding='utf8'), delimiter='\t'))
w = csv.DictWriter(open(dst, 'w', encoding='utf8'), fieldnames=['letter','image','line','y','grp','signs','gloss'], delimiter='\t', extrasaction='ignore'); w.writeheader()
for r in rows:
    out = []
    for x in r['signs'].split():
        if x in MAP: x = MAP[x]
        elif x.startswith('X'): x = who + x
        out.append(x)
    r['signs'] = ' '.join(out); w.writerow(r)
print(who, len(rows))
