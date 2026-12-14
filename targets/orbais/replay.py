"""Adapter for docs/_replay.py: decode62.py's key (KEY, PER_GROUP, UNREAD; copied in texts/key.md) applied to
no62_cipher.txt, against the cipher runs of texts/no62_reading.md, one run per cipher passage.

The decode rule is decode62.py's: one sign, one value (KEY), with its one per-group value (ꝥ = l in P1); the code
signs it lists as UNREAD (Ƃ and the final ʃ of S1, τ in G1) and signs with no value are open codes. The groups C and
V2, which decode62.py does not read (no sense from the known values), are holes: the reading prints them […]. The
letter is in clear apart from fourteen short cipher groups, and the reading does not mark the runs in its text (its
Notes list them), so each run is taken from the reading by the clear words around it, and the clear text is left
out on both sides. Groups that run on in the letter are joined (S1a+S1b, P1+P2, V1+V2, G1+G2). There is no word
division inside a group, so words are counted over the reading. In the reading [Ƃ] [ʃ] [τ] and […] are holes.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'decode62.py (KEY, PER_GROUP, UNREAD) = texts/key.md', 'transcription': 'no62_cipher.txt',
           'reading': 'texts/no62_reading.md'}
RUNS = [('S1', ('S1a', 'S1b'), r'(\[Ƃ\] \S+ \[ʃ\]) dedans'),
        ('S2', ('S2',), r'dedans deux jours (\S+ \S+?)\.'),
        ('C', ('C',), r'ce qui touche (\S+?)\.'),
        ('P', ('P1', 'P2'), r'oublier (\S+ \S+) que vous'),
        ('Cas', ('Cas',), r'Monsieur (\S+?), detenu'),
        ('V', ('V1', 'V2'), r'serez à (\S+ \S+) si'),
        ('G', ('G1', 'G2'), r'Depuis que (.+?) a esté retiré'),
        ('H', ('H',), r"retiré, (.+?) qui confirme"),
        ('I', ('I',), r'qui (\S+) plus particulierement'),
        ('Sig', ('Sig',), r'serviteur (\S+) presente')]
NOT_READ = {'C', 'V2'}


def _key():
    src = open(os.path.join(HERE, 'decode62.py'), encoding='utf-8').read()
    ns = {}
    exec(src[src.index('KEY = {'):src.index('# group -> (reading')], ns)
    exec(re.search(r'^UNREAD = .*$', src, re.M).group(), ns)
    return ns['KEY'], ns['PER_GROUP'], ns['UNREAD']


def mechanical():
    KEY, PER, UN = _key()
    groups = {}
    for line in open(os.path.join(HERE, 'no62_cipher.txt'), encoding='utf-8'):
        if line.strip() and not line.startswith('#'):
            g, *toks = line.split()
            groups[g] = toks
    out = []
    for label, gs, _ in RUNS:
        word = []
        for g in gs:
            if g in NOT_READ:
                word.append((' '.join(groups[g]), None)); continue
            for t in groups[g]:
                v = None if (g, t) in UN else (PER.get((g, t)) or KEY.get(t))
                word.append((t, v[0] if v else None))
        out.append((label, [word]))
    return out


def reading():
    t = open(os.path.join(HERE, 'texts', 'no62_reading.md'), encoding='utf-8').read()
    t = ' '.join(t[t.index('## Reading'):t.index('## Notes')].split())
    out = {}
    for label, _, pat in RUNS:
        m = re.search(pat, t)
        s = m.group(1) if m else ''
        out[label] = re.sub(r'\[[Ƃʃτ]\]', '#', s)
    return out
