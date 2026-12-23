"""Put the meanings of code_list.tsv into the code phrases of telegrams.tsv. Nothing else is changed.

  python targets/pinkerton1861/decode.py           write decoded_phrases.txt and print the counts
  python targets/pinkerton1861/decode.py --check   compare with the file on disk; exit 1 if it differs
"""
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
NO_SENSE = {'cotton'}     # has a meaning in the list, but the sentence stays obscure
NOT_LISTED = {'ten'}      # looks like a code word (capital T in the print), not in the list


def rows(name):
    lines = [l for l in (HERE / name).read_text(encoding='utf-8').splitlines() if not l.startswith('#')]
    return list(csv.DictReader(lines, delimiter='\t', quoting=csv.QUOTE_NONE))


def main():
    codes = rows('code_list.tsv')
    key = {r['code_word'].lower(): r['meaning'] for r in codes}
    assert len(key) == len(codes), 'a code word stands twice in the list'
    out, count = [], dict(listed=0, value=0, sense=0, not_listed=0)

    def put(m):
        w = m.group(0)
        k = w.lower()
        if k in NOT_LISTED:
            count['not_listed'] += 1
            return '[%s: not in the list]' % w
        if k not in key:
            return w
        count['listed'] += 1
        if not key[k]:
            return '[%s: blank in the list]' % w
        count['value'] += 1
        count['sense'] += k not in NO_SENSE
        return '<%s>' % key[k]

    for t in rows('telegrams.tsv'):
        out.append('%s  p. %s  %s' % (t['id'], t['page'], t['phrase']))
        out.append('    = ' + re.sub(r"[A-Za-z]+(?:'[a-z]+)?", put, t['phrase']))
    n = len(codes)
    m = sum(bool(r['meaning']) for r in codes)
    out += ['', 'list: %d code words, %d with a meaning, %d left blank' % (n, m, n - m),
            'telegrams: %(listed)d code words on the list, %(value)d with a meaning, %(sense)d of them giving plain sense; '
            '%(not_listed)d more word (Ten) looks like code and is not in the list' % count]
    text = '\n'.join(out) + '\n'
    f = HERE / 'decoded_phrases.txt'
    if '--check' in sys.argv:
        ok = f.read_text(encoding='utf-8') == text
        print('decode: ' + ('same as decoded_phrases.txt' if ok else 'DIFFERS from decoded_phrases.txt'))
        sys.exit(0 if ok else 1)
    f.write_text(text, encoding='utf-8')
    print(text)


if __name__ == '__main__':
    main()
