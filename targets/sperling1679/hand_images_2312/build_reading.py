"""Splits the settled transcription into words, applies key v4 unchanged, checks every word against its groups, counts."""
import csv,re,sys
K={r['code']:(r['value'],r['provenance']) for r in csv.DictReader(open('key_sperling1679_v4.tsv',encoding='utf-8'),delimiter='\t')}
NOGLOSS={'48','102','116','137','145','178','180','197','225','235','245','247','317','336','6'}
# proposed after the measure (never counted as sure under v4)
P={'49':'ac','59':'ap','73':'bä','74':'bö','76':'ca','124':'fl','208':'lu','240':'ob','132':'få','215':'mb','291':'sl'}
# word:number of groups[:grade[:note]]  grade s (default), p probable, u unresolved, n numeral, x cut by page end
W={}
W['00134']='''när:2 min:2 ut:2 sände:3 ifrå:2 Lübeck:3 sigh:2 infinner:5 |
och:1 tro:2 de:1 meste:3 at:1 dhet:2 vil:2 giela:3 Malmö:1 |
låter:3:p:310_written_for_210 iag:2 efter:2 mäieligheten:6 medh:2 al:1 flit:2:u:code_124 sättia:4 alt:2 i:1 sådant:4 skick:3 |
med:2 gudz:2 kraftige:4 bistånd:5 tilbörligen:7:u:code_74 kunne:3 taga:2 emot:2 dhem:2 och:1 giöra:3 en:1 kraftig:4 motvärn:4 |
af:1 alt:2 dhet:2 som:2 K.M:t:1 alernådigst:6 befaler:4 låta:2 utur:4:p:stray_35 acht:3:u:code_49 utan:3 alt:2 behörigen:5 observeras:6:u:code_240 hvad:2 som:2 til:2 säkerheten:6 och:1 defensionen:6 reqvireras:6 fouragen:4 minskas:5 efter:2 handen:4 |
materien:4 til:2 at:1 brinna:3 dher:2 medh:2 aftager:4 iag:2 låter:3 nu:1 under:3 pretext:5 af:1 at:1 giöra:3 någon:3 provision:5 för:2 K.M:t:1 arme:2 utdela:4 1000:1:n tunnor:4 sädh:2 åt:2 borgarne:5 |
ginast:3 skole:3 förvandla:6 til:2 tort:2 brödh:3 på:1 slottet:4:u:291_sl har:2 iag:2 reda:2 til:2 en:1 3000:1:n lispund:5 af:1 det:2 slaget:4:u:291_sl til:2 redz:2 förutan:5 inemot:3 300:1:p:300_as_a_number tunnor:4 miöl:3 som:2 der:2 och:1 äre:2 |
om:1 något:3 förefaler:6 skal:3 brödet:4 intet:3 tryta:3 |
annan:3 provision:5 vil:2 iagh:2 efter:2 mäieligheten:7 förvara:5 på:1 slottet:4:u:291_sl |
intet:3 kunna:3 hindra:4 eler:2 divertera:5 folket:4 ifrå:2 defensionen:6 styckerne:5 äre:2 så:1 disponerade:6 at:1 fienden:4 skal:3 få:1:u:132_få nogh:2 at:1 giöra:3 innan:3 han:2 får:2:u:132_få post:2 när:2 under:3 fästningen:6 amunitionen:2 har:2 iag:2 så:1 fördelt:4 |
icke:2 alenast:4 medh:2 gudz:2 hielp:3 kan:2 vara:2 väl:2 förvarat:5 utan:3 och:1 altidh:3 vidh:2 handen:4 in:1 summa:3 här:2 skal:3 intet:3 fela:2 på:1 almenniskeligh:8 försorg:5 |
vilia:3 vi:1 förvänta:6 af:1 gudz:2 hand:3 och:1 intet:3 tänkia:4 på:1 annat:3 än:2:p:the_key_gives_ån huru:2 vi:1 troligen:4 kunne:3 tiena:3 K.M:t:1 så:1 länge:3 vi:1 lefva:3:p:138_written_for_130 |
besegla:4 samma:3 troheet:4 med:2 vårt:2 lif:2 och:1 blodh:2'''
W['00142R']='''magazinet:5 på:1 bästa:3:u:code_73 sättet:4 blifver:4 menagerat:5 och:1 dher:2 näst:2 fouragen:4 sat:2 i:1 sådan:3 säkerhet:5 at:1 derigenom:5 medh:2 gudz:2 hielp:3 ingen:3 fara:2 skal:3 vara:2 at:1 förmoda:4 |
innan:3 6:1:n vekor:3 skule:4 danske:4 trouperne:6 stå-:2:x |'''
W['00152R']='''dhese:3 preparatorier:7 giela:3 hit:2 eller:3 och:1 något:3 intenderas:6 emot:3 K.M:t:1 gifver:3 tiden:3 |
de:1 tuenne:3 ragementer:6 skole:3 stå:2 i:1 Lund:3:u:code_208 siukdomen:6 tag-:2:x |'''
W['00157L']='''utaf:3 dhen:2 danske:4 trompetaren:6 detta:3 kunnat:4 utleta:4 at:1 fiendens:5 fulkombligh:6:u:215_mb dessein:4 är:2 at:1 tentera:5 här:2 på:1 Malmö:1 så:1 snart:3 vatnet:4 blir:2 reent:3 och:1 då:1 skal:3 fotfolket:6 medh:2 amunition:1 och:1 artilleriet:6 under:3 faveur:3 af:1 flottan:4:u:code_124 debarqveras:7 vidh:2 Limhampn:5 |
mil:2 härfrå:4 |
[367]:1:u:code_367 gå:1 landvägen:6 frå:2 [347]:1:u:code_347 och:1 Landskrona:1 och:2 om:1 K.M:t:1 kommer:3 os:1 til:2 secours:4 kunne:3 de:1 således:4 dheste:4 snarare:4 salvera:4 [368]:1:u:code_368 och:1 artilleriet:6 på:1 skepen:4 och:1 [367]:1:u:code_367 taga:2 retraiten:6 åt:2 Landskrona:1 |
ruinera:4 staden:4 medh:2 eld:2 |
ala:2 brennande:5 materier:4 skole:3 fela:2 dem:2 ty:1 husen:3 blifva:3 tomma:3 nogh:2 |
fiendens:5 dessein:4 är:2 at:1 komma:3 alenast:4 medh:2 |
à:1 |
man:2 til:2 denne:3 entreprisen:6:p:no_e_written |'''
T={}
for l in open('transcription.txt'):
    k,v=l.rstrip('\n').split('\t'); d={'A':'00134','D':'00142R','E':'00152L','F':'00152R','G':'00157L'}[k[0]]
    if k=='D-L08': v=''   # 44 is the catchword; "stå-" is taken with it below
    T.setdefault(d,[]).extend((k,g) for g in v.split() if g!='|')
