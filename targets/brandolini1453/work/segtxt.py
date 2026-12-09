import sys,re
src=open('segS.py').read().split('k=json.load')[0];ns={};exec(src,ns);seg=ns['seg']
for f in sys.argv[1:]:
    rd=tot=0
    for l in open(f):
        s=l.strip().replace('u','v');sg=seg(s);rd+=sum(len(w) for w,ok in sg if ok);tot+=len(s)
    print(f,tot,'%.3f'%(rd/tot))
