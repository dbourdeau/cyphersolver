"""Pairs for the BUILD telegrams only (mssEC 16 build set; mssEC 22 No. 10 telegrams that are not copies of a held one)."""
import sys,csv,difflib,re; sys.path.insert(0,'output/cipher_no10_2026-12-22')
from ledger import *; import align
O='output/cipher_no10_2026-12-22/'
R={r['id']:r for r in csv.DictReader(open(O+'scores.tsv'),delimiter='\t')}
held=[r for r in R.values() if r['set']=='held']; TT={t['id']:t for n in ('mssEC16','mssEC22') for t in telegrams(n)}
def copy_of_held(t):
    w=align.norm(t['text']); s=R.get(t['id'])
    for h in held:
        if s and float(h['coverage'])>=.35 and float(s['coverage'])>=.35 and h['volume']==s['volume'] and abs(int(h['pos'])-int(s['pos']))<60: return h['id']
        hw=align.norm(TT[h['id']]['text']); m=sum(b.size for b in difflib.SequenceMatcher(None,w,hw,autojunk=False).get_matching_blocks() if b.size>=2)
        if m>=.45*min(len(w),len(hw)): return h['id']
    return ''
ex=[];rows=[];out=[]
for i,r in R.items():
    if r['book']!='10' or r['set']=='held' or float(r['coverage'])<.35: continue
    t=TT[i]
    if i.startswith('22-'):
        c=copy_of_held(t)
        if c: ex.append((i,c)); continue
    w=align.norm(t['text']); f=align.find(w)[0]; win=f[3]; bl=[b for b in difflib.SequenceMatcher(None,w,win,autojunk=False).get_matching_blocks() if b.size>=2]
    a,b=bl[0],bl[-1]; P=[p for p in align.pairs(w,win)]
    P=[(x,y) for x,y in P if x.replace(' ','')!=y.replace(' ','') and difflib.SequenceMatcher(None,x.replace(' ',''),y.replace(' ','')).ratio()<.72 and not(len(x.split())>5)]
    for x,y in P: rows.append((i,t['pages'][0],r['volume'],x,y))
    out.append(f"{i} {t['pages'][0][5:]} {r['volume'][:8]} {f[0]}\n  H| {' '.join(w[:a.a+1])} || {' '.join(win[max(0,a.b-26):a.b+1])}\n  P| "+'; '.join(f'{x}={y}' for x,y in P)+f"\n  T| {' '.join(w[b.a+b.size-1:])} || {' '.join(win[b.b+b.size-1:b.b+b.size+14])}")
open(O+'build_pairs.tsv','w').write('id\tpage\tvolume\tledger\tprinted\n'+'\n'.join('\t'.join(r) for r in rows)+'\n')
open(O+'tmp/build_view.txt','w').write('\n'.join(out)); open(O+'excluded_copies_of_held.tsv','w').write('id22\theld16\n'+'\n'.join('\t'.join(e) for e in ex)+'\n')
print(len(out),'telegrams',len(rows),'pairs; excluded copies of held:',len(ex))
