# S2-03a decode v1.1 HELD-OUT TEST (not the figure of record). Copy of decode_v1.0.py with one change: the v1.1 proposal's lone-digit rule: a flagged lone digit 7, 4, 1, 5 or 0 standing directly before a terminator is a mark, not a unit. Key = v1.1 proposal 'values' (frozen in S2-02 before these letters were seen). python3 -I decode_v1.1.py KEY TRANSCRIPTION
import sys,json,re
key=json.load(open(sys.argv[1],encoding='utf-8'))['values']
def parse(path):
    recs=[];cur=None
    for ln in open(path,encoding='utf-8'):
        ln=ln.rstrip('\n')
        if not ln or ln.startswith('#'): continue
        if ln.startswith('['): cur=[ln,[]]; recs.append(cur); continue
        for p in re.split(r'(\{[^}]*\})',ln):
            if p.startswith('{'): cur[1].append(('clear',p[1:-1])); continue
            toks=p.split()
            for j,t in enumerate(toks):
                if t in('|','='): continue
                if re.fullmatch(r'[74150]\??!',t.replace('!?','?!')) and j+1<len(toks) and toks[j+1]=='/': cur[1].append(('stop',',')); continue
                if t=='/': cur[1].append(('sep',))
                elif t=='.': cur[1].append(('stop','.'))
                elif t==':': cur[1].append(('stop',':'))
                elif t in('?','?/'):
                    cur[1].append(('code','??',True))
                    if t=='?/': cur[1].append(('sep',))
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
