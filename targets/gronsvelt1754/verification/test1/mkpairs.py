import re
P="""'''207=dat|''253=hy heer|:149=greve van gronsvelt|=654=voorts|923=by|434=dit alles|''461=ingevalle|v276=sulx|'''396=door hem|^840=te|^20=passe|''588=kan|=987=worden|892~=gebragt|'''378=dog|=711=uit sig selve|'''582=en|v210=sonder|^838=te|'''371=doen|849=blyken|'''208=dat|''253=hy|'''196=daar toe|'''476=eenige|''738=last|''164=heeft|'698=ontfangen|'792=op|'''220 ''857 9 11 2 3=een decente|v35=wyze|v85=sal|''494=insinueren|'''209=dat|''114=haar ho mog|917 428 '''317=by aldien|'''290=deselve|775=bevinden|55 19 64 ^841=mogten|'''210=dat de|^959 25 48=totale|3 34=|20 1 21 16=uine|=91=van den|55 30 17 ''126 16 90=maashandel|''383 61 24 14 27 28 43 33 90=inevitabel|=897=was|15=en|v210=sonder|''306=hoop|'393=om|'787=op|'''464=de een|'376=of|479=andere|v35=wyze|^840=te|6 39 196 185 15=konnen|=987=worden|624=behouden|'173=na het|687=begrip|=82=van|^657=sommige|'''280=des|702=kundig|'''221=de|'53~=middelen|''387=in de|''126=hand|''153=hebben|'404=om het|146 '395 105 72 41 46=comptoir|^840=te|=947 90=well|'319=notabel|^837=te|155 100 179 165 86=kunnen|50 44 '186 115=benadeelen|'378=ofte|'107=misschien|'''888=geheel en al|''456=infructueus|''867=maaken|=861=wanneer|268=aan deselve|'''471=eens|''382=in|'''862=gedagten|56 100 98 105 77=mogte|''683=koomen|'394=om|''109=haar|175 141 56 7 108 103 65 144=comptoir|=82=van|29 191 178 162=venlo|^839=te|=328=verplaatsen|'158=na|193 126 161 42 81 6=catwyk|'785=op|76 38 106 157=maze|115=en|436=aldaar|36=de|=541~=volle|^287~=regten|=500=volgens|'''224=den|^832=tarif|=84=van|'377 v400 v345 v396=#1683|=839=te|'''371=doen|'445 113 =123=ontfangen|'''378=dog|'''209=dat|''253=hy heer|:149=greve van gronsvelt|188 96 ^851=egter|=947=wel|174 62=is|^63~=gepersuadeert|'''209=dat|''115=haar ho mogende|'291=nimmer|^964=tot|'''724=deese extremiteit|v264=sullen|795=bewilligen|447=als|''387=in de|403 ''296 192=allerhoogste|'304=nood|=861=wanneer|434=alles|^840=te|=225=vergeefs|v239=soude zyn|^894~=getenteert|'''582=en|'''207=dat|'''223=den|56 107 66 ''126 157 178=maashandel|'''831=gantsch|11=en|428=al|v236=soude|'122 15=moeten|223~=geabandonneert|=987=worden"""
P=P.replace("^959 25 48=totale|3 34=|20 1 21 16=uine","^959 25 48 3 34 20 1 21 16=totale ruine")
out=[]
for s in P.split('|'):
    m=re.match(r"^(.*\d~?)=([^=]+)$",s); out.append((m[1],m[2]))
c=[]
for l in open('cipher.txt'):
    if l[0]!='#': c+=[t.rstrip('?') for t in l.split()[1:] if re.search(r'\d',t)]
f=' '.join(a for a,b in out).split()
for i,(a,b) in enumerate(zip(f,c)):
    if a!=b: print('ecart',i,a,b); break
print(len(f),len(c),len(out),'reste',c[len(f):])
open('pairs.tsv','w').write('groupes\tclair\n'+''.join(f'{a}\t{b}\n' for a,b in out))
