"""Counts the enciphered words of the four minutes again with the table in The Hague added. Run from this folder: python count.py

The words and their numbers are those of ../verification (copies and word division by Brice Dudout's agents), unchanged except for the
places in FIX, which were settled on the image or are slips of the writer. Keys: ../key.tsv grades A and B; ../../dalonne1712keys/tables/scan094.tsv
(number + 27); ../../torring1721/key.tsv grade A (number + 27). Persons: names.tsv.
Writes words_added.tsv: every word that did not rest on glossed values alone, with its values and class."""
import re, sys, pathlib, collections
H = pathlib.Path(__file__).resolve().parent; T18 = H.parent
sys.path.insert(0, str(H)); sys.dont_write_bytecode = True
import decode as d
G21 = {}
for l in (H.parent.parent / 'torring1721/key.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    p = l.split('\t')
    if p[0].isdigit() and p[2][:1] == 'A': G21[int(p[0])] = p[1]
FILES = {'express, January 1718': 'verification/minute-estafette.txt', '29 January 1718': 'verification/minute-29-janvier.txt',
         '4 January 1719': 'verification/wien131-1719/minute-4-janvier-1719.txt', '19 January 1719': 'verification/wien131-19jan1719/groupes.txt'}
# (minute, group as written in the file): (class, note); 'read' = use the numbers given
FIX = {
 ('express, January 1718', '?331'): ('open', 'slip? 381 = 408 "manque" would fit'),
 ('express, January 1718', '?599'): ('open', 'slip? 499 = 526 "pour" would fit; the table gives "sujet"'),
 ('express, January 1718', '?458'): ('open', 'slip? 548 = 575 "ret-our" would fit; the table gives "op"'),
 ('express, January 1718', '595'): ('open', 'the table is written over at 622: souvent or souverainet; the sense asks for souvent'),
 ('express, January 1718', '667'): ('open', 'the table has 694 "voye", 695 "vos"; the sense asks for "vos"'),
 ('express, January 1718', '!372.550.23.282'): ('open', 'written 772'),
 ('29 January 1718', '?371'): ('open', 'the first figure is written over; "m" gives no sense'),
 ('29 January 1718', '?69'): ('open', '"aucun" gives no sense'),
 ('29 January 1718', '371.692'): ('open', 'slip for 171.692, d + vn'),
 ('4 January 1719', '!466.679'): ('open', 'slip for 566.679, Saxe'),
 ('4 January 1719', '!565.679'): ('open', 'slip for 566.679, Saxe'),
 ('4 January 1719', '?566.356.531.472'): ('open', 'slip for 566.356.531.427, Salerno'),
 ('19 January 1719', '!?02'): ('open', 'the first figure has no upper stroke; 602 "sur" would fit'),
 ('19 January 1719', '!3?6.575'): ('open', '336.575 on the image; slip for 336.565, interets'),
 ('19 January 1719', '!538.261.538.414.172.341.260'): ('open', '"referendair" and 260 "f" or "fav"; slip in the last number'),
 ('19 January 1719', '!121.1391'): ('read', '121.139', 'image 020 left: 139 and a comma, settled by Brice Dudout, see ../NOTES.md'),
 ('19 January 1719', '?77?'): ('read', '776', 'image 018 right: 776'),
 ('19 January 1719', '!72?'): ('read', '722', 'image 021 right: 722'),
 ('19 January 1719', '!68.47'): ('open', '63.47 asseurance fits; the last figure is 3, 8 or 0 on image 019 left, two readers differ'),
 ('19 January 1719', '?561'): ('name, open', 'clear on the image; slip for 761, Prince Eugene?'),
}
def groups(name):
    s = (T18 / FILES[name]).read_text(encoding='utf-8')
    return s.split() if name.startswith('19') else re.findall(r'\[([?!]?[\d.?]+)\]', s)
def classify(name, g):
    f = FIX.get((name, g)); note = ''
    if f and f[0] != 'read': return f[0], g, f[1]
    if f: g, note = f[1], f[2]
    ns = [int(x) for x in g.strip('?!').split('.')]
    if ns[0] >= 722:
        k, v = d.word(str(ns[0])); return k, v, note
    val = [f"{d.G.get(n, '-')} / {' or '.join(d.T[n + 27]) or '-'}" + (f" / {G21[n + 27]}" if n + 27 in G21 and n not in d.G else '') for n in ns]
    if all(n in d.G for n in ns): return 'gloss', ' + '.join(val), note
    return ('table' if all(n in d.G or d.T[n + 27] or n + 27 in G21 for n in ns) else 'open'), ' + '.join(val), note
if __name__ == '__main__':
    out = ['minute\tnumbers\tvalues: glossed key 1718 / table in The Hague (number + 27) / glossed key 1721 (number + 27)\tclass\tnote']
    for name in FILES:
        c = collections.Counter()
        for g in groups(name):
            if g.strip('.') == '': continue
            k, v, note = classify(name, g); c[k] += 1
            if k != 'gloss' and (not k.startswith('name') or note): out.append(f'{name}\t{g}\t{v}\t{k}\t{note}')
        print('##', name); print(d.report(c)); print(dict(c))
    (H / 'words_added.tsv').write_text('\n'.join(out) + '\n', encoding='utf-8')
