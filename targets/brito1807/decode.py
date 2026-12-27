"""Decode transcription.txt with key.tsv, sign by sign, nothing edited, and count the words the key gives.

  python targets/brito1807/decode.py            writes decryption.txt and prints the counts
  python targets/brito1807/decode.py --check    exits 1 if decryption.txt is not this output"""
import csv, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent


def key():
    with open(HERE / 'key.tsv', encoding='utf-8') as f:
        rows = list(csv.DictReader((l for l in f if not l.startswith('# ')), delimiter='\t', quoting=csv.QUOTE_NONE))
    return {r['sign']: r['value'] for r in rows}


def value(sign, k):
    """value of one sign; a small figure over it (^5) adds its vowel; None = no value"""
    s, _, fig = sign.partition('^')
    v = k.get(s)
    return v if v is None or not fig else v + k['^' + fig]


def lines():
    for l in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if l and l[0] != '#':
            label, t = l.split(': ', 1)
            yield label, t.split()


def output():
    k = key()
    out = ['# Output of decode.py: key.tsv applied to transcription.txt, nothing edited. "." = stop sign, "?" = sign without a value. No word division in the cipher.']
    return '\n'.join(out + [label + ': ' + ''.join(value(s, k) or '?' for s in t) for label, t in lines()]) + '\n'


def counts():
    k = key()
    with open(HERE / 'words.tsv', encoding='utf-8') as f:
        rows = list(csv.DictReader((l for l in f if not l.startswith('# ')), delimiter='\t', quoting=csv.QUOTE_NONE))
    signs = [s for _, t in lines() for s in t]
    assert [s for s in signs if value(s, k) != '.'] == [s for r in rows for s in r['cipher'].split()], 'words.tsv and transcription.txt differ'
    assert all(''.join(value(s, k) or '?' for s in r['cipher'].split()) == r['key_gives'] for r in rows), 'words.tsv and key.tsv differ'
    yes = sum(r['read'] == 'yes' for r in rows)
    print('%d signs, %d different' % (len(signs), len({s.partition('^')[0] for s in signs})))
    print('cipher words given by the key alone: %d of %d (%.3f)' % (yes, len(rows), yes / len(rows)))
    for r in rows:
        if r['read'] != 'yes':
            print('  not given: word %s, %s: key %s, reading %s' % (r['n'], r['line'], r['key_gives'], r['reading']))


if __name__ == '__main__':
    f = HERE / 'decryption.txt'
    counts()
    if '--check' in sys.argv:
        ok = f.read_text(encoding='utf-8') == output(); print('decryption.txt', 'is' if ok else 'is NOT', 'the output of the key'); sys.exit(not ok)
    f.write_text(output(), encoding='utf-8')
