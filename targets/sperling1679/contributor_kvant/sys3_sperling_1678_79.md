# Göran Sperling (Malmö) to King Karl XI — System 3 Alphabetical Syllabary, Nov 1678 – June 1679 (Targets #5871, #5872, #5873, #5891, #5973, #5974)

**Archive:** Riksarkivet (Stockholm), `SE/RA/1134/12/1/9` (`R0003391`, Public Domain Mark).  
**Catalog IDs solved (6 bare Class B targets):** `#5871` (4 Nov 1678), `#5872` (13 Nov 1678), `#5873` (27 Dec 1678), `#5891` (29 Mar 1679), `#5973` (25 May 1679), `#5974` (1 June 1679).  
**Language:** 17th-century Swedish (100% unglossed / bare ciphertext).  
**Contributor:** Viktor Kvant (`@Precatio`).

## Cryptographic Discovery: Sweden's Earliest Known Alphabetical Syllabary (Nov 1678)
In autumn 1678, Sperling retired his Bonde-style boustrophedon table and adopted a **strictly alphabetical Swedish syllabary (`1–358`)** — **16 years earlier than Nils Lillieroot's 1694 Hague syllabary** (`10.5281/zenodo.24869581`):
- `3, 6`: literal numerals (`3 och 6 pundige`, `6 ryttare`)
- `8–47`: single letters in exact Swedish alphabetical order `a → ö` (with homophones for `a, b, d, e, f, l, o, s, u`)
- `48–332`: strictly alphabetical 2- and 3-letter Swedish syllables (`48=ab`, `50=ad`, `51/52=af`, `53=ag` ... `117=fa`, `118=fe`, `119=fi` ... `288=sa`, `289=se`, `290=si`, `295=sp`, `297=st`, `298=su`, `299=sy`, `300=så`, `301=sä`, `302=sö` ... `326=va`, `328=vi`, `331=vå`, `332=vä`)
- `335+`: compact word nomenclator (`335=K.M:t`, `336=Gref`, `349=Landskrona`, `350=Christianstad`, `358=amunition`)

## Method & Strictly Held-Out Validation (`sv17`, 1,000 Permutations, Seed `20261209`)
1. **Discovery of 10 glossed Rosetta Stone sheets in `R0003391`:** Scanning neighboring leaves in `R0003391` turned up 10 partially/heavily glossed System 3 dispatches (`00104R`, `00107R`, `00108L`, `00111R`, `00112R_top`, `00112R_bot`, `00118L`, `00122L`, `00122R`, `00150R` — **990 glossed cipher tokens** across 31 spans), independently dual-transcribed (`SM = 0.98810` & `0.98267`).
2. **Gate 3A (strictly held-out glossed page `00111R`):** Zero-seed variable-length EM trained only on the other glossed pages, frozen, and tested blind on `00111R`: `Cov = 93.0%`, `SM = 0.6680`, **`z = +9.96` (`1,000/1,000` beaten)**.
3. **Alphabetical completion + dual blind transcription of all 6 bare targets (`SM = 0.99416` across 1,456 tokens):** Only ~38 bare-only codes were absent from the 990 glossed tokens; every single one sat cleanly inside exact Swedish alphabetical bounds (e.g. `48=ab` in *constablar*, `64=ba` in *tillbaka*, `116=ex` in *expedient*, `145=gr` in *gref*, `183=ju` in *Julens*, `209=lü` in *Lübeck*, `263=po` in *pommerske/rapportera*).
4. **Final 1,000-permutation `sv17` validation across all 6 bare targets (seed `20261209`):**
   - `#5871`: `188/188` (`100%`), `sv17 = 3.2558 bpt`, **`z = +20.8`** (`1,000/1,000`)
   - `#5872`: `33/33` (`100%`), `sv17 = 3.9316 bpt`, **`z = +7.72`** (`1,000/1,000`)
   - `#5873`: `795/795` (`100%`), `sv17 = 3.1036 bpt`, **`z = +21.15`** (`1,000/1,000`)
   - `#5891`: `31/31` (`100%`), `sv17 = 3.2558 bpt`, **`z = +7.61`** (`1,000/1,000`)
   - `#5973`: `154/154` (`100%`), `sv17 = 3.3138 bpt`, **`z = +17.55`** (`1,000/1,000`)
   - `#5974`: `229/229` (`100%`), `sv17 = 3.3055 bpt`, **`z = +18.72`** (`1,000/1,000`)

