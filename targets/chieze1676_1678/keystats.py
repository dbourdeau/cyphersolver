import csv, re, collections, sys
sys.path.insert(0,'.')
from decode import norm, KEY1676
occ=collections.Counter(); agr=collections.Counter(); cmp_=collections.Counter()
for ln in open('decryption.txt',encoding='utf-8'):
    if ln.startswith('#'): continue
    L,ref,figs,dec,rd,kind=ln.rstrip('\n').split('\t')
    if kind=='code': continue
    vals=[re.match(r'\d+',f).group(0) if re.match(r'\d',f) else '?' for f in figs.split(',')]
    keep=[i for i,v in enumerate(vals) if len(v)<3]
    if not keep: continue
    for i in keep: occ[vals[i]]+=1
    if '{' in dec: continue
    a,b=norm(dec),norm(rd.lstrip('+'))
    if kind!='doubt' and len(a)==len(b)==len(vals):
        for v,x,y in zip(vals,a,b):
            cmp_[v]+=1; agr[v]+=(x==y)
allv=sorted(set(list(KEY1676)+list(occ)),key=lambda x:(x=='?',int(x) if x.isdigit() else 999))
notes={'76':'z; one group in heemskerck1676 (1676-04-06), not in its key.tsv; here once, "alliez" (0014R 17)',
 '25':'w; once, "Niewpoort" (0058L 27); 25 = w in the Dutch instruction of 1675 (heemskerck1676 codes.tsv note)',
 '28':'once, "veuille" (0062L 28), where e is wanted; 28 = k in the Dutch instruction of 1675; a slip, or a value of its own: not settled',
 '77':'once, "efforts" (0132L 05), where f is wanted (settle.tsv place 13; second copy read 37 = f); a slip for 37',
 '94':'once, "autre" (0058L 26), where u is wanted; read by both copies; not settled',
 '1':'once, 1[?] in "iours" (0062R 04), second digit faded (13 or 15)',
 '?':'figure lost at the burnt edge: 0064L 16 ("aussi")'}
with open('key.tsv','w',encoding='utf-8',newline='\n') as f:
    f.write('# Letter values in the twelve letters, against the heemskerck1676 key (../heemskerck1676/key.tsv), which decode.py uses unchanged.\n')
    f.write('# times = occurrences in groups of one- and two-digit figures; checked = occurrences in groups whose reading has the same\n')
    f.write('# length as the decode; agree = of those, where the key letter is the letter of the reading (the reading follows the period gloss).\n')
    f.write('code\tletter\tin_heemskerck1676\ttimes\tchecked\tagree\tnote\n')
    for v in allv:
        lt=KEY1676.get(v, {'76':'z','25':'w'}.get(v,''))
        inh='yes' if v in KEY1676 else 'no'
        if occ[v]==0 and v in KEY1676: note='not used here'
        else:
            note=notes.get(v,'')
            if v in KEY1676 and cmp_[v] and agr[v]<cmp_[v]:
                note=(note+'; ' if note else '')+f"{cmp_[v]-agr[v]} disagreement(s), writer's slips listed in corrections.tsv"
        f.write(f'{v}\t{lt}\t{inh}\t{occ[v]}\t{cmp_[v]}\t{agr[v]}\t{note}\n')
print('used',len(occ),'outside',{v:occ[v] for v in occ if v not in KEY1676},'unused',[v for v in KEY1676 if occ[v]==0])
print('times',sum(occ.values()),'checked',sum(cmp_.values()),'agree',sum(agr.values()))
