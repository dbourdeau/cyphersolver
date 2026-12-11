"""Replay the published grid from the Polish intercept and locate the press parallel."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(name):
    return (HERE / name).read_text().strip()


pages = (read('page028.txt') + ' ' + read('page029.txt')).split()
# Page 28 gives NIUCY followed by its alternative AIUCY. Score the second reading.
i = pages.index('niucy')
assert pages[i:i + 2] == ['niucy', 'aiucy']
sample = read('second_transcription.txt').split()
independent_region = [g for g in pages[4:32] if g != 'aiucy']
assert len(independent_region) == len(sample) == 27
comparisons = list(zip(independent_region, sample, strict=True))
assert sum(a == b for a, b in comparisons) == 22
assert sum(x == y for a, b in comparisons for x, y in zip(a, b, strict=True)) == 130
groups = pages[:i] + pages[i + 1:]
assert [g for g in groups if len(g) != 5] == ['amvo', 'onsuit']
cipher = ''.join(g if len(g) == 5 else '?????' for g in groups)
assert cipher == read('transcription.txt')
key = json.loads(read('key.json'))
order = key['readout_order_zero_based']
width = key['width']
assert sorted(order) == list(range(width))
height, remainder = divmod(len(cipher), width)
assert (height, remainder) == (35, 0)
cols = [''] * width
for index, col in enumerate(order):
    cols[col] = cipher[index * height:(index + 1) * height]
plain = ''.join(''.join(row) for row in zip(*cols, strict=True))
assert plain == read('decryption.txt')
assert ''.join(plain[col::width] for col in order) == cipher
end = 0
for line in read('parallel.tsv').splitlines()[1:]:
    raw, translation = line.split('\t')
    end = plain.index(raw, end) + len(raw)
print(f'{len(cipher)} slots replayed, {cipher.count("?")} masked, 130/135 sampled letters agree, three financing clauses located')
