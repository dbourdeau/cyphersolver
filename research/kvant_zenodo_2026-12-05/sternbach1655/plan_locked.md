# Låst plan: Sternbach och Vellingk i Transsylvanien 1655–1657 – nyckelrekonstruktion och läsning av otolkade C-sidor

**Låst:** 2026-12-05, innan några tolkningar i Sternbach-avskrifterna analyserats för nyckelbygge och innan någon kodlösare körts. Avvikelser loggas längst ner.

**Bakgrund:** Under plan `planer/2026-12-02-hemligt-tillagg-sternbach.md` (S2, *"Vad var hemligt?"*) inventerades hela Diplomatica Transsylvanica `SE/RA/2119/2119.5/2–3` (120 bilder) och samtliga 33 chiffersidor (`22 CT` + `11 C`) skrevs av oberoende av två läsare (`A` och `B`, >=95 % överensstämmelse på 28 av 33 sidor; 57 tvister på `R0003532_00022–00026` avgjorda av domare i `D`). S2 räknade bara ordklasser — ingen nyckel byggdes och inga otolkade C-sidor lästes.

## Material

- Riksarkivet, Diplomatica Transsylvanica, Public Domain Mark:
  - `SE/RA/2119/2119.5/2` (IIIF `R0003531`, 87 bilder lokalt)
  - `SE/RA/2119/2119.5/3` (IIIF `R0003532`, 31 bilder lokalt)
- Befintliga avskrifter i `data/cache/sverige/sternbach/avskrift/` (`A`, `B`, samt domarens `D` för `R0003532_00022–00026`).
- Två distinkta chiffersystem har observerats i inventeringen:
  - **System 1 (1655–1656):** tal `1–102` + specialsymboler (`□`, `⊕`, `V`, `Z` m.fl.), använt på både **tyska** och **latin**. 18 CT-sidor i `R0003531` (`23, 24, 25, 28, 29, 30, 33, 35, 59, 60, 61, 62, 63, 65, 66, 67, 68, 82`; 5 623 CH-tokens) + 10 C-sidor (`R0003531_00019` samt `R0003532_00005–00009, 00011, 00012, 00014, 00016`; 2 877 CH-tokens).
  - **System 2 (februari 1657):** rena tal upp till `701` (inga specialsymboler), använt på både **tyska** och **latin**. 4 CT-sidor (`R0003532_00022–00025`; 866 CH-tokens) + 1 otolkad C-sida (`R0003532_00026`; 48 CH-tokens).

## Förkontroll (utförd 2026-12-05)

- **Cyphersolver** (`catalogue.json`, `SOLVED_CATALOGUE.md`, `svenska_rader.json`): **0 träffar** för `R0003531`, `R0003532`, `2119.5` eller Sternbachs chiffer.
- **DECODE** (svensk lista): **0 träffar**.
- **Tryckt litteratur / webbsökning:** Franz Babinger (1937) och historiska översikter om traktatet i Radnot 1656 nämner beskickningen, men ingen nyckel eller utgåva av dessa chifferbrev har hittats.

## Steg

### Spår 1 — System 1 (1655–1656)

1. **Mekaniskt utvalda avskilda hållprov (ALDRIG i träning):**
   - **Tyskt hållprov:** `R0003531_00035` (`442` CH-tokens, näst största tyska CT-sida).
   - **Latinskt hållprov:** `R0003531_00061` (`558` CH-tokens, näst största latinska CT-sida).
   - Samtliga övriga 16 CT-sidor utgör träningssetet. Alla C-sidor hålls helt utanför nyckelträning.
2. **Harmoniserad tokenström & symbolkarta:**
   - För icke-numeriska specialsymboler som `A` och `B` skrev olika (se avvikelse i S2-planen) fastställs en entydig symbolnormalisering mellan `A` och `B` (utan att se på hållproven `35` och `61`).
   - Dubblettanalys av alla 10 C-sidor mot CT-sidorna skiljer rena renskriftsdubbletter (`R0003532_00005, 00006, 00007, 00014` samt ev. delöverlapp på `00011–00012`) från helt unika otolkade C-sidor (`R0003531_00019`, `R0003532_00008, 00009, 00016` m.fl.).
3. **Nyckelutvinning (Forward-Backward EM + blind kontroll):**
   - **Metod 1 (EM):** Monoton Forward-Backward EM (`skript/sternbach_1655.py`) tränas **enbart** på de 16 tränings-CT-sidorna (`KLAR`-avgränsade block + eniga/A-tolkningar) för att återvinna bokstavs- och nomenklatortabellen.
   - **Metod 2 (oberoende blind kontroll, endast siffertokens):** Kör även `chiffer.solvers.substitution` (`de17`) helt blint på de tyska siffertokens utan några tolkningar för att verifiera alfabetet oberoende av tolkningarna.
