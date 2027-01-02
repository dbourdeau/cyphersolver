import subprocess,re,html,time,json,sys
d,w,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); D={}; T0=time.time()
for k in range(3): D.update(json.load(open(f'{d}/notices_{k}.json',encoding='utf8')))
todo=[]
for k,v in sorted(D.items()):
    t=v['text']; i=t.find('Sous-unités de description')
    if k.startswith('cc1052') or i<0 or 'sans cote sans' not in t[i:]: continue
    c=re.search(r'Pelliot chinois (\d+)',t[300:]).group(1); todo+=[(c,k,s) for s in(1,2)]
for c,k,s in todo[w::n]:
    if time.time()-T0>60: print('LEFT',c,s); continue
    r=subprocess.run(['curl','-sL','-m','20','-A','Mozilla/5.0',f'https://archivesetmanuscrits.bnf.fr/ark:/12148/{k}/ca00000{s}'],capture_output=True).stdout.decode('utf8','replace')
    t=html.unescape(re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',re.sub(r'(?s)<(script|style).*?</\1>','',r))))
    p=t.find('Présentation du contenu'); b=t[p+24:] if p>0 else 'NOPRES '+t[500:900]
    print('##',c,s,re.split('Conditions d.utilisation|Documents de substitution',b)[0][:520]); time.sleep(1.2)
