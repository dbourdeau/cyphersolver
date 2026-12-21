# -*- coding: utf-8 -*-
"""Mesure lexicale pré-enregistrée martelli-roma-1496 (19/12/2026). Copie adaptée de trezzo-1464/scripts/lexmeasure.py
(même norm, même coverage DP, MINL 4, FMIN 20). Changements : chemin du clone ; corpus d'italien XVe-XVIe élargi aux cibles
florentines/romaines 1480-1520 de cyphersolver (hors *_en*) ; décodage par signe unique (une clé = signe -> chaîne, '' = nulle)."""
import gzip, hashlib, json, random, re, sys
from pathlib import Path

CS = Path(__file__).resolve().parents[4]
MAXW = 18
MINL = 4
FMIN = 20
PATS = ['visconti1446/texts/*', 'barbavara1447/texts/*', 'birago1448/texts/*', 'cattanei1430/texts/*',
        'florence1429/texts/*', 'malatesta1428/texts/*', 'florence1414/texts/*', 'medici1425/texts/*',
        'medici1521/reading-it.txt', 'medici1521/decryption.txt', 'acciaiuoli1513/192-reading-rows.txt',
        'rucellai1482/reading/*', 'cappelli1494/reading.md', 'medici733/CLEAR-PASSAGES.md']
CALIB_FILE = 'acciaiuoli1513/191-clear.txt'   # jamais dans le lexique : sert à calibrer sur du clair


def norm(s):
    s = s.lower()
    s = s.replace('v', 'u').replace('j', 'i').replace('y', 'i').replace('k', 'c').replace('h', '')
    s = re.sub(r'[^a-z#]', '', s)
    return re.sub(r'([a-z])\1+', r'\1', s)


def text_words(t):
    t = re.sub(r'\{[^}]*\}', ' ', t)
    t = re.sub(r'[\[\]\(\)?]', '', t)
    t = re.sub(r'^\s*(L?\d+:?|#.*)', ' ', t, flags=re.M)
    return [norm(w) for w in re.findall(r"[A-Za-z]+", t)]


def build_lexicon():
    lex = set()
    d = json.load(gzip.open(CS / 'lang/lexicons/it.json.gz'))
    for w, f in d.items():
        if f >= FMIN:
            n = norm(w)
            if MINL <= len(n) <= MAXW:
                lex.add(n)
    for p in PATS:
        for f in sorted((CS / 'targets').glob(p)):
            if '_en' in f.name or f.suffix not in ('.md', '.txt'):
                continue
            for n in text_words(f.read_text(encoding='utf-8', errors='ignore')):
                if MINL <= len(n) <= MAXW:
                    lex.add(n)
    return lex


def lex_sha(lex):
    return hashlib.sha256('\n'.join(sorted(lex)).encode()).hexdigest()


def coverage(s, lex):
    n = len(s)
    best = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        b = best[i + 1]
        if s[i] != '#':
            for L in range(MINL, MAXW + 1):
                j = i + L
                if j > n or '#' in s[i:j]:
                    break
                if s[i:j] in lex:
                    b = max(b, L + best[j])
        best[i] = b
    return best[0] / n if n else 0.0


def cipher_stream(lines):
    """Lignes de transcription -> suite de signes chiffrés (clair {..} et biffés [..] retirés, blancs retirés)."""
    out = []
    for l in lines:
        l = re.sub(r'\{[^}]*\}', ' ', l)
        l = re.sub(r'\[[^\]]*\]', ' ', l)
        l = re.sub(r'^L\d+\s*', '', l)
        out.extend(c for c in l if not c.isspace() and c not in '.,:')
    return out


def decode(tokens, table):
    return ''.join(norm(table[t]) if t in table else '#' for t in tokens)


def witnesses(tokens, table, lex, n=200, seed=19122026):
    rng = random.Random(seed)
    keys = list(table.keys())
    vals = [table[k] for k in keys]
    res = []
    for _ in range(n):
        v = vals[:]
        rng.shuffle(v)
        res.append(coverage(decode(tokens, dict(zip(keys, v))), lex))
    return res


if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'calib':
    lex = build_lexicon()
    print('lexicon', len(lex), lex_sha(lex))
    for f in sys.argv[2:]:
        t = Path(f).read_text(encoding='utf-8', errors='ignore')
        s = ''.join(text_words(t))[:600]
        print(f, len(s), round(coverage(s, lex), 3))
