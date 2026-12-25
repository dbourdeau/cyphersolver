"""Decode both documents with key.tsv, write decryption.txt, and count the words of words.tsv."""
import csv,pathlib,re
H=pathlib.Path(__file__).parent
K={r['number']:r for r in csv.DictReader(open(H/'key.tsv',encoding='utf8'),delimiter='\t')}
def one(g):
    r=K.get(re.sub('[-?]','',g))
    if not r: return f'{g}=[{g}]'
    if r['source'].startswith('stop'): return f'{g}=.'
    return f"{g}={{{r['value']}}}" if r['source'].startswith(('proposed','from')) else f"{g}={r['value']}"
out=[]; seq={}
for d in ('letter','annex'):
    ls=(H/f'{d}_groups.txt').read_text(encoding='utf8').splitlines(); seq[d]=[re.sub('[-?]','',g) for l in ls for g in l.split()]
    out+=[f'== {d}']+['  '.join(map(one,l.split())) for l in ls]
(H/'decryption.txt').write_text('# {value} = proposed; [n] = no value; . = stop\n'+'\n'.join(out)+'\n',encoding='utf8',newline='\n')
R=list(csv.DictReader(open(H/'words.tsv',encoding='utf8'),delimiter='\t'))
for d in seq:
    r=[x for x in R if x['document']==d]; g=[y for x in r for y in x['groups'].split()]
    assert g==[y for y in seq[d] if not (y in K and K[y]['source'].startswith('stop'))]
    n=sum(2 if x['word']=='le Roi' else 1 for x in r); h=sum(x['state']=='hole' for x in r)
    print(d,len(seq[d]),'groups;',n-h,'of',n,'words read')
