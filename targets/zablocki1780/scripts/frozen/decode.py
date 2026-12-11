# Decode a frozen transcription with the frozen key. Run: python3 -I scripts/decode.py key transcription
import sys
key={}
for l in open(sys.argv[1],encoding='utf8'):
    if l.startswith('#') or l.startswith('code'): continue
    c,v,s,*_=l.rstrip('\n').split('\t'); key[c]=(v,s)
for l in open(sys.argv[2],encoding='utf8'):
    if not l.startswith('H'): continue
    p=l.split(); out=[]
    for g in p[1:]:
        v,s=key.get(g,('?','-'))
        out.append(f'{g}={v if v!="?" else "·"}' + ('' if s in 'SP' else f'({s})'))
    print(p[0],' '.join(out))
