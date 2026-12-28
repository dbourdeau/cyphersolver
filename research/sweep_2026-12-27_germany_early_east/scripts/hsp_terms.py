# full-text term searches in the Handschriftenportal, objects dated to 1100
import json,subprocess,urllib.parse,time,sys
sys.stdout.reconfigure(encoding='utf-8')
fq=json.dumps({"orig-date-to-facet":{"from":400,"to":1100,"missing":False}},separators=(',',':'))
for q in ['Geheimschrift','Geheimschriften','Kryptogramm','kryptographisch','Chiffre','verschlüsselt','Geheimalphabet','Runen','runisch','Alphabete','griechischen Buchstaben','Punktschrift','unentziffert','nicht entziffert','bfk-Geheimschrift','Vokale','notae','unbekannte Zeichen']:
    r=subprocess.run(['curl','-s','-m','90','https://handschriftenportal.de/api/hspobjects/search?q=%s&rows=60&fq=%s'%(urllib.parse.quote('"'+q+'"'),urllib.parse.quote(fq))],capture_output=True)
    try: d=json.loads(r.stdout.decode('utf-8'))
    except Exception: print(q,'bad',r.stdout[:100]); continue
    print('==',q,d['metadata']['numFound'])
    for p in d['payload'][:60]:
        h=p['hspObject']; print('  ',h.get('settlement-display'),'|',h.get('idno-display'),'|',h.get('orig-date-lang-display'),'|',(h.get('title-display') or '')[:50],'| dig' if p.get('hspDigitizeds') else '')
    if d['payload'] and q=='Geheimschrift': json.dump(d,open('east_extra/hsp_geheim.json','w'))
    time.sleep(2)
