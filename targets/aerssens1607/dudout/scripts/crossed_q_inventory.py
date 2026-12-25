"""Crossed-q inventory (20 Dec 2026): for every sign transcribed q on views 112-114, whether a or m gives the longer match with the 1607 gloss of the row and its neighbours. Decode-based, not an image check. usage (from dudout/): python3 -I scripts/crossed_q_inventory.py crossed_q_inventory_2026-12-20.tsv"""
import importlib.util,collections,csv,sys
spec = importlib.util.spec_from_file_location('al', __file__.replace('crossed_q_inventory.py','rowsload.py')); al = importlib.util.module_from_spec(spec); spec.loader.exec_module(al)
tab = {r['jeton']: r['valeur'] for r in csv.DictReader(open('decode_table_v3.tsv'), delimiter='\t') if r['valeur'] not in ('∅', '') and int(r['n']) >= 2}
G={}
rows=al.load('.',['a112','a113','a114','a116','a117','a118'])
for p,k,toks,letters,words in rows: G[(p,k)]=''.join(w for w,_,_ in words)
out=[]
for p,k,toks,letters,words in rows:
    g=G.get((p,k-1),'')+G[(p,k)]+G.get((p,k+1),'')
    dec=[tab.get(t,'?') if not al.is_num(t) else '#' for t,x in toks]
    for i,(t,x) in enumerate(toks):
        if t!='q': continue
        def win(v,w=3):
            L=dec[:]; L[i]=v
            left=''.join(L[max(0,i-w):i]); right=''.join(L[i+1:i+1+w])
            return left+v+right
        sc={}
        for v in ('a','m'):
            best=0
            for w in (4,3,2):
                s=win(v,w)
                if '#' in s or '?' in s: continue
                # longest substring containing v found in gloss
                L=dec[:]; L[i]=v
                for a in range(max(0,i-w),i+1):
                    for b in range(i+1,min(len(L),i+1+w)+1):
                        sub=''.join(L[a:b])
                        if '#' in sub or '?' in sub: continue
                        if sub in g and len(sub)>best: best=len(sub)
            sc[v]=best
        verdict='m' if sc['m']>sc['a']+1 else ('a' if sc['a']>sc['m']+1 else 'undecided')
        ctx=''.join(dec[max(0,i-6):i])+'<q>'+''.join(dec[i+1:i+7])
        out.append((p,k,int(x),verdict,sc['a'],sc['m'],ctx))
c=collections.Counter((o[0][:4] in('a112','a113','a114'),o[3]) for o in out)
print(c)
w=csv.writer(open(sys.argv[1],'w'),delimiter='\t'); w.writerow(['page','row','x','sense','match_a','match_m','context'])
for o in out:
    if o[0] in ('a112','a113','a114'): w.writerow(o)
