# Transcription of HStAS A 16 a Bü 402, Bild 13-21 and 23-25 (as read on the images). Writes the TSV tables, checks the two built-in redundancies.
import os,sys
O=sys.argv[1]; L='abcdefghiklmnopqrstuvwxyz'
C={}
def col(p,bild,s):
    ws=[w.strip() for w in s.replace('\n',' ').split(',')]
    assert len(ws)==25,(p,len(ws))
    for l,w in zip(L,ws): C[p+l]=(w,bild)
col('t',13,'aber,Abrechnung,Abreise,Abschluß,Abtey,äusserst,allein,alle,allenfalls,allgemein,als,alsdann,also,an,ander,anfangs,Anlaß,Anspruch,Anstand,Antheil,Antrag,Antwort,Armee,Arrondissement,Art')
col('v',13,'auch,auf,Aufschub,Aufsicht,Auftrag,Augereau,Auswärtig,Baaden,bald,Basel,Bayern,bedenklich,Befehl,Belgien,Benehmen,Berlin,Bern,Beschaffenheit,Beschluß,Beschwerde,besser,besorgen,besonders,Betrachtung,bewirken')
col('u',13,'bey,Bezahlung,billig,bin,bis,Bonaparte Consul,Bonaparte Joseph,Bureau,Cambaceres,Canonicat,Canonici,Churfürst,Clarke,Closter,Cobenzl,Comit. Gesandte,Comerce,Compensation,Conseil conservateur,Consul,Consulat,Contribution,Convention,Credit,dafür')
col('q',14,'dafür halten,damit,darüber,das,daß,daß nicht,davon,Depêche,Departement,der,die,das,derselbe,dieselbe,dasselbe,dieser,diese,dieses,Ding,Dingen,disseits,discours,Donau,durch,Effingen')
col('s',14,'ein,eine,eines,Einfluß,einig,Einigkeit,einigermassen,einverstanden,Einverständniß,einzig,Ellwangen,Ende,endlich,England,Englisch,Engl. Subsid. Tractat,entgegen,Erfolg,erklären,Erklärung,ernstlich,Erzherzog,es,Eßlingen,etwas')
# column s: the scribe skipped ss (entgegen sr, Erfolg st ... es sy, Eßlingen sz) and closed with stz = etwas
_s=[C.pop('s'+l) for l in L]
for c,v in zip([ 's'+l for l in L if l!='s']+['stz'],_s): C[c]=v
col('r',14,'Eifer,feindlich,Folge,Frage,Frankreich,Französisch,Französ. Gouvernement,Franzosen,Frieden,Friedens Unterhandlung,Friedens Tractat,Friedlich,füglich,für,Fürsten,gänzlich,geben,gegeben,gefährlich,gegenwärtig,geheim,Geheimniß,Geh. Rath,gehen,gegangen')
col('n',14,'gehört,Geld,gemeinschaftlich,gemäß,General,geneigt,genug,Genugthuung,gering,gern,gesagt,Gesandter,Gesandtschaft,geschehen,geschehen lassen,geschwind,gesezt,gesezt daß,gesinnt,gestern,gethan,getreu,gewafnet,gewis,glauben')
col('p',14,'glaubwürdig,gleich,gleichbald,gleichmäsig,Gouvernement,groß,Grösse,Grund,gut,gültig,haben,haben wollen,hat,hätte,Hardenberg,Haugwiz,Hauptpunkt,hauptsächlich,Herzog v. Würtemberg,Hessen Cassel,Hessendarmstatt,heute,Heilbronn,hier,hieher')
col('o',14,'hierauf,hieraus,hierüber,Hof,Hofnung,Jahr,Jährlich,ich,jeder,jede,jedes,jemals,jenseits,jetzo,im,in,indem,indemnisation,indemnisations object,indessen,Innhalt,insbesondere,Interesse,ist,Italien')
col('k',15,'Kaiser Röm.,Kaiser Russ.,Kaiserin Russ.,Kaiserlich,kann,Kehl,kein,klar,können,,konnte,Krieg,Lage,Landschaft,Lehrbach Graf,leicht,Lieferung,Lieferant,Linie,London,Luchesini,Ludwigsburg,Luneville,machen,machte')
del C['kk']; C['ktz']=('man',15)
col('l',15,'Mantua,Maynz,Marchthal,mediation,mehr,mehrentheils,mein,meiste,meistens,Meynung,ministre,mir,mißbilligen,mißtrauen,mit,Mitglieder,Mittel,möchte,möglich,Möglichkeit,Mömpelgart,Monat,monatl. Contribution,Moreau,Mosel')
col('m',15,'Mühe,muß,mußte,müssen,muthmassen,Muthmassung,nach,nachdem,Nachfrage,nachgeben,Nachricht,Nachtheil,nächstens,Naturalien,nehmlich,Neresheim,Neuhausen,neutral,Neutralität,nicht,nicht allein,nichts,nichts desto weniger,niemals,Niemand')
col('i',15,'nirgends,noch,nöthig,Nothwendigkeit,Note,Norden,nur,nützlich,Nutzen,ob,Oberkirch,obschon,oder,oft,ohne,Oppenau,Pacification,Paris,Parthie,Pfand,Pfauhausen,Pitt,Präsent,Preussen,Preussisch')
col('h',15,'Preussisch Cabinet,Pflicht,Punct,Quelle,Rath,rathgeben,ratification,Rechnung,recht,rechtmässig,reden,Rede,Reichsstände,Reichsstädte,Reichstag,Reise,Relation,Republik,Republik Französ.,Reutlingen,Requiriren,Requisition,Revenüen,Rhein,Richtschnur')
col('f',15,'richtig,rüsten,Russisch,Sache,Sachsen,sagen,sagte,Salmansweil,Satz,Secularisation,Secularisiren,schädlich,scheint,schlimm,Schuld,schuldig,Schutz,schwach,Schwaben,Schwäb. Kreis,Schwäb. Gmünd,Schwäbisch Hall,schwer,schwerlich,sehr')
col('g',16,'Seite,Separat,seye,seyn,sich,sicher,sicherlich,so,sodann,sofern,solang,sondern,sonsten,so oft,so sehr,so wohl,Sorge,sorgfältig,Sprache,sprechen,Sprengporten,Stände,stark,stärker,stehen')
col('e',16,'steht,stets,Strasburg,sterben,Stuttgart,Stütze,Subsidien,System,Tag,täglich,Talleyrand,Tausch,Theil,theilhaftig,theilen,theils,Thugut,Teutsche,Teutschland,thun,thunlich,Tractat,Tribunat,Truppen,übel')
col('d',16,'über,Übergabe,übergeben,übergehen,überhaupt,überlassen,überlegen,Überlegung,übermässig,überschreiten,übrig,um,Umschweif,umsonst,Umstand,unangenehm,unbillig,und,undienlich,uneinig,Uneinigkeit,ungeachtet,ungegründet,ungern,ungern thun')
col('y',16,'zuschreiben,zur,zurück,Zusage,zusagen,Zusatz,Zustand,zustandbringen,zustandkommen,zuviel,zuvor,zuwider,zuwiderlaufen,zwar,Zweck,zwekmäsig,zwekwidrig,Zweifel,zweiflen,zweifelhaft,Zweybrück,Zwiefalten,zwingen,Zwang,zwischen')
col('c',17,'ungern gethan,unten,unterhandlen,Unterhandlung,unterreden,Unterredung,Unterschied,unterstützen,Unterstützung,unterwerfen,Unterwerfung,unverrichtet,unvermuthet,Ursach,Urtheil,Ursprung,Vasall,verabreden,Verabredung,verändern,Veränderung,verbergen,verbarg,Verbindung,verdacht')
col('b',17,'verderblich,Vereinigung,Verfassung,verfertigen,Verfertigung,vergebens,vergeblich,Verglich,verglichen,Verhältniß,verhüten,verlieren,vermehren,vermeiden,vermögen,verrichten,Verrichtung,versichern,Versicherung,versuchen,Versuch,Vertrag,Vertrauen,verursachen,verwahren')
col('a',17,'verweigern,Verweigerung,verwenden,Verwendung,verwilligen,Verwilligung,Verziehen,Verzug,viel,vielleicht,vielmehr,vollenden,Vollendung,voll,völlig,von,vor,voran,voraus,vorbey,vorbringen,vorher,vorher bestimmen,Vorsicht,Vortheil')
col('',18,'Vorwand,Vorzug,Waffenstillstand,wahr,Wahrheit,wahrscheinlich,war,wäre,warten,warum,was,Wechsel,weder,wegen,weigern,weil,Weise,weiter,weitläuftig,welcher,welche,welches,wenig,weniger,wenigstens')
col('w',18,'wenn,werde,weßhalben,wichtig,Wickham,widerlegen,Widerlegung,widersetzen,Widersetzung,widersprechen,Widerspruch,wie,wieder,wiederherstellen,Wiederherstellung,Wien,will,willfahren,Willkühr,wird,wirken,Würtemberg,wissen,wo,wofern')
col('x',18,'woher,wohin,wohl,wollen,wollte,worden,wünschen,Wunsch,würde,wurde,Zeit,Zeitlang,Ziel,Zielen,zu,zudem,zuerst,zufrieden,Zufriedenheit,zufriedenstellen,zugeben,zugegeben,zugleich,Zukunft,zukünftig')
# supplement, Bild 23-25
N={}
def nach(p,bild,s):
    ws=[w.strip() for w in s.split(',')]
    assert len(ws)==25,(p,len(ws))
    for l,w in zip(L,ws): N[p+l]=(w,bild)
