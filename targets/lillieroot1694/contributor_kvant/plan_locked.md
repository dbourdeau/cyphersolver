# Låst plan: Drottning Kristinas juveler — Nils Lillieroots chiffer i Haag 1694 (`K 99` / `A0073503`)

**Skapad:** 2026-12-06 (före tvåläsaravskrift och före nyckelrekonstruktion)
**Arkivkälla:** Riksarkivet, `SE/RA/710003/02/004/g/K 99`, IIIF `A0073503`, bild `00322`, `00323`, `00324` (samt kontext `00325–00326`, `00347`), Public Domain Mark.
**Bok:** Bok 2 (*Stormaktens chiffer*, Del VI · 1680–1699).

---

## 1. Förkontroll
- **Cyphersolver:** 0 träffar på `A0073503` och `K 99` i `CATALOGUE.md`, `SOLVED_CATALOGUE.md`, `catalogue.json` och `research/leads.json` (kontrollerat 2026-12-06).
- **DECODE:** Inga poster.

---

## 2. Datadelning (strikt separation mellan träning och hållprov)

1. **Tränings-CT (holländsk chiffrerad juvelförteckning, punkter 1–16):**
   - `A0073503_00322` vänster (`1.–5.`) och höger (`6.–11.`)
   - `A0073503_00323` vänster (`12.–16.`)
2. **Hållen test-CT (ALDRIG i träning!):**
   - `A0073503_00324` (punkter `17.–21.`, separat blad)
3. **Tvärspråkligt test & nyckelutvidgning (svenskt diplomatbrev i samma chiffer):**
   - `A0073503_00323` höger (svenskt brev om inlösen av juvelerna, *Grillen*, kvittenser, ständerna; blandar 1–3-siffriga stavelsekoder ur samma tabell med 3–4-siffriga nomenklatortal upp mot `2016`).

---

## 3. Tvåläsaravskrift (`A` och `B` → `D`)

Två helt oberoende läsagenter (`K99 Reader A` och `K99 Reader B`) transkriberar separat till `data/cache/sverige/k99_1694/avskrift/A/` respektive `B/` i TSV-format (`rad\ttyp\ttal\ttolkning`) för samtliga tre uppslag (`00322`, `00323`, `00324`).
- Varje chiffertal skrivs exakt som i originalet (`111`, `207`, `479`, …), med `?` efter osäkra tal.
- Vid sammanjämkning (`A` mot `B` → `D`) redovisas token-samstämmighet och samtliga avvikelser avgörs mot originalbilderna (4× zoom vid behov i `data/cache/_tmp/`).

---

## 4. Förregistrerade grindar och validering (`seed = 20261206`)

### Grind A — Hållprov på separat holländskt blad (`00324`, punkter 17–21)
- Nyckeltabellen (stavelse-, bokstavs- och ordkoder) extraheras/tränas **enbart** från tränings-CT (`00322L`, `00322R`, `00323L`) med parvis/EM-linjering.
- Appliceras blint på de 5 hållna punkterna på `00324` (utan insyn i `00324`:s tolkningar).
- **Krav för PASS:**
  - `difflib.SequenceMatcher(None, pred, facit, autojunk=False).ratio() >= 0.75`
  - **OCH** strikt högre än `max` av 20 frekvensmatchade nollpermutationer (`np.random.default_rng(20261206)`).

### Grind B — Tvärspråklig överföring till det svenska brevet (`00323R`)
- Efter att Grind A avgjorts utvärderas hur stor andel av talen `< 560` på det svenska brevet `00323R` som återfinns i den holländska tabellen (`00322`–`00324`) och hur väl de förutsäger svensk text mot 20 frekvensmatchade nollpermutationer (`SequenceMatcher` mot läsbara glosor på `00323R` + `z`-poäng).
- Därefter dokumenteras samtliga nomenklatorkoder (`>= 560`) och eventuella tidigare olästa/svårlästa partier på `00323R` med full ärlighet om säkerhetsgrad.

### Strukturanalyser
- Pröva om koderna `1–550` följer en alfabetisk stavelsetabell (likt 1690-/1710-talets svenska och franska kanslinycklar) eller slumpad ordning, och redovisa typologin (bokstav vs stavelse vs ord, antal homofoner, genomsnittlig längd per kod).

---

## 5. Leverabler
- `skript/lillieroot_juveler_1694.py` — reproducerbar avkodning, validering och tabellanalys.
- `rapporter/lillieroot_juveler_1694/RESULTAT.md` + `nyckel_1694.tsv` + `avkodning_323R.txt` + `resultat.json`.
- Uppdatering av `mal/lillieroot-juveler-1694.md` och `mal/README.md`.

---

## Utfall

**LÖST (2026-12-06, 0 träffar i Cyphersolver/DECODE):** Tvåläsaravskrift `A–B = 0,9954` (1 252 chiffertal). **Grind A (hållen `324`, punkter 17–21): PASS** (`SM = 0,9463`, exakt kodträff `178/183 = 97,3 %`, 20 frekvensmatchade nollor `0,2326 ± 0,0682`, max `0,3752`, `z = +10,46`). **Grind B (tvärspråklig överföring NL → SV `323_R`): PASS** (`138/187 = 73,8 %` täckning `< 560`, 3-gramträff `0,5802` vs noll max `0,2863`, `z = +10,74`). Rekonstruerar Nils Lillieroots alfabetiska 1694 års Haag-nomenklator (`1–9` blindtal, 160 stavelse-/bokstavskoder `10–559` med `95,7 %` monotoni `< 400`, 38 svenska ordkoder `596–2016` med `98,2 %` monotoni). Se [rapporter/lillieroot_juveler_1694/RESULTAT.md](../rapporter/lillieroot_juveler_1694/RESULTAT.md).
