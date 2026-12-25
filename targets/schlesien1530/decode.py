"""schlesien1530: apply key.tsv to the cipher words of text.txt.

    python targets/schlesien1530/decode.py           # prints counts
    python targets/schlesien1530/decode.py --write   # also writes decryption.txt

The decryption is the unedited output of the key: each cipher word {..} letter by letter; a letter the key does not
have (or '?') gives '?'. Clear words and name signs are not part of the decryption.
"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))


def key():
    out = {}
    rows = open(os.path.join(HERE, 'key.tsv'), encoding='utf-8').read().split('\n')[1:]
    for r in rows:
        if r:
            sign, plain = r.split('\t')[:2]
            out[sign] = plain
    return out


def lines():
    """-> [(label, [token, ...])]; token = ('c', letters) | ('s', name) | ('w', clear word) | ('u', None)."""
    out = []
    for raw in open(os.path.join(HERE, 'text.txt'), encoding='utf-8'):
        raw = raw.rstrip('\n')
        if not raw or raw.startswith('#'):
            continue
        lab, rest = raw.split(': ', 1)
        toks = []
        for t in rest.split():
            if t == '||':
                continue
            m = re.fullmatch(r'\{(.+)\}', t)
            if m:
                toks.append(('c', m.group(1)))
            elif re.fullmatch(r'<.+>', t):
                toks.append(('s', t[1:-1]))
            elif t == '[?]':
                toks.append(('u', None))
            else:
                toks.append(('w', t))
        out.append((lab, toks))
    return out


def decode_word(letters, K):
    return ''.join(K.get(ch, '?') for ch in letters)


def main():
    K = key()
    rows, n, holes = [], 0, 0
    for lab, toks in lines():
        words = [decode_word(l, K) for k, l in toks if k == 'c']
        n += len(words)
        holes += sum('?' in w for w in words)
        rows.append(f'{lab}: ' + ' '.join(words))
    print(f'cipher words: {n}; with a letter the key does not give: {holes}')
    if '--write' in sys.argv:
        with open(os.path.join(HERE, 'decryption.txt'), 'w', encoding='utf-8', newline='\n') as f:
            f.write('# schlesien1530: unedited output of key.tsv on the cipher words of text.txt, one line per manuscript line.\n')
            f.write('# ? = a letter not made out on the image or not in the key. Clear words and name signs are left out.\n')
            f.write('\n'.join(r for r in rows if r.split(': ', 1)[1]) + '\n')


if __name__ == '__main__':
    main()
