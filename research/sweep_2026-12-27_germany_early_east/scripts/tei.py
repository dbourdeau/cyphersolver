# descriptions from the Handschriftenportal for this lane's books, 1 per 2 s
import json,re,os,subprocess,time,sys
sys.stdout.reconfigure(encoding='utf-8')
d=json.load(open('early.json',encoding='utf-8'))
for k,x in d.items():
    if not re.match('Leipzig|Dresden|Halle|Rostock|Weimar|N.rnberg|Hannover|Bremen|Stralsund|Freiberg',x['city'] or ''): continue
    f=f'east_extra/tei/{k}.xml'
    if os.path.exists(f): continue
    time.sleep(2); r=subprocess.run(['curl','-s','-L','-m','60','-A','manuscript-research-script/1.0','-o',f,'-w','%{http_code} %{size_download}',f'https://handschriftenportal.de/api/tei/{k}'],capture_output=True,text=True)
    print(x['sh'],r.stdout,flush=True)
    if r.stdout[:3] in('403','429'): sys.exit('BLOCKED')
