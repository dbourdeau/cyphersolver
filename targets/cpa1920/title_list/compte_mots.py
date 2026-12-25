#!/usr/bin/env python3
"""Jetons et mots lus, avant et apres les cellules proposees. Usage: compte_mots.py <targets/cpa1920> cellules.tsv"""
import sys,re,os
d=sys.argv[1]
def key(f):
    k={}
    for l in open(os.path.join(d,f),encoding='utf-8'):
        p=l.rstrip('\n').split('\t')
        if re.match(r'^\d+/\d+$',p[0]): k[p[0]]=p[1]
    return k
new,old=key('key_new.tsv'),key('key_old_p14.tsv')
add={p[0]:p[1] for p in (l.rstrip('\n').split('\t') for l in open(sys.argv[2],encoding='utf-8')) if re.match(r'^\d+/\d+$',p[0])}
assert not set(add)&set(new)
def run(extra,fix916):
    tok=ok=w=wok=0; openw=[]
    for line in open(os.path.join(d,'transcription.txt'),encoding='utf-8'):
        if not line.strip() or line.startswith('#'): continue
        rid,kind,text=line.rstrip('\n').split('\t')
        if fix916 and rid=='A887.2': text=text.replace('?/16','9/16')
        k=dict(old) if kind=='old' else {**new,**extra}
        for word in re.sub(r'\{[^}]*\}',' ',text).split(' - '):
            t=word.split()
            if not t: continue
            good=[x in k and '|' not in k[x] for x in t]
            lost='[cut]' in t
            tok+=sum(x!='[cut]' for x in t); ok+=sum(good); w+=1; wok+=all(good) and not lost
            if not all(good): openw.append(rid+':'+''.join(k[x] if g else '['+x+']' for x,g in zip(t,good)))
    return ok,tok,wok,w,openw
for name,r in (('avant',run({},False)),('apres',run(add,True))):
    ok,tok,wok,w,o=r
    print(f'{name}: jetons {ok}/{tok} = {ok/tok:.4f} ; mots codes complets {wok}/{w} = {wok/w:.4f}')
    print('   ouverts:',' '.join(o))
