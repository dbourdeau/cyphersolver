"""Count uncertain lines, marked (?), in the draft translations of the UD.GAL.NUN texts on kiengi.org.
Usage: kiengi_uncertainty.py WORKDIR   (pages are cached in WORKDIR/kg; robots.txt allows all crawlers)
It measures the translator's doubt, not the number of undeciphered signs."""
import sys
import re,html,subprocess,time,os
os.chdir(sys.argv[1]); os.makedirs('kg',exist_ok=True)
def text(t):
    t=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S)
    t=html.unescape(re.sub(r'<(br|/p|/tr|/div|/li|/h\d)[^>]*>','\n',t));t=re.sub(r'<[^>]+>',' ',t)
    return re.sub(r'\n\s*\n+','\n',re.sub(r'[ \t]+',' ',t))
if not os.path.exists('k_browse.html'): subprocess.run(['curl','-sL','-m','30','https://www.kiengi.org/browse.html','-o','k_browse.html'])
b=open('k_browse.html').read()
sel=[]
sel=re.findall(r'<li><span><a href="(texts/[^"]+)">[^<]*</a> <span class="sub">\(CUT',b)
sel=list(dict.fromkeys(sel));print(len(sel))
for l in sel[:40]:
    f='kg/'+l.split('/')[1]
    if not os.path.exists(f) or os.path.getsize(f)<500: subprocess.run(['curl','-sL','-m','30','https://www.kiengi.org/'+l,'-o',f]); time.sleep(1.5)
for l in sel:
    f='kg/'+l.split('/')[1]
    t=text(open(f,errors='replace').read())
    if 'UD.GAL.NUN orthography' not in t: continue
    tr=t.split('Translation Sources')[-1].split('\n Sources')[0]
    L=[x for x in tr.split('\n') if re.match(r' ?(U?\d+\w?) ',x)]
    q=sum('(?)' in x for x in L);br=sum(bool(re.search('…',x)) for x in L)
    cut=re.search(r'CUT \d+\w*',t);wit=len(re.findall(r'\n \d*\w+ (?:IAS|SF|TSŠ|NTSŠ|OSP)',t))
    ed=re.search(r'Edition: [^\n]{0,260}',t)
    print(cut and cut.group(),'|',l[6:-5],'| lines',len(L),'with (?)',q,'broken',br,'| wit',wit,'|',(ed.group()[-170:] if ed else 'NO EDITION LINE'))
