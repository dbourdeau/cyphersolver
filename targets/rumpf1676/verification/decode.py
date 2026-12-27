import re,sys
def key(p):
    d={}
    for l in open(p,encoding='utf-8').read().split('\n')[1:]:
        if l: c,v=l.split('\t')[:2]; d[c]=v
    return d
def lines(p):
    for l in open(p,encoding='utf-8'):
        m=re.match(r'(L\d+\w*): ?(.*)',l.strip())
        if m: yield m[1],re.findall(r'\{[^}]*\}|\[struck[^\]]*\]|\S+',m[2])
def show(p,k):
    for lab,t in lines(p):
        o='';
        for x in t:
            if x[0] in '{[': o+=' '+x+' ';continue
            c=re.findall(r'\d+',x)
            if not c: continue
            v=k.get(c[0]); o+= f'({c[0]})' if v is None else (v if len(v)<2 else f' {v} ')
        print(lab,re.sub(' +',' ',o))
if __name__=='__main__': show(sys.argv[2],key(sys.argv[1]))
