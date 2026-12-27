"""Decode both despatches with key.tsv, write decryption.txt, and count the words of words.tsv."""
import csv,pathlib,re
H=pathlib.Path(__file__).parent
R=lambda f:list(csv.DictReader(open(H/f,encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE))
K={r['number']:r for r in R('key.tsv')}; W=R('words.tsv')
def one(g):
    if g[0]=='(': return f'{g[1:-1]}=pad'
    k=K[g.rstrip('-')]
    return f"{g}="+{'D':'%s','T':'%s*','O':'{%s}','?':'[?]%s'}[k['class']]%k['value']
out=[]
for d in ('N26','N03'):
    ls=(H/f'{d}_groups.txt').read_text(encoding='utf8').splitlines(); s=[g for l in ls for g in l.split() if g[0]!='(']
    out+=[f'== {d}']+['  '.join(map(one,l.split())) for l in ls]
    w=[x for x in W if x['document']==d]; assert [g for x in w for g in x['groups'].split()]==s
    for x in w:   # a word counted as read may use only D and T values; a proposal needs at least one O value
        c={K[g.rstrip('-')]['class'] for g in x['groups'].split()}
        if x['state']=='read': assert c<={'D','T'},x
        if x['state']=='proposal': assert 'O' in c,x
    n=lambda k,v:sum(x[k]==v for x in w)
    c=[K[g.rstrip('-')]['class'] for g in s]
    print(d,sum(len(l.split()) for l in ls),'groups,',len(s),'of text',{k:c.count(k) for k in 'DTO?'},'|',n('state','read'),'of',len(w),'words read,',
          n('spelling','letter for letter'),'letter for letter;',n('state','proposal'),'proposals,',n('state','hole'),'holes')
(H/'decryption.txt').write_text('# value = from a decipherment; value* = from the order, confirmed; {value} = proposed; [?] = no value; pad = padding. a/b = the values the number stands for\n'+'\n'.join(out)+'\n',encoding='utf8',newline='\n')
