"""python pz.py <MS n> <page label> pct w out"""
import sys,json,subprocess,urllib.parse,re,time
sm,lab,pct,w,out=sys.argv[1:6]
i=[l.split('\t')[0] for l in open('pall.lst',encoding='utf8') if l.split('\t')[1].strip()==sm][0]
for x in json.load(open(f'pk/{i}/m.json',encoding='utf8'))['sequences'][0]['canvases']:
    s=x['images'][0]['resource']['service']['@id']; f=urllib.parse.unquote(s).split('/')[-1]
    q=re.match(r'\w+?_(\d+)([a-z]?)(?:_([RV]))?_TC',f)
    if q and f"{int(q[1])}{q[2]}{(q[3] or '').lower()}"==lab:
        print(s,x['width'],x['height'],subprocess.run(['curl','-s','-L','-m','100','-A','Mozilla/5.0','-o',out,'-w','%{http_code}',f'{s}/pct:{pct}/{w},/0/default.jpg'],capture_output=True,text=True).stdout); time.sleep(2)
