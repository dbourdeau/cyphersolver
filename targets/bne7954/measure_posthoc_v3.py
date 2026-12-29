import os,sys
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
import measure2 as m
def table(ext=False):
    t={}
    for l in open(D+'/key_v3.tsv',encoding='utf8').read().splitlines()[1:]:
        s,v=l.split('\t')[:2]
        if v!='?': t[s]=v.replace('/qu','').replace('(a)','a').replace('(es)','').replace('S. Mag[esta]d','smagestad')
    return t
m.table=table; m.run(sys.argv[1],sys.argv[2])
