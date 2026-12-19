"""Key replay adapter for docs/_replay.py, and a direct run: `python replay.py` applies key.json to
cipher_027_v3.txt (v2 with the four human-checked sign corrections of 14 Dec 2026) unchanged and writes decryption.txt, one line per cipher run: the clear text of the letter in
[ ], '.' for a null, '|' where the transcription has a gap. It prints the counts (259 signs, 29 distinct)."""
import json, re, pathlib
from collections import Counter

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = False          # nulls fall mostly, not always, at word ends; words are counted over the reading
POLYPHONY = {}
SOURCES = {'key': 'key.json', 'transcription': 'cipher_027_v3.txt', 'reading': 'reading.md'}
LABEL = 'A23-311 scan 027'


def _key():
    return json.loads((HERE / 'key.json').read_text(encoding='utf-8'))['key']


def _runs():
    lines = (HERE / 'cipher_027_v3.txt').read_text(encoding='utf-8').splitlines()
    return [re.findall(r'\[[^\]]*\]|S\d\d|\|', l) for l in lines if l.strip()]


def mechanical():
    key, words = _key(), []
    for run in _runs():
        cur = []
        for tok in run:
            if tok.startswith('[') or tok == '|' or key.get(tok, None) == '':
                if cur: words.append(cur); cur = []
                continue
            v = key.get(tok)
            cur.append((tok, v.strip('[]') if v else None))
        if cur: words.append(cur)
    return [(LABEL, words)]


def reading():
    text = (HERE / 'reading.md').read_text(encoding='utf-8')
    body = text[text.index('## Reading'):text.index('## Translation')]
    lines = [re.sub(r'«[^»]*»', ' ', l[3:]) for l in body.splitlines() if re.match(r'\d\. ', l)]
    return {LABEL: ' '.join(' '.join(lines).split())}


def main():
    key, out, seen = _key(), [], Counter()
    for run in _runs():
        parts = []
        for tok in run:
            if tok.startswith('['):
                parts.append(' ' + tok + ' ')
            elif tok == '|':
                parts.append(' | ')
            else:
                seen[tok] += 1
                parts.append(key[tok] or '.')
        out.append(re.sub(' +', ' ', ''.join(parts)).strip())
    (HERE / 'decryption.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
    print('\n'.join(out))
    print('signs', sum(seen.values()), 'distinct', len(seen), 'without a value', [s for s in seen if s not in key])


if __name__ == '__main__':
    main()
