# Låst plan: ”Elisabeth” i Haag — två franska chifferbrev, ca 1636–1640 (`K 85` / `A0073488`)

**Skapad:** 2026-12-06 (före tvåläsaravskrift och före statistisk analys/angrepp)
**Arkivkälla:** Riksarkivet, `SE/RA/710003/02/003/b/K 85`, IIIF `A0073488`, bild `00076R`, `00077L`, `00077R` (Public Domain Mark).
**Bok:** Bok 2 (*Stormaktens chiffer*, Del I · Trettioåriga kriget).

---

## 1. Förkontroll
- **Cyphersolver:** 0 träffar på `A0073488` och `K 85` i `CATALOGUE.md`, `SOLVED_CATALOGUE.md`, `catalogue.json` och `research/leads.json`.
- **DECODE:** Inga poster.

---

## 2. Tvåläsaravskrift (`A` och `B` → `D`)
Två helt oberoende läsagenter (`Elisabeth Reader A` och `Elisabeth Reader B`) transkriberar bild `00076R`, `00077L` och `00077R` (både fransk omgivande klartext och samtliga siffersekvenser, med exakt notering om talen är oskiljda 2-siffriga kedjor, prickade eller överstrukna/understrukna!) till `data/cache/sverige/elisabeth_k85/avskrift/A/` respektive `B/`. Avvikelser avgörs mot originalbilderna till guldkorpus `D`.

---

## 3. Typbestämning, segmentering och blind angreppsplan (`seed = 20261206`)

1. **Struktur- och segmenteringsanalys:** Pröva parvis 2-siffersegmentering (t.ex. `10–99`) på de sammanhängande siffersträngarna, identifiera över-/understreck (ofta markering av blindtecken eller bokstavs-/ordkoder i 1630-talets franska chiffer), samt separera 3-siffriga person-/ortkoder (`111`, `121`, `122`, `123`, `138`, `155`, `219`, `259`).
2. **Grind A (blind `fr17`-lösning, `fr17-26-n5.npz`):**
   - Kör simulerad glödgning (flera oberoende seeds) på de 2-siffriga bokstavssekvenserna mot `fr17` 5-gram.
   - Pröva mot **20–50 frekvensbevarande nollpermutationer** (`np.random.default_rng(20261206)`).
   - **Krav för positivt utslag:** `z >= 5,0` (`p <= 0,05`) **och** grammatisk 1600-talsfranska som stämmer med den omgivande franska klartexten.
   - **Ärlig nollregel:** Om mängden 2-siffriga bokstavstokens ligger under entydighetsavståndet ($L/U < 1$) eller om slumptestet inte ger `z >= 5`, redovisas utfallet ärligt som negativt/underbestämt utan efterkonstruktion (med full redovisning av kodnamnens sammanhang).

---

## 4. Leverabler
- `skript/elisabeth_k85.py`
- `rapporter/elisabeth_k85/RESULTAT.md` + `resultat.json` (+ ev. `nyckel.tsv` och `avkodning.txt` vid PASS).
- Uppdatering av `mal/elisabeth-haag-k85.md` och `mal/README.md`.

---

## Utfall

*(fylls i efter körning)*
