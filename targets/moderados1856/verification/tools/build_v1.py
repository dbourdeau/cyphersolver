#!/usr/bin/env python3
"""build_v1.py — construit MÉCANIQUEMENT, à partir des transcriptions aveugles gelées
(gel/MANIFEST-TRANSCRIPTIONS-v1.sha256), les fichiers de la mesure v1 :
  key_v1.tsv      clé : B<code> = lettre majoritaire des gloses (Baracaldo) ; R<code> = feuille Remisa 047
  holdout_v1.txt  passages NON glosés (statut N, >= 2 nombres) des trois correspondances, préfixés B / R
  lexicon_v1.txt  lexique espagnol indépendant (cyphersolver lang/lexicons/es.json.gz, commit ea8775f5dc)
                  + noms propres pris aux SEULES gloses-mots d'entraînement + liste fixe de contemporains
Usage : python3 -I build_v1.py <dossier moderados-1856-1859> <es.json.gz>
"""
import collections, gzip, json, os, re, sys, unicodedata

ROOT, LEX = sys.argv[1], sys.argv[2]
OUT = os.path.join(ROOT, 'verification')
EXCLU_IMAGES = {'d1353704_013', 'd1353704_017', 'd1353704_022'}   # vues et en partie lues par l'agent avant le gel


def norm(s):
    s = unicodedata.normalize('NFD', s.lower())
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z]', '', s)


def rows(path):
    with open(path, encoding='utf-8') as f:
        head = f.readline().rstrip('\n').split('\t')
        for line in f:
            c = line.rstrip('\n').split('\t')
            c += [''] * (len(head) - len(c))
            yield dict(zip(head, c))


def codes_of(chiffre):
    """Liste de mots, chaque mot = liste de codes ('?' si douteux ou illisible)."""
    words = []
    for w in chiffre.replace(',', ' ').replace('/', ' ').split():
        toks = [t for t in w.split('.') if t != '']
        words.append([t if re.fullmatch(r'\d+', t) else '?' for t in toks])
    return [w for w in words if w]


# ---------- 1. Clé Baracaldo, depuis les gloses G et P ----------
votes = collections.defaultdict(collections.Counter)
first = {}
gloss_words = set()
order = 0
for fn in ('TRANSCRIPTION-1856.tsv', 'TRANSCRIPTION-1857-1858.tsv'):
    for r in rows(os.path.join(ROOT, 'baracaldo', fn)):
        if r['statut'] not in ('G', 'P'):
            continue
        flat = [c for w in codes_of(r['chiffre']) for c in w]
        g = r['glose'].strip()
        if len(flat) <= 1:
            # nom de code isolé : seulement pour le lexique de noms
            for w in re.findall(r'[A-Za-zÁÉÍÓÚÑáéíóúñ]+', g):
                if len(norm(w)) >= 4:
                    gloss_words.add(norm(w))
            continue
        if '|' in g:
            cells = [c.strip() for c in g.split('|')]
        else:
            letters = norm(g)
            cells = list(letters)
        if len(cells) != len(flat):
            continue
        word = ''
        for code, cell in zip(flat, cells):
            v = norm(cell)
            if code == '?' or not v or cell.strip() in ('_', '?') or len(v) > 2:
                continue
            votes[code][v] += 1
            first.setdefault((code, v), order)
            order += 1
            word += v
        if len(word) >= 4:
            gloss_words.add(word)

key = {}
for code, cnt in votes.items():
    best = max(cnt.items(), key=lambda kv: (kv[1], -first[(code, kv[0])]))
    key['B' + code] = best[0]

# ---------- 2. Clé Remisa (feuille 047, transcription gelée) ----------
for line in open(os.path.join(ROOT, 'gel', 'TRANSCRIPTION-CLE-REMISA-v1.txt'), encoding='utf-8'):
    if line.startswith('#') or '\t' not in line:
        continue
    letter, num = line.rstrip('\n').split('\t')
    key['R' + num.strip()] = norm(letter)

# ---------- 3. Passages tenus à l'écart (N, >= 2 nombres) ----------
H = []
nb = {'B': 0, 'R': 0}


def add(prefix, words):
    toks = []
    for w in words:
        toks += [('?' if c == '?' else prefix + c) for c in w] + ['|']
    if sum(1 for t in toks if t != '|') >= 2:
        H.extend(toks)
        nb[prefix] += sum(1 for t in toks if t != '|')


for fn in ('TRANSCRIPTION-1856.tsv', 'TRANSCRIPTION-1857-1858.tsv'):
    for r in rows(os.path.join(ROOT, 'baracaldo', fn)):
        if r['statut'] == 'N' and r['image'] not in EXCLU_IMAGES:
            add('B', codes_of(r['chiffre']))

for sub in ('carriquiri', 'remisa'):
    for r in rows(os.path.join(ROOT, sub, 'TRANSCRIPTION.tsv')):
        if r['statut'] != 'N':
            continue
        words = []
        for w in re.split(r'[\s/]+', r['chiffre'].replace(',', ' ').replace('.', ' ')):
            if not w:
                continue
            if re.fullmatch(r'\d+', w):
                if len(w) == 2:
                    words.append([w])
                elif len(w) % 2 == 0:          # chiffres liés (Remisa) : découpe en paires
                    words.append([w[i:i + 2] for i in range(0, len(w), 2)])
                else:
                    words.append(['?'])
            else:
                words.append(['?'])            # 26|28, ?, chiffres mêlés de signes
        # Carriquiri : les nombres d'un mot sont séparés par des virgules ; on garde un seul mot par passage
        flat = [c for w in words for c in w]
        add('R', [flat])

# ---------- 4. Lexique ----------
lex = set(k for k in json.load(gzip.open(LEX)) if len(norm(k)) >= 4)
CONTEMPORAINS = ('narvaez odonnell espartero riansares cristina isabel francisco montpensier serrano prim dulce '
                 'nocedal pidal bravo murillo sartorius armero lersundi isturiz moyano mon olano mazarredo '
                 'claret patrocinio fulgencio infanta reina principe duque marques conde ministro gobierno '
                 'progresistas moderados absolutistas union liberal vicalvaro malmaison paris madrid').split()
lex |= set(norm(w) for w in CONTEMPORAINS if len(norm(w)) >= 4)
lex |= gloss_words

with open(os.path.join(OUT, 'key_v1.tsv'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('# clé v1 : B = gloses Baracaldo (majorité), R = feuille Remisa 047\n')
    for k in sorted(key, key=lambda x: (x[0], int(x[1:]))):
        f.write(f'{k}\t{key[k]}\n')
with open(os.path.join(OUT, 'holdout_v1.txt'), 'w', encoding='utf-8', newline='\n') as f:
    f.write(' '.join(H) + '\n')
with open(os.path.join(OUT, 'lexicon_v1.txt'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(sorted(lex)) + '\n')
print('clé B', sum(1 for k in key if k[0] == 'B'), 'codes ; clé R', sum(1 for k in key if k[0] == 'R'))
print('H : B', nb['B'], 'groupes ; R', nb['R'], 'groupes ; lexique', len(lex), '; mots de gloses', len(gloss_words))
