import json,sys,glob,os
def walk(n,out):
    if n.get('node')=='d' and n.get('type')=='line-start': out.append([n.get('label',''),[]])
    if n.get('node')=='l' and out:
        f=n.get('f',{}); out[-1][1].append((f.get('form',''),f.get('gw',''),f.get('pos','')))
    for c in n.get('cdl',[]): walk(c,out)
for f in glob.glob(sys.argv[1]+'/**/corpusjson/*.json',recursive=True):
    try: d=json.load(open(f,encoding='utf8'))
    except Exception: continue
    out=[]; walk({'cdl':d.get('cdl',[])},out)
    for lab,w in out: print(os.path.basename(f)[:-5],lab,' '.join(x[0] for x in w),sep='\t')
