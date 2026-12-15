"""show_I.py (show_F.py with I paths) <page>: per line, the BLIND tokens with target signs bracketed and numbered by lettered index, the v2/v3.1 decode."""
import sys
W='/home/claude/gsp/I'; P=sys.argv[1]
NL={',','=',';',':','.','#'}
T={}
for l in open(f'{W}/targets_I.tsv').read().split('\n')[1:]:
    f=l.split('\t')
    if len(f)>4 and f[0]==P: T[(f[1],int(f[2]))]=f[4][0]+(f[5] or '')
V={}
for l in open(f'{W}/I_v31.tsv').read().split('\n')[1:]:
    f=l.split('\t')
    if len(f)>3 and f[0]==P: V[f[1]]=f[2]
for r in [l.rstrip('\n').split('\t') for l in open(f'{W}/first_pass/BLIND.tsv')][1:]:
    if r[0]!=P: continue
    k=0; out=[]
    for t in r[2].split():
        if t in NL or t.startswith('{') or t.startswith('['): out.append(t); continue
        out.append(f'<{k}:{t}:{T[(r[1],k)]}>' if (r[1],k) in T else t); k+=1
    print(r[1],' '.join(out)); print('    v31:',V.get(r[1],''), '| note:', r[4] if len(r)>4 else '')
