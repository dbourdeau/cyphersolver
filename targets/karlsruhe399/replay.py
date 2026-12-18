"""Karlsruhe 399 f. 229r (catalogue 3814): reciprocal letter swap (a/h, c/q, d/t, e/i, f/s, g/r, m/n, o/u), key.tsv."""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def _key():
    rows = open(os.path.join(HERE, 'key.tsv'), encoding='utf-8').read().split('\n')[1:]
    return {r.split('\t')[0]: r.split('\t')[1] for r in rows if r}


def mechanical():
    K = _key()
    out = []
    for line in open(os.path.join(HERE, 'transcription.txt'), encoding='utf-8'):
        if line.startswith('line'):
            lab, rest = line.strip().split(': ', 1)
            out.append((lab, [[(c, K.get(c.lower(), c.lower())) for c in w] for w in rest.split()]))
    return out


def reading():
    text = open(os.path.join(HERE, 'reading.md'), encoding='utf-8').read()
    res, lab = {}, None
    for line in text.split('\n'):
        m = re.match(r'## (line\d)', line)
        if m: lab = m.group(1)
        elif lab and line.startswith('⟦'):
            res[lab] = line.strip('⟦⟧ ')
    return res


if __name__ == '__main__':
    lines = []
    for lab, words in mechanical():
        lines.append(f"{lab}: " + ' '.join(''.join(v for _, v in w) for w in words))
    open(os.path.join(HERE, 'decryption.txt'), 'w').write("# unedited output of key.tsv on transcription.txt (letters not in the key pass unchanged)\n" + '\n'.join(lines) + '\n')
    print('\n'.join(lines))
