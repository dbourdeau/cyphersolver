# run in the work directory; needs q.json, done.txt, the fetched images and a remarks.txt (shelfmark TAB remark), whose content is now the last column of books_seen.tsv
import json,re,glob,sys
D=sys.argv[1]
R={}
for l in open(D+'/remarks.txt',encoding='utf8'):
    k,_,r=l.rstrip('\n').partition('\t'); R[k]=(R[k]+'. ' if k in R else '')+r
Q=json.load(open('q.json',encoding='utf8')); done=set(open('done.txt',encoding='utf8').read().split('\n'))
# dates corrected from the notice or the page itself; the rest is the first century number in the notice
T={'Grec '+x:'16th c.' for x in '2459 2462 2463 2464 2495 2703'.split()}
T.update({'Coislin 60':'1345, guards older','Grec 1470':'890'})
rows=[]
for c,k,a,n,d in Q:
    s=k.replace('Supplément grec','Sg').replace('Grec','G').replace('Coislin','C').replace(' ','').replace('/','_')
    if s not in done and k not in R: continue
    F=sorted(int(re.search(r'_(\d{4})\.jpg$',f)[1]) for f in glob.glob('img/'+glob.escape(s)+'_[0-9][0-9][0-9][0-9].jpg'))
    v=[]
    for x in F:
        if v and x==v[-1][1]+1: v[-1][1]=x
        else: v.append([x,x])
    rows.append((k,a,T.get(k,f'{c}th c. (queue)'),','.join(f'{x}-{y}' if x!=y else str(x) for x,y in v),str(len(F)),R.get(k,'plain')))
with open(D+'/books_seen.tsv','w',encoding='utf8',newline='\n') as f:
    f.write('shelfmark\tark\tdate\tviews seen\tnumber\tremark\n')
    for r in rows: f.write('\t'.join(r)+'\n')
print(len(rows),sum(int(r[4]) for r in rows)); print(set(R)-{r[0] for r in rows})
