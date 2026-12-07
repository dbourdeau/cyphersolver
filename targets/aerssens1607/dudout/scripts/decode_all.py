"""Décode toutes les rangées chiffrées d'un dossier avec une table ; marque les rangées sans glose. usage: decode_all.py TABLE DIR pages..."""
import sys, csv, collections, importlib.util
spec = importlib.util.spec_from_file_location('al', __file__.replace('decode_all.py', 'rowsload.py'))
al = importlib.util.module_from_spec(spec); spec.loader.exec_module(al)
tab = {r['jeton']: r['valeur'] for r in csv.DictReader(open(sys.argv[1]), delimiter='\t') if r['valeur'] not in ('∅', '') and int(r['n']) >= 2}
D = sys.argv[2]
for p in sys.argv[3:]:
    glossed = {k for pp, k, *_ in al.load(D, [p])}
    C = collections.defaultdict(list)
    for r in csv.DictReader(open(f'{D}/transcription/{p}.tsv'), delimiter='\t'): C[int(r['rangee'])].append(r)
    for k in sorted(C):
        out = []
        for t in C[k]:
            j = al.norm_tok(p, t['jeton'])
            if j.startswith('«'): out.append(' ' + j + ' ')
            elif j in al.SEP: out.append(' ' if j in '|,' else '')
            else: out.append(tab.get(j, '[' + j + ']'))
        print(f"{p} r{k:02d} {'G' if k in glossed else '-'} " + ''.join(out))
