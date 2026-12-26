"""Decode transcription.txt with key.tsv, nothing edited.

Numbers up to 240 without a mark are letters or the syllables en, de, eeren; every other number is a word or a phrase.
Marks above a number: ^ circumflex, - bar, ' acute. The mark makes another number.

  python targets/larrey1749/decode.py            writes decryption.txt and decryption_numbers.txt
  python targets/larrey1749/decode.py --check    exits 1 if decryption.txt is not this output
"""
import csv, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent


def key(fn='key.tsv'):
    with open(HERE / fn, encoding='utf-8') as f:
        return {r['number']: r['value'] for r in csv.DictReader((l for l in f if not l.startswith('#')), delimiter='\t') if r['value']}


def lines():
    for l in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if l and not l.startswith('#'):
            label, body = l.split(':', 1)
            yield label, body.split()


def numbers():
    k = key()
    out = ['# number=value, unedited; output of decode.py with key.tsv.']
    for label, groups in lines():
        out.append(label + ':  ' + '  '.join('%s=%s' % (g, k.get(g, '[?]')) for g in groups))
    return '\n'.join(out) + '\n'


def decode():
    """Running text: each cipher word of words.tsv spelled by key.tsv; only the word division is taken from words.tsv."""
    k = key()
    with open(HERE / 'words.tsv', encoding='utf-8') as f:
        rows = list(csv.DictReader((l for l in f if not l.startswith('#')), delimiter='\t', quoting=csv.QUOTE_NONE))
    assert [g for r in rows for g in r['groups'].split()] == [g for _, gs in lines() for g in gs]
    words = [''.join(k.get(g, '[?]') for g in r['groups'].split()).replace('_', ' ') for r in rows]
    return '# output of decode.py with key.tsv; word division from words.tsv; numbers in decryption_numbers.txt.\n' + '\n'.join(
        ' '.join(words[i:i + 12]) for i in range(0, len(words), 12)) + '\n'


if __name__ == '__main__':
    files = {'decryption.txt': decode(), 'decryption_numbers.txt': numbers()}
    for name, text in files.items():
        f = HERE / name
        if '--check' in sys.argv:
            if f.read_text(encoding='utf-8') != text:
                print(name, 'DIFFERS')
                sys.exit(1)
            print(name, 'reproduces')
        else:
            f.write_text(text, encoding='utf-8')
            print('wrote', name)
