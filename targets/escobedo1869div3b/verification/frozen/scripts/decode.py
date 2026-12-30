import sys; sys.path.insert(0,sys.argv[1]+'/scripts'); from lib import *
k=key(sys.argv[1]+'/ref/key.tsv'); k={a:b for a,b in k.items()}
for l in list(open(sys.argv[2],encoding='utf8'))[1:]:
    p,n,a,t,b=l.rstrip('\n').split('\t'); print(p,n,'|',a,'<<',''.join(k.get(x,'#' if x=='#' else '{'+x+'}') for x in t.split()),'>>',b)
