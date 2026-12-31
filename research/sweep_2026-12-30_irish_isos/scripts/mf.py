import subprocess,json,time,os
UA='manuscript-research-script/1.0'
def g(u,o):
    r=subprocess.run(['curl','-sL','-m','60','-A',UA,'-o',o,'-w','%{http_code}',u],capture_output=True,text=True).stdout; time.sleep(2.5); return r
for m in ['KINGS_MS_12','RIA_MS_23_E_29','RIA_MS_D_i_3','RIA_MS_24_P_33','RIA_MS_23_D_4','RIA_MS_C_iv_3']:
    u=f'https://www.isos.dias.ie/static/manifests/{m}.json'
    for k in range(3):
        c=g(u,m+'.json'); print(m,c)
        if c in('200','403','404','429'): break
    try: d=json.load(open(m+'.json'))
    except Exception as e: print('  bad',repr(e)[:100]); continue
    C=d['sequences'][0]['canvases'] if 'sequences' in d else d['items']
    lab=[c['label'] if isinstance(c['label'],str) else str(c['label']) for c in C]
    print('  ',len(C),lab[:6],lab[-3:]); print('  ',json.dumps(C[5])[:500])
