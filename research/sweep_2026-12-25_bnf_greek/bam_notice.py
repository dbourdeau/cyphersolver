import subprocess,sys,re,html,time
b=sys.argv[1]; pat=sys.argv[2]
def curl(*a): return subprocess.run(['curl','-sL','-m','20','-b','jar'+b,'-c','jar'+b,'-A','Mozilla/5.0',*a],capture_output=True).stdout.decode('utf8','replace')
curl('https://archivesetmanuscrits.bnf.fr/')
for cc in sys.argv[3:]:
    r=curl('https://archivesetmanuscrits.bnf.fr/ark:/12148/'+cc); open(f'n_{cc}.html','w',encoding='utf8').write(r)
    t=html.unescape(re.sub(r'\s+',' ',re.sub(r'<(script|style).*?</\1>|<[^>]*>',' ',r,flags=re.S)))
    print('=====',cc,len(r),set(re.findall(r'gallica\.bnf\.fr/ark:/12148/(\w+)',r)), re.findall(r'Cote : ?.{0,40}',t)[:1])
    for m in list(re.finditer(pat,t,re.I))[:7]: print('  ..',t[max(0,m.start()-200):m.end()+220])
    time.sleep(0.6)
