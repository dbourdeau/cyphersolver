import re,html,subprocess,time,sys,os
sys.stdout.reconfigure(encoding='utf-8')
rx=re.compile(r'Geheim|[KkCc]r[yi][pt]t?ogr|verschlüssel|entziffert|[Cc]hiffr|Phantasie|unbekannte Schrift|Rune|unlesbar|nicht lesbar|cipher|secret',re.I)
for k in sys.argv[1:]:
    f='desc/'+k.replace('/','_')+'.html'
    if not os.path.exists(f):
        subprocess.run(['curl','-s','-L','-m','45','-A','manuscript-research-script/1.0','-o',f,f'https://www.e-codices.unifr.ch/en/description/{k}']); time.sleep(1.6)
    t=open(f,encoding='utf-8',errors='replace').read(); t=re.sub(r'<script.*?</script>','',t,flags=re.S)
    t=re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',html.unescape(t)))
    print('##',k,len(t)); last=-999
    for m in rx.finditer(t):
        if m.start()-last<250: continue
        last=m.start(); print('  -',t[max(0,m.start()-160):m.end()+200])
