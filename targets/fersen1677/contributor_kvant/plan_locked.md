# Låst förregistrerad analysplan: Malmö 1677–1679 (Skånska kriget — Fabian von Fersen & Göran Sperling)

**Datum:** 2026-12-09 (låst före fullständig transkribering och nyckelrekonstruktion)  
**Arkiv:** Riksarkivet, *Kollegiers m.fl., landshövdingars, hovrätters och konsistoriers skrivelser till Kungl. Maj:t, Skåne, Halland och Blekinge*, `SE/RA/1134/12/1/7` (`R0003389`), `SE/RA/1134/12/1/8` (`R0003390`), `SE/RA/1134/12/1/9` (`R0003391`), Public Domain Mark.  
**Cyphersolver-mål (14 öppna Klass B-mål, 0 befintliga `targets/`-mappar och 0 öppna PRs kontrollerat 2026-12-09):**
- **System 1 (Fabian von Fersen, tyska, juni 1677):** `#5786` (`R0003389_00369–00371`, 4 juni 1677), `#5787` (`R0003389_00367–00368`, 9 juni 1677).
- **System 2 (Göran Sperling *Tidiga nyckeln*, svenska, aug 1677 – juli 1678):** `#5665` (`R0003390_00006–00007`, 15 aug 1677), `#5666` (`R0003390_00349–00352`, 8 juni 1678), `#5704` (`R0003390_00361–00362`, 22 juni 1678), `#5519` (`R0003391_00007–00008`, 4 juli 1678), `#5517` (`R0003391_00013–00014`, 11 juli 1678), `#5518` (`R0003391_00015–00016`, 13 juli 1678). Glosade grannblad i samma volymer: `R0003390_00028R` (21 sep 1677), `R0003390_00354L` (9 juni 1678), `R0003391_00019L` (17 juli 1678), `R0003391_00020R` (24 juli 1678).
- **System 3 (Göran Sperling *Sena nyckeln*, svenska, nov 1678 – juni 1679):** `#5871` (`R0003391_00108–00109`, 4 nov 1678), `#5872` (`R0003391_00101–00102`, 13 nov 1678), `#5873` (`R0003391_00120–00121`, 27 dec 1678), `#5891` (`R0003391_00172–00173`, 29 mars 1679), `#5973` (`R0003391_00207–00208`, 25 maj 1679), `#5974` (`R0003391_00212–00213`, 1 juni 1679).

---

## Låsta grindar och valideringsregler

### System 1 — Fabian von Fersen (tyska, 4 & 9 juni 1677, helt oglosserat)
1. **Oberoende dubbelläsning:** Två helt oberoende blinda läsare (`Reader A` & `Reader B`) transkriberar samtliga fem sidor (`R0003389_00367R`, `00368L`, `00369R`, `00370R`, `00371L`). Mål: `A–B`-samstämmighet `≥ 95 %`, alla avvikelser domarfällda mot originalbild.
2. **Grind 1A (100 % blind knäckning + strikt hållet brev):** En 100 % blind historisk tysk 5-grams-annealer (`de17`) tränas **enbart** på brevet den 4 juni 1677 (`369R–371L`, `#5786`). Nyckeln fryses oförändrad och utvärderas på det helt hållna brevet den 9 juni 1677 (`367R–368L`, `#5787`) mot **1 000 frekvensbevarande slumppermutationer** (`seed = 20261209`). **Godkännandegräns:** `z ≥ +5,0` och `1 000 / 1 000` slumppermutationer slagna + sammanhängande tysk militärprosa.
3. **Grind 1B (full korpus):** Samma frysta arkitektur prövas på hela korpusen (`#5786 + #5787`), med explicit `sure`/`probable`/`hole`-räkning per brev (`≥ 90 %` lästa chifferord).

### System 2 — Göran Sperling *Tidiga nyckeln* (svenska, aug 1677 – juli 1678, 6 mål)
1. **Oberoende dubbelläsning:** Två blinda läsare transkriberar träningsbladen (`R0003390_00028R`, `R0003390_00354L`, `R0003391_00019L`), det hållna glosade kontrollbladet (`R0003391_00020R`), samt de 6 helt nakna målen (`#5665, #5666, #5704, #5519, #5517, #5518`).
2. **Grind 2A (hållet glosat kontrollblad):** Nollfröad EM tränad enbart på `00028R + 00354L + 00019L`, fryst och utvärderad på `R0003391_00020R` mot 1 000 slumppermutationer (`SM ≥ 0,70`, `z_SM ≥ +8,0`).
3. **Grind 2B (100 % blind `sv17`-korsvalidering):** Helt blind 1600-talssvensk 5-grams-annealer (noll glosor!) körd direkt på de 6 nakna målen (`#5665..#5518`); jämförs kvantitativt mot EM-nyckeln (krav: `z ≥ +8,0` mot 1 000 slumppermutationer).
4. **Grind 2C (samtliga 6 mål):** Varje enskilt mål (`#5665, #5666, #5704, #5519, #5517, #5518`) utvärderas individuellt mot 1 000 slumppermutationer med ord-för-ord-läsning (`sure/probable/hole`) och engelsk översättning.

### System 3 — Göran Sperling *Sena nyckeln* (svenska, nov 1678 – juni 1679, 6 mål)
1. **Förkontroll av `R0003391` (`095–215`):** Kontrollera om grannblad i volymen bär samtida glosor (inkl. de lokala glosorna i mitten av `00121L`).
2. **Oberoende dubbelläsning + strikt hållet blindtest:** Dubbelläsning av alla 6 mål (`#5871, #5872, #5873, #5891, #5973, #5974`), fryst nyckel prövad på minst ett strikt hållet brev (`#5973` eller `#5974`, maj–juni 1679) mot 1 000 slumppermutationer (`z ≥ +5,0`, `1 000 / 1 000` slagna).
