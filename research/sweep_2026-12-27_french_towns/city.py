import subprocess,json,sys,time,re
city,per,pat=sys.argv[1:4]; p=1
while p<20:
    r=subprocess.run(["curl","-s","-m","100","-w","\n%{http_code}","-G","https://api.irht.cnrs.fr/manuscripts","--data-urlencode","country[]=France","--data-urlencode","city[]="+city,"--data-urlencode","dating[]="+per,"-d",f"imagesOnline=1&nbPerPage=50&page={p}"],capture_output=True).stdout.decode('utf8','replace')
    b,c=r.rsplit('\n',1)
    if c!='200': print('code',c); break
    a=json.loads(b)
    for m in a['data']:
        if re.search(pat,m['shelfmark']['identifier']): print(m['id'],m['shelfmark']['identifier'],m.get('dating'))
    if p==1: print(a['nbResults'])
    if p*50>=a['nbResults']: break
    p+=1; time.sleep(3)
