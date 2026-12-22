import re,difflib
def load(n):
    t=open(f'lecteurs/{n}-lecture.txt').read().split('=== TEXTE ')
    return [re.sub(r'#.*?#','',x[1:]).lower().split() for x in t[1:]]
A,B=load('A'),load('B')
def acc(a,b,l):
    a=[re.sub(r'[^a-z?]','',w) or '?' for w in a]; b=[re.sub(r'[^a-z?]','',w) or '?' for w in b]
    m=sum(1 for bl in difflib.SequenceMatcher(None,a,b,autojunk=False).get_matching_blocks() for w in a[bl.a:bl.a+bl.size] if w!='?')
    print(l,len(a),len(b),'non lus',a.count('?'),b.count('?'),'identiques',m,'accord %.4f'%(m/max(len(a),len(b))))
acc(A[0],B[1],'vrai'); acc(A[1],B[0],'temoin')