4. **Förregistrerad grind (Grind A1) på avskilda `R0003531_00035` (tyska) och `R0003531_00061` (latin):**
   - Nyckeln från steg 3 tillämpas helt blint på de avskilda sidorna `35` och `61`.
   - Normalisering: gemener, `ſ→s`, `ß→ss`, `ä→ae`, `ö→oe`, `ü→ue`, `j→i`, `v→u` (för latin), endast `a–z`.
   - Mått: teckenlikhet `difflib.SequenceMatcher(..., autojunk=False).ratio()` (samt blockvis `1 − Levenshtein / max(len)`) mot avskriftens tolkningar.
   - **Grind A1 = PASS** om `SequenceMatcher` (och/eller blockmedel) **≥ 0,75** på båda avskilda sidorna (`35` och `61`) OCH högre än max av **20 frekvensmatchade nollnycklar** (`default_rng(20261205)`).
5. **Läsning av samtliga otolkade C-sidor (BARA om Grind A1 klaras):**
   - Slutlig nyckel tränas på alla 18 CT-sidor och tillämpas på alla 10 C-sidor:
     - Dubblettsidor redovisas uttryckligen som **kontroll mot CT (ej ny läsning)**.
     - Helt unika otolkade C-sidor (`R0003531_00019`, `R0003532_00008, 00009, 00016` samt eventuella unika partier på `00011–00012`) avkodas, prövas med språkmodell (`de17` för tyska) mot 20 nollnycklar och redovisas som **ny läsning** med gradering (*läst / delvis / inte läst*).

### Spår 2 — System 2 (februari 1657, `R0003532_00022–00026`)

1. **Mekaniskt utvalt avskilt hållprov:** `R0003532_00024` (`336` CH-tokens, största CT-sidan i System 2) hålls utanför träning. Träning sker enbart på `22, 23, 25` (`530` CH-tokens).
2. **Grind A2:** EM-nyckeln från `22, 23, 25` tillämpas blint på avskilda `24`. **PASS** om `SequenceMatcher(..., autojunk=False)` **≥ 0,65** och högre än max av 20 frekvensmatchade nollnycklar (`default_rng(20261205)`).
3. **Läsning av otolkad `R0003532_00026` (`48` CH-tokens, BARA om Grind A2 klaras):** Nyckel från alla 4 CT-sidor (`22–25`) tillämpas på `26` och redovisas med språkkontroll.

### Redovisning
- Full rapport i `rapporter/sternbach_1655/RESULTAT.md` + nyckeltabeller `nyckel_sys1.tsv` och `nyckel_sys2.tsv`.
- Om en grind inte klaras loggas negativt utfall ärligt utan att C-sidorna påstås lästa.

## Utfall

**BÅDA SPÅREN KLARADE MED STOR MARGINAL (2026-12-05) — full rapport i `rapporter/sternbach_1655/RESULTAT.md`.**

- **Spår 1 — System 1 (1655–1656, `nyckel_sys1.tsv`):**
  - **Grind A1 (tyska `R0003531_00035`, 428 CH):** `SM = 0,7711` vs 20 nollor max `0,2109` (`>= 0,75`) → **PASS**.
  - **Grind A1 (latin `R0003531_00061`, 556 CH):** `SM = 0,7541` vs 20 nollor max `0,2295` (`>= 0,75`) → **PASS**.
  - **Metod 2 (100 % blind `de17` på 2 539 tyska tokens, 25 symboler, 0 tolkningar):** `3,563 bpt` (`seed 1 = seed 2`), **`25 / 25` (`100,0 %`) exakta symbolträffar**!
  - **Ny läsning av unika otolkade C-sidor:** `R0003531_00019` (15 CH), `R0003532_00008–00009` (160 CH, `de17 = 4,012 bpt`, `z = 10,1`) och `R0003532_00016` (Weißenburg 5 okt 1656, 320 CH, `de17 = 3,632 bpt`, `z = 14,5`). Dubblettsidorna `3532_00005–00007, 00011–00012, 00014` skildes skarpt ut som kontroll mot CT.
- **Spår 2 — System 2 (feb–aug 1657, `nyckel_sys2.tsv`):**
  - **Grind A2 (latin `R0003532_00024`, 324 CH, `D`):** `SM = 0,8941` (Block-Lev `0,8333`) vs 20 nollor max `0,2555` (`>= 0,65`) → **PASS**.
  - **Ny läsning av otolkad C-sida `R0003532_00026`** (Patak 14/24 aug 1657, 48 CH): *"nicht so sehr wieder Pohlen … als wieder den König in Ungarn"*.

## Avvikelser

*(inga ännu)*
