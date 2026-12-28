# README.md = head.md + table of books seen (from sheeted_img.txt) ; run after each batch viewed
import os,re,json,collections,sys,shutil
R=sys.argv[1]; info={r[0].replace('/','-'):r for r in json.load(open('early2.json',encoding='utf-8'))}
S=collections.OrderedDict()
for l in open('sheeted_img.txt',encoding='utf-8').read().splitlines():
    p=re.split(r'[\\/]',l); lab=p[2][5:-4]
    if re.search('card|view|ruler|digital|tail|head|profil',lab,re.I): continue
    S.setdefault(p[1],[]).append((p[2][:4],lab))
def rng(L):
    L=[x[1] for x in sorted(L)]; return ' '.join(L)
t=open('head.md',encoding='utf-8').read().replace('@BOOKS@',str(len(S))).replace('@IMGS@',str(sum(map(len,S.values()))))
t+='\n## Books seen\n\nLabels are the library\'s own; blank pages are included in the count but were not put on a sheet.\n\n| Shelfmark (e-codices id) | Date | Images | Leaves |\n|---|---|---|---|\n'
for ms in sorted(S): t+=f"| {ms} | {info.get(ms,['','','?'])[2]} | {len(S[ms])} | {rng(S[ms])} |\n"
open(R+'/README.md','w',encoding='utf-8',newline='\n').write(t)
os.makedirs(R+'/scripts',exist_ok=True)
for f in ('ends.py','ends2.py','ends3.py','mksheets.py','pg.py','cr.py','srch3.py','srch2.py','mkreadme.py','harv.py','early.py'):
    if os.path.exists('scripts/'+f): shutil.copy('scripts/'+f,R+'/scripts/'+f)
print(len(S),sum(map(len,S.values())))
