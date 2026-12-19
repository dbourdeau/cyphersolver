"""A. Medina to Carranza, 20 April 1915 (catalogue 4203): monoalphabetic two-digit substitution, key.tsv."""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def _key():
    rows = open(os.path.join(HERE, 'key.tsv'), encoding='utf-8').read().split('\n')[1:]
    return dict(r.split('\t') for r in rows if r)


def mechanical():
    K = _key()
    out = []
    for line in open(os.path.join(HERE, 'transcription.txt'), encoding='utf-8'):
        if line.startswith('run'):
            lab, groups = line.strip().split(': ')
            out.append((lab, [[(g, K.get(g)) for g in groups.split('.')]]))
    return out


def reading():
    text = open(os.path.join(HERE, 'reading.md'), encoding='utf-8').read()
    res, lab = {}, None
    for line in text.split('\n'):
        m = re.match(r'## (run\d)', line)
        if m: lab = m.group(1)
        elif lab and line.startswith('⟦'):
            res[lab] = line.strip('⟦⟧ ')
    return res


if __name__ == '__main__':
    for lab, words in mechanical():
        print(lab, ''.join(v or '?' for w in words for _, v in w))
