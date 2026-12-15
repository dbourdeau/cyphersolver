import sys,csv
K={}
for r in csv.reader(open('<workdir>/zablocki1780/key/key_v6_1.tsv',encoding='utf-8'),delimiter='\t'):
    if not r or r[0].startswith('#') or r[0]=='code': continue
    K[r[0]]=(r[1],r[2],r[3],r[4])
for line in sys.stdin:
    out=[]
    for c in line.split():
        cc=c.lstrip('~')
        v=K.get(cc)
        if v: out.append(f'{c}={v[0]}/{v[1]}'+(f'[{v[3]}]' if v[3] else ''))
        else:
            b=cc.rstrip('abcdefghijklmnopqrstuvwxyz')
            alt=[k for k in K if k.rstrip('abcdefghijklmnopqrstuvwxyz')==b]
            out.append(f'{c}=??'+(('('+','.join(f"{a}:{K[a][0]}" for a in alt)+')') if alt else ''))
    print(' '.join(out))
