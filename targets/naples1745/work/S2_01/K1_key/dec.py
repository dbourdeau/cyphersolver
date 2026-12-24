import sys,json,re
def load_key(p):
    return json.load(open(p,encoding='utf-8'))['values']
def tokens(line):
    return line.split()
def parse(path):
    """yield (header, [units]) ; unit = ('code',str,uncertain) | ('sep',) | ('clear',text) | ('stop',) | ('unk',) | ('br',)"""
    recs=[];cur=None
    for ln in open(path,encoding='utf-8'):
        ln=ln.rstrip('\n')
        if not ln or ln.startswith('#'): continue
        if ln.startswith('['): cur=[ln,[]]; recs.append(cur); continue
        # split clear
        parts=re.split(r'(\{[^}]*\})',ln)
        for p in parts:
            if p.startswith('{'): cur[1].append(('clear',p[1:-1])); continue
            for t in p.split():
                if t=='|': cur[1].append(('br',))
                elif t=='/': cur[1].append(('sep',))
                elif t=='.': cur[1].append(('stop',))
                elif t=='=': continue
                elif t in('?/','?'):
                    cur[1].append(('unk',)); 
                    if t=='?/': cur[1].append(('sep',))
                else:
                    sep=t.endswith('/'); t=t.rstrip('/')
                    unc='?' in t; d=t.replace('?','')
                    cur[1].append(('code',d,unc))
                    if sep: cur[1].append(('sep',))
    return recs
def units_to_codes(units):
    """merge 9x + xx into 4-digit nomenclator codes"""
    out=[];i=0
    while i<len(units):
        u=units[i]
        if u[0]=='code' and len(u[1])==2 and u[1][0]=='9' and i+1<len(units) and units[i+1][0]=='code' and len(units[i+1][1])==2:
            out.append(('code',u[1]+units[i+1][1],u[2] or units[i+1][2])); i+=2; continue
        out.append(u); i+=1
    return out
def decode(units,key):
    s=[];w=''
    for u in units_to_codes(units):
        if u[0]=='code':
            v=key.get(u[1]); w+= (v if v is not None else '<'+u[1]+'>')+('?' if u[2] else '')
        elif u[0]=='sep': s.append(w); w=''
        elif u[0]=='clear':
            if w: s.append(w+'-'); w=''
            s.append('{'+u[1]+'}')
        elif u[0]=='stop': w+='.'
        elif u[0]=='unk': w+='<?>'
        elif u[0]=='br': pass
    if w: s.append(w)
    return ' '.join(s)
if __name__=='__main__':
    key=load_key(sys.argv[1])
    for h,u in parse(sys.argv[2]):
        print(h); print(decode(u,key)); print()
