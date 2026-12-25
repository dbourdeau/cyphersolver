# Build the settled clear text: copy 1 normalised (score.norm), each disagreement replaced by the third reader's answer.
# X/Y -> that reading; OTHER:[...] or UNREADABLE -> sign left out (unread); Q21 OTHER:ナシ -> シ only (ナ doubtful). Written 17:10 CET, no score known.
import json,importlib.util
sp=importlib.util.spec_from_file_location('score','../score.py'); S=importlib.util.module_from_spec(sp); sp.loader.exec_module(S)
def load(f):
    C={};cur=None
    for l in open(f,encoding='utf-8').read().splitlines():
        if l.startswith('==='): cur=l[3:].strip(); C[cur]=''
        elif cur and not l.startswith('#'): C[cur]+=l
    return C
A=load('clears_1.txt'); key=json.load(open('third_reader_key.json'))
ans={int(l.split('\t')[0][1:]):l.split('\t')[1] for l in open('third_reader_answers.txt',encoding='utf-8') if l.strip()}
T={t:S.norm(v) for t,v in A.items()}
for k in sorted(key,key=lambda k:-k['i1']):
    a=ans[k['q']]; X,Y=(k['b'],k['a']) if k['swapped'] else (k['a'],k['b'])
    new=X if a=='X' else Y if a=='Y' else 'シ' if a=='OTHER:ナシ' else ''
    t=k['t']; T[t]=T[t][:k['i1']]+new+T[t][k['i2']:]
with open('clears_settled.txt','w',encoding='utf-8') as f:
    for t,v in T.items(): f.write('=== %s\n%s\n'%(t,v))
