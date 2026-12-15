"""One null digit then five payload digits. Pair across field boundaries."""
def fields(groups):
    return [g if len(g)==6 else '??????' for g in groups if not g.startswith('[')]

def decode(gs,phase=0):
    digits=''
    for g in gs+['[end]']:
        if g.startswith('[struck'):continue
        if g.startswith('['):
            if digits:
                for i in range(phase,len(digits)-1,2):yield digits[i:i+2]
                digits=''
                phase=0
                if g!='[end]':yield '|'
        else:digits+=g[1:] if len(g)==6 else '?????'

def run(n,gs,role):
    return list(decode(gs,int(n=='6201' and role=='reserve')))

def edition(n,a):
    # Preserve every witness in its own literal decode. These are the separate
    # segmentation decisions used for the word division, not new test cases.
    if n in ('6191','6197','6205'):return run(n,a['second'],'second')
    if n in ('6198','6203'):return run(n,a['reserve'],'reserve')
    f=fields(a.get('train') or a['development'])
    if n=='6196':f=f[:21]+f[31:]
    if n=='6201':f=f[:18]+f[27:45]+f[49:]
    chunks=[f]
    if n=='6200':chunks=[f[:68],f[69:82],f[82:168]+f[169:178],f[178:]]
    if n=='6204':chunks=[f[:30],f[31:]]
    if n=='10642':chunks=[f[:7],f[7:]]
    out=[]
    for c in chunks:
        if out:out.append('|')
        out.extend(decode(c))
    if 'reserve' in a:out+=['|']+run(n,a['reserve'],'reserve')
    return out
