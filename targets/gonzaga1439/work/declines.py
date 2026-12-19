import re, json
K=json.load(open('C:/Users/dbour/cypher/targets/gonzaga1439/work/key_manual.json'))
D='C:/Users/dbour/cypher/targets/gonzaga1439/'
tot=0; known=0
for l in open(D+'transcription_v2.txt',encoding='utf-8'):
    if l.startswith('# uncertain'): break
    m=re.match(r'(215\.\d+) (?!changes:)(.*)',l)
    if not m: continue
    out=[]
    toks=re.findall(r'\{[^}]*\}|\S+',m.group(2))
    i=0
    while i<len(toks):
        t=toks[i]
        if t.startswith('{'): out.append(' '+t[1:-1]+' '); i+=1; continue
        if t in ('/',): out.append(' '); i+=1; continue
        if t in (',','.','-',')'): i+=1; continue
        if t=='o' and i+1<len(toks) and toks[i+1]=='X2': t='OFF'; i+=1
        elif t=='X2': t='OFF'
        if t.startswith('n:'): out.append(' '+t[2:]+' '); i+=1; continue
        tot+=1
        if t in K: known+=1; out.append(K[t].upper())
        else: out.append('['+t+']')
        i+=1
    print(m.group(1), re.sub(' +',' ',''.join(out)).strip())
print('# cipher signs', tot, 'with a value', known)