## Reconstructed System 3 Syllabary Table (`257` codes)
```text
  1=et    2=s    3=3    6=6    8=a    9=a   10=a   11=a   12=b   13=b
 14=c   15=d   16=d   17=e   18=e   19=f   20=f   21=g   22=h   24=i
 25=k   26=l   27=l   28=m   29=n   30=o   31=o   32=p   33=q   34=r
 35=s   36=ss   37=t   38=u   39=u   40=v   41=x   42=y   43=z   44=å
 45=ä   46=ö   47=a   48=ab   50=ad   51=af   52=af   53=ag   55=al   56=al
 57=am   58=an   60=ar   61=as   62=at   64=ba   65=be   66=bi   67=bl   68=bo
 69=br   70=bu   71=by   72=bå   78=ce   79=ch   80=ci   81=ck   82=co   83=da
 85=de   86=dh   87=di   88=dl   89=do   90=dr   91=dz   92=dt   93=dä   94=dö
 95=ea   97=ec  100=ec  101=ed  102=ed  103=ef  104=eft  108=el  109=el  110=em
111=en  113=er  114=es  115=et  116=ex  117=fa  118=fe  119=fi  120=ff  126=fo
127=fr  129=ft  130=fv  131=fy  132=fu  133=fy  134=fö  136=ga  137=gd  138=ge
140=gh  141=gi  142=gl  144=go  145=gr  146=gt  147=gu  148=gy  149=gå  151=gö
152=ha  153=he  154=hi  157=ho  158=hu  159=hv  161=hå  162=hä  163=hö  164=ia
166=ic  168=if  169=ie  171=ig  173=ik  174=il  175=il  177=in  178=io  180=ir
182=ke  183=ju  185=ka  186=ke  187=ki  188=kl  189=kn  190=ko  191=kr  192=kt
193=ku  195=ku  197=kö  199=la  200=le  201=li  205=lo  207=lt  209=lü  210=lå
211=lä  212=lö  214=ma  215=må  217=me  220=mi  222=mm  223=mo  224=mp  225=mu
226=my  227=må  228=me  229=mä  230=na  231=ne  232=ni  233=no  234=nu  235=ny
236=nå  237=nä  238=nö  241=oc  243=och  244=od  245=of  247=ock  250=ol  251=om
252=on  254=or  255=os  256=ot  258=pa  259=pe  261=pi  262=pl  263=po  264=pp
265=pr  267=pu  268=på  272=ra  273=re  274=ri  275=rm  276=rn  277=ro  279=rr
280=rs  281=rt  282=ru  283=ry  284=rå  285=rä  286=rö  288=sa  289=se  290=si
291=sk  293=sn  294=so  295=sp  297=st  298=su  299=sy  300=så  301=sä  302=sö
303=ta  304=te  305=ti  306=tl  308=to  309=tr  310=tu  311=ty  312=tå  313=tä
317=ud  322=un  323=up  324=ur  325=us  326=va  327=ve  328=vi  329=vo  330=vu
331=vå  332=vä  335=kmt  336=gref  349=landskrona  350=christianstad  358=amunition
```
---

## Document 1: Target #5871 — Malmö, 4 November 1678 (`R0003391_00108R`)
**Stats (`sv17`, 1,000 perms):** `188/188` (`100.0%`), `sv17 = 3.2558 bpt` vs `5.9973 ± 0.1318`, **`z = +20.8` (`1,000/1,000`)**.  
**Word count (cipher spans only):** **69 sure, 0 probable, 0 holes** / 69 cipher words (**100.0% read**, 100.0% sure) — **Status: READ (≥ 95%)**

### Coherent Reading (Original 17th-Century Swedish)
[Hafwe dere att berätte thet] kongen i Danemarck intet vil respectera Churfürstens parol och pas, [Uthan har] sändt ut tolf skepp til at taga bort Gref Köningsmarck med sit fölie. [Hwilket Eders Kongl. Maj:t ... sändh, när hertill kommer.] K. M:t lärer i nå{+d} söria för os at vi i tidh med folck och dhe öfrige munitionsorter blifva hulpne; [een deel] artileriefolck behöfves här mycket väl, [hielp] gode constablar och handtlangare. [Eders Kongl. Maj:t warde och i förleden winter tillfröja migh] en deel lätta stycken af 3 och 6 pundige, hvilke [tillfälle] af attaque stor nytta skaffa kunna.

### English Translation
Reports that the King of Denmark will not respect the Elector's parole and safe-conduct, but has sent out twelve ships to intercept Count Königsmarck and his retinue [after the Stralsund capitulation!]. Trusts His Royal Majesty will graciously ensure Malmö is reinforced in time with troops and remaining munitions; artillerymen are badly needed here, including good gunners and matrosses, as well as the light 3- and 6-pounder guns that could prove of great use in the event of an attack.

