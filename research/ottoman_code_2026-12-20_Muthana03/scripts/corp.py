import json,collections
CL=json.load(open('clean.json',encoding='utf-8'))
BAD={'7297','7368','7370','4129','4130','4131','4089','4090','4091','4092','4093','4132','4094'}
LETCUT={'7330':11}
def load():
    T={}
    for k,v in CL.items():
        if k in BAD: continue
        g=[x for x in v['groups']]
        T[k]=dict(v,groups=g)
    return T
T=load()
def cut_letter(k,g):
    # letter-cipher telegrams: keep groups up to and including the first 9071 marker (or fixed cut)
    if k in LETCUT: return g[:LETCUT[k]]
    if k in ('7334','7338','7339','7341','7347'):
        if '9071' in g: return g[:g.index('9071')+1]
        return g[:12]
    return g
def sets():
    H={'H1':{},'H2':{}}
    for k,v in T.items():
        g=cut_letter(k,v['groups'])
        H[v['h']][k]=[x for x in g if len(x)==4 and '?' not in x]
    return H
H=sets()
def counter(h): return collections.Counter(g for k,gs in H[h].items() for g in gs)
