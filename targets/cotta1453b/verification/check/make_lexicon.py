"""Rebuild it_lexicon_top30000.tsv from the repository's lang/lexicons/it.json.gz (top 30,000 words by frequency).
usage: python3 make_lexicon.py <repo root> <out.tsv>"""
import gzip, json, sys, os
d = json.load(gzip.open(os.path.join(sys.argv[1], 'lang/lexicons/it.json.gz')))
with open(sys.argv[2], 'w') as f:
    for w, c in sorted(d.items(), key=lambda x: -x[1])[:30000]: f.write(f'{w}\t{c}\n')
