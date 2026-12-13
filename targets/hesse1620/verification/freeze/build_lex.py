"""Rebuild lex_de.txt from the repository's German lexicon. usage (from the repo root): python -I <this> lang/lexicons/de.json.gz out.txt"""
import gzip, json, sys
d = json.load(gzip.open(sys.argv[1])); out = set()
for w, c in d.items():
    if c >= 3 and len(w) >= 4 and w.isalpha():
        w = w.lower().replace('ä','a').replace('ö','o').replace('ü','u').replace('ß','ss').replace('j','i').replace('v','u')
        if w.isascii(): out.add(w)
open(sys.argv[2], 'w').write('\n'.join(sorted(out)) + '\n')
