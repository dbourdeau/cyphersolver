# tok.py rawfile... -> transcription notation on stdout + parity report on stderr. Structure only; uses no key.
# Rules: read left to right. At a group start: digit 2 = terminator "/"; a digit followed by 2 = lone stop mark (6 -> ".", 8 -> ":", other -> "<d>!" flagged);
# x = one illegible digit (a group holding x becomes "?");
# otherwise two digits = one group. "?" after a digit marks doubt and is carried onto the group. {..} = clear text or note. Line breaks "|".
import sys,re
def tok(lines):
    out=[];odd=0;carry=None;cq=False
    for ln in lines:
        ln=ln.rstrip('\n')
        if ln.startswith('#'): continue
        if ln.startswith('['): out.append(ln); continue
        parts=re.split(r'(\{[^}]*\})',ln); row=[]
        seq=[]
        for p in parts:
            if p.startswith('{'):
                seq.append(('c',p)); continue
            for m in re.finditer(r'([\dx])(\?)?',p): seq.append(('d',m.group(1),bool(m.group(2))))
        i=0
        while i<len(seq):
            s=seq[i]
            if s[0]=='c':
                if carry is not None: row.append(carry+('?' if cq else '')+'!'); odd+=1; carry=None
                if s[1] in('{blot}','{illegible}'): row.append('?')
                else: row.append(s[1])
                i+=1; continue
            d,q=s[1],s[2]
            if carry is None:
                if d=='2': row.append('/'); i+=1; continue
                carry=d;cq=q;i+=1; continue
            if d=='2':
                row.append({'6':'.','8':':'}.get(carry,carry+'!')+('' if carry in '68' else ''))
                if carry not in '68': odd+=1
                row.append('/'); carry=None; i+=1; continue
            row.append('?' if 'x' in carry+d else carry+d+('?' if (cq or q) else '')); carry=None; i+=1
        out.append(' '.join(row)+' |')
    if carry is not None: out[-1]=out[-1][:-1]+carry+'! |'; odd+=1
    return out,odd
if __name__=='__main__':
    for f in sys.argv[1:]:
        o,odd=tok(open(f,encoding='utf-8'))
        print('\n'.join(o)); sys.stderr.write('%s: flagged lone digits=%d\n'%(f,odd))
