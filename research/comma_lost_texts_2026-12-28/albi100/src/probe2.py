import glob,sys
from m import norm
Q=['ut ad regnum caritatis cuncta que docuerit uel exposuerit referat','expositoris itaque proprium est uere si hoc ex dei dono possit','non solum scilicet de expositoris officio uel proprietate','ethicus scriptor est cuius tota intentio est mores hominum','prophetici scriptoris est ut mihi uidetur occulta','malos boni secum in ecclesia mixtos in eorumdem sacramentorum','si exponis expone cum caritate','utrum hoc in euangelio ebreorum legerit','plus aliquid lector quam que pre diximus istis','hinc hominem scriptura refert in imagine factum factoris','naturam dicens sermonis denoto sensum','simpliciter dico monachus raptor fuit iste','optimus ille est lector qui dictorum intelligentiam expectet ex dictis','plus homine sapiens uerbi misteria summi','quid potissimum scriptor senserit non dinoscere aliud a regula pietatis']
P=[(q,norm(q).encode()[k:k+16]) for q in Q for k in (0,8) if len(norm(q))>=k+16]
F=sorted(glob.glob('norm/*.bin'))[int(sys.argv[1])::4]
for b in F:
    d=open(b,'rb').read()
    for q,p in P:
        c=d.count(p)
        if c: print(b[-14:-4],'|',q,'|',p.decode(),'|',c)
print('done',sys.argv[1],len(F))
