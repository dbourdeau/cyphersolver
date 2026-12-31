import subprocess,re,html,json,time,sys
seen={l.split('\t')[0] for l in open('/home/user/cyphersolver/research/sweep_2026-12-27_bnf_greek_early/books_seen.tsv',encoding='utf8')}
try: N=json.load(open('n.json'))
except Exception: N={}
T0=time.time()
for l in open('hits.tsv',encoding='utf8'):
    t,a,c=l.rstrip('\n').split('\t'); s=c.split(' . ')[0].strip()
    if s in seen or a in N: continue
    if time.time()-T0>float(sys.argv[1]): print('time'); break
    r=subprocess.run(['curl','-sL','-m','25','-A','manuscript-research-script/1.0','https://archivesetmanuscrits.bnf.fr/ark:/12148/'+a],capture_output=True).stdout.decode('utf8','replace')
    x=html.unescape(re.sub(r'\s+',' ',re.sub(r'<(script|style).*?</\1>|<[^>]*>',' ',r,flags=re.S)))
    j=x.find('Cote : '); N[a]={'s':s,'g':sorted(set(re.findall(r'gallica\.bnf\.fr/ark:/12148/(\w+)',r))),'d':x[j:j+260]}
    json.dump(N,open('n.json','w'),ensure_ascii=False); time.sleep(1.5)
print(len(N))
for v in list(N.values())[:6]: print(v)
