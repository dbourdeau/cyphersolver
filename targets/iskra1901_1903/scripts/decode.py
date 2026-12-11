"""Decode the Iskra coordinate ciphers with the Martov 'Gimn' key (key/gimn_zarya_1901.txt).

python3 scripts/decode.py        (run from targets/iskra1901_1903)

Table = key lines (pre-1918 spelling, hard signs counted), row.letter, 1-based.
  printed   : refrain on two lines, as printed in Zarya (the key file as is)
  one-line  : refrain joined into one line (Sinelnikov's account of Lepeshinskii's manuscript key)
Lepeshinskii counts rows from the poem's 2nd line; Dimka (doc. 277) from the 1st.
"""
import re, pathlib
HERE = pathlib.Path(__file__).resolve().parent.parent

def key_lines():
    return [l for l in (HERE / 'key/gimn_zarya_1901.txt').read_text(encoding='utf-8').splitlines()
            if l.strip() and not l.startswith('#')]

def table(lines, start):
    return [[c for c in l.lower() if c.isalpha()] for l in lines][start - 1:]

def one_line(lines):
    out, i = [], 0
    while i < len(lines):
        if lines[i].startswith(('Тише', 'Шествуй')) and i + 1 < len(lines):
            out.append(lines[i] + ' ' + lines[i + 1]); i += 2
        else:
            out.append(lines[i]); i += 1
    return out

def tokens(name):
    return [t for l in (HERE / 'transcription' / name).read_text(encoding='utf-8').splitlines()
            if l.strip() and not l.startswith('#') for t in l.split()]

def dec(toks, tab):
    s = []
    for t in toks:
        m = re.fullmatch(r'(\d+)[./](\d+)', t)
        if not m: s.append(f'[{t}]'); continue
        r, c = int(m.group(1)), int(m.group(2))
        s.append(tab[r - 1][c - 1] if 1 <= r <= len(tab) and 1 <= c <= len(tab[r - 1]) else '·')
    return ''.join(s)

if __name__ == '__main__':
    L = key_lines()
    printed2, oneline2, printed1 = table(L, 2), table(one_line(L), 2), table(L, 1)
    print('doc. 449, words read by Krupskaya (one-line table | printed table):')
    for l in (HERE / 'transcription/449_krupskaya_glossed_tokens.txt').read_text(encoding='utf-8').splitlines():
        if l.startswith('#') or not l.strip(): continue
        w, g = l.split('\t')
        print(f'  {w:26s} {dec(g.split(), oneline2):12s} | {dec(g.split(), printed2)}')
    t277 = tokens('277_control_tokens.txt')
    print('control doc. 277 (printed table from line 1):', dec(t277, printed1))
    # Period reading of doc. 277 (edition footnote ****): Krupskaya's, except the surname,
    # deciphered by the 1969 compilers. Modern spelling, so і -> и and ѣ -> е before comparing.
    ref277 = 'киевбольшаяжитомирская' + 'софьениколаевнеа' + 'анасьевой'
    enc277 = [t for t in t277 if re.fullmatch(r'\d+[./]\d+', t)]
    for name, tab in (('printed table', printed1), ('one-line table', table(one_line(L), 1))):
        got = dec(enc277, tab).replace('і', 'и').replace('ѣ', 'е')
        diffs = [f'{enc277[i]} {got[i]} for {ref277[i]}' for i in range(len(ref277)) if got[i] != ref277[i]]
        print(f'  doc. 277 vs period reading, {name}: {len(ref277) - len(diffs)}/{len(ref277)} letters agree;',
              'differences:', '; '.join(diffs))
    t449 = tokens('449_final_tokens.txt')
    print('doc. 449 final block, one-line table:', dec(t449, oneline2))
    print('doc. 449 final block, printed table :', dec(t449, printed2))
