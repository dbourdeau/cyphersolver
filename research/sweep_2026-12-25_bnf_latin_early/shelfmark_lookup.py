import subprocess,sys,re,html,time
b=sys.argv[1]; P={'n':'NAL','l':'Latin'}[sys.argv[2]]
def curl(*a): return subprocess.run(['curl','-sL','-m','12','-b','jar'+b,'-c','jar'+b,'-A','Mozilla/5.0',*a],capture_output=True).stdout.decode('utf8','replace')
curl('https://archivesetmanuscrits.bnf.fr/')
for n in sys.argv[3:]:
    r=curl('--data-urlencode',f'TEXTE_LIBRE_INPUT={P} {n}','-d','DOC_NUMERISE_INPUT_RADIO=all_docs','https://archivesetmanuscrits.bnf.fr/resultatRechercheSimple.html')
    L=[(a.split('12148/')[1],html.unescape(re.sub(r'\s+',' ',re.sub('<[^>]*>',' ',c))).strip()) for a,c in re.findall(r'<a[^>]+href="([^"]*ark:/12148/cc[^"]*)"[^>]*>(.*?)</a>',r,re.S)]
    for a,t in L:
        if re.search(rf'{P} [\d-]*\b{n}\b',t):
            p=curl('https://archivesetmanuscrits.bnf.fr/ark:/12148/'+a); x=html.unescape(re.sub(r'\s+',' ',re.sub(r'<(script|style).*?</\1>|<[^>]*>',' ',p,flags=re.S)))
            d=re.findall(r'[IVX]+ ?e(?:-[IVX]+ ?e)? si[eè]cle',x)[:2]; g=re.findall(r'gallica\.bnf\.fr/ark:/12148/(btv1b\w+)',p)[:3]
            print(P,n,a,t[:80],d,g, 'SALOMON' if 'Salomon' in x else ''); break
    else: print(n,'none')
    sys.stdout.flush(); time.sleep(.4)
