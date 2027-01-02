"""seg.py OWN.tsv LETTER... : the cipher text between two clear parts in one run; | = clear words; Dutch words of the list in <>"""
import sys,re,csv
K={r['code']:(r['value'],r['series']) for r in csv.DictReader(open('freeze/key.tsv',encoding='utf-8'),delimiter='\t')}
O=dict(l.rstrip('\n').split('\t')[:2] for l in open(sys.argv[1],encoding='utf-8') if l.strip())
def toks(k):
    T=[]
    for l in open(f'settled/{k}.txt',encoding='utf-8'):
        m=re.match(r'(\S+\.\d\d): (.*)$',l)
        if m: T+=[(m[1],t) for t in re.findall(r'"[^"]*"|\S+',m[2])]
    return T
def val(t):
    s=t.strip('.,;:'); v=O.get(s) or (K[s][0] if s in K else None)
    return s,v
if __name__=='__main__':
    for k in sys.argv[2:]:
        o=''; last='|'
        for w,t in toks(k):
            if t[0]=='"':
                if last!='|': o+=' | '
                last='|'; continue
            s,v=val(t); p=t[len(s):]
            if v is None: o+=f'<?{s}>'
            elif len(v)==1 or (s.isdigit() and int(s)<=200 and len(v)<=2): o+=v
            else: o+=f'<{v}>'
            if ',' in p or ';' in p or ':' in p: o+=','
            last=s
        print(k,o)
