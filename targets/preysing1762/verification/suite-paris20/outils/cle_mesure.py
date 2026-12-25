# key.tsv publie (number grade value occurrences other_values) -> format de mesure2.py (nombre valeur grade places autres)
import sys
print('nombre\tvaleur\tgrade\tplaces\tautres')
for l in open(sys.argv[1],encoding='utf-8'):
    c=l.rstrip('\n').split('\t')
    if not c[0].isdigit(): continue
    c+=['']*(5-len(c)); z=lambda x:x.replace('(nul)','_'); print(c[0],z(c[2]),c[1],c[3],z(c[4]),sep='\t')
