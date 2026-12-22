import re,sys
from pathlib import Path
H=Path(__file__).resolve().parent.parent; sys.path.insert(0,str(H.parent/'flemming_kirchmann_finish2_2026-12-20/wtk/targets/kirchmann1717/scripts')); a=sys.argv; sys.argv=[a[0],'--no-doubt-rule']
import count_reading as C
pl,st=C.load_key(H/'../flemming_kirchmann_finish2_2026-12-20/wtk/targets/kirchmann1717/keys/R5075_key.tsv')
for l in open(a[1]):
    m=re.match(r'(\d{4}[LR])\t(\w+)\t(.*)',l)
    if not m or not re.search(r'\((fragment, )?(hole|read-slip|read-gloss)\)',m[3]): continue
    f=H/a[2]/f'{m[1]}_settled.tsv'
    t=next(x['numbers'].split() for x in C.rows(f) if x['run_no']==m[2])
    s=''
    for v,i,vals in C.decode(t,pl,st): s+=(v if v and not v.startswith('[') else f' {v} ' if v else '('+t[i]+'='+'/'.join(x or '?' for x in vals)+')')
    print(m[1],m[2],'\n  R',m[3].replace('read-',''),'\n  D',s)
