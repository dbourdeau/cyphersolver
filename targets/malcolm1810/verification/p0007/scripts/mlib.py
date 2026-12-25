"""mlib : lecture des transcriptions Malcolm 1810, normalisation, modèle de langue 5-grammes, décodage.
Aucun accès réseau, aucune écriture hors des chemins donnés par les scripts appelants."""
import re, json, math, collections, hashlib, random, os

ROOT = '/Users/bdudout/Documents/cypher/dechiffrements-europe/malcolm-1810-ior-ps-9-67-88'
LEC = ROOT + '/lecture'
MES = ROOT + '/mesure'   # corpus-en (figé, lecture seule)
REP = ROOT + '/replication-P0007'   # sorties de la réplication
KEY0_PATH = '/Users/bdudout/Documents/cypher/_shared/cyphersolver/targets/morier1808/key.json'


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def page_file(page, reader):
    n = int(page[1:])
    h = 'H1' if n <= 3 else 'H2'
    return '%s/%s/lecteur%s/%s.txt' % (LEC, h, reader, page)


PAGES = ['P%04d' % i for i in range(1, 13)]
LEARN = ['P0002', 'P0003', 'P0004', 'P0005', 'P0006', 'P0008', 'P0009', 'P0010', 'P0011']
HELD = 'P0007'

NOMEN = {8674, 4087}


# ---------------------------------------------------------------- parsing
def _clean_cipher(s):
    """Nettoie le contenu d'un passage chiffré : 1re lecture des {a|b}, ratures retirées, insertions en place."""
    def ins(m):
        # insertion : collée à un chiffre précédent = correction de ce nombre ; sinon nombre(s) à part
        before = m.string[:m.start()].rstrip()
        # (la rature précédente a été retirée avant : on regarde le caractère réel avant)
        after = m.string[m.end():m.end() + 1]
        body = m.group(1)
        if m.string[m.start() - 1:m.start()].isdigit():
            return body
        return body + (',' if after.isdigit() else '')
    s = re.sub(r'<rature[^>]*>', '', s) if False else s
    s = re.sub(r'(?<=\d)<rature[^>]*>(?=\[interl)', '', s)   # 7<rature:4>[interl:3] -> 7[interl:3]
    s = re.sub(r'<rature[^>]*>', '', s)
    s = re.sub(r'<renvoi[^>]*>', '', s)
    s = re.sub(r'<(?:en exposant|ajout)[^:>]*:([^>]*)>', ins, s)
    s = re.sub(r'\[(?:interl|surélevé)[^:\]]*:((?:[^\[\]]|\{[^}]*\})*)\]', ins, s)
    s = re.sub(r'\[(?:barre|signe)[^\]]*\]', '', s)
    s = re.sub(r'\s*\([^)]*\)', '', s)
    s = re.sub(r'\{([^{}|]*)\|[^{}]*\}', lambda m: m.group(1), s)
    s = s.replace('?', '')
    s = re.sub(r'\s+', '', s)
    return s


def _tokens(s):
    out = []
    for t in re.findall(r'\d+|[.,]', s):
        out.append(('s', t) if t in '.,' else ('n', int(t)))
    return out


def read_lines(page, reader):
    lines = []
    for ln in open(page_file(page, reader), encoding='utf8'):
        m = re.match(r'(L\d+):\s?(.*)$', ln.rstrip('\n'))
        if m:
            lines.append((m.group(1), m.group(2)))
    return lines


def parse_page(page, reader):
    """Liste ordonnée d'items : ('clear', mot) ou ('word', [nombres], ligne).
    Mots chiffrés délimités par les points ; une virgule joint ; un mot en clair interrompt le mot chiffré ;
    un mot chiffré sans point final en fin de ligne se poursuit sur la ligne chiffrée suivante."""
    items = []
    cur = []
    curline = None

    def flush():
        nonlocal cur, curline
        if cur:
            items.append(('word', cur, curline))
        cur, curline = [], None

    for lid, txt in read_lines(page, reader):
        parts = re.split(r'(⟦.*?⟧)', txt)
        if not any(p.startswith('⟦') for p in parts):
            flush()
            for w in re.findall(r"[A-Za-z][A-Za-z'’\-]*", re.sub(r'<[^>]*>|\[[^\]]*\]', '', txt)):
                items.append(('clear', w))
            continue
        for p in parts:
            if p.startswith('⟦'):
                for kind, v in _tokens(_clean_cipher(p[1:-1])):
                    if kind == 'n':
                        cur.append(v)
                        curline = curline or lid
                    elif v == '.':
                        flush()
            else:
                clr = re.sub(r'<[^>]*>|\[[^\]]*\]|[+]', ' ', p)
                ws = re.findall(r"[A-Za-z][A-Za-z'’\-]*", clr)
                if ws:
                    flush()
                    for w in ws:
                        items.append(('clear', w))
    flush()
    return items


