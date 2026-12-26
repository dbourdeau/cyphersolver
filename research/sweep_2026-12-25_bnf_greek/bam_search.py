import subprocess,sys,re,html,time,json
b=sys.argv[1]; T0=time.time(); out={}
def curl(*a): return subprocess.run(['curl','-s','-m','20','-b','jar'+b,'-c','jar'+b,'-A','Mozilla/5.0',*a],capture_output=True).stdout.decode('utf8','replace')
curl('https://archivesetmanuscrits.bnf.fr/')
for t in sys.argv[2:]:
    if time.time()-T0>48: print('SKIPPED (time)',t); continue
    r=curl('--data-urlencode','TEXTE_LIBRE_INPUT='+t,'-d','DOC_NUMERISE_INPUT_RADIO=all_docs','https://archivesetmanuscrits.bnf.fr/resultatRechercheSimple.html')
    n=re.search(r'(\d[\d\s]*)\s*r(?:é|&eacute;)sultats?\s+sur',re.sub(r'<[^>]*>',' ',r))
    links=[(a.split('12148/')[1],html.unescape(re.sub(r'\s+',' ',re.sub('<[^>]*>',' ',c))).strip()) for a,c in re.findall(r'<a[^>]+href="([^"]*ark:/12148/cc[^"]*)"[^>]*>(.*?)</a>',r,re.S)]
    g=[l for l in links if re.search(r'\bgrec\b|Coislin|Smith-Lesou',l[1])]
    out[t]={'n':n.group(1).strip() if n else ('0' if r else 'FAIL'),'links':links}
    print('##',t,'|',out[t]['n'],'| shown',len(links),'greek',len(g))
    for l in g[:25]: print('   ',l[0],l[1][:110])
    time.sleep(0.6)
json.dump(out,open(f'out_{b}.json','w',encoding='utf8'),ensure_ascii=False)
