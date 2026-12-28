# q.py text : plain q= search with images online, prints id + shelfmark
import subprocess,json,sys,time
for q in sys.argv[1:]:
    time.sleep(3)
    r=subprocess.run(["curl","-s","-m","100","-w","\n%{http_code}","-G","https://api.irht.cnrs.fr/manuscripts","--data-urlencode","q="+q,"-d","nbPerPage=10&page=1"],capture_output=True).stdout.decode('utf8','replace')
    b,c=r.rsplit('\n',1)
    try: a=json.loads(b); print(q,c,a['nbResults'],[(m['id'],m['shelfmark']['identifier'],m.get('dating')) for m in a['data']][:6])
    except Exception as e: print(q,c,'no json'); sys.exit()
