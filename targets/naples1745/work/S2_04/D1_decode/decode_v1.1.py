# S2-03b decode_v1.1.py: decode_v1.0.py plus the v1.1 lone-digit rule (LONE_AS_MARK). Used only for the held-out test of key v1.1; v1.0 stays figure of record.
# S2-02 decode v1.0 (copy of out/S2_01/D1_decode/decode_v1.0.py; one change: a flagged lone digit 'd!' never merges into a 4-digit group): one pass, frozen key v1.0 (S2-01), frozen S2-02 transcription v1.0. python3 -I decode_v1.0.py KEY TRANSCRIPTION
import sys,json,re
key=json.load(open(sys.argv[1],encoding='utf-8'))['values']
LONE_AS_MARK=True
def parse(path):
    recs=[];cur=None
    for ln in open(path,encoding='utf-8'):
        ln=ln.rstrip('\n')
        if not ln or ln.startswith('#'): continue
        if ln.startswith('['): cur=[ln,[]]; recs.append(cur); continue
        for p in re.split(r'(\{[^}]*\})',ln):
            if p.startswith('{'): cur[1].append(('clear',p[1:-1])); continue
            for t in p.split():
                if t in('|','='): continue
                if t=='/': cur[1].append(('sep',))
                elif t=='.': cur[1].append(('stop','.'))
                elif t==':': cur[1].append(('stop',':'))
                elif t in('?','?/'):
                    cur[1].append(('code','??',True))
                    if t=='?/': cur[1].append(('sep',))
                elif LONE_AS_MARK and re.fullmatch(r'\d\??!',t): cur[1].append(('stop','~'+t[0]))   # v1.1 system rule: a lone digit before a terminator is a mark, not a unit
                else:
                    cur[1].append(('code',t.replace('?',''),'?' in t))
    return recs
def merge(units):
    out=[];i=0
    while i<len(units):
        u=units[i]
        if u[0]=='code' and len(u[1])==2 and u[1][0]=='9' and '!' not in u[1] and i+1<len(units) and units[i+1][0]=='code' and len(units[i+1][1])==2 and '!' not in units[i+1][1] and units[i+1][1]!='??':
            out.append(('code',u[1]+units[i+1][1],u[2] or units[i+1][2])); i+=2
        else: out.append(u); i+=1
    return out
def words(units):
    """-> list of ('w',[codes]) | ('clear',txt) | ('stop',c)"""
    out=[];w=[]
    for u in merge(units):
        if u[0]=='code': w.append(u)
        else:
            if w: out.append(('w',w)); w=[]
            if u[0]!='sep': out.append(u)
    if w: out.append(('w',w))
    return out
def dec(w): return ''.join((key.get(c[1]) or '<'+c[1]+'>')+('?' if c[2] else '') for c in w)
if __name__=='__main__':
    tot=0;kn=0
    for h,u in parse(sys.argv[2]):
        print(h); n=0;k=0;line=[]
        for i,x in enumerate(words(u)):
            if x[0]=='w':
                n+=len(x[1]); k+=sum(1 for c in x[1] if c[1] in key); line.append(dec(x[1]))
            elif x[0]=='clear': line.append('{'+x[1]+'}')
            else: line.append(x[1])
        print(' '.join(line)); print('  units=%d  in_key=%d  not_in_key=%d'%(n,k,n-k)); print(); tot+=n;kn+=k
    print('TOTAL units=%d in_key=%d not_in_key=%d'%(tot,kn,tot-kn))
