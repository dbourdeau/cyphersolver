"""Compare the two separate sign readings of fr. 3014 (R and V lines). python .../compare_readings.py"""
from pathlib import Path
import difflib
H = Path(__file__).resolve().parent


def load(name):
    d = {}
    for s in (H / name).read_text(encoding='utf-8').splitlines():
        if s[:1] in 'RV' and ':' in s:
            k, v = s.split(':', 1)
            d[k.strip()] = [t.rstrip('?') for t in v.replace('|', ' ').split() if t.rstrip('?') not in (',', '{,}')]
    return d


a, b = load('ciphertext.txt'), load('second_reading.txt')
n = same = 0
for k in a:
    x, y = a[k], b[k]
    n += len(x)
    m = difflib.SequenceMatcher(None, x, y, autojunk=False)
    for op, i, j, p, q in m.get_opcodes():
        if op == 'equal':
            same += j - i
        else:
            print(f'{k} sign {i + 1}: first {" ".join(x[i:j]) or "-"} / second {" ".join(y[p:q]) or "-"}   (after {" ".join(x[max(0, i - 4):i])})')
print(f'signs in the first reading {n}, same in both {same} ({same / n:.2%})')
