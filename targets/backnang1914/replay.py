"""Catalogue 5463, the Backnang postcard of 22 October 1914 (historical private postcard cipher).

`python3 targets/backnang1914/replay.py` applies key.json to transcription.txt, writes decryption.txt, checks that the
German reading (reading.md) has exactly the decoded letters outside its brackets and braces, and measures the words and
holes against profile.json. The module is also the key-replay adapter for docs/_replay.py."""
import json
import re
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.json', 'transcription': 'transcription.txt', 'reading': 'reading.md'}
LABEL = '5463'


def _key():
    return json.loads((HERE / 'key.json').read_text(encoding='utf-8'))['key']


def signs():
    """(sign, struck, legible) for every sign of the card, in order."""
    out = []
    for line in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if not line.strip() or line.startswith('#'):
            continue
        struck = False
        for tok in line.split():
            opens, closes = tok.startswith('{'), tok.endswith('}')
            struck = struck or opens
            t = tok.strip('{}').replace('(?)', '')
            legible = not t.startswith('[')
            out.append((t, struck, legible))
            if closes:
                struck = False
    return out


def decode(sign, key):
    return key[sign] if sign.isdigit() else sign.lower()


def mechanical():
    key = _key()
    words = []
    for s, struck, legible in signs():
        if legible:
            words.append([(s, key[s]) if s.isdigit() else (None, s.lower())])
    return [(LABEL, words)]


def _quote():
    text = (HERE / 'reading.md').read_text(encoding='utf-8')
    return ' '.join(l[1:].strip() for l in text.split('## German')[1].split('## Notes')[0].splitlines() if l.startswith('>'))


def reading():
    return {LABEL: _quote()}


def letters(text):
    return ''.join(c for c in unicodedata.normalize('NFC', text.lower()) if c.isalpha())


def main():
    key = _key()
    rows, line = [], []
    for raw in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if raw.strip() and not raw.startswith('#'):
            rows.append(' '.join(('{' if t.startswith('{') else '') + ('#' if t.strip('{}').startswith('[') else
                        decode(t.strip('{}').replace('(?)', ''), key)) + ('}' if t.endswith('}') else '') for t in raw.split()))
    text = '\n'.join(r.replace(' ', '') for r in rows) + '\n'
    if '--write' in sys.argv:
        (HERE / 'decryption.txt').write_text(text, encoding='utf-8')
    assert (HERE / 'decryption.txt').read_text(encoding='utf-8').replace('\r', '') == text
    # every letter of the reading outside brackets and braces is a legible sign of the card, in order, and vice versa
    quote = _quote()
    outside = letters(re.sub(r'\[[^\]]*\]|\{[^}]*\}', '', quote))
    card = letters(''.join(decode(s, key) for s, struck, legible in signs() if legible and not struck))
    assert outside == card, (outside, card)
    struck_r = letters(''.join(re.findall(r'\{([^}]*)\}', quote)))
    struck_c = letters(''.join(decode(s, key) for s, struck, legible in signs() if legible and struck))
    assert struck_r == struck_c, (struck_r, struck_c)
    words = [w for w in re.sub(r'\{[^}]*\}', ' ', quote).split() if letters(re.sub(r'\[[^\]]*\]', '', w)) or '[' in w]
    holes = sum('[' in w for w in words)
    entry = json.loads((HERE / 'profile.json').read_text(encoding='utf-8'))['outcome']['texts'][0]
    assert (entry['cipher_words'], entry['holes']) == (len(words), holes), (len(words), holes)
    n_digits = sum(s.isdigit() for s, _, legible in signs() if legible)
    print(text.strip())
    print(f'{len(signs())} signs, {n_digits} digits; {len(words)} words, {len(words) - holes} read, {holes} with a supplied letter')


if __name__ == '__main__':
    main()