T['00142R'].append(('D-L08','44')); T['00152R']=T['00152R'][:]
def dec(gs): return ''.join('K.M:t' if g=='335' else K[g][0] if g in K else f'<{g}>' for g in gs)
def fold(s): return re.sub(r'[^a-zåäö0-9]','',s.lower()).replace('v','u')
tot={}
for d,s in W.items():
    i=0;rows=[];gs=T[d]
    if d=='00142R': pass
    for w in s.split():
        if w=='|': continue
        m=re.match(r'(.+?):(\d+)(?::([spunx])(?::(.*))?)?$',w); name,n,g,note=m[1],int(m[2]),m[3] or 's',(m[4] or '').replace('_',' ')
        name=name.split('=')[0]; seg=gs[i:i+n]; i+=n; codes=[x for _,x in seg]; raw=dec(codes)
        if g=='s' and any(c not in K for c in codes): sys.exit(f'{d} {name} {codes}')
        a,b=fold(name),fold(raw)
        if g=='s' and a!=b: note=(note+'; ' if note else '')+'key gives '+raw
        if g=='u' and any(c in P for c in codes): note+=' ; with proposed value: '+''.join(P.get(c,K.get(c,('',))[0]) for c in codes)
        rows.append([seg[0][0],name,' '.join(codes),raw,{'s':'sure','p':'probable','u':'unresolved','n':'numeral','x':'cut at page end'}[g],note, 'yes' if set(codes)&NOGLOSS else ''])
    if i!=len(gs): print(d,'LEFT',i,len(gs),gs[i:i+5])
    c=lambda t:sum(r[4]==t for r in rows)
    N=c('sure')+c('probable')+c('unresolved'); ng=sum(r[4]=='sure' and r[6]=='yes' for r in rows)
    fix=sum(1 for r in rows if r[4]=='unresolved' and 'proposed' in r[5])
    print(d,'words',N,'sure',c('sure'),f"{100*c('sure')/N:.1f}%",'probable',c('probable'),'unresolved',c('unresolved'),'| closed by proposed values',fix,f'{100*(c("sure")+fix)/N:.1f}%','| sure words with a code without gloss',ng)
    for r in rows:
        if r[5].startswith('key gives'): print('   ',r[1],r[2],r[5])
    with open(f'reading_{d}.tsv','w',encoding='utf-8') as f:
        f.write('line\tword\tgroups\tkey_v4_output\tstatus\tnote\tuses_code_without_gloss\n'); f.writelines('\t'.join(x or '-' for x in r)+'\n' for r in rows)
