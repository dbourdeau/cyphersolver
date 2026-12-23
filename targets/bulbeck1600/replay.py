"""Bülbeck cipher (catalogue 11859): simple substitution, key.tsv. Writes decryption.txt (build_texts.py does the same)."""
import os, re, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'lines_<page>.md (reading_<page>.md line by line; the ⟦ ⟧ words of each line)'}
DOCS = ['f105r', 'f114r', 'f114v', 'f115r', 'f115v', 'f191r', 'f117r', 'f118r']


def _key():
    rows = open(os.path.join(HERE, 'key.tsv'), encoding='utf-8').read().split('\n')[1:]
    k = {r.split('\t')[0]: r.split('\t')[1] for r in rows if r}
    return k


def _units(w):
    out, i = [], 0
    while i < len(w):
        u = w[i]; i += 1
        while i < len(w) and unicodedata.combining(w[i]): u += w[i]; i += 1
        if u not in ',.:': out.append(u)
    return out


def mechanical():
    """Cipher words only, per line; clear text (in [ ]) is left out."""
    K = _key()
    out = []
    for line in open(os.path.join(HERE, 'transcription.txt'), encoding='utf-8'):
        if line.startswith('#') or ': ' not in line: continue
        lab, rest = line.rstrip('\n').split(': ', 1)
        rest = re.sub(r'\[[^\]]*\]', ' ', rest)
        words = [w for w in rest.split() if _units(w)]
        out.append((lab, [[(u, None if K.get(u) == '?' else K.get(u)) for u in _units(w)] for w in words]))
    return out


def reading():
    """{label: the words inside ⟦ ⟧ on that line of lines_<page>.md}."""
    res = {}
    for d in DOCS:
        lab = None
        for line in open(os.path.join(HERE, f'lines_{d}.md'), encoding='utf-8'):
            m = re.match(r'## (\S+)', line)
            if m: lab = m.group(1); continue
            if lab and '⟦' in line:
                res[lab] = ' '.join(re.findall(r'⟦([^⟧]*)⟧', line))
                lab = None
    return res


if __name__ == '__main__':
    lines = [f"{lab}: " + ' '.join(''.join(v or '?' for _, v in w) for w in ws) for lab, ws in mechanical()]
    print('\n'.join(lines))