nach('aq',23,'Aalen,abändern,Abänderung,abgeändert,abbrechen,Abend,abermalig,Abfall,abfassen,Abfassung,Abfertigung,abfertigen,abfinden,Abfindung,Abgang,abgehen,abhalten,abhängen,Abhängikeit,abkürzen,Ablauf,ablehnen,abmessen,Abneigung,Abrede')
nach('ar',23,'Abschiednehmen,Abschrift,abseiten,Absicht,absondern,Absonderung,abstrahiren,abtreten,Abtretung,abwarten,abweichen,abwenden,Adresse,Aechtheit,alsbald,Alliirte,alt,anfangen,Anfang,anführen,Anführung,Angabe,Anhang,ankommen,Ankunft')
nach('as',23,'annehmlich,Anrede,anschließen,Ansehen,Ansicht,anständig,anwenden,Anwendung,anwesend,Anwesenheit,Argwohn,Artikel,auffallen,aufklären,aufrechthalten,aufschieben,Aufschluß,aufsehen,Augenmerk,aus,Ausdruk,Ausgang,Auskunft,Ausnahme,ausweichen')
nach('at',24,'auszuweichen,Autorität,Balley,Bedünken,befördern,Beförderung,Begebenheit,begründen,behutsam,bekräftigen,Belang,bemerken,berechtigt,bereit,bereitwillig,berichten,Bericht,berufen,berühren,besizen,Besiz,Beständigkeit,bestätigen,bestimmen,Bestimmung')
nach('au',24,'betreff in,bevollmächtigen,Beweggrund,Beweiß,beyde,beynahe,Beysiz,Beyseyn,Beystand,bezeugen,beziehen,Beziehung,Biberach,billigen,Billigkeit,Bißthum,bisher,bleiben,Böhmen,Bottschaft,bringen,Bruch,Buchau,Burgau,Comal')
nach('av',24,'Congreß,da,dabei,daher,doch,Dinkelsbühl,Eigenschaft,eigentlich,einwilligen,Einwilligung,Elchingen,erfüllen,erläutern,Erläuterung,erste,erweitern,Erweiterung,fernerhin,finden,fordern,Forderung,fortsezen,Gährung,gebräuchlich,gefaßt')
nach('aw',24,'gegen,Gegenstand,Gmünd,genehmigen,Geschäft,Giengen,Grenze,günstig,Hall,halten,herbey,hervor,hiesig,hoch,Hochberg,höher,Höchstdieselbe,Hülfe,immer,ingleichem,irgend,kommen,künftig,kurz,Land')
nach('ax',24,'lange,langsam,lassen,leiden,lezte,Licht,lieb,liegen,Mäßigung,Maasregel,meynen,Menge,Mißverstand,mittelbar,mittheilen,Monarchie,morgen,nahe,näher,nähern,Name,namentlich,natürlich,neben,nehmen')
nach('ay',24,'neu,Nördlingen,nun,Opfer,ordnen,Ordnung,Oesterreich,Person,Plan,Pfullendorf,Proportion,qualificiren,rathsam,Rechenschaft,rechnen,rechtfertigen,Regreß,Reichsschluß,Reichssache,relativ,Revers,Richtigkeit,Rolle,Rüksicht,Rüksprache')
nach('az',25,'saumselig,Schaden,schäzen,Schein,schließen,Schluß,schon,Schwierigkeit,sogar,solcher,Souverain,Staat,Stadt,statt,Stelle,Stift,Stimme,Stoff,Strich,Stük,suchen,termin,That,Theilnahme,Titel')
nach('ba',25,'trachten,tragen,treffen,tretten,überall,Uebereinkunft,Uebergewicht,überspannt,übertragen,Ueberzeugung,überzeugen,Ulm,Umfang,umgehen,umher,Ungarn,unabhängig,unauflöslich,unbedingt,unbekannt,unbeschadet,undeutlich,ungesäumt,unmittelbar,unmöglich')
nach('bb',25,'Ursperg Abtei,Urkunde,Verbindlichkeit,Verdienst,verhandlen,verhindern,verlangen,verlauten,Verlust,vermindern,vermitteln,vermuthen,verschieden,versezen,versprechen,verzögern,vorrüken,Vorschlag,vorstellen,vortheilhaft,Vortrag,Vorwissen,Vorwurf,vorzüglich,Wahlcapitulation')
for l,w in zip('abcdefg','Wahrnehmen,wechselseitig,Weingarten,Wille,wirksam,Zahl,Zufall'.split(',')): N['bc'+l]=(w,25)
# homophone triples written beside the words (encipherment side)
H={}
for r in '''te ano aof apd|vf aaa abt|vh aan acw|vl aak acp|vq anp aog ape|uf aab aba ack adi aem aff afp|ug aaz abx acf adk aep afb|um aar abc aca add aey afi|uo anq aoh|up akx aln amm|uu aav abb acm adf aer|uw aky alo amn|qz aaf abk adc|sl aam abf acr|so aad abh acx|sp aap acu adg|sq aax abl acz|sz aat acy|re aac abd acn afd|rf aal aco ady|rg aao abg ada afk|rh aas abi acv|ri aai abe acg|rk aaq abm acs adb|rl aae abn acd adu|nb aag abo acq|nm aah abp acl|nn aau abq aef|pe aaw abr ach|pt aay abs acb ade afa|pu abu ace adh|pv aby aci|px abv act adl|od abw adm aea|os abz adn aeb afc|ot ado aek afg|ka adp aec afe aga|kb adq aed afh agi|kc adr aeg afl|kd ads aeh afm agb|ko adt aee afn|kp adv aei afo|ku adw ael afq|kv adx aen afr|kx adz aeo afs|lc aeq aft agc|ld aes afu agd|ll aet afv age|lv aeu afw agf|lx aev afx agg|ly aew afy agh|mo aex afz agk|mq aez agl aha|mr agm ahb aia|ms agn ahc aib|mt ago ahd aic|il agp ahe aid|iq agq ahf aie|ir agr ahg aif|is ags ahh aig|iv agt ahi aih|iw agu ahk aii|ix agv ahl aik|iy agw ahm ail|iz agx ahn aim|ha agy aho ain|hg agz ahp aio|hn ahq aip aka|ho ahr aiq akb|hp ahs air|hs aht ais akc|ht ahu ait akd|hu ahv aiu ake|hv ahw aiv akf|hw ahx aiw akg|fc ahy aix akh|fh ahz aiy aki|fk ahtz aiz akk|fl akl ala ama|ft akm alb amb|fu akn alc amc|fv ako ald amd|fw akp ale ame|gb akq alf amf|gv akr alg amg|gw aks alh amh|ee akt ali|eg aku alk ami|el akv all amk|er akw alm aml|es akz alp amo|et alq amp ana|ew alr amq anb|ey als amr anc|cc alt ams and|cd alu amt ane|bh alv amu anf|bw alw amv ang|ad alx amw anh|c aly amx|m alz amy|we amz ani aoa|wl ank aob|wq anl aoc apa|ww anm aod apb|yw ann aoe apc'''.split('|'):
    a=r.split(); H[a[0]]=a[1:]
