import glob,sys
from m import norm
Q=['egipti plagas legis mandata decemque','uiribus arbitrii te quantumcumque parando','anceps hec igitur gladius bene lingua uocata','lucifer intumuit cecidit non carne grauatus','qui garrire solent alius quod sit dator huius','nunc tibi sanctifices opus hoc ut in hoc tibi laudes','plaga sequens pecudes perimit iumentaque cuncta','audiat attentus que tradit ilarius auctor','set quia forte tedet magnos euoluere libros','occupat aut mentem mundani cura tumultus','quidam stulti dum se reputant sapientes','ergo potes quantum dicendi perspice causas','qui non discernit sex ista sophismata peccat','rem quia sermo facit mens ut capiat','in quorundam uerbis expositorum sanctorum contrarietas','exigitis a me ut quid de huiusmodi sentiam','expositoris itaque proprium est uere si hoc','ystoria metaphorice texitur','monachis raptor fuit iste']
P=[(q,norm(q).encode()[k:k+16]) for q in Q for k in (0,8) if len(norm(q))>=k+16]
F=sorted(glob.glob('norm/*.bin'))[int(sys.argv[1])::4]
for b in F:
    d=open(b,'rb').read()
    for q,p in P:
        c=d.count(p)
        if c: print(b[-14:-4],'|',q,'|',p.decode(),'|',c)
print('done',sys.argv[1],len(F))
