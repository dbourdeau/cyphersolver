"""Decode the lowercase words with key.tsv and recount. python3 targets/moscow1658/replay.py"""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
key = {'d': {}, 'b': {}}
for line in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines()[2:]:
    alphabet, cipher, clear = line.split('\t')
    key[alphabet][cipher] = clear
with (HERE / 'words.tsv').open(encoding='utf-8') as handle:
    rows = list(csv.DictReader(handle, delimiter='\t'))
count = {}
for r in rows:
    decode = ''.join(key[r['alphabet']].get(c, '#') for c in r['cipher'])
    assert decode == r['decode'], r
    if r['status'] == 'exact':
        assert decode == r['word'].replace('v', 'u').replace('j', 'i'), r
    count[r['status']] = count.get(r['status'], 0) + 1
for name, column in (('transcription.txt', 'cipher'), ('decryption.txt', 'decode')):
    lines = (HERE / name).read_text(encoding='utf-8').splitlines()[1:]
    assert lines == [f"{r['image']} {r['alphabet']} {r[column]}" for r in rows], name
print(len(rows), 'words:', count)
