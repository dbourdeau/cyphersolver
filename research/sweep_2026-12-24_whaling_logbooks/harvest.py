import json,subprocess,time,sys
coll=sys.argv[1]; out=[]; page=1
while True:
    r=subprocess.run(['curl','-s','-m','60','--get','https://archive.org/advancedsearch.php','--data-urlencode',f'q=collection:{coll}','--data-urlencode','fl[]=identifier','--data-urlencode','fl[]=title','--data-urlencode','fl[]=description','--data-urlencode','fl[]=date','--data-urlencode','rows=500','--data-urlencode',f'page={page}','--data-urlencode','output=json'],capture_output=True,text=True).stdout
    d=json.loads(r)['response']; out+=d['docs']
    print(coll,page,len(out),d['numFound'],file=sys.stderr)
    if len(out)>=d['numFound'] or not d['docs']: break
    page+=1; time.sleep(3)
json.dump(out,open(f'{coll}.json','w'))