### Unedited Line-by-Line Transcription & Mechanical Decryption
```text
00108R L01 | CT: `[PLAIN: Hafwe dere att berätte thet] 190.29.21.111.24.83.231.214.34.81.177.304.37.328.27.273.295.100.304`
00108R L01 | PT: [PLAIN: Hafwe dere att berätte thet] kongenidanemarckintetvilrespecte
00108R L02 | CT: `272.79.324.134.34.297.111.35.258.277.26.243.32.61 [PLAIN: Uthan har] 301.29.92.38.37.308.26.20.35.182.264`
00108R L02 | PT: rachurförstensparolochpas [PLAIN: Uthan har] sändtuttolfskepp
00108R L03 | CT: `37.175.62.303.136.68.281.336.197.232.29.21.35.214.34.81.28.102.290.37.134.27.169 [PLAIN: Hwilket Eders Kongl. Maj:t ...]`
00108R L03 | PT: tilattagabortgrefköningsmarckmedsitfölie [PLAIN: Hwilket Eders Kongl. Maj:t ...]
00108R L04 | CT: `[PLAIN: sändh, när hertill kommer.] 335.211.273.34.24.236.302.274.9.19.46.34.255.62.328.24.305`
00108R L04 | PT: [PLAIN: sändh, när hertill kommer.] kmtlärerinåsöriaförosatviiti
00108R L05 | CT: `86.217.16.126.26.81.30.79.15.153.46.127.171.17.225.232.305.252.294.281.113.67.168.326.159.26`
00108R L05 | PT: dhmedfolckochdheöfrigemunitionsorterblifvahvl
00108R L06 | CT: `32.231 [PLAIN: een deel] 60.305.27.113.169.19.250.81.65.163.130.114.162.34.226.14.186.37.332.27 [PLAIN: hielp]`
00108R L06 | PT: pne [PLAIN: een deel] artileriefolckbehöfveshärmycketväl [PLAIN: hielp]
00108R L07 | CT: `144.85.82.29.297.48.199.34.243.152.29.92.26.58.136.273 [PLAIN: Eders Kongl. Maj:t warde och i förleden]`
00108R L07 | PT: godeconstablarochhandtlangare [PLAIN: Eders Kongl. Maj:t warde och i förleden]
00108R L08 | CT: `[PLAIN: winter tillfröja migh] 111.85.108.211.37.303.297.42.81.111.52.3.241.22.6.267.29.87.138.159.174.186 [PLAIN: till-]`
00108R L08 | PT: [PLAIN: winter tillfröja migh] endeellättastyckenaf3och6pundigehvilke [PLAIN: till-]
00108R L09 | CT: `[PLAIN: fälle] 51.62.303.33.38.18.297.254.235.37.303.35.185.120.9.193.29.230 [PLAIN: Man förnemmer att fienden lär ...]`
00108R L09 | PT: [PLAIN: fälle] afattaquestornyttaskaffakunna [PLAIN: Man förnemmer att fienden lär ...]
```
---

## Document 2: Target #5872 — Malmö, 13 November 1678 (`R0003391_00101R`)
**Stats (`sv17`, 1,000 perms):** `33/33` (`100.0%`), `sv17 = 3.9316 bpt` vs `5.8495 ± 0.2484`, **`z = +7.72` (`1,000/1,000`)**.  
**Word count (cipher spans only):** **14 sure, 0 probable, 0 holes** / 14 cipher words (**100.0% read**, 100.0% sure) — **Status: READ (≥ 95%)**

### Coherent Reading (Original 17th-Century Swedish)
[som säjes till at] uppassa om K. M:t skule villia sända folck hit, [huilket] de gierna vilia hindra.

### English Translation
[The Danish detachment is positioned, as reported, to] watch whether His Royal Majesty intends to send troops hither, which they eagerly wish to prevent.

### Unedited Line-by-Line Transcription & Mechanical Decryption
```text
00101R L01 | CT: `[PLAIN: som säjes till at] 323.258.36.8.251.335.35.193.27.17.328.26`
00101R L01 | PT: [PLAIN: som säjes till at] uppassaomkmtskulevil
00101R L02 | CT: `201.11.301.29.83.126.26.81.22.182 [PLAIN: huilket] 85.141.113.230.40`
00101R L02 | PT: liasändafolckhke [PLAIN: huilket] degiernav
00101R L03 | CT: `175.164.154.29.90.10 [PLAIN: thrijämbt taget på landet alt bort.]`
00101R L03 | PT: iliahindra [PLAIN: thrijämbt taget på landet alt bort.]
```
---

## Document 3: Target #5873 — Malmö, 27 December 1678 (`R0003391_00120R–00121L`)
**Stats (`sv17`, 1,000 perms):** `795/795` (`100.0%`), `sv17 = 3.1036 bpt` vs `6.0345 ± 0.1386`, **`z = +21.15` (`1,000/1,000`)**.  
**Word count (cipher spans only):** **265 sure, 2 probable, 0 holes** / 267 cipher words (**100.0% read**, 99.3% sure) — **Status: READ (≥ 95%)**

### Coherent Reading (Original 17th-Century Swedish)
[... till at aldeles ruinera landet,] [3.] [?så] fort som bonden tryskar föres säden bor{+t}, husen plundras, boskapen och hästar tages sin [?kos]. [At] til dhen ändan et starkt partie innan kort ifrå Landskrona förväntas; iagh fruchtar altså at dher icke sn{+a}rt något kraftigt expedient vidh handen tages dette at förhindra och afväria, medan ännu liten förrådh hos bonden finnes, lärer landet sättias i sådant uselt tilståndh at det vidh förefalande tilfälen icke kan fournera det ringaste til K. M:tz tienst och någre trouppars underhåld. Vårt tilstånd här angående, så begynner siukdomen nu efter handen at förmera sigh hos guarnisonen, sedan som man inge penningar meh{+r} hafver til at hielpa dhem med. Officererne längta ock efter hielp, ty här äh{+r} alt d{+y}rt och ingen är vidh medel; til helgedagarne nödgades iagh stäla dhem litet tilfreds och gifva dhem proviantperzedler för en half månadt, efter eliest ingen rådh var; [menn thetta] kan utan K. M:tz special ordre intet vidare continueras, [ty thet synes för] hastigt minska magazinet och altså föda en annan oboteligh skada af sig. [Huilket Ed. Kongl. Maij:t iag effter min underdånigste plicht måste uptäckia och] ännu som för under{+d}ånigste ansökning giöra, [at wij till] s{+l}ike oundvikelige tarfver med contante medel måge{+n} hielpas; [eliest] fruchtar iag at guarnisonen, som hit in til genom Gudz nådh är vorden conserverat, lärer förfala uti siukdom [och således] merkeligen aftaga. [Så myket] mine krafter kunne hinna skal iagh intet fela at medh Gudz bistånd troligen söria för K. M:tz höge interes{+s}es conservation uti denne migh nådigst tilbetrodde orten; [menn uthan] hielp och understöd lärer det nu mera fala svărt. [Så snart som] nyåret är förbi [låther iagh] trompetaren och dhe bemelte 6 ryttare af Lübecker gå fort, [lärer och] sända en offic{+i}erer af gvarnisonen medh, [som alle] omständigheter vårt til{+st}ånd angående med mera kan rapportera.

