# cipher wording in 17th-19th c. Latin catalogues; tolerant of long s read as f, and of broken spacing
import re,sys,os
S='[sf]'
R=re.compile(r"(?i)arcan[iao][sf]? ?(?:li?t|cha|no|\w+ li?t|\w+ cha)|(?:li?t+eri[sf]|characterib\w+|charactere|noti[sf]|[sf]igni[sf]|alphabeto) (?:quibu[sf]dam )?(?:arcan|occult|[sf]ecret|ignot|in[sf]olit|my[sf]tic|inu[sf]itat|my[sf]terio|fict|barbar|peregrin)|(?:occult|[sf]ecret|ignot|in[sf]olit|my[sf]tic|inu[sf]itat|fict)i[sf] (?:li?t+er|charact|noti)|cryptogra|[sf]teganogra|(?:per)?[sf]picaciori|extrican|enodand|\bzifr|\bcifr|\bciphr|legi non po(?:tui|te)|legere non po(?:tui|te)|nequi?v?i legere|a[sf]{2}equi non")
for f in sys.argv[1:]:
    if not os.path.exists(f): print('MISSING',f); continue
    t=open(f,encoding='utf8',errors='replace').read(); t=re.sub(r'-\s*\n+\s*','',t); t=re.sub(r'\s+',' ',t); last=-999;o=[]
    for m in R.finditer(t):
        if m.start()-last<200: continue
        last=m.start(); o.append((m.group(0),m.start(),t[max(0,m.start()-260):m.end()+260]))
    print('=====',os.path.basename(f)[:50],len(t),len(o))
    for g,p,c in o: print('  [%s @%d] %s'%(g,p,c))
