"""Look up Spanish words by the strokes seen in the shorthand.

Marti's script writes the consonants, usually writes a, o, u, and leaves out e and i. Give the strokes you can see:

    python tools/skel.py prnst            consonants only
    python tools/skel.py dsmst            (a, o, u are always allowed between consonants)
    python tools/skel.py "f.rm"           . = one consonant you cannot read
    python tools/skel.py "k*n"            * = any run of strokes
    python tools/skel.py "[nl]s[dt]"      [..] = one of these
    python tools/skel.py "fs-mente"       -mente -cion -dad -ado -ncia -ndo -ble -oso -nte -aba -miento = ending sign
    python tools/skel.py "kom" --need     the a/o/u you write must be there

Consonant classes used here: k = c(a,o,u) qu k; s = s z ce ci x before a consonant; j = j, ge, gi, x between vowels;
g = ga go gu; C = ch; b = b or v; n = n or enye; l = l or ll; r = r or rr; h is not written.
Words come from the Spanish texts in lang/corpora, with the texts of this business counted far more heavily.
"""
import os, re, sys, unicodedata, collections

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(TARGET))
CORPORA = [('lang/corpora/es-gutenberg.txt', 1), ('lang/corpora/es-quijote.txt', 1)]
DOMAIN = [('ms1424_saavedra.md', 60), ('ms1426_informe.md', 60), ('plain_A.md', 60), ('plain_B.md', 30)]
ENDINGS = {'mente': 'm[n][t]', 'miento': 'm[n]to', 'cion': '[sj]on', 'dad': 'dad', 'ado': '[ao]?d[oa]s?',
           'ncia': 'ns[a]', 'ndo': 'ndo', 'ble': 'bl', 'oso': 'os[oa]s?', 'nte': 'nt', 'aba': 'ab[a]'}


def plain(w):
    w = w.lower().replace('ñ', 'N')
    w = ''.join(c for c in unicodedata.normalize('NFD', w) if unicodedata.category(c) != 'Mn')
    return w


def skeleton(word):
    w = plain(word)
    w = re.sub(r'qu(?=[ei])', 'k', w)
    w = w.replace('ch', 'C')
    w = re.sub(r'gu(?=[ei])', 'g', w)
    w = re.sub(r'g(?=[ei])', 'j', w)
    w = re.sub(r'c(?=[ei])', 's', w)
    w = re.sub(r'x(?=[bcdfgklmnpqrstv])', 's', w)
    w = w.replace('x', 'j').replace('c', 'k').replace('q', 'k').replace('z', 's')
    w = w.replace('v', 'b').replace('N', 'n').replace('ll', 'l').replace('rr', 'r').replace('h', '')
    w = re.sub(r'm(?=[bp])', 'm', w)
    w = re.sub(r'[eiy]', '', w)
    return w


def text(path):
    out = []
    for line in open(path, 'rb').read().split(b'\n'):
        try:
            out.append(line.decode('utf8'))
        except UnicodeDecodeError:
            out.append(line.decode('latin-1'))
    return '\n'.join(out).lower()


ENGLISH = set('the and of with that this from which have not are was were'.split())


def load():
    c = collections.Counter()
    for f, k in CORPORA:
        p = os.path.join(ROOT, f)
        if os.path.exists(p):
            for w in re.findall(r"[a-zñáéíóúü]+", text(p)):
                c[w] += k
    for f, k in DOMAIN:
        p = os.path.join(TARGET, f)
        if os.path.exists(p):
            for w in re.findall(r"[a-zñáéíóúü]+", text(p)):
                c[w] += k
    return c


def regex(q, need):
    end = ''
    m = re.search(r'-(\w+)$', q)
    if m:
        end = ENDINGS[m.group(1)]; q = q[:m.start()]
    toks = re.findall(r'\[[^\]]+\]|.', q)
    out = ['[aou]*']
    for t in toks:
        if t == '.':
            out.append('[bCdfgjklmnprst]')
        elif t == '*':
            out.append('.*')
        elif t in 'aou' and not need:
            continue
        else:
            out.append(t)
        out.append('[aou]*')
    if end:
        out.append(end)
    out.append('' if end else '')
    return re.compile('^' + ''.join(out) + '$')


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    need = '--need' in sys.argv
    words = load()
    sk = collections.defaultdict(list)
    for w, n in words.items():
        sk[skeleton(w)].append((n, w))
    for q in args:
        r = regex(q, need)
        hits = sorted((h for s, ws in sk.items() if r.match(s) for h in ws), reverse=True)
        print(q, '->', ', '.join(f'{w} {n}' for n, w in hits[:40]) or 'no word')
