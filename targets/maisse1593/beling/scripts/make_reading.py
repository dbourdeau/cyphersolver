"""The part in cipher of both letters as running text, made from results/two_witness_words.tsv (run two_witness.py first).

  python3 -I scripts/make_reading.py          run from beling/ ; rewrites the second half of reading_f406.md and reading_f410.md
A word the key gives on one of the two leaves stands plain, with the spelling and the accents of the Brienne 13 copy. Where the leaves
have another word than the copy, the leaves are followed. A word that neither leaf gives in full stands as [word], from the copy.
"""
import re
from pathlib import Path
HERE = Path(__file__).resolve().parent.parent
PARA = {'406': ['Le sieur de Gondy est', "L'un des affaires", 'Orez que', 'Vous aurez avecq'],
        '410': ['Et combien', "J'ay receu", 'Et ce qui me faict', "J'ay entendu", 'La Clielle', 'Le sieur de Gondy me', 'Enquoy', 'Vous aurez veu']}
OTHER = {'mesmes': 'mesme', 'leurs': 'leur', 'nouvelle': 'nouvelles'}
CLOSE = {'406': '\n\n*In clear:* Priant Dieu, etc.', '410': ''}


def rows(path):
    return [r.split('\t') for r in path.read_text(encoding='utf-8').splitlines() if r.strip() and not r.startswith('#')]


own = {(r[0], int(r[1])): (int(r[2]), r[4]) for r in rows(HERE / 'twins' / 'own_wording.tsv') + rows(HERE / 'twins' / 'leaf_words.tsv')}
table = rows(HERE / 'results' / 'two_witness_words.tsv')[1:]
for L in ('406', '410'):
    out, notes, skip = [], [], -1
    W = [r for r in table if r[0] == L and not r[1].startswith('r')]
    for r in W:
        n, raw, verdict = int(r[1]), r[2], r[7]
        if n <= skip:
            continue
        end = lambda s: (re.search(r'[,;.:]+$', s) or [''])[0]  # noqa: E731
        if (L, n) in own:
            skip, text = own[(L, n)]
            if text == '-':      # the leaves have no such word
                notes.append(f'{raw} → (not on the leaves)')
                continue
            out.append(text + ('' if ',' in text else end(W[skip][2])))
            notes.append(f'{" ".join(x[2] for x in W[n:skip + 1]).strip(",;")} → {text}')
        elif verdict == 'hole':
            out.append(f'[{raw.rstrip(",;.:")}]' + end(raw) if not raw.endswith("'") else f'[{raw}]')
        elif verdict == 'wording':
            out.append(OTHER[raw])
            notes.append(f'{raw} → {OTHER[raw]}')
        else:
            out.append(raw)
    s = re.sub(r"' ", "'", ' '.join(out))
    s = re.sub(r"'\] ", "']", s).replace('[Led].', '[Led.]')
    for p in PARA[L]:
        assert s.count(p) == 1, (L, p, s.count(p))
        s = s.replace(p, '\n\n' + p)
    run = [r for r in table if r[0] == L and r[1].startswith('r')]  # the ten words inside the clear part
    read, words = (sum(int(r[9].split('/')[i]) for r in W + run) for i in (0, 1))
    assert s.count('[') == words - read, (s.count('['), words - read)
    f = HERE / f'reading_f{L}.md'
    head = f.read_text(encoding='utf-8').split('## In cipher')[0]
    first = 'Le surplus' if L == '406' else "L'experience"
    f.write_text(head + f'## In cipher, from "{first}" to the end: read from the leaves\n\n' + s.replace(' \n', '\n') + CLOSE[L] + '\n\n'
                 f'{words} words on the leaves, {read} read, {words - read} in brackets.' + (' The ten cipher words inside the clear part are counted.' if run else '') + '\n\n'
                 '## Where the leaves have other words than the copy\n\n' + '; '.join(notes) + '.\n', encoding='utf-8')
    print(L, words, read)
