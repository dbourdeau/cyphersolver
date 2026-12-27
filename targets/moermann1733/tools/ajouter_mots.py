"""Put words-additions-3.tsv into copies of the word tables: writes verification/words-3.txt and words-new-3.txt.
Every line must match once and once only on its page; the numbers must not change. Usage: python3 -I -B ajouter_mots.py"""
import csv, os, sys
V = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/verification/'
add = list(csv.reader(open(V + 'words-additions-3.tsv', encoding='utf-8'), delimiter='\t'))[1:]
used = [0] * len(add)
numbers = lambda e: [n for x in e for n in x.partition('=')[0].split('+')]
for src, dst in (('words.txt', 'words-3.txt'), ('words-new.txt', 'words-new-3.txt')):
    out, page = [], None
    for l in open(V + src, encoding='utf-8'):
        if l.startswith('@'):
            page = l[1:].strip()
        elif l.strip() and l[0] != '#':
            e = l.split()
            for k, (p, before, after, _) in enumerate(add):
                b = before.split()
                if p != page:
                    continue
                at = [i for i in range(len(e) - len(b) + 1) if e[i:i + len(b)] == b]
                if len(at) == 1:
                    e[at[0]:at[0] + len(b)] = after.split()
                    used[k] += 1
                elif at:
                    sys.exit(f'{len(at)} places: {p} {before}')
            l = ' '.join(e) + '\n'
        out.append(l)
    with open(V + dst, 'w', encoding='utf-8', newline='\n') as f:
        f.writelines(out)
    a = numbers(x for l in open(V + src, encoding='utf-8') if l[0] not in '@#' for x in l.split())
    b = numbers(x for l in open(V + dst, encoding='utf-8') if l[0] not in '@#' for x in l.split())
    print(dst, 'numbers', len(a), len(b), 'same' if a == b else 'DIFFERENT')
print('lines not used:', [add[k] for k in range(len(add)) if used[k] != 1])
