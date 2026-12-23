import sys,re
def key(p='key_wainut_frozen.tsv'):
    k={}
    for l in open(p,encoding='utf8'):
        if l.startswith('#') or not l.strip():continue
        a=l.rstrip('\n').split('\t');k[a[0]]=a[1]
    return k
def lines(f):
    for l in open(f,encoding='utf8'):
        if l.startswith('#') or not l.strip():continue
        a,b=l.rstrip('\n').split('\t');yield a,b.split()
if __name__=='__main__':
    k=key()
    for a,t in lines(sys.argv[1]):print(a,' '.join('·' if s.endswith('_') else k.get(s,'<'+s+'>') for s in t))
