"""Decode transcription.txt with key.tsv, sign by sign, nothing edited.

  python targets/lixraven1782/decode.py            writes decryption.txt
  python targets/lixraven1782/decode.py --check    exits 1 if decryption.txt is not this output

A doubtful sign {c|e} is decoded by its first reading. Clear words in [ ] are left out."""
import pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent


def key(fn='key.tsv'):
    rows = [l.split('\t') for l in (HERE / fn).read_text(encoding='utf-8').splitlines() if l and l[0] != '#']
    return {r[1]: r[0] for r in rows[1:]}


def lines():
    """(label, cipher text of the line without the clear words)"""
    for l in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if l and l[0] != '#':
            label, t = l.split(': ', 1)
            yield label, re.sub(r'\[.*?\]', '', t).strip()


def words():
    """(label of the line where it starts, the word as transcribed); words that run on over a line end are joined"""
    carry = None
    for label, t in lines():
        parts = [p for p in re.findall(r"[a-z^{}|']+=?", t)]
        for p in parts:
            if carry:
                p, lab = carry[1] + p, carry[0]
                carry = None
            else:
                lab = label
            if p.endswith('='):
                carry = (lab, p[:-1])
            else:
                yield lab, p


def plain(word, k=None):
    k = k or key()
    word = re.sub(r'\{(.)\|.\}', r'\1', word)
    return ''.join(k.get(c, '?') for c in word if c != "'")


def output():
    k, out = key(), ['# Output of decode.py: key.tsv applied to transcription.txt, one letter for each sign, nothing edited. "=" the word runs on.']
    for label, t in lines():
        t = re.sub(r'\{(.)\|.\}', r'\1', t)
        out.append(label + ': ' + ''.join(k.get(c, c) if re.match(r'[a-z^]', c) else c for c in t))
    return '\n'.join(out) + '\n'


if __name__ == '__main__':
    f = HERE / 'decryption.txt'
    if '--check' in sys.argv:
        ok = f.read_text(encoding='utf-8') == output(); print('decryption.txt', 'is' if ok else 'is NOT', 'the output of the key'); sys.exit(not ok)
    f.write_text(output(), encoding='utf-8'); print(output())
