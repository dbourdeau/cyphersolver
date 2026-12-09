"""Line-by-line decryption of a table-9933 transcription with Fable's frozen key (and, for reading, its extended key).
Usage: python decode9933.py ../key/key9933_fable_lot5.tsv ../key/key9933_fable_lot5_large.tsv ../transcription/z3_48.txt
Output per manuscript line: group=value, where
  value       comes from the measured key (key9933_fable_lot5.tsv, frozen 11 Nov 2026);
  +value      comes only from the extended key (given by Fable "for reading, not for measuring");
  !value      extended value set aside on 3 Dec 2026 (it gives a wrong letter under the clear of the time);
  -           null (9933, 14, single digits, the key's closed list, any group containing a 5);
  ?           no value in either key;
  ~           group struck through in the original (left out, as in the measurement).
Normalisation as in mesure9933_v3.py: lower case, no accents, v -> u, y -> i, doubled letters reduced."""
import importlib.util, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('m3', os.path.join(HERE, 'mesure9933_v3.py'))
m3 = importlib.util.module_from_spec(spec); spec.loader.exec_module(m3)
SET_ASIDE = {'1241', '1671', '828', '2749', '483'}
k1, n1 = m3.load_key(sys.argv[1]); kL, nL = m3.load_key(sys.argv[2]); nulls = n1 | nL
for line in m3.read_piece(sys.argv[3]):
    lid, *toks = line.split()
    out = []
    for t in toks:
        if t.startswith('~'):
            out.append(f"{t}=~"); continue
        g = t.replace('~', '').rstrip('?')
        if m3.isnull(g, nulls):
            v = '-'
        elif g in k1:
            v = k1[g]
        elif g in kL:
            v = ('!' if g in SET_ASIDE else '+') + kL[g]
        else:
            v = '?'
        out.append(f"{t}={v}")
    print(lid, ' '.join(out))
