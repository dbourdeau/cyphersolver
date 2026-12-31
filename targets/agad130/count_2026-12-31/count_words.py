"""No. 128, page 1, counted with the old decipherment on page 3 (RULE.md). Run: python count_words.py  (writes words.tsv)"""
import csv, pathlib, re, sys, unicodedata
sys.stdout.reconfigure(encoding='utf-8')
H = pathlib.Path(__file__).resolve().parent
T = H.parent


def fold(s):
    """Case, accents, u/v, i/j/y and doubled letters."""
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if c.isalpha())
    s = s.replace('v', 'u').replace('j', 'i').replace('y', 'i')
    return re.sub(r'(.)\1+', r'\1', s)


def dist(a, b):
    """Letters to put in, leave out or change."""
    p = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        q = [i]
        for j, y in enumerate(b, 1):
            q.append(min(p[j] + 1, q[-1] + 1, p[j - 1] + (x != y)))
        p = q
    return p[-1]


def bar(n):
    """Words needed: 95 %, or at most 2 holes under 40 words."""
    need = -(-95 * n // 100)
    return min(need, n - 2) if n < 40 else need


CELLS = """j'ai recu volre lettre et j'ai ette lres cotante de ce que vous m'aprenez Mr de Xosen á rendu a la comipion le comple le plus
exacte de tout ce qu'il á vus et entandu a ßiaTystok sans omelre les plus petites circonstences tout les gens raisonables donent raison
au grand General mais j'ignore encore quel effét son refus a fait sur ses esprit violents qui pretendent qu'on leurs sacrifie jusqu'al'honneur""".split()
SHEET = """J'ai reçu votre lettre et j'ai etté trés contente de ce que vous m'aprenez Mr - Rosen a rendu a la commission le compte le plus
exact de tout ce qu'il a vu et entendu a Bialystok sans omettre les plus petites circonstances touts les gens raisonnables donnent raison
au grand general mais j'ignore encore quel effet son refus a fait sur les esprits violents qui pretendent qu'on leur sacrifie jusqu'a_l'honneur""".split()
HOLES = 'volre lres cotante Xosen comipion comple vus ßiaTystok omelre esprit leurs'.split()   # nr128_reading.md

DOUBTED = ['Xosen']   # Rosen on the sheet: marked as doubtful by the blind copy (blind_copy.txt), so not filled (RULE.md, 2)

# the words above must be exactly the output of the grille, and exactly the sheet
bare = lambda s: ''.join(c for c in s if c.isalpha())
raw = ''.join(l.split(':', 1)[1] for l in (T / 'nr128_decryption.txt').read_text(encoding='utf-8').splitlines() if re.match(r'r\d\d:', l))
assert bare(raw) == bare(''.join(CELLS)), 'cells differ from nr128_decryption.txt'
quote = next(l for l in (T / 'nr128_clear_pages.md').read_text(encoding='utf-8').splitlines() if l.startswith('> '))
assert bare(quote) == bare(''.join(SHEET)), 'sheet differs from nr128_clear_pages.md'
assert len(CELLS) == len(SHEET) == 71

n, key, clear, wide, rows = 71, 0, 0, 0, []
for i, (c, s) in enumerate(zip(CELLS, SHEET), 1):
    d = ''
    if c not in HOLES: st = 'key'; key += 1
    else:
        d = dist(fold(c), fold(s)); ok = d <= 1 and c not in DOUBTED; st = 'clear' if ok else 'hole'; clear += ok; wide += 1
    rows.append((i, c, s, d, st))
with open(H / 'words.tsv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('word\tcells\tsheet\tletters_apart\tstate\n' + ''.join('\t'.join(map(str, r)) + '\n' for r in rows))
print(f'No. 128 p. 1: {n} words; key alone {key} ({key / n:.3f}); with the sheet {key + clear} ({(key + clear) / n:.3f}); bar {bar(n)}; every sheet word {key + wide}')
print('open:', ', '.join(f'{r[1]} / {r[2]} ({r[3]})' for r in rows if r[4] == 'hole'))