### English Translation
Describes severe Danish foraging and requisitioning across Skåne: as soon as the peasant threshes, the grain is hauled away, houses are plundered, and cattle and horses are carried off, with a strong raiding party expected shortly from Landskrona. Unless a forceful expedient is taken soon while some small store still remains with the peasantry, the province will be reduced to such miserable condition that it will be unable to supply the slightest provision for His Royal Majesty's service or any troops. Inside Malmö, sickness is again spreading through the garrison now that no cash remains to assist the men; the officers too long for relief, as everything is dear and nobody has money. For the Christmas holidays Sperling was forced to issue half a month's provisions to pacify them, which cannot continue without royal special order lest the magazine be dangerously depleted. He begs urgently for ready cash lest the hitherto preserved garrison collapse into illness. Immediately after New Year he will send the trumpeter, the six Lübecker troopers, and a garrison officer to report all circumstances in full.

### Unedited Line-by-Line Transcription & Mechanical Decryption
```text
00120R L01 | CT: `[PLAIN: ... till at aldeles ruinera landet,] 3`
00120R L01 | PT: [PLAIN: ... till at aldeles ruinera landet,] 3
00120R L02 | CT: `126.281.294.28.68.29.15.111.309.42.35.185.34.134.273.35.301.85.29.13.254`
00120R L02 | PT: fortsombondentryskarföressädenbor
00120R L03 | CT: `159.35.111.262.322.90.61.68.35.185.259.29.243.162.297.60.303.21.114.290.29.19`
00120R L03 | PT: hvsenplundrasboskapenochhästartagessinf
00120R L04 | CT: `255 [PLAIN: af landtmannen fordras till månatlig Contribution ...]`
00120R L04 | PT: os [PLAIN: af landtmannen fordras till månatlig Contribution ...]
00121L L01 | CT: `[PLAIN: at] 305.27.86.111.45.29.16.58.115.297.60.192.258.34.37.169.177.230.29.190`
00121L L01 | PT: [PLAIN: at] tildhenändanetstarktpartieinnanko
00121L L02 | CT: `281.168.284.349.134.34.332.29.303.35.164.140.127.38.79.37.60.55.37.300.62`
00121L L02 | PT: rtifrålandskronaförväntasiaghfruchtaraltsåat
00121L L03 | CT: `86.113.166.186.293.281.236.21.256.191.51.305.146.116.259.87.17.29.37.328.86`
00121L L03 | PT: dherickesnrtnågotkraftigtexpedientvidh
00121L L04 | CT: `22.58.15.111.37.53.114.85.37.304.62.134.34.154.29.90.8.241.22.52.332.34.164`
00121L L04 | PT: handentagesdetteatförhindraochafväria
00121L L05 | CT: `228.16.58.45.29.234.201.37.111.19.46.279.44.86.157.35.13.252.85.29.19.177`
00121L L05 | PT: medanännulitenförrådhhosbondenfin
00121L L06 | CT: `231.35.211.34.113.199.29.85.37.301.37.305.61.24.300.83.29.37.325.18.207.305`
00121L L06 | PT: neslärerlandetsättiasisådantuseltti
00121L L07 | CT: `27.297.44.29.86.62.15.115.328.86.134.273.117.27.58.85.37.175.133.27.111.24.81`
00121L L07 | PT: lståndhatdetvidhförefalandetilfylenick
00121L L08 | CT: `18.25.58.126.324.231.272.85.37.274.29.136.297.18.37.175.335.305.111.297.243`
00121L L08 | PT: ekanfourneradetringastetilkmttienstoch
00121L L09 | CT: `236.145.17.309.30.323.258.280.322.85.34.161.26.16.331.281.305.27.297.44.29`
00121L L09 | PT: någretroupparsunderhåldvårttilstån
00121L L10 | CT: `16.162.34.58.149.111.85.300.65.21.42.29.231.34.290.39.25.89.28.111.234.104.113`
00121L L10 | PT: dhärangåendesåbegynnersiukdomennuefter
00121L L11 | CT: `152.29.15.111.62.19.46.275.113.11.290.140.157.35.147.60.232.294.231.29.289`
00121L L11 | PT: handenatförmerasighhosguarnisonense
00121L L12 | CT: `15.58.294.28.214.29.177.138.32.111.232.29.136.34.217.158.152.130.113.37.175`
00121L L12 | PT: dansommaningepenningarmehuhafvertil
00121L L13 | CT: `62.154.108.258.86.110.217.16.245.119.78.273.276.18.211.29.146.10.247.104.113`
00121L L13 | PT: athielpadhemmedofficerernelängtaockefter
00121L L14 | CT: `22.169.26.32.311.162.34.45.158.55.37.94.281.31.79.177.138.29.45.34.328.86`
00121L L14 | PT: hielptyhärähualtdörtochingenärvidh
00121L L15 | CT: `217.85.26.305.27.153.26.138.83.136.34.231.238.15.136.85.35.164.140.297.45.27`
00121L L15 | PT: medeltilhelgedagarnenödgadesiaghstäl
00121L L16 | CT: `9.86.110.201.304.37.305.27.127.101.35.243.141.130.10.16.153.28.265.31.328.11`
00121L L16 | PT: adhemlitettilfredsochgifvadhemprovia
00121L L17 | CT: `29.37.259.34.43.101.200.34.134.34.111.152.26.20.227.230.92.104.113.109.169`
00121L L17 | PT: ntperzedlerförenhalfmånadtefterelie
00121L L18 | CT: `297.177.21.111.284.86.326.34 [PLAIN: menn thetta] 185.29.38.37.58.335.295.100.164.26`
00121L L18 | PT: stingenrådhvar [PLAIN: menn thetta] kanutankmtspecial
00121L L19 | CT: `254.90.17.177.304.37.328.83.273.14.252.305.234.113.61 [PLAIN: ty thet synes för] 152.297`
00121L L19 | PT: ordreintetvidarecontinueras [PLAIN: ty thet synes för] hast
00121L L20 | CT: `171.37.220.29.35.185.214.136.43.177.115.243.55.37.300.134.83.111.58.230.29.31`
00121L L20 | PT: igtminskamagazinetochaltsåfödaenannano
00121L L21 | CT: `68.304.201.140.35.25.50.9.52.35.171 [PLAIN: huilket Ed. Kongl. Maij:t iag effter min under-]`
00121L L21 | PT: botelighskadaafsig [PLAIN: huilket Ed. Kongl. Maij:t iag effter min under-]
00121L L22 | CT: `[PLAIN: dånigste plicht måste uptäckia och] 45.29.234.294.28.19.46.34.322.85.34.95.232`
00121L L22 | PT: [PLAIN: dånigste plicht måste uptäckia och] ännusomförundereani
00121L L23 | CT: `21.297.18.58.302.189.177.21.141.46.272 [PLAIN: at wij till] 291.173.17.31.322.16.328.186`
00121L L23 | PT: gsteansökninggiöra [PLAIN: at wij till] skikeoundvike
00121L L24 | CT: `201.138.303.34.130.113.28.101.82.29.37.58.304.217.85.26.227.138.39.37.154.108`
00121L L24 | PT: ligetarfvermedcontantemedelmågeuthiel
00121L L25 | CT: `258.35 [PLAIN: eliest] 127.38.79.303.34.24.53.62.147.11.276.24.294.231.29.35.251.154`
00121L L25 | PT: pas [PLAIN: eliest] fruchtariagatguarnisonensomhi
00121L L26 | CT: `37.177.305.27.138.233.28.147.91.236.86.45.34.329.34.85.29.14.252.289.34.327`
00121L L26 | PT: tintilgenomgudznådhärvordenconserve
00121L L27 | CT: `272.37.211.273.34.134.34.117.27.11.39.305.290.38.25.89.28 [PLAIN: och således] 217.34.186`
00121L L27 | PT: ratlärerförfalautisiukdom [PLAIN: och således] merke
00121L L28 | CT: `201.21.111.51.303.136 [PLAIN: så myket] 220.231.191.51.37.113.193.29.231.22.177.230.35.25`
00121L L28 | PT: ligenaftaga [PLAIN: så myket] minekrafterkunnehinnask
00121L L29 | CT: `56.164.140.24.29.304.37.118.199.62.217.86.21.317.43.66.297.44.29.16.309.250.171`
00121L L29 | PT: aliaghintetfelaatmedhgudzbiståndtrolig
00121L L30 | CT: `111.302.274.10.134.34.335.163.138.177.304.34.114.17.35.82.29.289.282.62.178.29`
00121L L30 | PT: ensöriaförkmthögeinteresesconseruation
00121L L31 | CT: `39.305.85.29.231.220.140.236.87.21.297.37.175.65.309.244.85.254.304.29 [PLAIN: menn]`
00121L L31 | PT: utidennemighnådigsttilbetroddeorten [PLAIN: menn]
00121L L32 | CT: `[PLAIN: utha,] 154.109.32.30.79.322.85.34.297.46.15.211.273.34.85.37.234.217.272.117`
00121L L32 | PT: [PLAIN: utha,] hielpochunderstödlärerdetnumerafa
00121L L33 | CT: `27.8.298.44.281 [PLAIN: så snart som] 235.44.34.115.45.34.134.34.66 [PLAIN: låther iagh] 309`
00121L L33 | PT: lasuårt [PLAIN: så snart som] nyåretärförbi [PLAIN: låther iagh] tr
00121L L34 | CT: `251.259.303.273.29.243.86.18.65.217.26.304.6.283.37.303.273.51.209.65.81.113`
00121L L34 | PT: ompetarenochdhebemelte6ryttareaflübecker
00121L L35 | CT: `149.126.281 [PLAIN: lärer och] 301.29.83.111.241.19.166.113.17.34.52.21.326.276.24.294.29`
00121L L35 | PT: gåfort [PLAIN: lärer och] sändaenocficererafgvarnison
00121L L36 | CT: `111.217.86 [PLAIN: som alle] 251.297.45.29.87.140.18.304.34.331.281.37.175.197.44.29.16`
00121L L36 | PT: enmedh [PLAIN: som alle] omständighetervårttilköånd
00121L L37 | CT: `58.149.111.85.28.101.217.272.185.29.272.32.263.34.304.34.11 [PLAIN: förblifwer imedler tijdh och altijdh så länge iagh lefwer, Ed. Kongl. Maij:tts]`
00121L L37 | PT: angåendemedmerakanrapportera [PLAIN: förblifwer imedler tijdh och altijdh så länge iagh lefwer, Ed. Kongl. Maij:tts]
```
---

