"""Write the decryption files of targets/nucci1549 (NOT FROZEN; made after both held-out tests).

Each cipher page is decoded line by line with the round-3 frozen table (nucci_round3/table_r3_frozen.json) by
nucci_round3/scripts/r3_decode.py, unchanged. Output: decryption/<page>.txt, one line per figure line:
plain letters straight from the table, [che] [per] [vs] word signs, ? for a symbol not in the table
(unknown dot-above signs, unsettled figures). No word division is added and nothing is supplied.
Also writes ciphertext/<page>.txt (the symbols) and validation.tsv (token TAB value) for docs/_validate.py.

Run from anywhere: python3 targets/nucci1549/scripts/make_texts.py
Packaging agent (Claude Opus 5.5), 28 Nov 2026."""
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TARGET = HERE.parent
sys.path.insert(0, str(TARGET / 'nucci_round3' / 'scripts'))
import r3_decode as D  # noqa: E402

# Addendum of 1 Dec 2026 (decision by Daniel Bourdeau): pairs added on top of the frozen round-3 table, which
# stays unchanged. table_addendum_2026-12-01.json holds 4^ 0 = non (supported 2 of 2 on a held-out portion, #1070).
import json as _json  # noqa: E402
ADDENDUM = TARGET / 'table_addendum_2026-12-01.json'
_frozen_load = D.load


def _load_with_addendum(fn=None):
    table, rules = _frozen_load(fn)
    table, rules = dict(table), dict(rules)
    if ADDENDUM.exists():
        add = _json.load(open(ADDENDUM, encoding='utf-8'))
        table.update(add.get('table', {}))
        rules.update(add.get('pair_rules', {}))
    return table, rules


D.load = _load_with_addendum
D.EXP.setdefault('NON', 'non')

PAGES = [
    ('S_394A_1150r', 'ASF MdP 394 A c. 1150r (to Pagni, Venice, 23 Oct 1549); decipherment of the time on c. 1151r; build page of both tables'),
    ('S_394A_1152r', 'ASF MdP 394 A c. 1152r (to Pagni, Venice, 23 Oct 1549); decipherment of the time on c. 1153r; build page of both tables'),
    ('S_395_130r_full', 'ASF MdP 395 c. 130r (to Cosimo I, 8 Dec 1549), 30 figure lines; decipherment of the time on c. 131r; lines 1-10 held out in round 2, all 30 lines build material in round 3'),
    ('S_395_130v', 'ASF MdP 395 c. 130v, 11 figure lines; decipherment of the time on c. 131r; held out in round 3'),
    ('S_413_625v', 'ASF MdP 413 c. 625v (9 Feb 1552, Florentine style = 1553), 8 figure lines, bare: no decipherment filed'),
]


def main():
    table, rules = D.load()
    out_dir = TARGET / 'decryption'
    out_dir.mkdir(exist_ok=True)
    for page, label in PAGES:
        rows = ['# ' + label,
                '# Decoded with nucci_round3/table_r3_frozen.json (round 3, frozen 21:24:44 UTC 28 Nov 2026) plus table_addendum_2026-12-01.json (4^ 0 = non) by make_texts.py.',
                '# Plain letters from the table; [che] [per] [non] [vs] word signs (vs = the title V.S. / S. Ex. / V. Ecc.a); ? = symbol not in the table.',
                '# Not checked by a person.']
        for ln, toks in D.line_tokens(page):
            u = D.units(toks, table, rules)
            rows.append(ln + ' ' + ''.join('[' + x.lower() + ']' if len(x) > 1 else x for x in u))
        name = page[2:] + '.txt'
        with open(out_dir / name, 'w', encoding='utf-8', newline='\n') as f:
            f.write('\n'.join(rows) + '\n')
        print('wrote', (out_dir / name).relative_to(TARGET).as_posix())


def write_validation():
    """validation.tsv for docs/_validate.py: every token of the five pages with its round-3 table value
    ('?' for a symbol not in the table; the pair 4^ 5 = per is written on its first token, the 5 as a null '-')."""
    table, rules = D.load()
    exp = {'CHE': 'che', 'PER': 'per', 'VS': 'vs', 'SEX': 'vs', 'NON': 'non'}
    rows = ['# model: it-cinquecento',
            '# source: round-3 frozen table (nucci_round3/table_r3_frozen.json) applied to the settled transcriptions of the five pages',
            '# note: made by scripts/make_texts.py after both held-out tests; 394 A cc. 1150r, 1152r and 395 c. 130r are build pages']
    for page, _ in PAGES:
        for ln, toks in D.line_tokens(page):
            k = 0
            while k < len(toks):
                if k + 1 < len(toks) and f'{toks[k]} {toks[k + 1]}' in rules:
                    rows.append(f'{toks[k]}\t{exp[rules[toks[k] + " " + toks[k + 1]]]}')
                    rows.append(f'{toks[k + 1]}\t-')
                    k += 2
                    continue
                v = table.get(toks[k], '?')
                rows.append(f'{toks[k]}\t{exp.get(v, v)}')
                k += 1
    with open(TARGET / 'validation.tsv', 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(rows) + '\n')
    print('wrote validation.tsv')


def write_ciphertext():
    """ciphertext/<page>.txt: the settled transcription cut into symbols by the frozen tokenising rule
    (a figure 1, 3 or 8 opens a two-figure symbol; other figures stand alone; ^ = dot above; ? = unsettled),
    one figure line per row, symbols separated by spaces. For counting (docs/_check_profile.py --measure --drop-first)."""
    out_dir = TARGET / 'ciphertext'
    out_dir.mkdir(exist_ok=True)
    for page, label in PAGES:
        rows = ['# ' + label, '# symbols of the settled transcription, cut by the frozen rule (scripts/make_texts.py); source: the S_ file of the same page']
        for ln, toks in D.line_tokens(page):
            if toks:
                rows.append(ln + ' ' + ' '.join(toks))
        with open(out_dir / (page[2:] + '.txt'), 'w', encoding='utf-8', newline='\n') as f:
            f.write('\n'.join(rows) + '\n')
    print('wrote ciphertext/')


if __name__ == '__main__':
    main()
    write_ciphertext()
    write_validation()
