import subprocess,json,time,os,sys
for i in open('pri.txt').read().split():
    o=f'tx/{i}.txt'
    if os.path.exists(o): continue
    m=subprocess.run(['curl','-s','-m','40',f'https://archive.org/metadata/{i}/files'],capture_output=True).stdout
    try: F=[f['name'] for f in json.loads(m)['result'] if f['name'].endswith('_djvu.txt')]
    except Exception as e: print(i,'no meta',flush=True); time.sleep(3); continue
    time.sleep(1.5)
    if not F: print(i,'no text',flush=True); continue
    import urllib.parse
    r=subprocess.run(['curl','-s','-L','-m','240','-w','%{http_code}','-o',o,f'https://archive.org/download/{i}/'+urllib.parse.quote(F[0])],capture_output=True,text=True).stdout
    if r!='200':
        if os.path.exists(o): os.remove(o)
        if r in('403','429'): sys.exit('STOP '+r)
    print(i,r,os.path.getsize(o) if os.path.exists(o) else '',flush=True); time.sleep(2)
