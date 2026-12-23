"""words.txt from the segmentation below; fails if a word does not equal the key's output of its groups.
word = as the key gives it; word!wanted = one digit changed; word?wanted = a hole; -?wanted = a word wholly in the binding;
word* = split at a page turn, not counted. _ = a group partly hidden by the binding (written ~ in the transcription)."""
import re,os
P='../../' if os.path.exists('../../key.tsv') else './'
key={}
for f in(P+'key.tsv',P+'key_corrections.tsv'):
  for l in open(f,encoding='utf-8'):
    p=l.rstrip('\n').split('\t')
    if l[0]!='#' and p[0].isdigit(): key[p[0]]=p[1]
W={}
W['301R']='''alhiesige kayserliche minister mit welchem ich ekmt aller_nedigstem?allergnedigstem befehl zu folge
gemeyne intehsse?interesse anlangen an mich geschrieben
dess königs in pohlen gutte intention mit ekmt eine rahere!nähere verbindnus einzugehen
herr zierowski schreiben circa moam!modum tractandi sich aussgelassen ware wann so_che?solche alliance aufs geheimste et citra strepitum legationis
_handelt?behandelt werden auss cehnen!dehnen mir _gesetzten?vorgesetzten schrancken me_ner?meiner actiuitaet mich begeben'''
W['302L']='''und gern in eine kappe die mn?meinen schultern nicht gerech_?gerecht der ardelionum _nheit?gewohnheit
herr zierowski s_?schon vor diesem zu mun_?mündlich gegen mir geredet
herr bern_?Bernig daselbst ankommen und verlau_?verlautet habe dass ein ambassadur von ekmt zu schwed_?Schweden'''
W['302R']='''folgen wurde so mis!mir gar nicht anstandig gewesen zu horen es wurde bey dehm verbmeiben!verbleiben
eine uollmacht und instruction pro foedere zur hand haben keinesweges aber ein ambassadur geschickt werden solle
den frantzösen und brandenburg allzugrosse ombrage gebe und sie zu einer gegen negotiation nicht zu sehr allarmire
dass unter ihnen keine grossere sorge ist scientifica scientia als dass es zu keiner alliance zwischen ihro kayserlichen maiestat meinnem allergradigsten!allergnädigsten herrn schwedn und pohlen kommen möcht
die herrn pohlen sagen nicht mit prigeln unter die uogel werfen sie sexn!seyn ohn dass unglaublich sorgfaltig
am brandenburgschen hofe auch hiervon den frantzösen nichts anders als hievon reden in summa sie sind ihnen nichts guttes bewust die abschickung'''
W['303L']='''eines ambassadus?ambassadeurs redressi_?redressiren konte ware es zur zeit _r?sehr gutt rebus secrete _ctis?confectis possunt in poste_?posterum per legatos solennitate?solennitates achiberi!adhiberi
resolutionibus ads_ti?adstiti so dann eyle vora?voran zeitlich nach warschaw _?und nschte?wünschte auch daf_?daselbst bald einfinden möcht damit wir ci_ca?circa modum ein und anders abra?abreden
konten von chur brandenburg komt _?Herr von krakau als gesanter reli?Regi zu persohn_em?persöhnlichem ersuchen herr zierowski auss guttem ver_rauen?vertrauen schreibet ich bill_?billich'''
W['304L']='''fe* dass ich fast nichts anders da_?daher sclussen?schlüssen kan als dass solche?solches de concert geschehe
gleichen zetungen?zeitungen herumb geflogen _?dass eine alliance zwischen schwedn und pohlen abzu_deln?abzuhandeln und mit ehestem eine -?Ambassade von ekmt erwartet wurde
von ho?Hofe spargirt theils auss da_g?Dantzig geschrieben woden?worden _hner?Einwohner allhier einiger verrichtungen _?bey fe?Hofe gewesen dass dess königs vertrateste?vertrauteste ministri der cron sta_mexster?Stallmeister und secretariu?Secretarius sarnowki?Sarnowski von
stucke_?stücken und recht data mpera!opera auf die hn?bahn gebracht und weitleftig?weitläuftig exaggerirt hetn?hetten die kriegs wieder moscow darin ekmt numehr begrif_?begriffen weren
zuglei_?zugleich gemeldet worden dass zwischen schwedn _?und pohlen eine alliance obhanden ware und _?es'''
C=[re.sub(r'\{[^}]*\}','.',l).split('|') for l in open('../transcription_1682-12-06.txt',encoding='utf-8') if '|' in l and l[0]!='#']
C=[(i.strip(),[t for t in re.split(r'[.\s]+',b) if t]) for i,b in C]
val=lambda t:'_' if '~' in t else key.get(t,'')
out=['# page-line\tn\tgroups\tkey output\tstatus\twanted (from the sense or the clerk)'];tot={}
for pg in W:
  s=[(i,t) for i,b in C if i.startswith(pg) for t in b];k=0;n=0;c=dict(sure=0,slip=0,hole=0,split=0)
  for w in W[pg].split():
    split=w.endswith('*');w=w.rstrip('*');tg,fl,wa=re.match(r'([^!?]*)([!?]?)(.*)',w).groups()
    if tg=='-': tg=''
    st=k;a=''
    while a!=tg:
      if k>=len(s) or not tg.startswith(a): raise SystemExit(f'{pg} {w}: have {a!r} at {s[st:k+1]}')
      a+=val(s[k][1]);k+=1
    if fl!='?' and '_' in a: raise SystemExit(f'{w}: a hidden group must be a hole')
    kind='split' if split else {'':'sure','!':'slip','?':'hole'}[fl];c[kind]+=1;n+=1
    out.append('\t'.join([s[min(st,len(s)-1)][0],str(n),'.'.join(t for _,t in s[st:k]),a,kind,wa]).rstrip())
  if k!=len(s): raise SystemExit(f'{pg}: left {s[k:]}')
  tot[pg]=c;N=c['sure']+c['slip']+c['hole'];print(pg,'groups',len(s),c,'words',N,'sure',round(c['sure']/N,4),'with slips',round((c['sure']+c['slip'])/N,4))
open('words.txt','w',encoding='utf-8').write('\n'.join(out)+'\n')
a,b,h=[sum(t[x] for t in tot.values()) for x in('sure','slip','hole')];N=a+b+h
print('all',sum(len(b) for _,b in C),'groups; words',N,'sure',a,'slip',b,'hole',h,round(a/N,4),round((a+b)/N,4), 'distinct',len({t for _,b in C for t in b}))
