"""Apply key.tsv to transcription.txt, sign by sign, nothing edited, compare with decryption.txt, and count the reading.
    python targets/colombia1824/replay.py [--write]
Also the adapter for docs/_replay.py: one label per cipher passage (pieces that run on over a printed line are joined),
words counted over the reading because misprints and run-on words blur the cipher's own word spaces."""
import pathlib, re, sys
D = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}
PASSAGES = [('G', p.split()) for p in ('G1', 'G2', 'G3 G4', 'G5 G6')] + [('H', p.split()) for p in (
    'H1 H2', 'H3', 'H4 H5 H6', 'H7 H8', 'H9 H10', 'H11 H12', 'H13 H14', 'H15', 'H16', 'H17 H18 H19')]


def key():
    k = {}
    for l in (D / 'key.tsv').read_text(encoding='utf-8').splitlines():
        if l.startswith('#') or l.startswith('cipher\t') or not l.strip():
            continue
        c, p, _ = l.split('\t'); k[c] = p or None
    return k


def pieces():
    return dict(l.split('\t') for l in (D / 'transcription.txt').read_text(encoding='utf-8').splitlines()
                if l.strip() and not l.startswith('#'))


def signs(s):
    """ll is one sign, lll is ll + l; an accent does not change a sign; {clear} is left out."""
    s = re.sub(r'\{.*?\}', '', s.lower()).translate(str.maketrans('áàú', 'aau'))
    return re.findall(r'll|\w', s)


def decode(s, k=None):
    k = k or key()
    return ''.join(k.get(c) or '?' for c in signs(s))


def label(ids):
    return '+'.join(ids)


def mechanical():
    k, p = key(), pieces()
    return [(label(ids), [[(c, k.get(c))] for i in ids for c in signs(p[i]) if c != 'a']) for _, ids in PASSAGES]


def reading():
    s, out = (D / 'reading.md').read_text(encoding='utf-8'), {}
    for doc in 'GH':
        t = s.split(f'<!-- replay {doc} -->')[1].split(f'<!-- /replay {doc} -->')[0]
        seg = [' '.join(x.split()) for x in re.findall('«(.*?)»', t, re.S)]
        ids = [label(i) for d, i in PASSAGES if d == doc]
        assert len(seg) == len(ids), (doc, len(seg), len(ids))
        out.update(zip(ids, seg))
    return out


def count(doc):
    w = ' '.join(v for k, v in reading().items() if k.startswith(doc)).split()
    return w, [x for x in w if '[' in x]


if __name__ == '__main__':
    p = pieces()
    text = ''.join(f'{i}\t{decode(s)}\n' for i, s in p.items())
    head = ("# Decryption: key.tsv applied to transcription.txt sign by sign, nothing edited (replay.py). One line per piece.\n"
            "# Cipher a = word space; ? = the sign g, which has no value in the key. {de} of G4 is clear and left out.\n")
    f = D / 'decryption.txt'
    if '--write' in sys.argv:
        f.write_text(head + text, encoding='utf-8')
    body = ''.join(l + '\n' for l in f.read_text(encoding='utf-8').splitlines() if not l.startswith('#'))
    print(text, end=''); print('decryption.txt matches:', body == text)
    tw = th = 0
    for d in 'GH':
        w, h = count(d); tw += len(w); th += len(h)
        print(f'{d}: cipher words {len(w)}, holes {len(h)}, read {len(w)-len(h)} = {(len(w)-len(h))/len(w):.3f}')
    print(f'both: cipher words {tw}, holes {th}, read {tw-th} = {(tw-th)/tw:.3f}')
    sys.exit(0 if body == text else 1)