names={}
# decipherment side, Bild 19-21 (independent page): code of the main table standing for the word written there
D={}
def tri(p,s,letters=L):
    a=s.split()
    assert len(a)==len(letters),(p,len(a),len(letters))
    for l,k in zip(letters,a): D[p+l]=k
tri('aa','vf uf re so rl qz nb nm ri vl rf sl vh rg sp rk um rh sz nn uu pe sq pt ug')
tri('ab','uf uu um re ri sl rg so rh qz sq rk rl nb nm nn pe pt vf pu px od ug pv os')
tri('ac','um pt rl pu ug ri pe pv uf nm uu re rf vl nb sl rk px sp rh vh so sz sq',L.replace('c',''))
tri('ad','rg rk qz um pt uu sp pu uf - px od os ot ka kb kc kd ko rl kp ku kv rf kx')
tri('ae','od os ka kb ko nn kc kd kp ot ku uf kv kx ug lc uu ld ll lv lx ly mo um mq')
tri('af','pt ug os re ka uf ot kb um rg kc kd ko kp uf ku kv kx lc ld ll lv lx ly mo')
tri('ag','ka kd lc ld ll lv lx ly kb mo mq mr ms mt il iq ir is iv iw ix iy iz ha hg')
tri('ah','mq mr ms mt il iq ir is iv iw ix iy iz ha hg hn ho hp hs ht hu hv hw fc fh'); D['ahtz']='fk'
tri('ai','mr ms mt il iq ir is iv iw ix iy iz ha hg hn ho hp hs ht hu hv hw fc fh fk')
tri('ak','hn ho hs ht hu hv hw fc fh fk fl ft fu fv fw gb gv gw ee eg el er up uw es')
tri('al','fl ft fu fv fw gb gv gw ee eg el er up uw es et ew ey cc cd bh bw ad c m')
tri('am','fl ft fu fv fw gb gv gw eg el er up uw es et ew ey cc cd bh bw ad c m we')
tri('an','et ew ey cc cd bh bw ad we wl wq ww yw te vq uo','abcdefghiklmnopq')
tri('ao','we wl wq ww yw te vq uo','abcdefgh')
tri('ap','wq ww yw te vq','abcde')
null3=['an'+l for l in 'rstuvwxyz']+['ao'+l for l in 'iklmnopqrstuvwxyz']+['ap'+l for l in 'fghikl']
E={}
for k,v in H.items():
    for t in v: assert t not in E,(t,k,E[t]); E[t]=k
