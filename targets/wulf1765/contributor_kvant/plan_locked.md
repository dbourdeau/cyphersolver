# Låst plan: Svenska konsulernas chiffer i Marocko 1765–1775 (`Diplomatica Maroccana`)

**Låst:** 2026-12-07 (före avskrift och nyckelrekonstruktion).
**Arkiv & signum:** Riksarkivet, `Diplomatica Maroccana` (`SE/RA/2112`):
- **Otolkat huvudmål (C):** `R0003632`, bild `11–13` (*ank. d. 8 augusti*, undertecknat *P. Chr. Wulf* — Peter Christian Wulf, svensk konsul i Marocko; ~4 200 osegmenterade siffror utan samtida tolkning).
- **Samtida tolkade tränings- och hållsidor (CT):**
  - `R0003632`, bild `14` (Wulfs brev om den franska eskaderns bombardemang och skeppet *Hercules*, partiellt chiffrerat med tolkning)
  - `R0003633`, bild `15, 16, 18, 19` (Salé 6 nov 1775 m.fl., konsul Johan M. Wenström — täta osegmenterade talrader med full svensk kanslitolkning)
  - `R0003619`, bild `76, 78, 79` (beskickningsskrivelser från Marocko med samtida svensk tolkning)

**Förkontroll (2026-12-07):** 0 träffar i DECODE och 0 träffar i Cyphersolver (`marocc`, `wenstr`, `R0003632`, `R0003633`, `R0003619`).

## 1. Hypotes om chiffertyp och språk
- **Språk:** 1700-talssvenska (med inslag av franska/diplomatiska lånord och nordafrikanska egennamn som *Maroco, Salé, Mogador, Ceuta, Gibraltar*).
- **System:** Osegmenterad svensk 1700-talsnomenklator med 3-siffriga (ev. 2–4-siffriga + blindtal) koder, besläktad med den självsynkroniserande 1760-talsfamiljen i `Gustaf Celsing 1763` (`10.5281/zenodo.24869538`) och `Gustav III 1789` (`A0073763`, där enstaka siffror kan fungera som blindtal). Redan på `R0003632` bild `14` syns upprepningen `447162374` ovanför *fredspresenter* på båda sidor av uppslaget, vilket talar starkt för 3-siffriga eller självavgränsande stavelse-/ordkoder.

## 2. Strikt uppdelning mellan träning, blindt hållprov och okänt mål
1. **Avskrift med två oberoende läsare (`A` och `B`) + domare (`D`):**
   - Full IIIF-upplösning (`full/max/0/default.jpg`) hämtas till `data/cache/sverige/marocko1765/bilder/`.
   - **Träningsuppslag (CT):** `R0003633_00015`, `R0003633_00016`, `R0003633_00018`, `R0003632_00014` (samt vid behov `R0003619_00076`, `00078`).
   - **Låst blindt hållprov (CT, rörs EJ under nyckelbygge):** `R0003633_00019` (helt undanhållen under segmentering och nyckelrekonstruktion!).
   - **Okänt, aldrig tidigare läst mål (C):** `R0003632_00011`, `R0003632_00012`, `R0003632_00013` (Konsul P. Chr. Wulfs 4-sidiga depesch).
2. **Grind A (Hållet blindprov på `R0003633_00019`):**
   - Den frysta nyckeln byggd enbart på tränings-CT appliceras helt blint på `R0003633_00019`s råa sifferström (utan att titta på tolkningen).
   - **Krav för godkänt:** stränglikhet (`SequenceMatcher` ratio) `>= 0,70` mot den samtida tolkningen OCH signifikant över 1 000 slumpade kodpermutationer (`z >= 8,0`).
3. **Grind B (Överföring till Wulfs olästa depesch `R0003632_00011–00013`):**
   - Kontrollera först om `R0003632` (1764–1775) och `R0003633` (1775–1787) använder **samma** nyckel (via `R0003632_00014` och kodfrekvenskorrelation) eller två skilda nycklar.
   - Om samma nyckel: avkoda `R0003632_00011–00013` rakt av med den frysta nyckeln och pröva mot historisk svensk språkmodell (`sv17`) och 1 000 slumppermutationer (`z >= 10,0`, läsbar sammanhängande 1700-talssvenska).
   - Om skild nyckel: använd strukturen + `R0003632_00014` som frö och pröva helt blint med `sv17` på `R0003632_00011–00013` mot 1 000 slumppermutationer (`z >= 10,0`).
4. **Honest negative clause:** Om `R0003632_00011–00013` använder en helt annan, otillräckligt belagd nyckel eller inte når `z >= 10,0` / begriplig svensk prosa, redovisas detta öppet utan övertolkning.
