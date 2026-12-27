import json,re
R=json.load(open('dl/list.json')); out=[]
A=r'gramm|priscian|donat|etymolog|gloss|vocab|comput|natura rerum|temporum|tempor|medic|médic|herbar|recueil|varia|scol|schol|tiron|arithm|astro|martian|boe[ct]|virgil|vergil|horat|juven|persius|carmin|poem|poèm|rhet|cicero|solin|macrob|recett|recept|alphab|enigm|aenig|versus|sortes|prognos|musi|orthogr|aldhel|sedul|pruden|avitus|arator|formula|hygin|vitruv|phaed|terent|stati|lucan|ovid|plin|sene[ck]|sallust|alcuin|fulgent|servius|remig|hucbald|abbo|gerbert|geomet|mathem|logic|dialect|porphyr|aristot|quintil|epitom|lex |capitul|proverb|annal|epistol|epistul|cyclus|calend|dhuoda|dicuil|computus|musica|leges|lois|hisperic|catalog'
for r in R:
    t=r[5]; s=0
    h=set(x.lower() for x in re.findall(A,t,re.I)); s+=min(len(h),4)*2
    s+=min(t.count(' ; ')+t.count(' - '),5)*0.6
    s+={5:2,6:2,7:3,8:3,9:2,10:1,11:0}[r[0]]
    if re.search(r'fragment',t,re.I): s-=1
    if re.search(r'^(evangil|missel|sacrament|bible|psaut|lection|graduel|homil|brev|bréviaire|évang|évangé)',t.strip(),re.I): s-=2
    out.append((s,r))
out.sort(key=lambda x:(-x[0],x[1][0]))
json.dump([[s]+r for s,r in out],open('dl/scored.json','w'))
import sys
for i,(s,r) in enumerate(out[:330]): print(i,round(s,1),r[0],r[1],re.sub(r"France, |Bibliothèque |Médiathèque |municipale|de l'Abbaye Saint-Vaast",'',r[3])[:42],'|',r[4][:14],'|',t[:0]+r[5][:85],'|',r[6])
