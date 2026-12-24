"""Check the files of this folder against each other (Python standard library, no network).

    python3 verify_restes.py            check everything; exit 1 on a mismatch
    python3 verify_restes.py --write    write decryption.txt again from the frozen word table

It checks: the SHA-256 of the frozen files; the word table against the transcription; every value against
key_attested.tsv; the letter words against letter_pairs.tsv; the counts of the table in NOTES.md; the sense test.
It checks consistency, not whether a value or a sentence is right.
"""
import csv, hashlib, json, re, sys
from pathlib import Path

H = Path(__file__).resolve().parent
F = H / 'frozen'
EXPECT = {  # sure before, sure, probable, open, words
    'f280': (26, 44, 5, 8, 57), 'f410': (10, 12, 2, 0, 14), 'f443': (55, 75, 11, 0, 86), 'f457': (15, 15, 2, 0, 17),
    'f477': (48, 56, 2, 1, 59), 'f521': (7, 7, 5, 2, 14), 'f539': (24, 34, 5, 0, 39), 'total': (185, 243, 32, 11, 286)}
bad = []


def ok(cond, what):
    print(('ok    ' if cond else 'FAIL  ') + what)
    if not cond: bad.append(what)


def rows(p):
    lines = [l for l in p.read_text(encoding='utf-8').splitlines() if l.strip() and not l.startswith('#')]
    return list(csv.DictReader(lines, delimiter='\t'))


def page_line(g):
    """Athens order: page = figures 4, 5, 1; line = figures 2, 3. A four-figure group has lost its leading 0."""
    return f'{g[3:5]}{g[0]}-{g[1:3]}' if len(g) == 5 else f'0{g[3]}{g[0]}-{g[1:3]}'


for line in (F / 'SHA256SUMS').read_text().splitlines():
    h, n = line.split(None, 1)
    ok(hashlib.sha256((F / n).read_bytes()).hexdigest() == h, f'SHA-256 {n}')

R = rows(F / 'ETATS-FINAUX.tsv')
M = {m['id']: m['jetons'].split() for m in rows(F / 'TRANSCRIPTION.tsv')}
K = {r['codegroup']: r for r in rows(H / 'key_attested.tsv')}
pairs = {}
for r in rows(H / 'letter_pairs.tsv'):
    a, b = r['pair'].split('<->')
    pairs[a], pairs[b] = b, a

by = {}
for r in R: by.setdefault(r['feuillet'], []).append(r)
ok({f: [r['groupe'] for r in v] for f, v in by.items()} == M, 'word table = transcription, group by group')

codes = [r for r in R if r['etat_final'] != 'clair' and not r['groupe'].startswith('qe')]
strip = lambda v: re.sub(r'[{}]|\[\?\]', '', v)
ok(all(strip(r['valeur']) in K[r['groupe']]['value'].split(' ; ') for r in codes), 'every value stands in key_attested.tsv')
ok({r['groupe'] for r in codes} == set(K), f'key_attested.tsv holds the {len(K)} groups of the texts and no other')
ok(all(K[g]['athens_page_line'] == page_line(g) for g in K), 'page and line follow from the figures')
ok(all(int(K[g]['count']) == sum(r['groupe'] == g for r in codes) for g in K), 'counts in key_attested.tsv')
letters = [r for r in R if r['groupe'].startswith('qe')]
ok(all(''.join(pairs[c] for c in r['groupe'][2:]) == strip(r['valeur']).lower() for r in letters), f'{len(letters)} letter words')

count = {}
for r in R:
    if r['etat_final'] == 'clair': continue
    for f in (r['feuillet'], 'total'):
        c = count.setdefault(f, [0] * 5)
        c[0] += r['etat_v1'] == 'sur'
        c[1 + ['sur', 'probable', 'irresolu'].index(r['etat_final'])] += 1
        c[4] += 1
for f, e in EXPECT.items():
    ok(tuple(count[f]) == e, f'{f}: {e[1]}/{e[4]} sure ({100 * e[1] / e[4]:.1f}%), {e[2]} probable, {e[3]} open')

key = {str(n): k for n, f, k, a, b in json.loads((F / 'C4-CORRIGE.json').read_text(encoding='utf-8'))}
ans = dict(l.split()[:2] for l in (F / 'C4-REPONSES.txt').read_text().splitlines() if l.strip())
hits = sum(ans.get(n) == k for n, k in key.items())
ok((hits, len(key)) == (51, 60), f'sense test {hits}/{len(key)}')


def decryption():
    out = ['# Word for word, from frozen/ETATS-FINAUX.tsv. State of 24 December 2026, 14:04 UTC; later corrections are in NOTES.md.',
           '# plain = sure; {..} = probable; <group: guess?> = open; "..." = in clear on the sheet (33995 in f539 is an error, see NOTES.md)']
    for f, v in by.items():
        words = []
        for r in v:
            x = strip(r['valeur'])
            words.append({'sur': x, 'probable': '{' + x + '}', 'clair': f'"{x}"',
                          'irresolu': f"<{r['groupe']}>" if x == '?' else f"<{r['groupe']}: {x}>"}[r['etat_final']])
        out += ['', f'## {f}', '', ' | '.join(words)]
    return '\n'.join(out) + '\n'


if '--write' in sys.argv: (H / 'decryption.txt').write_text(decryption(), encoding='utf-8')
ok((H / 'decryption.txt').read_text(encoding='utf-8') == decryption(), 'decryption.txt = word table')
print('VERIFY_OK' if not bad else f'{len(bad)} problem(s)')
sys.exit(bool(bad))
