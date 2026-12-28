"""Decode the two letters of November 1813 (transcription_*.tsv) with the period code sheet
(../beling/key/codebook_M97_13_transcription.csv, column morris_number_after_reversal; 981 = are, ../NOTES.md).
Writes decoded_*.txt and prints the counts. Python standard library only.
Marks: (5) (55) (5555) = drop 1, 2 or 4 letters; (c) and (k) = double the last letter (no effect if it is double already); = is -s; ^ is -d, -ed or -n (left as a mark)."""
import csv, pathlib, re
H = pathlib.Path(__file__).resolve().parent
K = {r['morris_number_after_reversal']: r['reading'] for r in
     csv.DictReader((H.parent / 'beling/key/codebook_M97_13_transcription.csv').open(encoding='utf-8'))}
K['981'] = 'are'
SIGNS = {',', ';', ':', '.', '!', '?', '-', '(', ')'}
# words that the sheet does not give (slip or short form, the same in the coded copies compared): (letter, line, decoded word)
OPEN = {('26nov', 'L9', 'indepartence'): 'independence', ('26nov', 'L14', 'roT'): 'Rota', ('26nov', 'L16', 'buy'): 'but, or &',
        ('26nov', 'L8', 'townS'): 'towards (1075 in the two other coded copies)', ('26nov', 'L21', 'H'): 'Hackley, only H written',
        ('8nov', 'L15', 'secretarmyy'): 'secretary', ('8nov', 'L20', 'uictic'): 'victim', ('8nov', 'L40', 'endous'): 'for',
        ('8nov', 'L39', 'bury'): 'British (877 in both M37 copies)'}
def main():
    for name in ('26nov', '8nov'):
        out, groups, novalue, words, holes = [], 0, 0, 0, []
        for line in (H / f'transcription_{name}.tsv').read_text(encoding='utf-8').splitlines():
            if line.startswith('#') or line.startswith('line\t'): continue
            no, cipher, _clear = line.split('\t'); got = []
            for q in re.findall(r'"[^"]*"|\S+', cipher.replace('{', '').replace('}', '')):
                if q[0] == '"': got.append(q); continue
                word = ''
                for g, m in re.findall(r'(\d+)((?:\([a-z0-9]+\)|[=^:])*)', q):
                    groups += 1; v = K.get(g, '')
                    if not v: novalue += 1; v = f'[{g}]'
                    if v in SIGNS: word += ' ' + v; continue
                    word += v
                    if (d := re.search(r'\((5+)\)', m)): word = word[:-len(d[1])]
                    if ('(c)' in m or '(k)' in m) and word[-1:] != word[-2:-1]: word += word[-1]
                    word += ('s' if '=' in m else '') + ('^' if '^' in m else '')
                got.append(word.strip())
                w = word.split(' ')[0]
                if w and w not in SIGNS:
                    words += 1
                    if (name, no, w) in OPEN or '[' in w: holes.append(f'{no} {w}')
            out.append(f'{no}\t' + ' '.join(got))
        (H / f'decoded_{name}.txt').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
        print(f'{name}: {groups} groups, {novalue} without a value; {words} cipher words, {len(holes)} not given by the sheet: ' + '; '.join(holes))
if __name__ == '__main__': main()
