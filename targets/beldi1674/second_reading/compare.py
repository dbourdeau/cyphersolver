"""python compare.py: the two transcriptions compared sign by sign (wide gaps, struck signs and ? marks left out)."""
import difflib
from pathlib import Path
H = Path(__file__).resolve().parent
def rd(f): return {l.split()[0]: [t.rstrip('?') for t in l.split()[1:] if t not in ('/', '[..]')] for l in f.read_text(encoding='utf-8').splitlines() if l.startswith('P')}
a, b = rd(H.parent / 'transcription.txt'), rd(H / 'second-reader.txt'); same = 0
for k in a:
    m = difflib.SequenceMatcher(None, a[k], b[k], False)
    same += sum(x.size for x in m.get_matching_blocks())
    for t, i, j, p, q in m.get_opcodes():
        if t != 'equal': print(k, 'first', a[k][i:j], 'second', b[k][p:q])
n = sum(map(len, a.values())); print(f'{same} of {n} signs identical ({100 * same / n:.2f}%)')
