# usage : cle_publiee.py cle.tsv > key.tsv (corps) : colonnes number grade value occurrences other_values
import sys
print('number\tgrade\tvalue\toccurrences\tother_values')
for l in list(open(sys.argv[1],encoding='utf-8'))[1:]:
    n,v,g,c,o=l.rstrip('\n').split('\t'); z=lambda x:x.replace('_','(nul)')
    print('\t'.join([n,g,z(v),c]+([z(o)] if o else [])))
