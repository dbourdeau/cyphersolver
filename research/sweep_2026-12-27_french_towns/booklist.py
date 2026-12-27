# writes the list of digitised books and the list of books seen: booklist.py <outdir>
import json,sys,csv,os,re
out=sys.argv[1]
r=json.load(open('dl/scored.json',encoding='utf8'))
seen=[int(x) for x in open('dl/viewed.txt').read().split()]
gal={int(k) for k in json.load(open('dl/gal_seen.json')) if k.isdigit()}
with open(os.path.join(out,'books_arca.csv'),'w',newline='',encoding='utf8') as f:
    w=csv.writer(f); w.writerow(['no','library_shelfmark','date','title','arca_id','end_leaves_seen'])
    for i,x in enumerate(r): w.writerow([i,x[4].replace('France, ',''),x[5],x[6],x[8],'yes' if i in seen else 'yes (Gallica)' if i in gal else ''])
L=[];pages=0
for i in seen:
    x=r[i];p='dl/man/%04d.meta.json'%i;rg='seed, see text'
    if os.path.exists(p):
        m=json.load(open(p,encoding='utf8'));inf=[t for t in m['info'] if t[3] and open(t[4],'rb').read(3)==b'\xff\xd8\xff'];pages+=len(inf)
        lab=[re.sub(r'\s+',' ',str(t[1])) for t in inf]
        c=[t[0] for t in inf]
        k=next((j for j in range(1,len(c)) if c[j]-c[j-1]>1),None)
        rg=('%s to %s; %s to %s'%(lab[0],lab[k-1],lab[k],lab[-1])) if k else '%s to %s'%(lab[0],lab[-1])
        rg+=' (%d images, canvases %d-%d of %s)'%(len(c),c[0],c[-1],m.get('n'))
    L.append('| %d | %s | %s | %s |'%(i,x[4].replace('France, ',''),x[5],rg))
open('dl/seen_table.md','w',encoding='utf8').write('| No. | Book | Date (ARCA) | Leaves seen |\n|---|---|---|---|\n'+'\n'.join(L)+'\n')
print(len(seen),'books',pages,'images')
