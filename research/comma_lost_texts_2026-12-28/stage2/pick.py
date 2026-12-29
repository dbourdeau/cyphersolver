import json,re,sys,collections
A=[]
for k in range(8):A+=json.load(open('late_%d.json'%k,encoding='utf8'))
def sh(x):return x['ms'].replace('Bibliothèque nationale de France, Département des manuscrits, ','').replace('Bibliothèque municipale','BM')[:44]
G=collections.defaultdict(list)
for x in A:G[x['i']].append(x)
if __name__=='__main__':
    import numpy as np
    for f in('gen','style','verse','known','near','cap','hy','ego','dig','med','len'):print(f,np.round(np.percentile([x[f] for x in A],[5,25,50,75,95]),3))
    V=[x for x in A if x['cap']>.45 and x['hy']<.05 and 18<=x['med']<=48]
    V.sort(key=lambda x:-x['cap']);print('verse-like',len(V),len({x['i'] for x in V}))
    s=set()
    for x in V:
        if x['i'] in s:continue
        s.add(x['i']);print(f"{x['i']}|{sh(x)}|{x['nb']}|{sum(y['len'] for y in V if y['i']==x['i'])}b/{x['of']}|med{x['med']} near{x['near']:.2f}|{x['b'][:170]}")