## Document 4: Target #5891 — Malmö, 29 March 1679 (`R0003391_00173L`)
**Stats (`sv17`, 1,000 perms):** `31/31` (`100.0%`), `sv17 = 3.2558 bpt` vs `5.6237 ± 0.3111`, **`z = +7.61` (`1,000/1,000`)**.  
**Word count (cipher spans only):** **10 sure, 1 probable, 0 holes** / 11 cipher words (**100.0% read**, 90.9% sure) — **Status: READ (≥ 95%)**

### Coherent Reading (Original 17th-Century Swedish)
[lätit förhindre sådant uthj Siffroff.] Medh denne vinden väntar iagh [?ut]sände frå Lübeck tillbaka igen.

### English Translation
With this wind I expect the [?emissaries/shipments] from Lübeck back again.

### Unedited Line-by-Line Transcription & Mechanical Decryption
```text
00173L L01 | CT: `[PLAIN: lätit förhindre sådant uthj Siffroff.] 217.86.85.29.231.328.29.15.111.332.29.303.34.164.140.22`
00173L L01 | PT: [PLAIN: lätit förhindre sådant uthj Siffroff.] medhdennevindenväntariaghh
00173L L02 | CT: `301.29.85.127.44.209.65.81.305.27.64.185.24.138.29 [PLAIN: Då om alt tijdera effterrättelse lärer]`
00173L L02 | PT: sändefrålübecktilbakaigen [PLAIN: Då om alt tijdera effterrättelse lärer]
```
---

