"""Search the transliterations on the live eBL site: ebl_transliteration_query.py "[GENRE]@SIGNS" ... e.g. "@3 5 2 1". Run in a folder that holds a subfolder tq/. ? = any sign, [a|b] = alternatives.
Waits 10 s between requests (robots.txt). Runs of long alternatives such as "N N N" time out: do not use them."""
import subprocess,json,sys,time,re
U='https://www.ebl.lmu.de/api/fragments/query'
G=None
def run(q,limit=100,off=0):
    r=subprocess.run(['curl','-s','-m','90','-G',U,'--data-urlencode','transliteration='+q,'-d',f'limit={limit}','-d',f'offset={off}']+(['--data-urlencode','genre='+G] if G else []),capture_output=True)
    f='tq/'+re.sub(r'\W+','_',q)[:60]+re.sub(r'\W+','_',G or '')+f'_{off}.json'; open(f,'wb').write(r.stdout); time.sleep(10)
    try: return json.loads(r.stdout)
    except Exception: return {'title':r.stdout[:200].decode('utf8','replace')}
def line(l):
    def tk(t): return t.get('cleanValue') or t.get('value') or ''
    return ' '.join(tk(t) for t in l.get('content',[]))
def show(q,n=12,**k):
    d=run(q,**k); print('##',q,'docs',d.get('totalDocuments'),'matches',d.get('matchCountTotal'),d.get('title',''),str(d.get('description',''))[:200],flush=True)
    for i in d.get('items',[])[:n]:
        m=i['museumNumber']; print(' ','.'.join(x for x in (m['prefix'],m['number'],m['suffix']) if x),'|',i['script']['period'],'|',(i.get('description') or '')[:50],'|',' // '.join(line(l)[:130] for l in (i.get('matchingLinePreview') or {}).get('lines',[])[:3]),flush=True)
if __name__=='__main__':
    for a in sys.argv[1:]:
        g,_,q=a.rpartition('@'); G=g or None; print(g); show(q,n=40)
