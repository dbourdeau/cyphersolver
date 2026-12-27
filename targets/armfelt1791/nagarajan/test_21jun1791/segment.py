# Découpage des suites : un groupe commençant par 9 a 4 chiffres, sinon 3 chiffres (règle tirée de l'entraînement v823 + F 493).
import re,sys,json
def alts(s):
    # s may contain [x/y] ; return list of variants (max 4)
    parts=re.split(r'(\[\w/\w\])',s);out=['']
    for p in parts:
        m=re.match(r'\[(\w)/(\w)\]',p)
        if m: out=[o+m.group(1) for o in out]+[o+m.group(2) for o in out]
        else: out=[o+p for o in out]
    return out
def seg(d):
    t=[];i=0
    while i<len(d):
        L=4 if d[i]=='9' else 3
        if i+L>len(d): return None
        t.append(d[i:i+L]);i+=L
    return t
if __name__=='__main__':
    rows=[]
    for l in open(sys.argv[1]):
        if l.startswith('#') or '|' not in l: continue
        pid,ctx,ct=[x.strip() for x in l.split('|')]
        segs=[(v,seg(v)) for v in alts(ct)]
        rows.append({'id':pid,'ctx':ctx,'ct':ct,'variants':[{'digits':v,'groups':g} for v,g in segs]})
    json.dump(rows,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
    for r in rows:
        print(r['id'],r['ctx'],' || '.join(' '.join(v['groups']) if v['groups'] else 'NOPARSE:'+v['digits'] for v in r['variants']))