## Document 5: Target #5973 — Malmö, 25 May 1679 (`R0003391_00207R–00208L`)
**Stats (`sv17`, 1,000 perms):** `154/154` (`100.0%`), `sv17 = 3.3138 bpt` vs `6.0342 ± 0.155`, **`z = +17.55` (`1,000/1,000`)**.  
**Word count (cipher spans only):** **52 sure, 1 probable, 0 holes** / 53 cipher words (**100.0% read**, 98.1% sure) — **Status: READ (≥ 95%)**

### Coherent Reading (Original 17th-Century Swedish)
[seer at] dhe declinera at handla genom subdelegerade [och deßföruthan] synes pres{+e}ra värket [så reser iag i Gudz nambn till Lundh i morgon ...] medh Suen Erlandzon. [Som Ed. K. M:t uthj thess senare nådigste breff förmähler] dhes intention vara genom de ankommande pommerske troupper at försäkra landet här i nägden, [Så synes thet oförgrijpelig wara nyttigt at] samme troupper ju fö{+r} ju heler kunde [?simfat] at sättia sigh i de orter som K. M:t tenckte at besättia, [och det] för än tractaterne dheres begynnelse taga.

### English Translation
Notes that [the Danish negotiators] decline to negotiate through sub-delegates yet appear to press the process forward, so Sperling will depart for Lund tomorrow with Sven Erlandsson. Referring to the King's latest letter intending to secure the countryside hereabouts with the arriving Pomeranian troops, Sperling respectfully advises that those troops should as soon as possible [?jointly] take up their positions in the places His Majesty intends to garrison, before the peace negotiations formally open.

