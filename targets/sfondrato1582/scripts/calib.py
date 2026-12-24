"""Calibration of the rule on letters ALREADY READ by others with the same two keys. No Sfondrato 1582 page is used."""
import sys,re,random
sys.path.insert(0,__file__.rsplit('/',1)[0])
exec(open(__file__.rsplit('/',1)[0]+'/core.py').read())
S=H/'suite/dev'
def rd(f):
    o=[]
    for l in open(S/f,encoding='utf-8'):
        l=l.rstrip('\n')
        if not l.strip() or l[0]=='#': continue
        l=re.sub(r'^[A-Za-z0-9.]+(:|\t)\s*','',l)
        o+=[t.replace('?','').replace('%','v') for t in l.split() if t not in('/','~')]
    return [t for t in o if t]
def rd135(f): # vowel marks written by value in that file
    return [re.sub(r'(\d)([aeio])(?=\W|$|_)',lambda m:m[1]+{'a':'+','e':'.','i':'@','o':'e'}[m[2]],t) for t in rd(f)]
dev=[('Cg12 2518',rd('transcript_2518.txt'),dC,KC),('Cg12 2077',rd('transcript_2077_v2.txt'),dC,KC),
     ('G 1410,115 i1-2',rd('transcription_1410_115.txt'),dG,KG),('G 1410,115 i3-6',rd('transcription_images_3_6.txt'),dG,KG),('G 1410,135',rd135('transcription_1410_135.txt'),dG,KG)]
print('block | signs | noise | score | C z gap | V z gap')
for nm,T0,f,K in dev:
    for b in range(0,max(1,len(T0)-250),450):
        B=T0[b:b+450]
        for q in (0,.1,.2):
            r=random.Random(b+7); X=[r.choice(T0) if r.random()<q else t for t in B]
            s,l,d=stat([('',X)],f,K,11,100)
            print(f"{nm}+{b} | {len(X)} | {q:.0%} | {s:.3f} | {d['C']['z']:.1f} {d['C']['gap']:.3f} | {d['V']['z']:.1f} {d['V']['gap']:.3f}",flush=True)
