#!/usr/bin/env python3
"""Decode ZbPop 84 1774 letters with the Spa key (frozen TSV + rules). One pass; ledger per group.
usage: decode.py key.tsv tx.txt [--dash ignore|cut]   (figure of record: --dash cut, the frozen rule)"""
import sys,re,csv,json
keyf,txf=sys.argv[1],sys.argv[2]
dash='cut' if '--dash' not in sys.argv else sys.argv[sys.argv.index('--dash')+1]
KEY={}
for r in csv.DictReader(open(keyf),delimiter='\t'): KEY[r['code']]=(r['value'],r['status'])
NULLR=[(389,400),(741,800),(841,900),(959,1000),(1092,1300)]  # exclusive ends at used values
def isnull(c):
    if '½' in c: return False
    n=int(c)
    if any(a<=n<b for a,b in NULLR) and c not in KEY: return True
    if '2' in c and not (120<=n<=129) and c not in KEY: return True
    return False
SUB={'a':1,'b':2,'c':3,'d':4,'e':5,'f':6}
def decode_line(gs):
    out=[]
    for g in gs:
        m=re.match(r'^(\d+½?)(\?)?(?:_([a-f]))?(\?)?(\^)?(\?)?$',g)
        if not m: out.append(dict(g=g,code=None,cls='X',v='')); continue
        code,q1,sub,q2,dsh,q3=m.groups(); dbt=bool(q1 or q2 or q3)
        if code in KEY:
            v,st=KEY[code]
            if v.startswith('#'): vv=v[1:]
            else: vv=v
            if sub and not v.startswith('#'): vv=vv[:-SUB[sub]] if len(vv)>SUB[sub] else ''
            if dsh and dash=='cut' and not v.startswith('#'): vv=vv[1:]
            out.append(dict(g=g,code=code,cls=st,v=vv,doubt=dbt))
        elif isnull(code): out.append(dict(g=g,code=code,cls='null',v='',doubt=dbt))
        else: out.append(dict(g=g,code=code,cls='N',v=f'[{code}]',doubt=dbt))
    return out
lines=[]
for l in open(txf):
    if l.startswith('#') or not l.strip(): continue
    lab,rest=l.split(None,1)
    if lab=='CW': continue
    rest=re.sub(r'\{.*?\}','',rest)
    lines.append((lab,decode_line(rest.split())))
if __name__=='__main__':
    from collections import Counter
    C=Counter(); txt=[]
    for lab,ds in lines:
        for d in ds: C[d['cls']]+=1
        txt.append(lab+'  '+' '.join((d['v'] if d['cls'] not in('null',) else '·') for d in ds))
    nn=sum(v for k,v in C.items() if k!='null')
    print('\n'.join(txt)); print()
    print('dash rule:',dash,' counts:',dict(C))
    print(f"groups {sum(C.values())}; nulls {C['null']}; non-null {nn}; S {C['S']} ({C['S']}/{nn} = {C['S']/nn:.3f}); S+P {C['S']+C['P']} ({(C['S']+C['P'])/nn:.3f}); N {C['N']}")
