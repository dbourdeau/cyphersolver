import sys,json,re
from urllib.parse import urlencode
from locfetch import fetch
def search(q,ops='PHRASE',a=None,b=None,sp=1,c=50,extra=None):
    d={'q':q,'dl':'page','ops':ops,'fo':'json','c':c,'sp':sp,'at':'results,pagination'}
    if a: d['start_date']=a; d['end_date']=b; d['dates']=None; d.pop('dates')
    if extra: d.update(extra)
    b=fetch('https://www.loc.gov/collections/chronicling-america/?'+urlencode(d),'json')
    return json.loads(b) if b else None
if __name__=='__main__':
    r=search(*sys.argv[1:])
    print(r and r['pagination'].get('of'))
    for x in (r or {}).get('results',[])[:4]: print(json.dumps(x)[:2500]); print()