def cipher_words(page, reader):
    return [(it[1], it[2]) for it in parse_page(page, reader) if it[0] == 'word']


# ---------------------------------------------------------------- clé
def load_key0():
    d = json.load(open(KEY0_PATH))['map']
    return {int(k): v for k, v in d.items()}


def decode_word(figs, key):
    """(texte, complet?) ; nomenclateur -> (None, True) ; figure inconnue -> '?' ; null ('') permis."""
    if len(figs) == 1 and figs[0] in NOMEN:
        return None, True
    if figs in ([86, 74], [40, 87]):
        return None, True
    out = []
    ok = True
    for f in figs:
        if f in NOMEN:
            return None, True
        v = key.get(f)
        if v is None:
            out.append('?')
            ok = False
        else:
            out.append(v)
    return ''.join(out), ok


# ---------------------------------------------------------------- texte anglais
def norm_en(text):
    t = text.lower().replace('v', 'u').replace('j', 'i')
    t = re.sub(r'[^a-z]+', ' ', t)
    return re.sub(r' +', ' ', t).strip()


def strip_pg(raw):
    a = raw.find('*** START OF')
    b = raw.find('*** END OF')
    a = raw.find('\n', a) + 1 if a >= 0 else 0
    if b < 0:
        b = len(raw)
    return raw[a:b]


class LM:
    """5-grammes de caractères (a-z + espace), interpolation Witten-Bell."""

    def __init__(self, text, order=5):
        self.n = order
        self.cnt = [collections.defaultdict(collections.Counter) for _ in range(order)]
        t = ' ' * (order - 1) + text
        for i in range(order - 1, len(t)):
            for k in range(order):
                self.cnt[k][t[i - k:i]][t[i]] += 1
        self.tot = [{c: sum(v.values()) for c, v in d.items()} for d in self.cnt]
        self.typ = [{c: len(v) for c, v in d.items()} for d in self.cnt]
        self.V = 27
        self.cache = {}

    def p(self, ctx, ch):
        key = (ctx, ch)
        r = self.cache.get(key)
        if r is not None:
            return r
        pr = 1.0 / self.V
        for k in range(0, self.n):
            c = ctx[len(ctx) - k:] if k else ''
            tot = self.tot[k].get(c)
            if not tot:
                break
            typ = self.typ[k][c]
            lam = tot / (tot + typ)
            pr = lam * self.cnt[k][c].get(ch, 0) / tot + (1 - lam) * pr
        r = math.log(pr)
        self.cache[key] = r
        return r

    def score(self, s):
        t = ' ' * (self.n - 1) + s
        tot = 0.0
        for i in range(self.n - 1, len(t)):
            tot += self.p(t[i - self.n + 1:i], t[i])
        return tot

    def per_char(self, s):
        return self.score(s) / max(1, len(s))


def corpus_paths():
    return ['%s/corpus-en/pg52189/pg52189.txt' % MES, '%s/corpus-en/pg51819/pg51819.txt' % MES]


def build_corpus_text():
    texts = []
    for p in corpus_paths():
        texts.append(norm_en(strip_pg(open(p, encoding='utf8', errors='replace').read())))
    return ' '.join(texts)


# ---------------------------------------------------------------- mesure
def load_dict(path=None):
    path = path or REP + '/sorties/dictionnaire_propre.txt'
    return set(l.strip() for l in open(path, encoding='utf8') if l.strip())


def norm_word(w):
    return w.lower().replace('v', 'u').replace('j', 'i')


def score_words(words, key, D, numeral=(24,)):
    """words : liste de listes de nombres. Retourne (hits, total, liste des (word, texte, hit)).
    total = mots décodés (hors nomenclateurs, hors mots contenant un numéral) d'au moins 3 lettres (symboles '?' comptés)."""
    hits = tot = 0
    det = []
    for w in words:
        if any(f in numeral for f in w):
            continue
        t, ok = decode_word(w, key)
        if t is None:
            continue
        if len(t) < 3:
            continue
        tot += 1
        h = ok and t in D
        hits += 1 if h else 0
        det.append((w, t, h))
    return hits, tot, det


def figs_of(words):
    return [f for w in words for f in w]


def shuffled_chain(words, rng):
    """permute les nombres en conservant le squelette (longueurs de mots)."""
    flat = figs_of(words)
    rng.shuffle(flat)
    out = []
    i = 0
    for w in words:
        out.append(flat[i:i + len(w)])
        i += len(w)
    return out


def permuted_key(key, rng):
    letters = sorted(set(v for v in key.values() if v))
    perm = letters[:]
    rng.shuffle(perm)
    m = dict(zip(letters, perm))
    return {f: (m[v] if v else v) for f, v in key.items()}
