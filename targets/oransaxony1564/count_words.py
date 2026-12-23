"""Count the cipher words of the reading and check the word list against the other files.
alignment.tsv gives each cipher word: its signs, the key output and the word of the reading. This script checks that
(1) the signs, in order, are exactly the signs of transcription.txt; (2) the key output is key.tsv applied to them;
(3) the reading words, in order, are exactly the words of the text in reading.md; then counts. A word is read when the
reading has the key output with no [ ] mark (case, punctuation, u/v and i/j aside); any other word is a hole.
Writes COUNTS.json."""
import json, re, sys, unicodedata
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import decode


def fold(s):
    return ''.join({'v': 'u', 'j': 'i'}.get(c, c) for c in unicodedata.normalize('NFD', s.lower()) if c.isascii() and c.isalpha())


def table(name):
    rows = [r.split('\t') for r in (HERE / name).read_text(encoding='utf-8').splitlines() if r and not r.startswith('#')]
    return [dict(zip(rows[0], r)) for r in rows[1:]]


def main():
    k = decode.key()
    al = table('alignment.tsv')
    tx = [t for _, ts in decode.lines() for t in ts if t != '/' and k.get(t, {}).get('kind') != 'point']
    sg = [t for r in al for t in r['signs'].split() if k.get(t, {}).get('kind') != 'point']
    assert sg == tx, 'alignment signs differ from transcription.txt'
    for r in al:
        out = ''.join((decode.value(u, k) or '<%s>' % u) for u in decode.units(r['signs'].split(), k) if k[u].get('kind') != 'point')
        assert out == r['key_output'], (r, out)
    text = (HERE / 'reading.md').read_text(encoding='utf-8').rstrip('\n').split('\n')[-1]
    assert text.split() == [r['reading'] for r in al], 'reading.md words differ from alignment.tsv'
    words = al
    read = [r for r in words if '[' not in r['reading'] and fold(r['reading']) == fold(r['key_output'])]
    holes = [r for r in words if r not in read]
    for r in words:
        assert (r['status'] == 'key') == (r in read), r
    c = {'signs': len(tx), 'cipher_words': len(words), 'read_by_key': len(read), 'holes': len(holes),
         'hole_words': [r['reading'] for r in holes], 'share': round(len(read) / len(words), 3)}
    (HERE / 'COUNTS.json').write_text(json.dumps(c, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    print(json.dumps(c, ensure_ascii=False))


if __name__ == '__main__':
    main()
