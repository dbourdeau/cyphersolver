"""Compare the blind transcription with transcription.tsv, line by line.

The two lists name signs differently, so both are first mapped to one common name per shape (MINE, THEIRS).
Merged on both sides because only one of the lists tells the shapes apart: long-c and round-c with a cross
(Cplus, Eplus), the short c and the epsilon (E, BigE), h with and without a bar, one- and two-stroke tails.
Clear text (=word, {word}) and struck signs ([..]) are left out; cover words (@word) stay in. Output: compare.tsv.
"""
import csv, difflib, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
MINE = {'cb': 'Cbar', 'c+': 'C+', 'c-': 'C', 'c': 'E', 'E3': 'E', 'cc': 'CC', 'cc=': 'EE', 'ff': 'FF', 'f': 'F',
        'LL': 'LL', 'LLx': 'LLx', 'r': 'R', 'R': 'R', 'R+': 'R+', 'R#': 'R#', 'Rb': 'Rbar', 'rb': 'Rbar', 'h': 'H',
        'hb': 'H', 'tz': 'K', 't': 'K', 'k': 'K', 'q+': 'I', "n'": 'I', 'j': 'N', 'd': 'D', 'd/': 'D', 'd#': 'T',
        'd=': 'T', 'e~': 'Emark', 'p~': 'Y', 'y': 'Y', 'y+': 'Y', 'SS': 'SS', 'S': 'TallS', 'T': 'TallSbar', 'm': 'M',
        'm+': 'M+', 'mb': 'Mbar', 'nb': 'nbar', 'pb': 'Pbar', 'g': 'Gq', 'gb': 'Gqbar', 'H=': 'G', 'a+': 'A', 'A': 'A',
        'o-': 'O', 'o+': 'O', 'v': 'Lam', 'x': 'X', 's': 'S', 'tb': 'B', '::': 'REP', ':.': 'REP', 'tt=': 'tt='}
THEIRS = {'Cplus': 'C+', 'Eplus': 'C+', 'BigE': 'E', 'Iplus': 'I', 'Rplus': 'R+', 'Rhash': 'R#', 'Mplus': 'M+', 'Oplus': 'O',
          'Rlongbar': 'Rbar', 'Rtail': 'Y', 'Gqplus': 'Gq', 'Rdot': 'Emark', 'hash': '#'}
LINES = dict([(f'A{i}', f'B{i + 1:02d}') for i in range(1, 11)] + [(f'B{i}', f'M{i:02d}') for i in range(1, 12)])


def mine():
    out = {}
    for row in (HERE / 'blind_transcription.txt').read_text(encoding='utf-8').splitlines():
        if row.startswith('#'):
            continue
        name, text = row.split('\t')
        if name == 'B12':  # clear text and the number 20, which the main file keeps at the end of M11
            name, text = 'B11', out.pop('B11') + ' ' + text
        out[name] = text
    done = {}
    for name, text in out.items():
        text = re.sub(r'\[[^]]*\]', ' ', text)
        text = re.sub(r'\{([^}]*)\}', lambda m: ' @ ' if name + m[1] in COVER else ' ', text)
        sig = []
        for t in text.replace('|', ' ').split():
            if t in '.,':
                if sig and t == ',' and sig[-1] in ('R', 'Gq', 'TallS', 'Emark'):
                    sig[-1] += ','
                continue
            t = t.rstrip('?')
            sig.append(MINE.get(t, t))
        done[LINES[name]] = [s for s in sig if s]
    return done


# clear-script words of the blind file that the main file writes as cover words (@)
COVER = {'A1fagnea', 'A2delabe', 'A4lescabelle', 'A5gaza', 'A6ocare', 'A7fasara de la poiste il y en ha qui disent',
         'A8papila', 'A8jamaru', 'A9lescabelle il attend de ce coste la anauu', 'A10fagara', 'B1letama', 'B1moyau',
         'B2pabila', 'B4minadu', 'B4etamu', 'B11etama'}
TWICE = {'B10': 1}  # B10 has two cover words inside one stretch of clear script


def theirs():
    out = {}
    with (HERE.parent / 'main_20261211' / 'transcription.tsv').open(encoding='utf-8') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            sig = []
            for g in r['groups'].split('|'):
                g = g.strip()
                if g.startswith('='):
                    continue
                for t in g.split():
                    t = t.lstrip('?')
                    if t.startswith('@'):
                        sig.append('@')
                        continue
                    t = {'Rcomma': 'R,', 'Gqcomma': 'Gq,', 'TallScomma': 'TallS,'}.get(t, THEIRS.get(t, t))
                    m = re.fullmatch(r'(\d+)(E|bar)', t)
                    if m and m[2] == 'E':
                        sig += [m[1], 'E']
                    elif m:
                        sig.append(m[1] + 'b')
                    else:
                        sig.append(t)
            out[r['line']] = sig
    return out


def main():
    a, b = mine(), theirs()
    rows, same, na, nb = [], 0, 0, 0
    for line in b:
        x, y = list(a[line]), b[line]
        if line in TWICE:
            i = x.index('@')
            x.insert(i, '@')
        na, nb = na + len(x), nb + len(y)
        for op, i, j, k, l in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes():
            if op == 'equal':
                same += j - i
            else:
                rows.append([line, ' '.join(x[max(0, i - 2):i]), ' '.join(x[i:j]) or '-', ' '.join(y[k:l]) or '-'])
    with (HERE / 'compare.tsv').open('w', encoding='utf-8', newline='\n') as f:
        f.write('line\tafter\tblind\tmain_file\n')
        f.writelines('\t'.join(r) + '\n' for r in rows)
    print(f'blind {na} signs, main file {nb} signs, {same} equal after mapping '
          f'({same / max(na, nb):.1%} of the longer), {len(rows)} places differ')


if __name__ == '__main__':
    main()
