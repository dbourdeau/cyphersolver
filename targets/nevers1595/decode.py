#!/usr/bin/env python3
"""Apply key.tsv to ct.txt. Output decryption.txt is the unedited key output; [x] is a sign without a value."""
import csv, pathlib
H = pathlib.Path(__file__).resolve().parent
K = {r['sign']: f"({r['value']})" if r['kind'] == 'code word' else r['value'] for r in csv.DictReader(open(H/'key.tsv', encoding='utf-8'), delimiter='\t')}
R = [l.split() for l in open(H/'ct.txt', encoding='utf-8') if l.strip() and not l.startswith('#')]
def val(s): return '' if s == ':.' or K.get(s) == '-' else K.get(s, f'[{s}]')   # '-' is a null
if __name__ == '__main__':
    out = [f'{i:2}  ' + ' '.join(val(s) for s in r if val(s)) for i, r in enumerate(R)]
    (H/'decryption.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
    with open(H/'validation.tsv', 'w', encoding='utf-8', newline='\n') as f:  # input of docs/_validate.py
        f.write('# model: fr-1600-letters\n# source: ct.txt and key.tsv\n')
        f.writelines(f"{s}\t{K[s].strip('()') if s in K else '?'}\n" for r in R for s in r + ['/'] if s != ':.')
    n = [s for r in R for s in r if s != ':.']
    print('\n'.join(out)); print(len(n), 'units,', len(set(n)), 'different,', sum(s in K for s in n), 'with a value')
