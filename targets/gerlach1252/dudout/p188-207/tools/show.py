import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from gtools import *
key=load_key(sys.argv[1]); rows=load_blind(sys.argv[2]); pages=sys.argv[3].split(',')
for r in rows:
    if r['page'] not in pages: continue
    out=[]
    for t in r['tokens'].split():
        if t in (',',';',':','.'): out.append(' ')
        elif t=='=': out.append('=')
        elif t.startswith('{') or t.startswith('['): out.append(t)
        else:
            l=t.rstrip('?'); out.append((key.get(l,'<'+l+'>'))+('?' if t.endswith('?') else ''))
    print(r['page'],r['line'],''.join(out).replace('  ',' '),'|',r['clear'])
