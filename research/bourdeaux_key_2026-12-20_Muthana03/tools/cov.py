import sys,csv,collections,subprocess
docs=['57','94','65a','81a','65b','97b']
for X in docs:
    others=','.join(d for d in docs if d!=X)
    subprocess.run([sys.executable,'-I','consolidate.py',others,'../data/cv.tsv'],capture_output=True)
    st={r['code']:r['status'] for r in csv.DictReader(open('../data/cv.tsv',encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE)}
    g=[x.rstrip('?') for x in open('../data/g%s.txt'%X).read().split()]
    c=collections.Counter(st.get(x,'unseen') for x in g)
    n=len(g); good=c['aligned-multi']+c['aligned+1808']
    print(X,n,'key(multi/1808)=%.0f%%'%(100*good/n),'single=%.0f%%'%(100*c['aligned-single']/n),'conflict=%.0f%%'%(100*c['conflict']/n),'null?=%.0f%%'%(100*c['null?']/n),'unseen=%.0f%%'%(100*c['unseen']/n))
