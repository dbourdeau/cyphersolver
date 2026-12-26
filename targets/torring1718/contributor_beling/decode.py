"""Reads the enciphered words of the minute of 25 January 1719 with the two keys and counts them. Run from this folder: python decode.py

minute-25jan1719/words.txt   the numbers of each word (from transcription.txt); ! = a slip of the writer or a doubtful number
../../dalonne1712keys/tables/scan094.tsv   the table in The Hague (1.02.20 inv. 17, scan 94); its number = the number of the letters of 1718-1719 + 27
../key.tsv        the key rebuilt from decipherments of the time (Brice Dudout); grades A and B are used here
names.tsv         persons (722 and higher)
Writes minute-25jan1719/decryption.txt: under every word its numbers, the value of each number in both keys, and the class of the word."""
import re, pathlib, collections, sys
D = pathlib.Path(__file__).resolve().parent; M = D / 'minute-25jan1719'
def table():
    t = collections.defaultdict(list)
    for l in (D.parent.parent / 'dalonne1712keys/tables/scan094.tsv').read_text(encoding='utf-8').splitlines()[1:]:
        p = l.split('\t'); t[int(re.sub(r'\D', '', p[0]))] += [v.strip() for v in p[1].split(' | ')]
    return t
def glossed():
    g = {}
    for l in (D.parent / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]:
        p = l.split('\t')
        if p[0].isdigit() and p[2][:1] in 'AB': g[int(p[0])] = p[1]
    return g
T, G = table(), glossed()
G.pop(186)   # glossed once 'demi' (grade B); the table has 'derniere' at 213, see NOTES.md; the word is counted with the table
N = {int(l.split('\t')[0]): l.split('\t')[1:3] for l in (D / 'names.tsv').read_text(encoding='utf-8').splitlines()[1:]}
def word(w):
    """class of one enciphered word, and its values"""
    ns = [int(x) for x in w.strip('!').split('.')]
    if w[0] == '!': return 'open', ' + '.join(str(n) for n in ns)
    if ns[0] >= 722:
        who, basis = N.get(ns[0], ('not known', ''))
        return 'name, ' + (basis or 'open'), who
    v = [f"{G.get(n, '-')} / {' or '.join(T[n + 27]) or '-'}" for n in ns]
    if all(n in G for n in ns): return 'gloss', ' + '.join(v)
    return ('table' if all(n in G or T[n + 27] for n in ns) else 'open'), ' + '.join(v)
def report(c):
    tot = sum(c.values()); names = {k: v for k, v in c.items() if k.startswith('name')}; nn = tot - sum(names.values())
    r = c['gloss'] + c['table']; g = r + c['name, gloss']; d = g + c['name, document']; x = d + c['name, context']
    return (f"{tot} enciphered words: {nn} words and {sum(names.values())} numbers for persons. Words read: {r} of {nn} ({r/nn:.3f}), "
            f"{c['gloss']} from glossed values alone, {c['table']} with the table.\n"
            f"All words, names fixed by a gloss: {g} of {tot} ({g/tot:.3f}); and by a clear document: {d} of {tot} ({d/tot:.3f}); and from the context: {x} of {tot} ({x/tot:.3f}).")
if __name__ == '__main__':
    c = collections.Counter(); out = ['# word (numbers) : value in ../../key.tsv, grades A and B / value in ../../dalonne1712keys/tables/scan094.tsv (number + 27) : class; written by decode.py, nothing corrected']
    for l in (M / 'words.txt').read_text(encoding='utf-8').splitlines():
        if l[0] == '#': continue
        im, *ws = l.split(); out.append(f'## image {im}')
        for w in ws:
            k, v = word(w); c[k] += 1; out.append(f'{w} : {v} : {k}')
    out += ['', '# ' + report(c).replace('\n', '\n# ')]
    (M / 'decryption.txt').write_text('\n'.join(out) + '\n', encoding='utf-8'); print(report(c)); print(dict(c))
