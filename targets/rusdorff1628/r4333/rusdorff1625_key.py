"""Apply George Lasry's Rusdorff key of 1625 (targets/rusdorff1625/lasry2026/ctts/key.txt) to the R4333 slip,
at every shift from -40 to +40. The key file sits one folder deeper than keysweep.py looks, so it has its own script.
usage: python3 rusdorff1625_key.py        (needs numpy and the repository's lang package)
"""
import pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from lang import lm

letters = {}
for line in (ROOT / 'targets/rusdorff1625/lasry2026/ctts/key.txt').read_text(encoding='utf8').splitlines():
    if not line or line.startswith('#') or ' - ' not in line:
        continue
    left, right = line.split(' - ', 1)
    if re.fullmatch(r'[\d|]+', left):
        for n in left.split('|'):
            if len(n) == 2 and len(right.strip()) == 1:
                letters[int(n)] = right.strip().lower()
print(len(letters), 'two-digit letter values in the 1625 key, from', min(letters), 'to', max(letters))
M = lm.load('de-1640s', order=4, spaces=False)
toks = re.findall(r'\[[^\]]*\]|\||\d+', (pathlib.Path(__file__).resolve().parent / 'slip.stream').read_text(encoding='utf8'))
nums = [int(t) for t in toks if t.isdigit()]
res = []
for sh in range(-40, 41):
    s = ''.join(letters.get(n + sh, '') for n in nums)
    s = ''.join(c for c in s if c in M.index)
    if len(s) >= 60:
        res.append((M.per_char(s), sh, len(s), s))
res.sort(reverse=True)
print('as it stands:', ''.join(letters.get(n, '_') for n in nums)[:80])
for sc, sh, n, s in res[:3]:
    print(f'best shift {sh:+d}: {sc:.2f} per letter, {n}/{len(nums)} numbers in the table: {s[:60]}')
