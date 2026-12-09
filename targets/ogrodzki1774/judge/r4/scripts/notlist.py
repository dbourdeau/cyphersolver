import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from judgments import J
base=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # judge/r4 (was the working folder's absolute path; changed 4 Dec 2026)
for p in 'ABCD':
    print(f'\n### page_{p}: groups marked NOT (by line)\n')
    for l in open(f'{base}/in/page_{p}.txt',encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        lab, rest = l.rstrip('\n').split(None,1)
        g=[x.strip() for x in rest.split(' | ')]; k=0; out=[]
        for c,lb,note in J[p][lab]:
            if lb=='N': out.append(f'[{" | ".join(g[k:k+c])}] ({c}; {note})')
            k+=c
        if out: print(f'- {lab}: '+'; '.join(out))
