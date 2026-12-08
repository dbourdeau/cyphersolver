import re,sys
T=open(sys.argv[1],encoding='utf8',errors='replace').read()
T=re.sub(r'\s+',' ',T).lower()
core={'rhubarb':['reubarb','rubarb','reobarb'],'clove':['gariof'],'cinnamon':['cinam','cinnam'],'pyreth':['piret'],'cassia':['casi','cassi'],'carpob':['carpob'],'sagap':['serapin','sagap'],'galb':['galban'],'ammon':['armon','ammon'],'myrrh':['mirr','myrr'],'frank':['liban','turis','thuris'],'anac':['anacard'],'agar':['agaric']}
mid={'costus':['costi'],'xilob':['xilob'],'opop':['opop','oppop'],'asa':['ase ','asse ','asa ','assa'],'bdel':['bdel'],'coloq':['coloq','colloq'],'mastic':['mastic']}
idx=[m.start() for m in re.finditer(r'recipe',T)]
out=[]
for i in idx:
    seg=T[i:i+1200]
    e=seg.find('quod sufficit')
    if e>0: seg=seg[:e]
    c=[k for k,v in core.items() if any(x in seg for x in v)]
    m=[k for k,v in mid.items() if any(x in seg for x in v)]
    head=T[max(0,i-700):i]
    out.append((len(c)+0.5*len(m),len(c),len(m),i,c,m,head[-160:]))
out.sort(reverse=True)
for o in out[:12]: print(o[:6]);print('   ',o[6]);print()
