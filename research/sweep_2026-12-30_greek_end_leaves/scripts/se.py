import subprocess,re,html,sys,time
for t in sys.argv[1:]:
    r=subprocess.run(['curl','-s','-m','90','-b','jar','-c','jar','-A','manuscript-research-script/1.0','--data-urlencode','TEXTE_LIBRE_INPUT='+t,'-d','DOC_NUMERISE_INPUT_RADIO=all_docs','https://archivesetmanuscrits.bnf.fr/resultatRechercheSimple.html'],capture_output=True).stdout.decode('utf8','replace')
    L=[(a,re.sub(r'\s+',' ',re.sub('<[^>]*>',' ',html.unescape(c))).strip()[:90]) for a,c in re.findall(r'<a[^>]+href="[^"]*ark:/12148/(cc[^"/?]*)[^"]*"[^>]*>(.*?)</a>',r,re.S)]
    G=[l for l in L if re.match(r'(Suppl.{1,8} )?(G|g)rec|Coislin',l[1])]
    open('hits.tsv','a').write(''.join(f'{t}\t{a}\t{c}\n' for a,c in G)); print('##',t,len(L),len(G)); print('  ',[g[1][:18] for g in G[:4]]); time.sleep(2)
