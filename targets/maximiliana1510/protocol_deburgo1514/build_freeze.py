"""Build the frozen inputs of the de Burgo 1514 blind-pack protocol (PROTOCOL.md) and their hashes.

Run from the repository root:  python targets/maximiliana1510/protocol_deburgo1514/build_freeze.py
(needs the lang corpus la-latlib-letters: python -m lang.corpora la-latlib-letters)

Writes, in this folder:
  key_signs_shapes.tsv     the signs of ../key_deburgo.md with their shape descriptions and NO values (the mapper's sheet)
  key_values.tsv           sign -> values, extracted from ../key_deburgo.md as it stands (used only by score.py, after
                           the mapping is frozen)
  lexicon_la_skeleton.tsv  consonant skeletons of the Latin word forms of the la-letters corpus (lang/), with the forms
                           and their counts (forms seen at least twice)
  FREEZE.sha256            sha256 of every file the protocol names (this folder and the pinned files outside it)
Nothing here reads the blind pack's images or applies the key to anything."""
import collections, hashlib, os, re, sys

H = os.path.dirname(os.path.abspath(__file__))
T = os.path.dirname(H)
ROOT = os.path.dirname(os.path.dirname(T))
sys.path.insert(0, ROOT)
from lang import corpora, lm  # noqa: E402

KEY = os.path.join(T, 'key_deburgo.md')
KEY_SHA = '0506485baa08e25fdf0f44b380b8e73c823f0c0aef67c174afc512dec2c34741'


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def skeleton(w):
    """first letter kept, then the consonants: de Burgo drops vowels freely inside words (debent = d b n t)"""
    w = lm.norm(w, 'latin', spaces=False)
    return w[:1] + re.sub('[aeiou]', '', w[1:]) if w else ''


def key_rows():
    rows = []
    sec = None
    for l in open(KEY, encoding='utf-8'):
        if l.startswith('## '):
            sec = l[3:].strip()
        if not l.startswith('| `'):
            continue
        c = [x.strip() for x in l.strip().strip('|').split('|')]
        signs = re.findall(r'`([^`]+)`', c[0])
        if sec == 'Letter signs':
            shape, value = c[1], c[2]
            vals = [v for v in re.split(r'\s*/\s*', re.sub(r'\*\*|new value', '', value).strip()) if v]
            rows.append(('letter', signs[0], shape, vals))
        elif sec == 'Word signs and name signs':
            rows.append(('word', ' / '.join(signs), c[0].replace('`', ''), [c[1]]))
    return rows


def main():
    if sha(KEY) != KEY_SHA:
        sys.exit(f'key_deburgo.md has changed (sha256 {sha(KEY)}); the protocol names {KEY_SHA}')
    rows = key_rows()
    shapes = collections.OrderedDict()
    values = collections.OrderedDict()
    for kind, s, shape, vals in rows:
        if kind == 'letter':
            if not shape.startswith('(same'):
                shapes[s] = shape
            values.setdefault(s, [])
            for v in vals:
                v = v.strip().lower()
                if v not in values[s]:
                    values[s].append(v)
        else:
            shapes[s] = 'word or name sign: ' + shape
            values[s] = [vals[0]]
    with open(os.path.join(H, 'key_signs_shapes.tsv'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('# The signs of key_deburgo.md (sha256 %s) with the shape descriptions it gives, values removed.\n' % KEY_SHA)
        f.write('# The mapper works from this sheet, the readers\' legends and the images; never from key_values.tsv.\n')
        f.write('kind\tsign\tshape\n')
        for s, shape in shapes.items():
            f.write(('word' if shape.startswith('word') else 'letter') + f'\t{s}\t{shape}\n')
    with open(os.path.join(H, 'key_values.tsv'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('# Values of key_deburgo.md (sha256 %s) as it stands, extracted by build_freeze.py; read only by score.py.\n' % KEY_SHA)
        f.write('kind\tsign\tvalues\n')
        kinds = {s: k for k, s, _, _ in rows}
        for s, vs in values.items():
            f.write(f'{kinds[s]}\t{s}\t{"|".join(vs)}\n')
    txt = corpora.text(['la-latlib-letters'])
    words = collections.Counter(w for w in lm.norm(txt, 'latin').split() if len(w) >= 1)
    sk = collections.defaultdict(list)
    for w, n in words.items():
        if n >= 2:
            sk[skeleton(w)].append((n, w))
    with open(os.path.join(H, 'lexicon_la_skeleton.tsv'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('# Consonant skeletons (first letter + consonants, lang.lm.norm latin: j=i, v=u, y=i, k=c, w=u) of the word forms\n')
        f.write('# seen at least twice in lang corpus la-latlib-letters; forms listed by count (top 5).\n')
        f.write('skeleton\tcount\tforms\n')
        for k in sorted(sk):
            v = sorted(sk[k], reverse=True)
            f.write(f'{k}\t{sum(n for n, _ in v)}\t{",".join(w for _, w in v[:5])}\n')
    pinned = ['PROTOCOL.md', 'build_freeze.py', 'agree.py', 'score.py', 'crosswalk_TEMPLATE.tsv', 'key_signs_shapes.tsv',
              'key_values.tsv', 'lexicon_la_skeleton.tsv', 'control_synthetic.txt']
    outside = ['../key_deburgo.md', '../deburgo1514_blindpack_v1/IMAGES.sha256',
               '../deburgo1514_blindpack_v1/stamps/MANIFEST.sha256', '../deburgo1514_blindpack_v1/README.md',
               '../deburgo1514_blindpack_v1/TEMPLATE.txt']
    with open(os.path.join(H, 'FREEZE.sha256'), 'w', encoding='utf-8', newline='\n') as f:
        for p in pinned + outside:
            fp = os.path.normpath(os.path.join(H, p))
            if os.path.exists(fp):
                f.write(f'{sha(fp)}  {p}\n')
    print(len(shapes), 'signs on the mapper sheet;', len(values), 'signs with values;', len(sk), 'skeletons from',
          sum(1 for n in words.values() if n >= 2), 'forms')


if __name__ == '__main__':
    main()
