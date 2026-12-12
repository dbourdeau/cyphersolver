"""Fit the alphabet using the amendment alone, then replay the target and controls."""
import json
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent


def stream(name):
    return ''.join((HERE / name).read_text().split())


def align(cipher, words):
    keys = {()}
    for word in words:
        matches = set()
        for start in range(len(cipher) - len(word) + 1):
            span = cipher[start:start + len(word)]
            trial = dict(zip(span, word))
            if len(set(trial.values())) == len(trial) and ''.join(trial[c] for c in span) == word:
                matches.add(tuple(sorted(trial.items())))
        next_keys = set()
        for partial in keys:
            for match in matches:
                merged = dict(partial + match)
                if all(merged[c] == p for c, p in partial) and len(set(merged.values())) == len(merged):
                    next_keys.add(tuple(sorted(merged.items())))
        keys = next_keys
    return [dict(key) for key in keys]


record = json.loads((HERE / 'key.json').read_text())
key = record['cipher_to_plain']
amendment = stream('amendment_cipher.txt')
words = sorted((w for _, w in record['anchors_reversed_zero_based']), key=len, reverse=True)
assert align(amendment[::-1], words) == [key]
assert align(amendment, words) == []
for offset, word in record['anchors_reversed_zero_based']:
    assert ''.join(key[c] for c in amendment[::-1][offset:offset + len(word)]) == word

cipher = stream('transcription.txt')
literal = ''.join(key[c] for c in cipher[::-1])
assert literal == stream('decryption.txt')
normalized = ''.join(c for c in unicodedata.normalize('NFD', stream('reading.txt').upper()) if 'A' <= c <= 'Z')
assert normalized.replace('PATDESIAT', 'PEDESIAT') == literal
inverse = {p: c for c, p in key.items()}
assert ''.join(inverse[p] for p in literal[::-1]) == cipher
for source, fragments in [('control100.txt', ['PODAJTE', 'PRIDE']), ('control101.txt', ['ZARIADTE', 'PRIPRAVENA'])]:
    text = ''.join(key.get(c, '?') for c in stream(source)[::-1])
    end = 0
    for fragment in fragments:
        end = text.index(fragment, end) + len(fragment)
print(f'{len(key)} assignments from the amendment, {len(cipher)} target letters re-encrypted, four control fragments matched')
