"""Strict word count. A hole = a word with a wrong, missing or still doubtful number, or a code without a value in the published key."""
import sys,json,pathlib
H=pathlib.Path(__file__).resolve().parent
from decode import key,items,words
SPL='''uandeacteuan=uande acte uan|uythetsecrete=uyt het secrete|becommertonsseer=becommert ons seer|besprooccentyt=besprooccen tyt|uoorschyncomen=uoorschyn comen|deextraditie=de extraditie|salwerden=sal werden|ratificerenuande=ratificeren uande|secretearticulen=secrete articulen|besluytenmoeten=besluyten moeten|uannecessiteyt=uan necessiteyt|endenyet=ende nyet|sestiendetereguleren=sestiende te reguleren|wierdengeluxeert=wierden geluxeert|dieuan=die uan|uierendetachtich=uier ende tachtich|grooteschepen=groote schepen|uierentwintich=uier en twintich|seuenmillioenen=seuen millioenen|inses=in ses|tegensultimo=tegens ultimo|marinierstydelyccen=mariniers tydelyccen|machturoech=macht uroech|omons=om ons|desenstaet=desen staet|ondragelyccsyn=ondragelycc syn|aldaertegen=aldaer tegen|gelwcceuigeur=gelwcce uigeur|oportuneen=oportune en|luxenburghop=luxenburgh op|onuersienuan=onuersien uan|dieons=die ons|datmen=dat men|seerreflecteert=seer reflecteert|uoorstellende=uoorstellen de|nyetmoeten=nyet moeten|despaenschehostiliteyten=de spaensche hostiliteyten|tedenuntieren=te denuntieren|inindien=in indien|europabuyten=europa buyten|canwerden=can werden|notableuloot=notable uloot|uandeselue=uande selue|alsontrent=als ontrent|metdeselue=met de selue|gehandeltom=gehandelt om|dienstuan=dienst uan|te#erden=te #erden|deconcertin=deconcert in|geheelwercc=geheel wercc|opghehoudencanofte=opghehouden can ofte'''
SPL=dict(x.split('=') for x in SPL.replace('\n','').split('|'))
SLIP={'meu':'me[t]','apprmbatie':'appr[o]batie','compleren':'comple[te]ren','choecce':'c[l]oecce','ze':'ze[e]','u#erwaeter':'u[a]erwaeter','gelwcce':'gel[y]cce','ratoficatie':'rat[i]ficatie','#oor':'[d]oor','eyploicten':'e[x]ploicten','uammen':'ua[ll]en','#erden':'[w]erden','ontpent':'ont[r]ent','ge########':'ge[schieden]','######':'[sonder]'}
NUM={('142R.21','900'),('142R.25','#'),('142R.26','m')}          # plain numerals 900, 49, 20
def rows(base=H):
    T,C=key(base/'key.tsv'); ws=words(items(base/'transcription.txt'),T,C); out=[]; i=0
    ws2=[]
    for w in ws:                                                   # voor|geven runs over a line end
        if ws2 and w['type']=='w' and w['line']=='146L.05' and w['s']=='geuen':
            p=ws2[-1]; p['s']+=w['s']; p['nums']+=w['nums']; p['q']|=w['q']; continue
        ws2.append(w)
    for w in ws2:
        if w['type']=='t': out.append(('clear',w['line'],w['s'],'','','')); continue
        n='.'.join(w['nums'])
        if (w['line'],w['s'] or w['nums'][0]) in NUM: out.append(('numeral',w['line'],w['nums'][0],n,'','')); continue
        if w['type']=='code':
            out.append(('code' if w['s'] else 'code-new',w['line'],w['s'] or NEW[w['nums'][0]],n,'',w['s'])); continue
        pos=0
        for p in SPL.get(w['s'],w['s']).split():
            nn=w['nums'][pos:pos+len(p)]; pos+=len(p)
            st='slip' if p in SLIP else 'doubt' if (w['line'],p) in OPEN else 'confirmed' if (w['line'],p) in CONF else 'plain'
            out.append((st,w['line'],SLIP.get(p,p),'.'.join(nn),w['al'],p))
        assert pos==len(w['nums']),w
    return out
NEW={'220':'Lunenburch','235':'Weenen','291':'Denemarcken','403':'voorverhaelde'}
# words with a number that reader A or B marked as doubtful; after the re-reading (verification/reread/) either confirmed or still a hole
OPEN={('141R.22','int'),('142L.08','dispenseren'),('142L.19','maeccen'),('144L.21','uan'),('145R.12','fransche')}
CONF={('141R.26','de'),('142R.07','ondragelycc'),('144L.01','fransche'),('145L.20','werden'),('145R.33','werde'),('146L.02','quamen'),('146L.04','uoorgeuen'),('144R.33','seer'),('144R.33','notable')}
if __name__=='__main__':
    from collections import Counter
    r=rows(); c=Counter(x[0] for x in r); n=sum(c[k] for k in ('plain','confirmed','code','slip','doubt','code-new')); h=c['slip']+c['doubt']+c['code-new']
    with open(H/'decryption.tsv','w') as f:
        f.write('line\tstatus\tnumbers\talphabet\tas_deciphered\treading\n')
        for st,l,rd,nu,al,raw in r: f.write('\t'.join([l,st,nu,al or '',raw,rd])+'\n')
    print(dict(c),'cipher words',n,'holes',h,'share',round((n-h)/n,4),'with the new codes',round((n-h+c['code-new'])/n,4))
