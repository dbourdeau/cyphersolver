import re,sys
sys.stdout.reconfigure(encoding='utf8')
T=open(sys.argv[1],encoding='utf8',errors='replace').read()
T=re.sub(r'-\s+','',T); T=re.sub(r'\s+',' ',T); t=T.lower()
core={'rhubarb':['reubarb','rubarb','reobarb','rheubarb','reu barb','reupont','rapont'],'clove':['gariof','cariof','gariophil','cariophil'],'cinnamon':['cinam','cinnam','cynam'],'pyreth':['piret','pyret','peret'],'cassia':['casi','cassi'],'carpob':['carpob'],'sagap':['serapin','sagap','sacap','sarapin'],'galb':['galban'],'ammon':['armon','ammon','amon'],'myrrh':['mirr','myrr','smyrn','zmirn'],'frank':['liban','turis','thuris','tus '],'anac':['anacard'],'agar':['agaric']}
mid={'costus':['costi','costu'],'xilob':['xilob','xylob'],'opop':['opop','oppop'],'asa':['ase ','asse ','asa ','assa','laser'],'bdel':['bdel','bdil'],'coloq':['coloq','colloq','colocy'],'mastic':['mastic']}
W=900;res=[]
for i in range(0,len(t)-W,150):
    s=t[i:i+W]
    c=[k for k,v in core.items() if any(x in s for x in v)]
    m=[k for k,v in mid.items() if any(x in s for x in v)]
    res.append((len(c)+0.5*len(m),i,c,m))
res.sort(reverse=True); seen=[]
for r in res:
    if any(abs(r[1]-x)<W for x in seen): continue
    seen.append(r[1]); print(r); print('   ',T[r[1]:r[1]+W][:700]); print()
    if len(seen)>=6: break
