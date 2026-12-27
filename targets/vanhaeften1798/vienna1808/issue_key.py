"""Turn the key listed in issue #3908 into the table compare_vienna.py reads.

gh issue view 3908 -R dbourdeau/cyphersolver --json body -q .body > issue3908.md
python issue_key.py issue3908.md > issue3908_key.tsv
"""
import re, sys
print('mark\tnumber\tvalue\tflag')
for l in open(sys.argv[1], encoding='utf-8'):
    m = re.match(r'- (double cross|cross|two dots|ring|v|tilde): (\d.*)', l.strip())
    if m:
        for e in m[2].split(';'):
            n, v, f = re.fullmatch(r'\s*(\d+) (\S+)(?: \((\w)\))?\s*', e).groups()
            print(m[1], n, v, f or '', sep='\t')
