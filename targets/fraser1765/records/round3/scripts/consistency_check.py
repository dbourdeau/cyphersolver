import re, sys, random, difflib, json
OUT=sys.argv[1]; sys.path.insert(0, OUT+'/scripts')
from wordlist import is_word
PAIRS="AQ BW CG DX EV FY HO IN KS LU MT PR".split()
KEY={}
for p in PAIRS:
    a,b=p.lower(); KEY[a]=b; KEY[b]=a
def parse(path):
    lines={}
    for ln in open(path):
        m=re.match(r'(p\d\d_L\d\d):\s*(.*)$', ln.strip())
        if not m: continue
        lid,txt=m.groups(); words=[]
        for tok in txt.split():
            struck = tok.startswith('{')
            t=tok.strip('{}')
            letters=[]; doubt=False
            for g in re.findall(r'\[[^\]]+\]|[A-Za-z?]', t):
                if g.startswith('['):
                    doubt=True; first=g[1:-1].split('/')[0]
                    letters.extend(list(first) if first!='?' else ['?'])
                else: letters.append(g)
            if not letters: continue
            words.append(dict(raw=tok, first=''.join(letters).lower(), doubt=doubt, struck=struck))
        lines[lid]=words
    return lines
A=parse(OUT+'/helpers/readerE.txt'); B=parse(OUT+'/helpers/readerF.txt')
rows=[]
for lid in sorted(set(A)|set(B), key=lambda s:(s[:3],s)):
    if lid=='p29_L00': continue  # heading, outside test (plan)
    wa,wb=A.get(lid,[]),B.get(lid,[])
    sa=[w['first'] for w in wa]; sb=[w['first'] for w in wb]
    pairs=[]
    if len(wa)==len(wb): pairs=list(zip(range(len(wa)),range(len(wb))))
    else:
        sm=difflib.SequenceMatcher(None,sa,sb,autojunk=False)
        for op,i1,i2,j1,j2 in sm.get_opcodes():
            if op=='equal' or (op=='replace' and i2-i1==j2-j1):
                pairs+=list(zip(range(i1,i2),range(j1,j2)))
            else:
                for i in range(i1,i2): pairs.append((i,None))
                for j in range(j1,j2): pairs.append((None,j))
    for i,j in pairs:
        a=wa[i] if i is not None else None; b=wb[j] if j is not None else None
        struck=(a and a['struck']) or (b and b['struck'])
        testable = a is not None and b is not None and a['first']==b['first'] and '?' not in a['first'] and not struck
        strict = testable and not a['doubt'] and not b['doubt']
        w=a['first'] if testable else None
        dec=''.join(KEY.get(c,'?') for c in w) if w else None
        rows.append(dict(line=lid, A=a['raw'] if a else '-', B=b['raw'] if b else '-', struck=bool(struck), testable=testable, strict=strict, cipher=w, plain=dec, ok=is_word(dec) if dec else None))
T=[r for r in rows if r['testable']]; S=[r for r in rows if r['strict']]
nonstruck=[r for r in rows if not r['struck']]
score=sum(r['ok'] for r in T)/len(T); sscore=sum(r['ok'] for r in S)/len(S)
L='abcdefghiklmnopqrstuvwxy'
rng=random.Random(20261117); ctl=[]
for k in range(1000):
    l=list(L); rng.shuffle(l); m={}
    for i in range(0,24,2): m[l[i]]=l[i+1]; m[l[i+1]]=l[i]
    ctl.append(sum(is_word(''.join(m.get(c,'?') for c in r['cipher'])) for r in T)/len(T))
cs=sorted(ctl)
out=dict(word_slots=len(nonstruck), testable=len(T), strict=len(S), score=score, strict_score=sscore,
         ctl_mean=sum(cs)/1000, ctl_p99=cs[989], ctl_max=cs[-1], ctl_ge_score=sum(c>=score for c in cs))
print(json.dumps(out,indent=1))
json.dump(dict(summary=out, rows=rows), open(OUT+'/data/consistency_check.json','w'), indent=1)
for r in rows:
    flag = ('OK ' if r['ok'] else 'NO ') if r['testable'] else ('-- ')
    print(f"{r['line']} {flag}{'S' if r['strict'] else ' '} A={r['A']:<22} B={r['B']:<22} -> {r['plain'] or ''}")
