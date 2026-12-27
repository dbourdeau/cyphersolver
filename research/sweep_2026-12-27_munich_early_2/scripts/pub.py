# rebuild README.md and seen.tsv of both sweep folders from head_*.md, done.txt, the image folders and view.txt
import os,re,glob,shutil,time
S='C:/Users/dbour/AppData/Local/Temp/claude/s/525473020022/scratchpad/'; R='C:/Users/dbour/cypher-wt-oldest/research/'
M=R+'sweep_2026-12-27_munich_early_2/'; G=R+'sweep_2026-12-27_goodspeed/'
def nums(ds): return ','.join(ds)
# Munich
state=set(open(S+'w3_mu/sheeted_mu.txt',encoding='utf-8').read().split('\n'))
rows=[]; ni=0; seen=set()
for l in open(S+'w3_mu/done.txt',encoding='utf-8'):
    f=l.rstrip('\n').split('\t')
    if len(f)<4 or f[0] in seen: continue
    d=glob.glob(S+'w3_mu/img/*_'+f[0])
    im=sorted(os.path.basename(x)[:-4] for x in glob.glob(d[0]+'/*.jpg')) if d else []
    if not im: continue
    seen.add(f[0]); ni+=len(im); rows.append('\t'.join([f[1],'bsb'+f[0],f[2],f[3],f[4] if len(f)>4 else '',' '.join(str(int(x)) for x in im)]))
open(M+'seen.tsv','w',encoding='utf-8',newline='\n').write('shelfmark\tscan\tdate\ttitle\timages in book\timages seen\n'+'\n'.join(rows)+'\n')
ns=len(glob.glob(S+'w3_mu/sheets/mu_*.jpg')); nb=len(glob.glob(S+'w3_mu/sheets/mublank_*.jpg'))
h=open(S+'w3_mu/head_mu.md',encoding='utf-8').read().replace('{BOOKS}',str(len(rows))).replace('{IMAGES}',str(ni)).replace('{SHEETS}',str(ns)).replace('{BLANK}',str(nb)).replace('{TIME}',time.strftime('%H:%M'))
open(M+'README.md','w',encoding='utf-8',newline='\n').write(h)
print('mu',len(rows),ni,ns,nb)
rows=[];ni=0
for d in sorted(glob.glob(S+'w3_gs/img/*')):
    k=os.path.basename(d); im=sorted((lambda q:int(q.group(1))+(1 if q.group(2) else 0))(re.search(r'(\d+)(_x)?\.jpg$',x)) for x in glob.glob(d+'/*.jpg'))
    if not im: continue
    ni+=len(im); t=''
    p=S+'w3_gs/d/'+k+'.html'
    if os.path.exists(p):
        m=re.search(r'<title>(.*?)</title>',open(p,encoding='utf-8',errors='replace').read(),re.S); t=re.sub(r'\s+',' ',m.group(1)).strip() if m else ''
    rows.append(f"{k}\t{t}\t{'coordinator' if k<='0128' else 'this lane'}\t{' '.join(map(str,im))}")
open(G+'seen.tsv','w',encoding='utf-8',newline='\n').write('Goodspeed MS\ttitle\tviewed by\timages seen (number in the IIIF id)\n'+'\n'.join(rows)+'\n')
ns=len(glob.glob(S+'w3_gs/sheets/gs2_*.jpg')); nb=len(glob.glob(S+'w3_gs/sheets/gs2blank_*.jpg'))
nl=sum(1 for r in rows if 'this lane' in r)
h=open(S+'w3_mu/head_gs.md',encoding='utf-8').read().replace('{BOOKS}',str(nl)).replace('{ALL}',str(len(rows))).replace('{IMAGES}',str(ni)).replace('{SHEETS}',str(ns)).replace('{BLANK}',str(nb)).replace('{TIME}',time.strftime('%H:%M'))
open(G+'README.md','w',encoding='utf-8',newline='\n').write(h); print('gs',nl,len(rows),ni,ns,nb)
for f in 'mends2.py mends3.py sheets3.py go.sh l.sh z.py hsp.py hspterm.py hspterm2.py hsptext.py join.py desc.py ocr.py tei.sh man.py pub.py'.split():
    if os.path.exists(S+'w3_mu/'+f): shutil.copy(S+'w3_mu/'+f,M+'scripts/'+f)
for f in 'gs.py sheets3.py z.py more.py jobs.sh'.split():
    if os.path.exists(S+'w3_gs/'+f): shutil.copy(S+'w3_gs/'+f,G+'scripts/'+f)
