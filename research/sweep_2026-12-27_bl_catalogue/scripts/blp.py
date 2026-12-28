import json,re,subprocess,time,html,os,sys
sys.stdout.reconfigure(encoding='utf8')
S=json.load(open('blq.json',encoding='utf8'))
W=['Add MS 21917','Add MS 46487','Burney MS 179','Egerton MS 2900','Royal MS 11 A VII','Royal MS 12 E VIII','Or 2579','Sloane MS 351','Royal MS 12 C VI','Burney MS 136','Royal MS 18 A XIII','Add MS 34248','Egerton MS 3721','Harley MS 2399','Harley MS 46','Add MS 4951, f 171r','Egerton MS 2785','Egerton MS 2785, ff 1r-8r','Add MS 5468, f 226v','Add MS 25881, ff 99v-108v','Add MS 41086','Harley MS 5599','Or 9861','Or 10619','Add MS 9398','Or 2091','Harley MS 7586 A','Or 13085 C','Sloane MS 1360','Royal MS 8 D I','Royal MS 12 B XXV','Harley MS 3542','Cotton MS Vitellius E XVIII']
for i,d in S.items():
    if d.get('reference') not in W: continue
    f=f'blp/{i}.htm'
    if not os.path.exists(f): subprocess.run(['curl','-s','-m','60','-A','manuscript-research-script/1.0','-o',f,'https://searcharchives.bl.uk/catalog/'+i]); time.sleep(2.5)
    t=open(f,encoding='utf8',errors='replace').read(); x=re.sub(r'\s+',' ',html.unescape(re.sub(r'<script.*?</script>|<[^>]+>',' ',t,flags=re.S)))
    H=[x[max(0,m.start()-160):m.end()+220] for m in re.finditer(r'c[iy]pher|cryptic|cryptog|secret writ|undeciph|encoded|unidentified script|secret char',x,re.I)]
    print('##',d['reference'],d.get('date_range'),'IMG' if d['img'] else '',' // '.join(H[:3])[:900] or '-',flush=True)
