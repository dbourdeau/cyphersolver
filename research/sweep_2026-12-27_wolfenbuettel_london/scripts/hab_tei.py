# full text of every HSP description (Butzmann etc.) of the books in habhsp.json -> tei/<shelfmark>__<id>.txt
import json,re,subprocess,time,html,os
os.makedirs('tei',exist_ok=True)
for p in json.load(open('habhsp.json')):
    for d in p.get('hspDescriptions') or []:
        f='tei/'+re.sub(r'\W+','_',p['hspObject']['idno-display'])+'__'+d['id'][-6:]+'.txt'
        if os.path.exists(f): continue
        t=subprocess.run(['curl','-s','-m','60','-A','manuscript-research-script/1.0','https://handschriftenportal.de/api/tei/'+d['id']],capture_output=True).stdout.decode('utf8','replace')
        i=t.find('<body'); t=re.sub(r'[ \t]+',' ',html.unescape(re.sub('<[^>]+>',' ',t[max(i,0):]))); open(f,'w',encoding='utf8').write(t); time.sleep(1.2)
print('END')
