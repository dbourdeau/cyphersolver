import sys, collections
sys.path.insert(0, __file__.rsplit('/',1)[0])
from ctc import char as ctcchar
def load_key(path):
    k={}
    for l in open(path,encoding='utf8'):
        if l.startswith('#') or l.startswith('char'): continue
        f=l.rstrip('\n').split('\t')
        if len(f)<2: continue
        k.setdefault(f[1],[]).append(f[0])
    return k
def load_groups(path):
    rows=[l.rstrip('\n').split('\t') for l in open(path,encoding='utf8') if not l.startswith('#') and not l.startswith('part')]
    return rows
if __name__=='__main__':
    key=load_key(sys.argv[1]); rows=load_groups(sys.argv[2])
    out=[]; hit=0
    for r in rows:
        g=r[4]; alts=[g]+[a for a in r[5].split('/') if a]
        ch=None
        for a in alts:
            if a in key: ch='/'.join(key[a]); break
        if ch: hit+=1
        out.append(f"{g}:{ch if ch else '·'}")
    print(f"{hit}/{len(rows)} groups in key")
    print(' '.join(out))
