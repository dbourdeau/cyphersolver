# Compare the two word copies and the two clear copies; write neutral question lists (X/Y order drawn at random, seed 31).
# Words: rows of kind sig/addr/struck/remark in BOTH copies are dropped; a row that is word/number in only one copy is asked too.
import csv,difflib,json,random,importlib.util,sys
sp=importlib.util.spec_from_file_location('score','../score.py'); S=importlib.util.module_from_spec(sp); sp.loader.exec_module(S)
rnd=random.Random(31); D=('word','number')
def W(f):
    T={}
    for r in csv.DictReader(open(f,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE):
        if r['kind'] in D: T.setdefault(r['tid'],[]).append(''.join(r['token'].lower().split('>')[-1].split()))
    return T
A,B=W('words_1.tsv'),W('words_2.tsv'); Q=[];J=[];n=same=0
for t in A:
    a,b=A[t],B[t]; sm=difflib.SequenceMatcher(None,a,b,autojunk=False); n+=max(len(a),len(b))
    for o,i1,i2,j1,j2 in sm.get_opcodes():
        if o=='equal': same+=i2-i1; continue
        pairs=[(i,i+1,j,j+1) for i,j in zip(range(i1,i2),range(j1,j2))] if i2-i1==j2-j1 else [(i1,i2,j1,j2)]
        for p,q,r,s in pairs:
            x,y=' '.join(a[p:q]),' '.join(b[r:s]); sw=rnd.random()<.5; k=len(Q)+1
            X,Y=(y,x) if sw else (x,y)
            Q.append(f'W{k:02d}\t{t}\tbefore: {" ".join(a[max(0,p-2):p])}\tX={X or "(nothing)"}\tY={Y or "(nothing)"}\tafter: {" ".join(a[q:q+2])}')
            J.append(dict(k=k,t=t,i1=p,i2=q,a=a[p:q],b=b[r:s],sw=sw))
open('q_words.txt','w',encoding='utf-8').write('\n'.join(Q)+'\n'); json.dump(J,open('q_words.json','w'),ensure_ascii=False)
print('words',n,'same',same,'questions',len(Q))
def C(f):
    T={};c=None
    for l in open(f,encoding='utf-8').read().splitlines():
        if l.startswith('==='): c=l[3:].strip(); T[c]=''
        elif c and not l.startswith('#'): T[c]+=l
    return T
A,B=C('clears_1.txt'),C('clears_2.txt'); Q=[];J=[];eq=0
for t in A:
    a,b=S.norm(A[t]),S.norm(B[t]); eq+=a==b
    for o,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
        if o=='equal': continue
        x,y=a[i1:i2],b[j1:j2]; sw=rnd.random()<.5; k=len(Q)+1; X,Y=(y,x) if sw else (x,y)
        Q.append(f'C{k:02d}\t{t}\t{a[max(0,i1-4):i1]}【 X={X or "(nothing)"} | Y={Y or "(nothing)"} 】{a[i2:i2+4]}')
        J.append(dict(k=k,t=t,i1=i1,i2=i2,a=x,b=y,sw=sw))
open('q_clears.txt','w',encoding='utf-8').write('\n'.join(Q)+'\n'); json.dump(J,open('q_clears.json','w'),ensure_ascii=False)
print('clears same',eq,'of',len(A),'questions',len(Q), 'ids equal', list(A)==list(B) or set(A)==set(B), 'signs', sum(len(S.norm(v)) for v in A.values()))
