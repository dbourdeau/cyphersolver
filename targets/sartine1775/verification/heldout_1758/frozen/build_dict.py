"""Build the French word list for the held-out measure.
Corpus: Plantet, Correspondance des deys d'Alger vol. 2 (1889) and Correspondance des beys de Tunis (Internet Archive
OCR text), with lines 11880-12420 of the Alger volume removed (the 1757-58 Moras/Massiac/Dey letters, same affair as
the test letters); plus the two period decipherments of 1774 and 1775 (upstream sartine1775 transcriptions, period
spelling). Words: accents stripped, a-z only, length >= 4, at least 2 occurrences in the corpus.
Usage: python3 -I build_dict.py <plantet_alger_t2.txt> <plantet_tunis.txt> <dec1774.txt> <dec1775.txt> > dict.txt"""
import sys, re, unicodedata, collections

def norm(s):
    s = unicodedata.normalize('NFKD', s.lower())
    return ''.join(c for c in s if 'a' <= c <= 'z')

cnt = collections.Counter()
for i, p in enumerate(sys.argv[1:]):
    lines = open(p, encoding='utf-8', errors='replace').read().split('\n')
    if i == 0:
        lines = lines[:11879] + lines[12420:]
    if p.endswith('.txt') and i >= 2:
        lines = [l for l in lines if not l.startswith('#')]
    text = '\n'.join(lines)
    text = re.sub(r'[¬-]\s*\n\s*', '', text)          # rejoin words hyphenated at line ends
    for w in re.split(r"[^A-Za-zÀ-ÿ]+", text):
        w = norm(w)
        if len(w) >= 4:
            cnt[w] += 1
for w in sorted(k for k, v in cnt.items() if v >= 2):
    print(w)
