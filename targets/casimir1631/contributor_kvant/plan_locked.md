# Låst förregistrerad analysplan: Gustav II Adolfs krigs- och rikschiffer 1627–1632

**Datum:** 2026-12-09 (låst före fullständig transkribering och nyckelrekonstruktion)  
**Arkiv:** Riksarkivet (Stockholm), *Skrivelser till konungen (Gustav II Adolf)*, `SE/RA/1133/1133.07/3` (`R0000623`), `SE/RA/1133/1133.07/27` (`R0002222`), `SE/RA/1133/1133.07/34` (`R0002229`), Public Domain Mark.  
**Cyphersolver-mål (7 öppna Klass C-mål, 0 befintliga `targets/`-mappar och 0 öppna PRs kontrollerat 2026-12-09):**
- **Svit A — Herman Wrangel → Gustav II Adolf (20 aug 1628, tyska):** `#5304` (`R0002229_00334R`, 6 helt oglosserade rader mitt på bladet; kringliggande rader på `00334R` och fortsättningen `00335L` bär samtida kansliglosor).
- **Svit B — Pfalzgreven Johan Casimir → Gustav II Adolf (1631–1632, franska & tyska, `R0002222`, 5 mål):**
  - `#5436` (7 mars 1631, franska, `R0002222_00093R–00096R` med duplett)
  - `#5437` (20 mars 1631, franska, `R0002222_00098R–00105L` med duplett & postskriptum)
  - `#5348` (21 jan 1632, tyska, `R0002222_00150R–00151L` + duplett `00146R–00147L`)
  - `#5349` (12 mars 1632, tyska, `R0002222_00173R`)
  - `#5392` (18 april 1632, franska, `R0002222_00178R`)
- **Svit C — Johan Banér → Gustav II Adolf (6 april 1627, svenska):** `#2568` (`R0000623_00357L`, sju helt nakna kolonseparerade chifferpassager).

---

## Låsta grindar och valideringsregler (`seed = 20261209`, 1 000 slumppermutationer)

### Svit A — Herman Wrangel (`#5304`, 20 aug 1628, tyska)
1. **Oberoende dubbelläsning:** Två oberoende läsare (`A` & `B`) transkriberar både de glosserade raderna (`00334R` topp/botten + `00335L`) och de 6 helt nakna målraderna på `00334R` (`SM ≥ 0,95`).
2. **Grind A1 (strikt hållet glosat blad + naket mål):** Nollfröad EM tränad enbart på glosserade rader på `00334R`, testad frusen på helt hållet `00335L` (`SM ≥ 0,70`) OCH på de 6 nakna målraderna (`#5304`) med `de17` mot 1 000 frekvensbevarande slumppermutationer (`z ≥ +5,0`, `1 000/1 000`).
3. **Grind A2 (oberoende blind kontroll):** 100 % blind `de17`-utvärdering samt ord-för-ord-läsning (`sure/probable/hole`, `≥ 95 %`) och engelsk översättning.

### Svit B — Pfalzgreven Johan Casimir (`#5436, #5437, #5348, #5349, #5392`, franska & tyska)
1. **Oberoende dubbelläsning:** Två oberoende läsare (`A` & `B`) transkriberar samtliga 5 mål (med duplettkollation där dupletter finns; `SM ≥ 0,95`).
2. **Grind B1 (100 % blind `fr17`-knäckning + strikt hållet franskt & tvärspråkligt tyskt test!):** En 100 % blind 1600-talsfransk 5-grams-annealer (`fr17`) tränas **enbart** på de nakna 2-siffriga bokstavskoderna i `#5437` (20 mars 1631). Den frysta nyckeln testas utan ändringar:
   - på strikt hållna franska `#5436` (7 mars 1631) och `#5392` (18 april 1632) med `fr17` (`z ≥ +5,0`, `1 000/1 000`), OCH
   - **tvärspråkligt helt hållet** på tyska `#5348` (21 jan 1632) och `#5349` (12 mars 1632) med `de17` (`z ≥ +5,0`, `1 000/1 000`).
3. **Grind B2:** Full rekonstruktion av både bokstavstabell och delad 3–4-siffrig nomenklator över samtliga 5 mål med ordindelade läsningar (franska/tyska), engelska översättningar och `sure/probable/hole`-räkning.

### Svit C — Johan Banér (`#2568`, 6 april 1627, svenska)
1. **Arkivsökning + oberoende dubbelläsning:** Genomsök grannblad i `R0000623` för fler passager/glosor i samma 1627-system; dubbelläs `00357L` (`SM ≥ 0,95`).
2. **Grind C1 (100 % blind `sv17` + strukturell prövning):** Testa kända Banér-nycklar och kör 100 % blind 1600-talssvensk 5-grams-annealer (`sv17`) + matrisanalys (`1–116`), med `1 000`-permutationsvalidering (`z ≥ +5,0`, `1 000/1 000`) innan läsning hävdas; om sviten skulle vara under unicitetsgränsen redovisas exakt statistiskt nollresultat utan spekulation.
