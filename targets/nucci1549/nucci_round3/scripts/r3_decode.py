"""Decode with the round-3 frozen table (Claude Opus 5.5, 28 Nov 2026). '4^ 5' -> per; unknown symbol -> '?'.
Usage: r3_decode.py PAGE [--lines] [--table FILE]"""
import sys,os,json,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import r3_lib as L
def load(fn=None):
    j=json.load(open(fn or os.path.join(L.R3,'table_r3_frozen.json'))); return j['table'],j.get('pair_rules',{})
def units(toks,table,rules):
    out=[];k=0
    while k<len(toks):
        if k+1<len(toks) and f'{toks[k]} {toks[k+1]}' in rules: out.append(rules[f'{toks[k]} {toks[k+1]}']); k+=2; continue
        out.append(table.get(toks[k],'?')); k+=1
    return out
EXP={'CHE':'che','PER':'per','VS':'vs','SEX':'sex'}
def text(toks,table,rules): return ''.join(EXP.get(u,u) for u in units(toks,table,rules))
def line_tokens(page):
    p=L.path(page); res=[]
    for l in open(p):
        m=re.match(r'^(L\d+):(.*)',l)
        if not m: continue
        s=m.group(2); s=re.sub(r'\{[^}]*\}','',s); s=re.sub(r'\[([0-9?])/[^\]]*\]',r'\1',s); s=re.sub(r'\[corr:[^>]*>([^\]]*)\]',r'\1',s)
        s=re.sub(r'\[del:[^\]]*\]','',s); s=re.sub(r'\[\?(\d+)\]',lambda m:'?'*int(m.group(1)),s); s=re.sub(r'\[[^\]]*\]','?',s); s=re.sub('[^0-9?^]','',s)
        res.append((m.group(1),[x.group(0).replace('^','')+('^' if '^' in x.group(0) else '') for x in re.finditer(r'[138]\^?[0-9?]\^?|[0-9?]\^?',s)]))
    return res
if __name__=='__main__':
    tf=sys.argv[sys.argv.index('--table')+1] if '--table' in sys.argv else None
    table,rules=load(tf)
    for ln,toks in line_tokens(sys.argv[1]):
        u=units(toks,table,rules)
        print(ln,''.join('['+x.lower()+']' if len(x)>1 else x for x in u))
        if '--lines' in sys.argv:
            k=0;pr=[]
            while k<len(toks):
                if k+1<len(toks) and f'{toks[k]} {toks[k+1]}' in rules: pr.append(f'{toks[k]}{toks[k+1]}=per'); k+=2
                else: pr.append(f'{toks[k]}={table.get(toks[k],"?")}'); k+=1
            print('    ',' '.join(pr))