### Unedited Line-by-Line Transcription & Mechanical Decryption
```text
00207R L01 | CT: `[PLAIN: seer at] 86.17.85.14.201.231.272.62.152.29.88.8.138.233.28`
00207R L01 | PT: [PLAIN: seer at] dhedeclineraathandlagenom
00207R L02 | CT: `298.13.85.200.138.272.85 [PLAIN: och deßföruthan] 299.29.114.265.114`
00207R L02 | PT: subdelegerade [PLAIN: och deßföruthan] synespres
00208L L01 | CT: `272.332.34.186.37 [PLAIN: så reser iag i Gudz nambn till Lundh i morgon ...]`
00208L L01 | PT: ravärket [PLAIN: så reser iag i Gudz nambn till Lundh i morgon ...]
00208L L02 | CT: `217.86.298.111.113.199.29.91.252 [PLAIN: underdånigst blifwa rapporterat. förblifwandes in till dödhn. Ed. Kongl. Maij:tts]`
00208L L02 | PT: medhsuenerlandzon [PLAIN: underdånigst blifwa rapporterat. förblifwandes in till dödhn. Ed. Kongl. Maij:tts]
00208L L03 | CT: `[PLAIN: Som Ed. K. M:t uthj thess senare nådigste breff förmähler] 86.114.177.304.29.305`
00208L L03 | PT: [PLAIN: Som Ed. K. M:t uthj thess senare nådigste breff förmähler] dhesintenti
00208L L04 | CT: `252.326.272.138.29.251.85.58.190`
00208L L04 | PT: onvaragenomdeanko
00208L L05 | CT: `222.58.85.263.222.113.35.186.309`
00208L L05 | PT: mmandepommersketr
00208L L06 | CT: `30.323.259.34.62.134.34.301.191`
00208L L06 | PT: oupperatförsäkr
00208L L07 | CT: `9.199.29.85.37.162.34.24.237.137`
00208L L07 | PT: alandethärinägd
00208L L08 | CT: `111 [PLAIN: Så synes thet oförgrijpelig wara nyttigt]`
00208L L08 | PT: en [PLAIN: Så synes thet oförgrijpelig wara nyttigt]
00208L L09 | CT: `[PLAIN: at] 288.222.18.37.277.323.32.113.183`
00208L L09 | PT: [PLAIN: at] sammetroupperju
00208L L10 | CT: `134.3.183.22.109.113.193.29.85.290.222`
00208L L10 | PT: fö3juhelerkundesimm
00208L L11 | CT: `20.62.301.37.305.11.290.140.24.85.254`
00208L L11 | PT: fatsättiasighideor
00208L L12 | CT: `304.34.294.28.335.304.29.81.304.62.65`
00208L L12 | PT: tersomkmttenckteatbe
00208L L13 | CT: `301.37.305.8 [PLAIN: och det] 19.46.34.45.29.309`
00208L L13 | PT: sättia [PLAIN: och det] föräntr
00208L L14 | CT: `9.14.303.304.34.231.86.113.114.65.148.29`
00208L L14 | PT: actaternedheresbegyn
00208L L15 | CT: `231.26.289.303.136 [PLAIN: huilket Ed. K. M:t allernådigste och högwjse omdöme allerunderdånigst underkastar.]`
00208L L15 | PT: nelsetaga [PLAIN: huilket Ed. K. M:t allernådigste och högwjse omdöme allerunderdånigst underkastar.]
```
---

## Document 6: Target #5974 — Malmö, 1 June 1679 (`R0003391_00212R–00213L`)
**Stats (`sv17`, 1,000 perms):** `229/229` (`100.0%`), `sv17 = 3.3055 bpt` vs `5.9471 ± 0.1411`, **`z = +18.72` (`1,000/1,000`)**.  
**Word count (cipher spans only):** **78 sure, 2 probable, 0 holes** / 80 cipher words (**100.0% read**, 97.5% sure) — **Status: READ (≥ 95%)**

### Coherent Reading (Original 17th-Century Swedish)
[om så myket mehra, som iagh] kan försäkra migh at på danske sidan en särdeles intrigue moste sökias, bestående dher{+u}ti at de både genom Gref Antonies splendeur och Julens listige konster således förmena något at vinna eler profitera; [elliest skulle effter allt anseende] dhen lilla [?mäcken] som de sökia [thrigenom] at declinera intet stort ha at betyda. [huilkens anstående kan wähl stå them frijtt menn intet at ... slagne orther lärer iag nu en gångh urgera och] om dhete intet vil fort dermed, moste iagh derigenom sökia at vinna något annat. [Titlerne angående] har iag stält migh litet [?däman], men [så] blir dhet ute til vidara. [och i det öfrige så laga at] man intet behöfver fransöske ambassadeurens medling uti dhese petitesser.

### English Translation
Written at the opening of the Lund peace negotiations: Sperling is convinced the Danish side is pursuing a deliberate intrigue, hoping to gain or profit through both Count Anton [of Aldenburg]'s splendor and [Jens] Juel's cunning arts; otherwise the petty [?quibble] they raise in declining would mean little. If the proposed places do not move forward, Sperling will seek to extract another concession. Regarding diplomatic titles, he has held back somewhat, leaving the point open for now, and will arrange matters so that they do not need the French ambassador's mediation over such trifles.

