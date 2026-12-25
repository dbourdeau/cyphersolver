"""Frozen parsing of protocol.md. decode.py [key.tsv] prints a decode by line."""
import re,sys,os
IND={'33','37','38','39','43'}
def key(p):
    K={}
    for l in open(p).read().split('\n')[1:]:
        if l: t,n,v=l.split('\t')[:3]; K[t,n]=v
    return K
def parse(s):
    o=[];i=0
    while i<len(s):
        if s[i]=='9': o.append('9');i+=1
        elif s[i] in '123' and i+1<len(s):
            x=s[i:i+2]
            if x[0]=='3' and x[1] not in '012': return None
            o.append(x);i+=2
        elif s[i] in '24': o.append(s[i]);i+=1
        else: return None
    return o
def words(path,K,piece=None):
    """yield (place, table, tokens|None, raw, doubtful)"""
    ind=None; raw='';loc=None;d=False;out=[]
    def flush():
        nonlocal raw,loc,d,ind
        s=raw; 
        if s:
            if s in IND: ind=s
            else:
                t=None; tab=ind
                code=(('word',s) in K) or (len(s)==2 and int(s)>43) or len(s)==3
                if len(s)==3 and ('word',s) not in K and (s[-1]=='9' or s[0]=='9') and ind in('37','38','39') and parse(s): code=False
                if code: tab='word'; t=[s]
                else: t=parse(s)
                out.append((loc,tab,t,s,d))
        raw='';loc=None;d=False
    for l in open(path):
        lab,t=l.rstrip('\n').split('|',1); pg=lab.split('.')[0]
        if piece and pg not in piece: continue
        t=re.sub(r'~~.*?~~','',t); t=re.sub(r'(\d)\s*[=—„]+\s*$',r'\1',t)
        for m in re.finditer(r'\{[^}]*\}|\[\.\.\.\]|\d+|[.,;:]|\?',t):
            x=m.group()
            if x[0]=='{': flush()
            elif x=='[...]': d=True
            elif x=='?': d=True
            elif x in '.,;:': flush()
            else:
                if not raw: loc=lab
                raw+=x
    flush(); return out
def val(K,tab,t):
    if t is None: return '?'
    if tab=='word': return '<'+K.get(('word',t[0]),t[0])+'>'
    return ''.join(K.get((tab,n),'?') for n in t)
if __name__=='__main__':
    h=os.path.dirname(os.path.abspath(__file__))
    K=key(sys.argv[1] if len(sys.argv)>1 else os.path.join(h,'key_frozen.tsv')); last=None
    for loc,tab,t,s,d in words(os.path.join(h,'transcription.txt'),K):
        v=val(K,tab,t)+('~' if d else '')+('' if t else '('+s+')')
        if loc!=last: print('\n'+loc,end=' '); last=loc
        print(v,end=' ')
    print()
