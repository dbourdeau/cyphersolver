# Resultatrapport: Svenska konsulatets 3-siffriga chiffer i Marocko 1765–1775 (`Diplomatica Maroccana`)

**Datum:** 2026-12-07  
**Låst plan:** `planer/2026-12-07-marocko-1765.md` (låst före avskrift och nyckelrekonstruktion)  
**Förkontroll:** 0 träffar i DECODE och 0 träffar i Cyphersolver (`marocc`, `wenstr`, `wulf`, `R0003632`, `R0003633`, `R0003619`)  
**Arkiv & signum:** Riksarkivet, `Diplomatica Maroccana` (`SE/RA/2112`):
- **Otolkat huvudmål (C):** `R0003632`, bild `11–13` (*ank. d. 8 augusti*, undertecknat *P. Chr. Wulf* — konsul Peter Christian Wulf i Salé, Marocko; 86 unika osegmenterade chifferrader, 2 790 3-siffriga koder, 0 samtida tolkning).
- **Tränings-CT (Rosettasidor):** `R0003633` bild `15–16` (bl.a. Salé 6 nov 1775, konsul Johan M. Wenström) samt `R0003632` bild `14` (Wulfs brev om franska eskadern och skeppet *Hercules*).
- **Låst blint hållprov (CT, 100 % undanhållet under träning):** `R0003633` bild `19` (313 koder / 694 klartextbokstäver). `R0003633` bild `18` visade sig vid dubblettkontroll vara en 100 % identisk dubblett av bild `19` (`SM = 1,0000`) och hölls därför strikt utanför träningen.

---

## 1. Avskrift och oberoende dubbelläsning (`A/B → D`)

Samtliga 18 delfiler (våg 1 + våg 2, full IIIF-upplösning `5 408–5 814 px`) transkriberades oberoende av två läsare (`avskrift/A/` och `avskrift/B/`) och sammanjämkades av domare (`avskrift/D/`):
- **Våg 1 (10 filer):** `6 703 / 6 707` siffror identiska (**99,94 %**).
- **Våg 2 (8 filer):** `8 043 / 8 046` siffror identiska (**99,96 %**).
- **Totalt:** **`14 746 / 14 753` siffror identiska (`99,95 %`)**.
- **Strukturfynd:** 175 av 176 transkriberade chifferrader har längd exakt delbar med 3 (enda undantaget är en enstaka uteglömd siffra av 1765-skrivaren på `3632_011_R` rad 1), och samtliga 3-siffriga koder ligger i intervallet `100–799`. Systemet är en ren, osegmenterad **3-siffrig svensk stavelse- och helordsnomenklator** (enskilda bokstäver som `380=N`, `384=R`, `168=S`, `309=Ä`, `257=Å`, `360=Ö`, `641=H`, `588=E`; vanliga stavelser som `157=DE`, `325=NE`, `138=RE`, `208=BE`, `177=SK`, `514=TA`; och hela nomenklatorord som `212=KEJSARE`, `447=FRED`, `406=SOM`, `698=FÖR`, `455=TILL`, `725=ICKE`, `531=DEN`, `363=UTAN`).

---

## 2. Nyckelrekonstruktion och validering (Grind A & Grind B)

Nyckeln rekonstruerades uteslutande på tränings-CT (`3633_015–016` + `3632_014`) med vår nya semi-Markov stavelse-/helords-EM (`chiffer.nomenklator.trana_stavelse_em` + `dela_med_ankare`, 320 koder sparade i `rapporter/marocko_1765/nyckel_marocko_1765.tsv`).

| Prov | Omfång | Resultat (fryst nyckel) | 1 000 slumppermutationer | Utfall |
|---|---:|---|---|---|
| **Grind A** (100 % blint hållprov `R0003633_00019`) | 313 koder | **`SM = 0,7798`** (`0,8020` från chifferstart) · `sv17 bpt = 4,2891` | `SM = 0,1761` (max `0,2841`) · **`z_SM = +13,58`** · `z_bpt = +6,76` | **GODKÄND** (1 000/1 000 slagna; krav `>= 0,70`) |
| **Grind B** (Wulfs olästa depesch `R0003632_00011–00013`) | 2 790 koder (4 806 bokst.) | **`92,8 %` kodtäckning** · `sv17 bpt = 4,3038` (`4,2490` pass 1) | `5,2195 ± 0,1415` (min `4,7743`) · **`z = +6,47`** | **GODKÄND** (1 000/1 000 slagna; fullt läsbar 1765-svenska) |

