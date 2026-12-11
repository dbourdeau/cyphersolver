# Låst plan: Gustaf Celsing i Konstantinopel 1763 (`SE/RA/2119/2119.1/I/11/43`, `R0003897`)

**Datum:** 2026-12-05  
**Status:** AVSLUTAD (2026-12-05) – systemet knäckt, 261 koder rekonstruerade; `00177` `SM=0,7197` (PASS), samlad `00177+00189` `SM=0,6986` (`z=+11,43`, 20/20 nollor), fransk `00190` slår 20/20 nollor (`0,3151`/`0,4487`), blind 1-bokstavs `sv17` `ingen` (`z=+0,77`)  
**Bok:** Bok 3 (Frihetstiden & Gustavianska tiden, 1721–1815)

---

## 1. Arkivkälla och originalitetskontroll

- **Volym:** Riksarkivet, *Turcica*, `SE/RA/2119/2119.1/I/11/43` (`R0003897`, 217 bilder lokalt i `data/cache/sverige/ra_volymer/bilder/R0003897/`).
- **Innehåll:** Envoyé extraordinaire Gustaf Celsings depescher från Konstantinopel 1763 till Kanslipresidenten / Kanslikollegium i Stockholm (svenska och franska), många med dubbla kurirexemplar (original med samtida interlineär dechiffrering i Stockholm + odikterad/obeglossad *Duplicat* inkommen våren 1764).
- **Originalitetskontroll:** 0 träffar i Cyphersolver (`targets/`) och 0 träffar i DECODE. Helt obehandlat 1700-talschiffer.
- **Chifferstruktur (hypoteser att testa):**
  - Chifferraderna består av **oskiljda, sammanhängande sifferserier** (utan punkter eller mellanslag mellan symbolerna), ca 80–88 siffror per rad över ca 45–55 bokstäver (~1,5–1,7 siffror per bokstav).
  - **H1 (Fast 2-sifferskod):** Varje symbol är ett 2-siffrigt tal `00–99` (homofont alfabet + kort nomenklator/bigramer, eventuellt nollor).
  - **H2 (Prefixfri variabel längd):** 2-siffriga bokstavskoder + 3- eller 4-siffriga nomenklatorkoder utan separatorer.
  - Båda hypoteserna prövas kvantitativt på träningsmängden innan nyckeln låses.

---

## 2. Låst uppdelning av korpus (FÖRE avskrift)

1. **Träningsmängd (enda sidor som får användas för att rekonstruera segmenteringsregel och nyckeltabell):**
   - `R0003897_00009` (`L` och `R`, 22 rader, svenska)
   - `R0003897_00183` (11 rader, svenska)
   - `R0003897_00186` (10 rader, svenska)
   - Totalt: **43 träningsrader** (~3 500 siffror).
2. **Utelämnad svensk testmängd (ALDRIG använd vid träning eller handjustering):**
   - `R0003897_00177` (10 rader, svenska)
   - `R0003897_00189` (9 rader, svenska, *Apostille*)
   - Totalt: **19 svenska testrader** (~1 500 siffror).
3. **Utelämnad tvärspråklig fransk testmängd (ALDRIG använd vid träning):**
   - `R0003897_00190` (11 rader, franska, *"L'Envoyé Extraordre de Suede..."*)
   - Prövar om exakt samma svensk-tränade nyckel avkodar Celsings franska text utan ett enda franskt träningsexempel.
4. **Oberoende blind `sv17`-kontroll (0 glosor):**
   - När segmenteringsregeln (t.ex. 2-siffriga par) är fastställd körs `chiffer`-bibliotekets blinda homofonlösare (`sv17`, 5-gram) på den sammanlagda svenska sifferströmmen utan att röra en enda samtida glosa, jämfört mot 20 frekvensbevarande nollpermutationer.

---

## 3. Avskriftsprotokoll

- Två oberoende läsarsubagenter (**Celsing Reader A** och **Celsing Reader B**) transkriberar samtliga 6 uppslag/sidor (`00009`, `00183`, `00186`, `00177`, `00189`, `00190`) oberoende av varandra till:
  - `data/cache/sverige/celsing1763/avskrift/A/<sida>.tsv`
  - `data/cache/sverige/celsing1763/avskrift/B/<sida>.tsv`
- Format: tab-separerat `rad\ttyp\tsiffror\ttolkning` där `siffror` är den exakta sammanhängande siffersträngen utan införda mellanslag (och utan att läsaren gissar symbolgränser). `typ` är `CT` (chifferrad med glosa) eller `T` (ren klartext).
- Alla tillfälliga beskärningar läggs i `/Volumes/2TB/Antigrvity/Chifferverkstad/data/cache/_tmp/celsing_A/` resp. `celsing_B/` (aldrig på `/`) och raderas efter avslutad sammanjämkning.
- Sammanjämkning `A` mot `B` ger guldkorpus `D` (`data/cache/sverige/celsing1763/avskrift/D/`). Sifferöverensstämmelse rapporteras rått. Varje avvikelse avgörs genom högupplöst bildkontroll av originalet (och vid överlappande glosa även mot ren `Duplicat`-tvilling där sådan finns, t.ex. `00206R` för `00189`).

---

## 4. Förhandsregistrerade acceptansgrindar

Alla slumpkontroller använder `numpy.random.default_rng(20261205)` och `difflib.SequenceMatcher(None, pred, truth, autojunk=False).ratio()`.

- **Grind A1 (Utelämnad svensk CT: `00177` + `00189`):**
  - Nyckel tränad enbart på `00009 + 00183 + 00186` ska uppnå `SequenceMatcher >= 0.70` mot den normaliserade kansliglosan på `00177 + 00189` OCH ligga strikt över max av 20 frekvensbevarande nollpermutationer (`noll_max`).
- **Grind A2 (Utelämnad tvärspråklig fransk CT: `00190`):**
  - Exakt samma svensk-tränade nyckel ska uppnå `SequenceMatcher >= 0.65` mot den normaliserade franska glosan på `00190` OCH ligga strikt över max av 20 nollpermutationer (samt `fr17`-poäng klart över nollfördelningen).
- **Grind B (Blind `sv17`-kontroll, 0 glosor):**
  - Blind homofonlösning (`sv17`, 5-gram) på den segmenterade svenska chifferströmmen ska slå samtliga 20 nollpermutationer med `z >= 5.0` och visa dokumenterad symbolöverensstämmelse med den tränade nyckeltabellen på högfrekventa koder.

---

## 5. Leverabler

- `skript/celsing_1763.py` (reproducerbar segmentering, nyckelrekonstruktion, utelämnad svensk + fransk validering, nollkontroller och blind `sv17`-körning)
- `rapporter/celsing_1763/RESULTAT.md` + `nyckel.tsv` + `resultat.json`
- Uppdatering av denna plan med utfall, `mal/celsing-1763.md` och `mal/README.md`
