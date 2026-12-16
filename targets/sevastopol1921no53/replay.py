"""Replay of the Niemiedlenno table on the 48 groups of Sevastopol radiogram no. 53 (issue #2457).
Run from the repository root: python targets/sevastopol1921no53/replay.py"""
import pathlib
HERE = pathlib.Path(__file__).resolve().parent
T = {}
for l in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines():
    if l and not l.startswith('#') and not l.startswith('code'):
        c, x = l.split('	'); T[int(c)] = x
shifts = [0, 13, 14, 3, 13, 11]
groups = [g for l in (HERE / 'ciphertext.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#') for g in l.split()]
n = inT = 0; out = []
for g in groups:
    s = ''
    for i in range(0, 6, 2):
        b = (int(g[i:i+2]) + shifts[n % 6]) % 100; n += 1
        if b in T: s += T[b]; inT += 1
        else: s += '[%02d]' % b
    out.append(s)
print(len(groups), 'groups,', inT, 'of', n, 'pairs in the table')
want = [l for l in (HERE / 'decryption.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#')]
print('matches decryption.txt:', ' '.join(out) == ' '.join(' '.join(want).split()))
