# Låst plan: Francesco Maria Santinelli i Wien → Drottning Kristina, 9 maj 1659 (`K 413` / `R0003475`)

**Skapad:** 2026-12-06 (före tvåläsaravskrift och före statistisk analys/angrepp)
**Arkivkälla:** Riksarkivet, Azzolinosamlingen `SE/RA/710003/04/~/K 413 (Nr 20)`, IIIF `R0003475`, bild `00194R`, `00195L`, `00195R` (Public Domain Mark).
**Bok:** Bok 2 (*Stormaktens chiffer*, Del II · Drottning Kristina).

---

## 1. Förkontroll
- **Cyphersolver:** 0 träffar i `CATALOGUE.md`, `SOLVED_CATALOGUE.md`, `catalogue.json` och `research/leads.json` (deras stickprov slutade på bild 142).
- **DECODE:** Inga poster.

---

## 2. Tvåläsaravskrift (`A` och `B` → `D`)
Två helt oberoende läsagenter (`Santinelli Reader A` och `Santinelli Reader B`) transkriberar bild `00194R`, `00195L`, `00195R` till `data/cache/sverige/santinelli1659/avskrift/A/` respektive `B/` (både italiensk omgivande klartext och samtliga siffersekvenser, med `?` på osäkra tal). Avvikelser avgörs mot originalbilderna till guldkorpus `D`.

---

## 3. Typbestämning, entydighetsavstånd och blind angreppsplan (`seed = 20261206`)

Eftersom brevet är **helt otolkat (`C`)** på **1600-talsitalienska** prövas följande strikt i ordning:
1. **Statistik & symbolfördelning:** Mät exakt antal tokens, unika tal, frekvensprofil och separation mellan låga tal (`< 150`, troligt bokstavs-/homofonregister) och höga tal (`>= 200`, troliga nomenklatorkoder / kodnamn som `272`, `378`, `871`, `388`, `863`). Beräkna entydighetsavstånd $U$ och kvoten $L/U$ för monoalfabetisk resp. homofonisk substitution på italienska (`it17`).
2. **Grind A (blind `it17`-lösning, `chiffer/domare.py` / `it17-26-n5.npz`):**
   - Kör simulerad glödgning (flera oberoende seeds) enbart på det låga bokstavsregistret (`< 150` eller statistiskt identifierat bokstavsband) mot `it17` 5-gram (samt test med omgivande italienska gränskontext för ordskarvar).
   - Utvärdera mot **20–50 frekvensbevarande nollpermutationer** (`np.random.default_rng(20261206)`).
   - **Krav för positivt utslag:** `z >= 5,0` (`p <= 0,05`, domslut `STARK` eller `TROLIG`) **och** grammatisk 1600-talsitalienska som hänger samman med den omgivande klartexten i brevet.
   - **Ärlig nollregel:** Om totallängden på bokstavsregistret ligger under entydighetsavståndet ($L/U < 1$) eller om domaren ger `kan vara slump` / `ingen lösning`, redovisas det ärligt som ett **negativt / underbestämt resultat** utan efterkonstruktion (och bara säkra strukturiakttagelser om nomenklatorkodernas kontext, t.ex. `272`, `378`, `871`, redovisas).

---

## 4. Leverabler
- `skript/santinelli_1659.py`
- `rapporter/santinelli_1659/RESULTAT.md` + `resultat.json` (+ ev. `nyckel.tsv` och `avkodning.txt` vid PASS).
- Uppdatering av `mal/santinelli-wien-1659.md` och `mal/README.md`.

---

## Utfall

*(fylls i efter körning)*
