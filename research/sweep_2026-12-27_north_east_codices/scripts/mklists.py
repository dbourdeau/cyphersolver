import json,re
O=json.load(open('mm.json',encoding='utf-8')); k=lambda o:min(int(x) for x in re.findall(r'\d+',o['c']))
O.sort(key=k)
P={'Brugge OB':'BrOB','Brugge GS':'BrGS'}
for h,f in(('adore.ugent.be','l_adore.tsv'),('sharedcanvas.be','l_shc.tsv')):
    with open(f,'w',encoding='utf-8') as w:
        for o in O:
            if h in o['m']: w.write(re.sub(r'[^A-Za-z0-9]+','_',o['inst'][:12]+' '+o['sh'])+'\t'+o['m']+'\n')
