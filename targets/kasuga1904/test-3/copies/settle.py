# Settled words and clears: copy 1 with the arbiters' answers put in. Written after the answers were seen, before any score.
# X/Y -> that reading; OTHER:<text> -> that text; UNREADABLE -> left out (RULE.md). Words holding [...] are dropped.
import csv,difflib,json,random,importlib.util,sys
sp=importlib.util.spec_from_file_location('score','../score.py'); S=importlib.util.module_from_spec(sp); sp.loader.exec_module(S)
rnd=random.Random(31); D=('word','number')
def W(f):
    T={}
    for r in csv.DictReader(open(f,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE):
        if r['kind'] in D: T.setdefault(r['tid'],[]).append(''.join(r['token'].lower().split('>')[-1].split()))
    return T
def C(f):
    T={};c=None
    for l in open(f,encoding='utf-8').read().splitlines():
        if l.startswith('==='): c=l[3:].strip(); T[c]=''
        elif c and not l.startswith('#'): T[c]+=l
    return T
def ans(f): return {int(l.split('\t')[0][1:]):l.rstrip('\n').split('\t')[1].strip() for l in open(f,encoding='utf-8') if l.strip()}
def new(k,a,join):
    A,B=join(k['a']),join(k['b']); X,Y=(B,A) if k['sw'] else (A,B)
    if a=='X': return X
    if a=='Y': return Y
    if a.startswith('OTHER:') and '[' not in a: return a[6:].strip()
    assert a=='UNREADABLE',a
    return ''
T=W('words_1.tsv'); q=json.load(open('q_words.json')); a=ans('a_words.txt')
for k in reversed(q): T[k['t']][k['i1']:k['i2']]=new(k,a[k['k']],' '.join).split()
with open('words_settled.tsv','w',encoding='utf-8') as f:
    f.write('telegram\trank\ttoken\n')
    for t,v in T.items():
        for r,w in enumerate([w for w in v if '[' not in w],1): f.write(f'{t}\t{r}\t{w}\n')
Z={t:S.norm(v) for t,v in C('clears_1.txt').items()}; q=json.load(open('q_clears.json')); a=ans('a_clears.txt')
for k in reversed(q): t=k['t']; Z[t]=Z[t][:k['i1']]+new(k,a[k['k']],lambda v:v)+Z[t][k['i2']:]
with open('clears_settled.txt','w',encoding='utf-8') as f:
    for t,v in Z.items(): f.write(f'=== {t}\n{v}\n')
