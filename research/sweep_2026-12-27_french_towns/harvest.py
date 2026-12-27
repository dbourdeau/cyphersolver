import subprocess,json,time,sys,os
out={}
for c in ["05e s.","06e s.","07e s.","08e s.","09e s.","10e s.","11e s."]:
    p=1
    while True:
        r=subprocess.run(["curl","-s","-m","110","-G","https://api.irht.cnrs.fr/manuscripts","--data-urlencode","country[]=France","--data-urlencode","dating[]="+c,"-d",f"imagesOnline=1&nbPerPage=200&mode=full&page={p}"],capture_output=True).stdout
        try: a=json.loads(r)
        except Exception as e: print(c,p,'ERR',r[:200]); break
        for m in a['data']: out[m['id']]=m
        print(c,p,len(a['data']),a['nbResults'],len(out),flush=True)
        json.dump(list(out.values()),open(sys.argv[1],'w'))
        time.sleep(2)
        if p*200>=a['nbResults'] or not a['data']: break
        p+=1
