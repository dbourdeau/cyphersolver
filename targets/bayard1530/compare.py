"""Compare two transcriptions of the Malines cipher, line by line: python compare.py transcription_A.md transcription_B.md"""
import re,difflib,sys,collections
def read(p):
    d={}
    for l in open(p,encoding='utf8'):
        m=re.match(r'\s*L(7[rv])\.(\d+)\s+signs:\s*(.*)',l)
        if m: d[(m.group(1),int(m.group(2)))]=m.group(3)
    return d
NA={'OSL':'o','INF':'H8','7P':'7p','TU':'Tu','i':'I','ME':'ME'}
NB={'‡3':'‡','z2':'z','Sao':'pao','7p':'7p','CN':'CM'}
DROP={'/','DOT','SL','[?]'}
def norm(s,mp):
    s=re.sub(r'\(.*?\)',' ',s); out=[]
    for t in s.split():
        t=t.rstrip('?')
        if t in DROP or not t: continue
        out.append(mp.get(t,t))
    return out
A=read(sys.argv[1]); B=read(sys.argv[2])
tot=agree=0; conf=collections.Counter()
for k in sorted(set(A)|set(B),key=lambda k:(k[0],k[1])):
    a=norm(A.get(k,''),NA); b=norm(B.get(k,''),NB)
    sm=difflib.SequenceMatcher(a=a,b=b,autojunk=False)
    m=sum(x.size for x in sm.get_matching_blocks()); tot+=max(len(a),len(b)); agree+=m
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op=='replace' and i2-i1==j2-j1:
            for x,y in zip(a[i1:i2],b[j1:j2]): conf[(x,y)]+=1
    print(f'L{k[0]}.{k[1]:<3} A{len(a):3} B{len(b):3} same {m:3} ({m/max(1,max(len(a),len(b))):.0%})')
print('overall',agree,tot,f'{agree/tot:.1%}')
print('top substitutions A->B:',', '.join(f'{x}>{y}:{c}' for (x,y),c in conf.most_common(30)))