bad=[(t,E.get(t),D.get(t)) for t in sorted(set(E)|set(D)) if E.get(t)!=D.get(t)]
print('triples: encipherment side',len(E),'decipherment side',len(D),'nulls',len(null3),'mismatches',bad)
X={'lgy':'Kalitschew','dvm':'Kalitschew','zim':'Kalitschew','xpq':'Kalitschew','rls':'Kalitschew','tlq':'Kourakin','lvp':'Kourakin','rol':'Kourakin','lam':'Kourakin','saw':'Kourakin'}
# letters
A='''a 39 76 7 20 117 156 191 205|b 14 58 87|c 148 81 27|d 130 4 177|e 29 64 99 134 168 200 196|f 84 119 154|g 90 125 160|h 9 44 79 114|i 2 37 72 107 142 175 23|k 25 60 95|l 33 68 103|m 110 145 178|n 93 128 162|o 13 48 83 118 153 186 74|p 132 166 198|q 16 51 86|r 53 88 123 158|s 77 112 147 180|t 31 66 101|u 45 80 115 150 183 193|v 69 104 139 173|w 137 170 202|x 63 98|y 56 91|z 120 189'''
ea={}
for r in A.split('|'):
    a=r.split()
    for n in a[1:]: assert int(n) not in ea; ea[int(n)]=a[0]
