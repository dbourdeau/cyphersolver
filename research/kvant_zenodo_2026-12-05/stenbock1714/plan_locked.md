# Låst plan: Stenbock 1714 – helsidesjustering v3 (tvåskikts-nomenklator: ord ≥ 200 + bokstäver/stavelser < 200)

**Låst:** 2026-12-04, innan v3 har körts. Avvikelser loggas längst ner.

**Bakgrund:** Version 2 (`planer/2026-12-04-stenbock-sidjustering-v2.md`) bevisade att tvåriktad IBM Model 1 över helsidor
inklusive slutraderna återvinner Stenbocks ordkoder rent (`618=jag`, `714=mig`, `764=och`, `366=at`, `997=til`, `939=som`,
`900=senaten`, `1087=görtz` m.fl., och `192H` lyfte från `0,104` till `0,353`), men EM stannade på 79 tal av två rent
tekniska skäl: (1) `LOG_TOM = log(0,05)` gjorde tomma strängen 1000× billigare än `LOG_OSETT = log(1e-4)` så att alla
bokstavs-/stavelsetal kollapsade till `""`; (2) steg 1 tillät låga bokstavstal (`< 200`) att ankras till långa helord.

## Material och avskilda provsidor (exakt samma som v1 och v2)

- Svenska sidor ur `D` (`data/cache/sverige/stenbock1714/avskrift/D/`), exkl. franska bilagor (`178H–180V`, `207H–209`),
  exkl. `176` och `203` (Viktors oberoende kontroll), samt exkl. de två avskilda provsidorna:
  - **Avskild sida 1 (`178V`):** 26 `KLAR`-avgränsade, domargodkända segment.
  - **Avskild sida 2 (`192H`):** helchiffrerad svensk sida med flest tal (376 tal inkl. slutrader).
- Samma 99 träningspar (10 565 tal inom kvoten `1,55 ≤ chars/tal ≤ 2,85`).

## Steg

1. **Tvåriktad IBM Model 1 på ordskiktet (`tal ≥ 200` eller bokstavskod som `ggg`, `bb`, `pp`).**
   - 20 iterationer av exakt IBM Model 1 i båda riktningarna ($P(w \mid t)$ och $P(t \mid w)$ med NULL) över de 99 träningsparen,
     där **endast** ordskiktets tal (`≥ 200` eller icke-numeriska koder) får bilda ordankare (så att bokstavstal `< 200` aldrig
     kan stjäla helord).
   - Symmetriska ordankare: `co_par(t, w) >= 2`, $P(w \mid t) \ge 0,20$ och $P(t \mid w) \ge 0,15$ (plus hög-konfidens-ankare
     där $P(w \mid t) \ge 0,75$ och `co_par >= 3`) initierar $P_0(w \mid t) = 0,85$.

2. **Tvåskikts monoton Viterbi-EM över de 99 träningsparen.**
   - Korrigerade sannolikheter: `LOG_OSETT = log(1e-4)`, **`LOG_TOM = log(1e-6)`** (så tomsträng bara används när det verkligen
     finns en null/skrivfel, aldrig för att kasta bort riktiga bokstäver).
   - **Tvåskiktsgräns för bitlängd:**
     - Numeriska tal `< 200` (bokstäver och stavelser): längd `1..4` (samt `0` med `LOG_TOM`).
     - Tal `≥ 200` och icke-numeriska koder (helord och namn): längd `1..12` eller helt ord om `len > 12` (samt `0` med `LOG_TOM`).
   - 20 iterationer av monoton Viterbi-EM. Första 5 iterationerna håller steg 1:s ordankare med en svag prior (pseudoräkning `+2`
     på ankarordet) så att de styr in bokstavsskiktet, därefter ren EM utan prior i iteration 6–20.
   - **Nyckel `fasta`:** varje tal med samma icke-tomma bit på minst 2 olika sidor i träningen (högsta värde).
     Även `alla` (minst 2 träffar totalt) redovisas.

3. **Prov och grindar (exakt samma krav som v1 och v2).**
   - **Grind A (`178V`, 26 KLAR-avgränsade segment):** medellikhet (`1 − Levenshtein/max`) **≥ 0,60** för `fasta` och högre
     än alla 20 frekvensmatchade omblandade nycklar (±20 %).
   - **Grind B (`192H`, helchiffrerad avskild sida inkl. slutrader):** helsideslikhet (`1 − Levenshtein/max`) **≥ 0,60** för
     `fasta` och högre än alla 20 frekvensmatchade omblandade nycklar (±20 %).
   - **Oberoende kontroll C (Viktors handläsningar av `176h`, `203v`, `203h`):** andel exakta ord och medellikhet redovisas
     (avgör inte grinden).

4. **Slutradsprov (bara om både Grind A och Grind B klaras).**
   - Samtliga svenska sidors ”otolkade” slutrader avkodas med `fasta` och jämförs mot slutet av sidans egen tolkningstext;
     eventuella genuint otolkade partier prövas med `sv18` + 1 000 omblandade nycklar. Resultat i
     `rapporter/stenbock_sidjustering_v3/RESULTAT.md` och `resultat.json`.

Om Grind A eller B inte klaras: negativt resultat loggas.

## Utfall

**GENOMBROTT — BÅDA GRINDARNA KLARADE (2026-12-04)** (`rapporter/stenbock_sidjustering_v3/RESULTAT.md`, `resultat.json`, `slutrader.json`).

- **Steg 1 (IBM Model 1 på ordskiktet ≥ 200 + bokstavskoder):** **129 symmetriska ordankare** (i alfabetisk ordning).
- **Steg 2 (tvåskikts monoton Viterbi-EM):** **338 fasta tal** (140 bokstavs-/stavelsetal `< 200` + 198 ord-/namnkoder `≥ 200`).
- **Grind A (`178V`, 26 KLAR-avgränsade segment, aldrig i träning):** likhet **0,6896** vs noll max `0,1675` (krav ≥ 0,60) → **KLARAD**.
- **Grind B (`192H`, 376 tal helsida inkl. slutrader, aldrig i träning):** likhet **0,7132** vs noll max `0,2484` (krav ≥ 0,60) → **KLARAD**.
- **Kontroll C (Viktors `176h`/`203v`/`203h`):** `13/161` exakta ord (`766=officerare`, `61.32.75.163=wägra`, `764=och`, `714=mig`, `66.81=än`, `319=af`, `653=konung`), medellikhet `0,294`.
- **Oberoende korsvalidering (franska bilagor `178H`, `179V`, `208V`, aldrig i träning):** 91–93 % täckning, direkt läsbar franska (*ecrit en … en cifre*, *par s[e]s ennemis je ne croy pas meme*).
- **Steg 4 (slutradsprov på alla 42 sidor med ≥ 8 otolkade tal):** 28/42 hade `sim ≥ 0,55` (upp till `1,000`, `z` upp till `+6,08`) mot slutet av samma sidas tolkning, och vid kontroll visade sig **samtliga återstående 14/42 också vara eftersläpande text** (inkl. dateringarna *Copenhagen … 1714* samt `180H`→`181V V1–V10`). Kanslisten tolkade alltså breven i sin helhet — slutraderna under vågräta linjer är eftersläpande chiffertal, inte utelämnade hemligheter. Nyckeln korrigerar däremot svårlästa ord i kanslistens handstil.

## Avvikelser

*(inga ännu)*
