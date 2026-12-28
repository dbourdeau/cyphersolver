"""Page the opening and closing leaves of digitised Bodleian Greek volumes, one request at a time via paced_get.py.
usage: /usr/bin/python3 endleaves_get.py <tei_index.json> <rawdir> <shelf-regex> [maxvols] [first] [last] [width]
Per volume: manifest -> skip covers, spine, edges, colour charts -> first N and last M leaf canvases at <width> px.
Writes <rawdir>/log.tsv: shelf, object, ncanvases, label, image id, file, status."""
import sys,json,re,subprocess,os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'fetch.py')
idx,raw,rx=sys.argv[1:4]; maxv=int(sys.argv[4]) if len(sys.argv)>4 else 999
NF=int(sys.argv[5]) if len(sys.argv)>5 else 6; NL=int(sys.argv[6]) if len(sys.argv)>6 else 6; W=sys.argv[7] if len(sys.argv)>7 else '1000'
SKIP=re.compile(r'cover|spine|edge|head|tail|colou?r|scale|ruler|binding|clasp|box|slip|label',re.I)
R=[r for r in json.load(open(idx)) if r['objects'] and re.search(rx,r['shelf'])]
def num(s):
    m=re.search(r'(\d+)',s); return int(m.group(1)) if m else 0
R.sort(key=lambda r:num(r['shelf']))
os.makedirs(raw+'/manifests',exist_ok=True); os.makedirs(raw+'/leaves',exist_ok=True)
log=open(raw+'/log.tsv','a',encoding='utf8')
def get(u,o):
    if os.path.exists(o) and os.path.getsize(o)>3000: return 'have'
    r=subprocess.run(['/usr/bin/python3',P,u,o],capture_output=True,text=True)
    out=(r.stdout+r.stderr).strip().replace('\n',' ')
    if r.returncode==2 or 'STOPPED' in out: print('STOP',out,flush=True); sys.exit(2)
    if r.returncode==3 or 'PAUSED' in out: print('PAUSE',out,flush=True); sys.exit(3)
    return out[:60]
done=0
for r in R:
    if done>=maxv: break
    slug=re.sub(r'[^A-Za-z0-9]+','_',r['shelf'].replace('MS. ','')).strip('_')
    for obj in r['objects'][:1]:
        mf=f'{raw}/manifests/{slug}.json'
        st=get(f'https://iiif.bodleian.ox.ac.uk/iiif/manifest/{obj}.json',mf)
        try: C=json.load(open(mf))['sequences'][0]['canvases']
        except Exception: log.write(f"{r['shelf']}\t{obj}\t0\t\t\t\tno manifest {st}\n"); continue
        L=[c for c in C if not SKIP.search(str(c.get('label','')))]
        if NL==0: pick=L
        else:
            isf=lambda c: re.match(r'fol\.? ?\d',str(c.get('label','')),re.I) or re.match(r'p\.? ?\d',str(c.get('label','')),re.I)
            F=[i for i,c in enumerate(L) if isf(c)]
            if F:
                a,b=F[0],F[-1]; NB=int(os.environ.get("NB","4")); front=L[:a][-NB:]; back=L[b+1:][:NB]
                pick=front+L[a:a+NF]+[c for c in L[max(a+NF,b+1-NL):b+1]]+back
            else: pick=L[:NF]+L[-NL:]
            seen=set(); pick=[c for c in pick if not (id(c) in seen or seen.add(id(c)))]
        for c in pick:
            iid=c['images'][0]['resource']['service']['@id']
            lab=re.sub(r'[^A-Za-z0-9]+','_',str(c['label'])).strip('_')
            o=f'{raw}/leaves/{slug}__{lab}.jpg'
            s=get(f'{iid}/full/{W},/0/default.jpg',o)
            log.write(f"{r['shelf']}\t{obj}\t{len(C)}\t{c['label']}\t{iid}\t{o}\t{s}\n"); log.flush()
    done+=1; print('vol',done,r['shelf'],len(C),flush=True)
print('done',done)