B='2i 4d 7a 9h 13o 14b 16q 20a 23i 25k 27c 29e 31t 33l 37i 39a 44h 45u 48o 51q 53r 56y 58b 60k 63x 64e 66t 68l 69v 72i 74o 76a 77s 79h 80u 81c 83o 84f 86q 87b 88r 90g 91y 93n 95k 98x 99e 101t 103l 104v 107i 110m 112s 114h 115u 117a 118o 119f 120z 123r 125g 128n 130d 132p 134e 137w 139v 142i 145m 147s 148c 150u 153o 154f 156a 158r 160g 162n 166p 168e 170w 173v 175i 177d 178m 180s 183u 186o 189z 191a 193u 196e 198p 200e 202w 205a'
da={int(t[:-1]):t[-1] for t in B.split()}
print('numbers: encipherment',len(ea),'decipherment',len(da),'mismatches',[(n,ea.get(n),da.get(n)) for n in sorted(set(ea)|set(da)) if ea.get(n)!=da.get(n)],'nulls',205-len(da))
os.makedirs(O,exist_ok=True)
with open(O+'/key.tsv','w') as f:
    f.write('code\tkind\tvalue\tsource (Bild of A 16 a Bü 402)\n')
    for n in range(1,206): f.write(f"{n}\t{'letter' if n in da else 'null'}\t{da.get(n,'')}\t16, 18\n")
    for c,(w,b) in C.items(): f.write(f'{c}\tword\t{w}\t{b}\n')
    for t in sorted(D):
        k=E.get(t) or D[t]; f.write(f"{t}\tname\t{C[k][0]}\t{C[k][1]}, {19 if t<'afq' else 20 if t<'alo' else 21}\n")
    for t in null3: f.write(f'{t}\tnull\t\t21\n')
    for t,w in X.items(): f.write(f'{t}\tname\t{w}\t15\n')
    for c,(w,b) in N.items(): f.write(f'{c}\tword (supplement)\t{w}\t{b}\n')
print('words',len(C),'supplement',len(N))
cl=set(C)&(set(D)|set(N)|set(X)|set(null3)); print('collisions',cl, set(N)&set(D))
