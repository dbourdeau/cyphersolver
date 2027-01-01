"""Tests values proposed elsewhere against the ledgers of other dispatches.
usage: python3 test_values.py key_additions.tsv key.tsv out.tsv out_numbers.tsv number,number,... ledger.tsv ...
Codes: every use, with the word that the clear of the time has at that place (the ledger's word if the clear has none there).
 agrees = the proposed value and that word have the same stem (first four letters, umlauts and endings apart).
Numbers: does the word come out right with the letter of the key, or with the number as a null? The rest of the word is left as it is."""
import sys,re,unicodedata
from build_ledger import norm,stem,cut
from decode import load,NULL
add,fkey,o1,o2,nums=sys.argv[1:6]; key=load(fkey)
R=[]
for f in sys.argv[6:]: R+=[l.split('\t') for l in open(f,encoding='utf8').read().splitlines()[1:]]
flat=lambda s:norm(''.join(c for c in unicodedata.normalize('NFD',s) if c!='\u0308'),1)
out=[]
for l in open(add,encoding='utf8').read().splitlines()[1:]:
    c,kind,v,uses,status,ev=(l.split('\t')+['']*6)[:6]
    if c.isdigit(): continue
    want=[flat(x) for x in re.sub(r'\(.*?\)|-','',v).split()]
    hits=[]
    for r in R:
        if c in r[4].split():
            W=[flat(x) for x in (r[7] or r[3].replace('_',' ')).split()]+[flat(r[3].replace('_',''))]
            ok=any(w[:max(3,min(4,len(a)))]==a[:4] or w==a or (len(a)>=3 and a[:4] in w) for a in want for w in W)
            n=[x for x in r[4].split() if x in key and key[x] or (x not in key and x!=c and not(len(x)==3 and x[:2] in NULL))]
            hits.append((ok,r))
    if not hits: continue
    a=sum(h[0] for h in hits)
    out.append([c,v,uses,str(len(hits)),str(a),'agrees' if a==len(hits) else 'does not agree' if a==0 else 'mixed',
       '; '.join(f"{h[1][1]} {h[1][2]} {h[1][3].replace('_',' ')}"+(f" (clear: {h[1][7]})" if h[1][7] and norm(h[1][7])!=norm(h[1][3].replace('_','')) else '')+('' if h[1][7] else ' (not in the clear at this place)') for h in hits)])
open(o1,'w',encoding='utf8').write('code\tproposed_value\tuses_in_9_and_10\tuses_here\tagree\tresult\tplaces\n'+'\n'.join('\t'.join(x) for x in out)+'\n')
N=[]
for n in nums.split(','):
    T={'null':[],'letter':[],'neither':[],'both':[]}
    for r in R:
        g=r[4].split()
        if n not in g or r[3][0]=='<': continue
        def show(null): return ''.join(norm(key.get(x,'')) for x in g if x!=n or not null)
        w=norm(r[3]); col=lambda s:re.sub(r'(.)\1+',r'\1',s)
        # letters only: code words of the ledger word are kept as they are
        rest=[x for x in g if not x.isdigit() and x not in key and not(len(x)==3 and x[:2] in NULL)]
        code=[x for x in g if not x.isdigit() and key.get(x)]
        def fits(null):
            lets=''.join(norm(key.get(x,'')) for x in g if x.isdigit() and not(x==n and null))
            if rest or code:
                i=iter(w); return all(c in i for c in lets) and (bool(rest) or any(norm(key[code[0]])[:k]+lets in (w,) or w.startswith(norm(key[code[0]])[:3]) for k in range(3,30)))
            return lets==w
        a,b=fits(False),fits(True); T['both' if a and b else 'letter' if a else 'null' if b else 'neither'].append(f'{r[1]} {r[2]} {r[3]}')
    N.append([n,key.get(n,'') or 'null',str(sum(map(len,T.values())))]+[str(len(T[k])) for k in('null','letter','both','neither')]+[' | '.join(f'{k}: '+', '.join(T[k]) for k in('null','letter','both','neither') if T[k])])
open(o2,'w',encoding='utf8').write('number\tin_the_key\tuses\tright_only_as_null\tright_only_as_the_letter\tright_either_way\tright_neither_way\tplaces\n'+'\n'.join('\t'.join(x) for x in N)+'\n')
