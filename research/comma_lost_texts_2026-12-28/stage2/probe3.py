import glob,sys
from m import norm
Q=['uexillum regis nostri heri ad uesperas', 'sub umbra crucifixi ipsius memoriam recolentes', 'maledicta buccella per quam uobis auferetur', 'dominus rex obligatus iuramento quandam partem', 'relaxandi interdictum sed propitius', 'quod hic auditur cito per totam angliam', 'malleus ex ferro et ligno componitur sic passio', 'durior est peccator petra cuius cor non scinditur', 'carnotensis apex et pater urbis', 'quatuor et semis confectum mensibus ad te', 'machabeorum carmina prima dedi', 'elcana de ramatha de ciuibus', 'excubat in petra seruando cadauera respha', 'lectio diuina propriis contenta figuris', 'uix facili orationis cursu non est potis', 'inuetulis cartulis undique corrasis et sparsim', 'non tulit ire moras intrat eique refert', 'sufficit hic simile metrico stillare meatu', 'maxime pontificum romane signifer aule', 'incipit liber machabeorum carmina prima dedi', 'inopinata turbam machabeus']
P=[(q,norm(q).encode()[k:k+16]) for q in Q for k in (0,8) if len(norm(q))>=k+16]
F=sorted(glob.glob('norm/*.bin'))[int(sys.argv[1])::4]
for b in F:
    d=open(b,'rb').read()
    for q,p in P:
        c=d.count(p)
        if c: print(b[-14:-4],'|',q,'|',p.decode(),'|',c)
print('done',sys.argv[1],len(F))