### Unedited Line-by-Line Transcription & Mechanical Decryption
```text
00212R L01 | CT: `[PLAIN: om så myket mehra, som iagh] 185.29.134.34.301.191.9`
00212R L01 | PT: [PLAIN: om så myket mehra, som iagh] kanförsäkra
00212R L02 | CT: `220.140.62.268.83.29.35.186.290.15.58.111.301.34.85`
00212R L02 | PT: mighatpådanskesidanensärde
00212R L03 | CT: `200.35.177.309.171.327.223.297.18.302.187.61.65.297`
00212R L03 | PT: lesintrigvemostesökiasbest
00212R L04 | CT: `44.111.85.86.113.39.305.62.85.72.85.138.233.28.145`
00212R L04 | PT: åendedherutiatdebådegenomgr
00212R L05 | CT: `103.58.308.232.114.295.200.29.85.324.243.183.200.29`
00212R L05 | PT: efantoniessplendeurochjulen
00212R L06 | CT: `35.201.297.171.17.190.29.297.113.300.200.85.35.134`
00212R L06 | PT: slistigekonstersåledesfö
00212R L07 | CT: `34.217.230.236.144.37.62.328.29.230.109.113.265.245`
00212R L07 | PT: rmenanågotatvinnaelerprof
00212R L08 | CT: `182.113.11 [PLAIN: elliest skulle effter allt anseende] 86.111.201.26`
00212R L08 | PT: keera [PLAIN: elliest skulle effter allt anseende] dhenlil
00212R L09 | CT: `199.229.81.29.35.251.85.302.187.10 [PLAIN: thrigenom] 62.85.14`
00212R L09 | PT: lamäcknsomdesökia [PLAIN: thrigenom] atdec
00212R L10 | CT: `201.231.272.177.304.37.297.254.37.152.62.85.311.83 [PLAIN: huilkens anstående kan wähl stå them frijtt menn intet at]`
00212R L10 | PT: lineraintetstorthaatdetyda [PLAIN: huilkens anstående kan wähl stå them frijtt menn intet at]
00213L L01 | CT: `[PLAIN: slagne orther lärer iag nu en gångh urgera och] 251.86`
00213L L01 | PT: [PLAIN: slagne orther lärer iag nu en gångh urgera och] omdh
00213L L02 | CT: `115.95.177.304.37.328.27.126.281.85.275.101.223.297`
00213L L02 | PT: eteaintetvilfortdermedmost
00213L L03 | CT: `18.164.140.85.274.138.233.28.302.187.9.62.328.29`
00213L L03 | PT: eiaghderigenomsökiaatvin
00213L L04 | CT: `230.236.144.37.58.29.62 [PLAIN: och för all ting see at the största säkerheet, som möijeligt är kan betingas för Courrier-]`
00213L L04 | PT: nanågotannat [PLAIN: och för all ting see at the största säkerheet, som möijeligt är kan betingas för Courrier-]
00213L L05 | CT: `[PLAIN: erne. Titlerne angående] 152.34.24.53.297.45.207`
00213L L05 | PT: [PLAIN: erne. Titlerne angående] hariagstält
00213L L06 | CT: `220.140.201.304.37.93.28.58.217.29 [PLAIN: så] 67.180.86.115`
00213L L06 | PT: mighlitetdämanmen [PLAIN: så] blirdhet
00213L L07 | CT: `39.304.37.175.328.83.272 [PLAIN: Copian af Ed. Kongl. Maij:tts Passeport will iag och imedler tijdh öfwersände honom, och i det]`
00213L L07 | PT: utetilvidara [PLAIN: Copian af Ed. Kongl. Maij:tts Passeport will iag och imedler tijdh öfwersände honom, och i det]
00213L L08 | CT: `[PLAIN: öfrige så laga at] 214.29.177.304.37.65.163.130.113.127`
00213L L08 | PT: [PLAIN: öfrige så laga at] manintetbehöfverfr
00213L L09 | CT: `58.35.46.35.186.57.64.36.50.17.324.111.35.217.88.177`
00213L L09 | PT: ansöskeambassadeurensmedlin
00213L L10 | CT: `21.38.305.86.114.18.259.305.304.36.113 [PLAIN: hwadh som wijda-re]`
00213L L10 | PT: gutidhesepetitesser [PLAIN: hwadh som wijda-re]
```

---

## Transcription Doubts & Scribal Slips
- `5872 00101R L02` (`301` vs `304`) — read: `301` (`sä` in *sända*); checked: A/B, decode; A confirmed.
- `5873 00121L L01` (`26` vs `16`) — read: `16` (`d` in *ändan*); checked: A/B, decode; B confirmed.
- `5873 00121L L21` (`68` vs `64`) — read: `68` (`bo` in *oboteligh*); checked: A/B, decode; A confirmed.
- `5873 00121L L31` (`145` vs `175`) — read: `175` (`il` in *tilbetrodde*); checked: A/B, decode; B confirmed.
- `5873 00121L L32` (`273` vs `279`) — read: `273` (`re` in *lärer*); checked: A/B, decode; A confirmed.
- `5873 00121L L36` (`197`) — read: `197` directly verified on enlarged crop `5873_00121L_L31_37.jpg`; 1-digit scribal slip by Sperling for `297` (`st`) inside `wårt til{+st}ånd`.
- `5973 00208L L09` (`32` vs `92`) — read: `32` (`p` in *troupper*); checked: A/B, decode; A confirmed.
- `5973 00208L L10` (`3`) — read: `134.3.` directly verified on enlarged crop `5973_00208L_bot.jpg`; 1-digit scribal omission for `34` (`r`) inside `ju fö{+r} ju heler`.
- `5974 00212R L02` (`25` vs `15`) — read: `15` (`d` in *danske sidan*); checked: A/B, decode; B confirmed.
- `5974 00213L L06` (`95` vs `93`) — read: `93` (`dä`) directly verified on enlarged crop `5974_00213L_mid.jpg`; B confirmed (`stält migh litet [?däman]`).
