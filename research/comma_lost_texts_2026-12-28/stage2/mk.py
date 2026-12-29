from un import *
NOTE={'Latin 8488A':'KNOWN: Waltharius','Clm 14798':'KNOWN: Walther of Speyer, Life of St Christopher','Ms. 930':'KNOWN: Stephen of Pisa and Antioch, Liber Mamonis','Latin 10851':'KNOWN: verse life of St Arnulf, attributed to Letselinus of Crepy','Latin 989':'CATALOGUED: verse passion of St Lucy','Clm 14784':'PROBABLY KNOWN: Alberic of Monte Cassino, rhetoric (heading in the machine text)','H 126':'PROBABLY KNOWN: declamations ascribed to Quintilian (from memory)','Latin 13090':'PROBABLY KNOWN: Latin life of Girart de Roussillon (from its names)','Latin 4406':'PROBABLY KNOWN: Roman imperial law (from its wording)','lat. 77':'PROBABLY KNOWN: miracles of Thomas Becket (from its wording)','Ms. 415':'PROBABLY KNOWN: Milo of Saint-Amand, De sobrietate (from memory)'}
v=sorted([x for x in E if x['st']=='none'],key=lambda x:-x['style']);o=['# Readable early stretches with no match','','268 stretches from manuscripts whose earliest date is before 1200, most classical in style first. No second copy among the CoMMA manuscripts and no match in the Latin-CC-170M library. Excerpts are raw machine text from the middle of each stretch. Notes mark the few that were identified; no note means NOT CHECKED, not unknown.','']
import re
for k,x in enumerate(v):
    m=ms[x['i']];c=int((x['start']+x['len']/2)*4000);q,r=raw(x['i'],c,c+420)
    n=next((b for a,b in NOTE.items() if x['ms'].endswith(a)),None)
    with open('../data/parts_000%d.jsonl'%m['file'],'rb') as f:f.seek(m['off']);u=str(json.loads(f.readline()).get('iiif_manifest') or '')
    g=re.search(r'gallica.bnf.fr/iiif/(ark:/12148/\w+)',u);u='https://gallica.bnf.fr/'+g[1] if g else u
    o+=[f"## {k+1}. {x['ms'].replace(' Bibliothèque nationale de France, Département des manuscrits,',' BnF')}",f"Earliest date {x['nb']}; about {x['len']*4000:,} letters, {x['start']/x['of']:.0%} of the way in. [Images]({u})"+(f"  \n**{n}**" if n else ''),'','> '+' '.join(r).replace('\n',' ')[:480],'']
open('C:/Users/dbour/cypher-wt-losttexts/research/comma_lost_texts_2026-12-28/unmatched_before_1200.md','w',encoding='utf8').write('\n'.join(o));print(len(v),sum(1 for x in v if any(x['ms'].endswith(a) for a in NOTE)))
