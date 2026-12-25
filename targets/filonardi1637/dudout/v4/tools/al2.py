import sys,json
from al import *
SEED={'00':'il','02':'a','03':'e','04':'i','05':'o','07':'u','08':'z','09':'al','20':'a','22':'a','23':'f','24':'r','25':'m','27':'p','28':'d','29':'l','30':'e','32':'e','34':'r','35':'s','37':'u','38':'t','39':'l','40':'i','42':'i','43':'f','44':'b','45':'s','47':'u','48':'t','49':'n','50':'o','52':'o','53':'c','54':'c','55':'qu','57':'h','58':'g','59':'n','70':'la','72':'da','73':'de','74':'di','75':'che','77':'chi','79':'per','80':'con','82':'non','84':'del','85':'nel','87':'et','88':'to','89':'ne','90':'no','92':'io','93':'st','94':'in','95':'se','97':'si','98':'mi','99':'ma',
'775':'re','777':'redifrancia','779':'redipolonia','337':'cardinale','335':'cardinalato','339':'cardinalantonio','338':'cardinalshonofrio','294':'arciuescouodignesna','529':'legato','853':'suamaesta','934':'uostrasignoria','730':'suasantita','833':'signor','257':'quanto','255':'quando','253':'quel','250':'qualche','254':'questa','249':'quali','237':'mentre','247':'poiche','208':'come','205':'bene','222':'essere','499':'imperatore','787':'regno','785':'regina','930':'ungheria','309':'boemia','874':'suetia','907':'uescouato','275':'santasede'}
SUB=[('XIII','decimo terzo'),('Paulo V ','Paulo quinto '),('S. Croce','Santa Croce'),(' et ',' e '),("N[ostro] S[ignore]","Sua Santita"),("S[ua] B[eatitudi]ne","Sua Santita")]
def pp():
    for n,c,p in pairs():
        for a,b in SUB: p=p.replace(a,b)
        yield n,c,p
if __name__=='__main__':
    k=K()
    for t,v in SEED.items():
        k.c[t][v]=8 if len(t)==2 else 3
    k.c['87']['e']=6; k.c['85']['ne']=3; k.c['337']['cardinal']=3
    for it in range(3):
        new=defaultdict(Counter); by=defaultdict(lambda:defaultdict(Counter)); T=0; outs=[]
        for nme,c,p in pp():
            P,E=nw(p); x,o=align(c,P,k,free=nme=='87'); T+=x; outs.append((nme,show(o,E)))
            for t,v,_,_ in o:
                if t[0]!='-' and '?' not in t: new[t][v]+=1; by[nme.split('.')[0]][t][v]+=1
        k=K(new); print(it,round(T,1),file=sys.stderr,flush=True)
        for t,v in SEED.items(): k.c[t][v]+=2
    json.dump(by,open('alignement-v4.json','w'),ensure_ascii=False,indent=0,sort_keys=True)
    for a,b in outs: print('##',a);print(b)
    print('## KEY')
    for t in sorted(new,key=lambda t:(len(t),t)):
        if t[0]!='1' and (t not in SEED or len(new[t])>1): print(t,dict(new[t].most_common(6)))
