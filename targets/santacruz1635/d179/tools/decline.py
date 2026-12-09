import re,sys
exec(open('key.py').read())
def dec(line):
    out=[]
    for t in re.sub(r'CLEAR\{[^}]*\}',' | ',line).split():
        if t=='|': out.append(' |CLEAR| '); continue
        if re.search(r'\^(I|T|IT)$',t) or t in('Ibar','Tedge','&edge'): continue
        m=re.match(r'^(\d+)\^(x|8)$',t)
        if m: out.append(' '+m.group(1)+' '); continue
        if t in K: out.append(K[t] if K[t]!='∅' else ''); continue
        if t[-1] in '<%v^' and t[:-1] in K and K[t[:-1]][-1] in 'aeiou':
            out.append(K[t[:-1]][:-1]+{'<':'a','%':'o','v':'i','^':'e'}[t[-1]]); continue
        out.append('['+t+']')
    return ''.join(out)
for l in open(sys.argv[1],encoding='utf-8'):
    if '\t' in l:
        a,b=l.rstrip('\n').split('\t',1); print(a, dec(b))
