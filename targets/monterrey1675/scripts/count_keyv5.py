"""monterrey1675, 22 Dec 2026: the three bare letters judged word by word against key v5 (passed M10) with scripts/judge.py,
whichever way the count moves (replaces the one-sided rule of verification/PROTOCOL_v9.md that kept 14 Aug on key v4).
The letters read from copies of the time (11 Sep, 9 Oct 1675) are shown separately by scripts/count_all.py.
Usage (from the target folder): python3 -I scripts/count_keyv5.py"""
import subprocess, sys, re
DOCS = [('14 Aug 1675', 'transcription/0814_cipher_settled.tsv', 'reading/0814_keyv5_reading.md'),
        ('3 Jul 1675', 'transcription/0703_cipher_settled.tsv', 'reading/0703_keyv5_reading.md'),
        ('17 Jul 1675', 'transcription/0717_cipher_settled.tsv', 'reading/0717_keyv5_reading.md')]
S = H = 0
for label, t, r in DOCS:
    out = subprocess.run([sys.executable, '-I', 'scripts/judge.py', 'verification/key_v5.tsv', t, r], capture_output=True, text=True, check=True).stdout
    s, h = (int(x) for x in re.search(r'strict (\d+) holes (\d+)', out).groups()); S += s; H += h
    print(f'{label} | {s} | {h} | {s + h} | {s / (s + h):.3f}')
print(f'total, read by key v5 alone | {S} | {H} | {S + H} | {S / (S + H):.3f}')
