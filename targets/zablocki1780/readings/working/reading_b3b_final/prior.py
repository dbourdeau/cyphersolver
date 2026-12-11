import sys,re,importlib.util
P={}
for b in ('b1','b2','b3a'):
    try:
        sp=importlib.util.spec_from_file_location('g_'+b,f'<workdir>/zab_reading_{b}/gaps.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    except Exception as e: print('ERR',b,e); continue
    for d,g in m.G.items():
        for c,v in g.items():
            if v[0] in('B','W','D2','O') : P.setdefault(c.lstrip('?'),[]).append((d,v[0],v[1],v[2][:60]))
if __name__=='__main__':
    d=sys.argv[1]
    seen=set()
    for l in open(f'<workdir>/zablocki1780/stamp_decode_b3_114906/DECODE_No{d}.txt',encoding='utf-8'):
        for c in re.findall(r'\[\??(\d+[a-z]?)\]',l):
            if c in P and c not in seen: seen.add(c); print(c, P[c])
