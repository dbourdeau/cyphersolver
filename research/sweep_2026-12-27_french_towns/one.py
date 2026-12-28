# one.py idx id : manifests of one manuscript into dl/man under a private index (9xxx)
import json,subprocess,sys,time
i,mid=sys.argv[1:3]
def g(u,p):
    for k in range(3):
        time.sleep(3)
        c=subprocess.run(['curl','-s','-L','-m','60','-o',p,'-w','%{http_code}',u],capture_output=True,text=True).stdout
        if c=='200': return True
        print(u,c)
        if c in('403','429'): sys.exit('blocked')
        time.sleep(15)
g(f'https://api.irht.cnrs.fr/manuscripts/{mid}/reproductions',f'dl/man/{i}.rep.json')
for r in json.load(open(f'dl/man/{i}.rep.json',encoding='utf8')):
    print(r['subject'],r['process_type'],bool(r.get('manifest_url')))
    if r.get('manifest_url') and g(r['manifest_url'],f"dl/man/{i}.{r['id']}.json"):
        c=json.load(open(f"dl/man/{i}.{r['id']}.json",encoding='utf8'))['sequences'][0]['canvases']; print(len(c),[x['label'] for x in c][:60])
