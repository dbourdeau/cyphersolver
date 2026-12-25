"""One null digit then five payload digits. Pair across field boundaries."""
COLLATE={
    '6189':('train','copy-c',[(8,8,'125303'),(31,31,'878014'),(54,54,'141888')]),
    '6190':('train','copy-c',[(4,4,'571891'),(7,7,'447414'),(24,24,'319431')]),
    '6202':('train','copy-b',[(53,45,'107963'),(56,48,'656116'),(65,57,'271510'),
                              (68,60,'470736'),(75,67,'825660'),(82,74,'462347')]),
    '6203':('reserve','copy-c',[(20,20,'475536'),(28,28,'159447'),(31,31,'144610')]),
    'U40':('train','copy-b',[(5,5,'451666'),(16,18,'216671'),(31,33,'184858'),(50,52,'642937')]),
}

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
    # segmentation and second-reception collation decisions used for the word division.
    b={r:gs.copy() for r,gs in a.items()}
    if n in COLLATE:
        primary,other,edits=COLLATE[n]
        for j,i,value in edits:
            assert b[other][i-1]==value,(n,j,i,b[other][i-1],value)
            b[primary][j-1]=value
    if n=='6201':
        assert b['reserve'][82:84]==['230514','230514']
        b['reserve'].pop(83)
    if n=='6203':
        # G37 on the first copy ends an odd run; do not attach its last digit
        # to the four intact closing groups on p. 113.
        q=run(n,b['reserve'][:37],'reserve')
        v=run(n,b['copy-b'],'copy-b')
        assert b['reserve'][-4:]==b['copy-b'][-4:]
        return q+['|']+v[90:]
    if n in ('6191','6197','6205'):return run(n,b['second'],'second')
    if n=='6198':return run(n,b['reserve'],'reserve')
    f=fields(b.get('train') or b['development'])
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
    if 'reserve' in b:out+=['|']+run(n,b['reserve'],'reserve')
    return out
