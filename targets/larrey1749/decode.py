"""Decode transcription.txt with key.tsv, nothing edited.

Numbers up to 240 without a mark are letters or the syllables en, de, eeren; every other number is a word or a phrase.
Marks above a number: ^ circumflex, - bar, ' acute. The mark makes another number.

  python targets/larrey1749/decode.py            writes decryption.txt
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


def decode():
    k = key()
    out = ['# number=value, unedited; output of decode.py with key.tsv.']
    for label, groups in lines():
        out.append(label + ':  ' + '  '.join('%s=%s' % (g, k.get(g, '[?]')) for g in groups))
    return '\n'.join(out) + '\n'


if __name__ == '__main__':
    f = HERE / 'decryption.txt'
    if '--check' in sys.argv:
        ok = f.read_text(encoding='utf-8') == decode()
        print(f.name, 'reproduces' if ok else 'DIFFERS')
        sys.exit(0 if ok else 1)
    f.write_text(decode(), encoding='utf-8')
    print('wrote', f.name)
