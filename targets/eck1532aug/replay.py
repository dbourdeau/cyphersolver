"""eck1532aug: Leonhard von Eck's third key (sheet in HStAM 3 Nr. 1452, images 55-56), letters of 26 Aug and 8 Sept 1532;
key.tsv on transcription.txt, compared with reading.md. Words are divided in the cipher (" | " in the transcription)."""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def _key():
    """sign -> value; '' for a null (no letter), None for a sign with no value."""
    out = {}
    for r in open(os.path.join(HERE, 'key.tsv'), encoding='utf-8').read().split('\n')[1:]:
        if not r:
            continue
        sign, plain, shape, source = r.split('\t')
        out[sign] = plain if plain else ('' if source.startswith('null') else None)
    return out


def mechanical():
    K = _key(); out = []
    for raw in open(os.path.join(HERE, 'transcription.txt'), encoding='utf-8'):
        raw = raw.rstrip('\n')
        if not raw or raw.startswith('#'):
            continue
        lab, rest = raw.split(': ', 1)
        words = []
        for w in rest.split(' | '):
            w = w.strip()
            if w.startswith('{'):
                words.append([(None, w.strip('{}'))])
            else:
                words.append([(t, K.get(t)) for t in w.split()])
        out.append((lab, words))
    return out


def reading():
    text = open(os.path.join(HERE, 'reading.md'), encoding='utf-8').read()
    res, lab = {}, None
    for line in text.split('\n'):
        m = re.match(r'## (f1(?:13|23)[rv]\.[LMB]\d+)', line)
        if m:
            lab = m.group(1)
        elif lab and line.startswith('⟦'):
            res[lab] = line.strip('⟦⟧ ')
    return res


def decryption():
    """Unedited key output, one line per transcription line: '?' for a sign with no value, {clear} kept."""
    lines = []
    for lab, words in mechanical():
        ws = []
        for w in words:
            if w and w[0][0] is None:
                ws.append('{%s}' % w[0][1])
            else:
                ws.append(''.join(v if v is not None else '?' for _, v in w))
        lines.append('%s: %s' % (lab, ' '.join(ws)))
    return lines


if __name__ == '__main__':
    print('\n'.join(decryption()))
