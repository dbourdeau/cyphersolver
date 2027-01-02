import subprocess,re,html,time,json,sys
d=sys.argv[1]; T0=time.time(); out={}
def curl(*a): return subprocess.run(['curl','-s','-m','30','-b',d+'/jar','-c',d+'/jar','-A','Mozilla/5.0',*a],capture_output=True).stdout.decode('utf8','replace')
U='https://archivesetmanuscrits.bnf.fr/'
curl(U)
for t in sys.argv[2:]:
    if time.time()-T0>45: print('SKIPPED (time)',t); continue
    r=curl('--data-urlencode','TEXTE_LIBRE_INPUT='+t,'-d','DOC_NUMERISE_INPUT_RADIO=all_docs',U+'resultatRechercheSimple.html')
    n=re.search(r'(\d[\d\s]*)\s*r(?:é|&eacute;)sultats?\s+sur',re.sub(r'<[^>]*>',' ',r))
    time.sleep(2)
    if n: r=curl(U+'resultatRechercheSimple.html?nbResultParPage=100&pageEnCours=1') or r
    links=[(a.split('12148/')[1],html.unescape(re.sub(r'\s+',' ',re.sub('<[^>]*>',' ',c))).strip()) for a,c in re.findall(r'<a[^>]+href="([^"]*ark:/12148/cc[^"]*)"[^>]*>(.*?)</a>',r,re.S)]
    out[t]={'n':n.group(1).strip() if n else ('0/none' if r else 'FAIL'),'links':links}
    print('##',t,'|',out[t]['n'],'| shown',len(links))
    for l in links[:60]: print('  ',l[0],l[1][:150])
    time.sleep(2)
json.dump(out,open(d+'/bam.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
