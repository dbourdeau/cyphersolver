"""The open place name axmbdle (14 September): which place name of the region costs the fewest changes? Standard library
only; under a second.

    python place.py

Each name is enciphered with key.tsv (all its values, the four that rest on mended words included; y as i; a letter
with no value in the key is ?) and compared with axmbdle by edit distance: one change = one letter replaced, lost or added.

The names are hard-coded below. The first group are the place names of the region that a search turned up among the
capitalised words of five to ten letters in Nathaniel Morris's thesis, "'The World Created Anew': Land, Religion and
Revolution in the Gran Nayar Region of Mexico" (DPhil, University of Oxford, 2015). That search ran on a local copy of
the thesis, which is not in this repository; words that are not places of the region (Yucatán, surnames, peoples) were
left out by hand. The second group were added by hand: other towns of the Tepic country and its coast. The list is not
complete, and nothing here decides among the names that tie."""
import pathlib, unicodedata
H = pathlib.Path(__file__).resolve().parent
THESIS = ['Ocotán', 'Ixcatán', 'Peyotán', 'Ocota', 'Acatán', 'Ixacatán', 'Saycota', 'Colotlán', 'Camotlán', 'Pochotitán',
          'Ixtlán']
BY_HAND = ['Jocotán', 'Jalcocotán', 'Mascota', 'Tecuala', 'Acaponeta', 'Mexcaltitán', 'Jalisco', 'Huaynamota', 'Jomulco',
           'Tuxpan', 'Rosamorada']
K = {l.split('\t')[1]: l.split('\t')[0] for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]}


def fold(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if 'a' <= c <= 'z').replace('y', 'i')


def ed(a, b):
    p = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        q = [i]
        for j, y in enumerate(b, 1): q.append(min(p[j] + 1, q[-1] + 1, p[j - 1] + (x != y)))
        p = q
    return p[-1]


rows = sorted((ed(''.join(K.get(c, '?') for c in fold(n)), 'axmbdle'), n, ''.join(K.get(c, '?') for c in fold(n)),
               'thesis' if n in THESIS else 'by hand') for n in THESIS + BY_HAND)
for d, n, c, src in rows: print(f'{d}  {n:12} {c:12} {src}')