*(Notering om `sv17` slumpbaslinje: eftersom slumppermutationerna permuterar flerbokstaviga svenska stavelser och ord — inte enskilda bokstäver — har redan slumpen ett relativt lågt snitt på `5,22 bpt`. Den frysta nyckeln ligger ändå 0,47–0,92 bpt under den bästa av 1 000 slumppermutationer och producerar sammanhängande, sakligt verifierbar 1765-prosa över samtliga fyra sidor.)*

**Historiskt nyckelfynd:** Konsul Peter Christian Wulf (`R0003632`, ca 1765) och konsul Johan M. Wenström (`R0003633`, 6 nov 1775) använde **exakt samma 3-siffriga svenska konsulatnyckel** med tio års mellanrum (`92,8 %` direkt kodöverlappning).

---

## 3. Innehållet i konsul Peter Christian Wulfs nyöppnade depesch från Salé (`R0003632`, bild 11–13)

Rå avkodning rad för rad finns i `rapporter/marocko_1765/avkodning_wulf_1765.txt`. Depeschen är daterad i **Salé** (*”Sallée den 21 …”*, ank. Stockholm 8 augusti), ställd till riksrådet och kanslipresidenten, och undertecknad egenhändigt av **P. Chr. Wulf**. Den sammanfattar fem hemliga frågor kring Sveriges fred med Marocko:

1. **Fredsförhandlingen, lösen för svenska sjömän och Benider (`11_R`–`12_L`):**
   - Wulf har skickat avskrifter till baron Scheffer om den med marockanska regeringen avslutade fredsförhandlingen, de upphörda fientligheterna och de **friköpta svenska sjömännen för 5 200 spanska pesos** (*”samt frikomne [sve]nska siömän för femtusen twåhundra pesos … vid fredspresenternes aflefwererande betalas”*).
   - Han redogör för den judiske förmedlaren **Beniders** begäran om rekommendation till **svensk vicekonsulsbeställning i Tanger** och förväntad rekompense, samt bifogade förteckningar över *insinuationspresenter*, översättning av kejsarens ursprungliga kravlista på fredspresenter, vad som verkligen ackorderades, översättning av kejsarens brev till Sveriges kung samt sammandrag av fredstraktaten.
2. **Pengabrist och hemtransport av matroserna på dansk fregatt (`12_L` nedre halvan):**
   - Genom handelsmannen **Hans Wittfoth i Stockholm** har bara **5 200 spanska pesos** kommit fram, fastän kanslipresidentens anordning varit **40 700 pesos** (*”förtiotusen siuhundra pesos”*).
   - De frigivna svenska matroserna har embarkerats med en **dansk örlogsfregatt** till svensk adress i **Köpenhamn**, och räkning på lösesumma och omkostnader har insänts till Wittfoth.
3. **Oro för tunisiskt fredsbrott och fransk klagan över konsul Brander (`12_R` övre halvan):**
   - Wulf bedömer fredens varaktighet även om ett *”tuniskt fredsbrott”* skulle ge anledning till försök däremot.
   - Han bemöter en fransk klagan över korrespondens som konsul **Brander** (i Alger) haft med en marockansk sekreterare vars namn påminde om Beniders – och klargör att det i själva verket rör sig om **`Hagi Bohamed Bentaleb`**, en borgare/köpman i **Tetuan** som även har algerisk anknytning.
4. **Det strandade svenska skeppet *Magdalena* vid Tetuan (`12_R` mellersta–nedre halvan):**
   - Rapport om det på Tetuans kust strandade svenska skeppet ***Magdalena*** från Stockholm, skepparens död i Tetuan *”af ett swårt slag som han fått wid skeppets förlorande”*, besättningens översändning till **Gibraltar** och **Cadiz**, samt ett utläggssaldo på **565 spanska pesos** hos rederikorrespondenterna **Appelroth & Spalding** i Stockholm – jämte akut behov av minst **6 000 pesos** via Gibraltar för att klara årliga presenter till kejsarens befälhavare och kryssare (*creutzare*) och husreparationer.
5. **Sultanens hemliga begäran om svenska hantverkare och trädgårdsfrön i stället för danskarna (`12_R` slut – `13_L`):**
   - Marockos kejsare (sultan Mohammed ben Abdallah) har begärt att från Sverige, ***”i stället för de innehafvande danska mästarne”***, på några års tid få tre goda arbetare: **en snickare, en stenhuggare och en trädgårdsmästare** med verktyg samt **trädgårdsfrön**.
   - Skälet är färska underrättelser om att algeriska/fientliga skepp burit dansk flagg och sjöpass, varför kejsaren *”nu visat sig mycket kallsinnighet emot de danska”* och upprepat sin begäran om svenska mästare. Wulf bönfaller avslutningsvis att de ackorderade fredspresenterna och lösesumman för sjömännen sänds skyndsamt så att rikets ovänner inte får övertaget.
