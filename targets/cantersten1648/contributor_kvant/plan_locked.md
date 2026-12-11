# Låst plan: Lars Cantersten i Warszawa → Drottning Kristina, 1648 (`R0003211`)

**Skapad:** 2026-12-06 (före tvåläsaravskrift och före nyckelrekonstruktion)
**Arkivkälla:** Riksarkivet, Diplomatica Polonica, `SE/RA/2115/I/5/17`, IIIF `R0003211`, bild `00009`, `00010`, `00011`, `00012` (brev 13 okt 1648) och `00032` (brev 4 nov 1648), Public Domain Mark.
**Bok:** Bok 2 (*Stormaktens chiffer*, Del II · Drottning Kristina).

---

## 1. Förkontroll
- **Cyphersolver:** Ej löst; endast listad som olöst ledtråd (`id: 2259` i `research/leads.json`), 0 träffar i `CATALOGUE.md` och `SOLVED_CATALOGUE.md`.
- **DECODE:** Inga poster.

---

## 2. Datadelning (strikt separation mellan brev 1 och brev 2)

1. **Tränings-CT (Brev 1, Warszawa 13 oktober 1648 — enbart tolkade block):**
   - `R0003211_00009` (vänster + höger), `00010` (vänster + höger), `00011` (vänster), `00012` (vänster)
2. **Hållen test-CT (Grind A, ALDRIG i träning — separat depesch 3 veckor senare):**
   - `R0003211_00032` (höger, brev 4 november 1648)
3. **Otolkade nakna chifferblock (Grind C — mål för ny avkodning):**
   - Samtliga rader/partier på `00009L`, `00010L`, `00010R`, `00011L` och `00012L` där kanslisten lämnade siffrorna utan interlineär tolkning.

---

## 3. Tvåläsaravskrift (`A` och `B` → `D`)
Två helt oberoende läsagenter (`Cantersten Reader A` och `Cantersten Reader B`) transkriberar separat till `data/cache/sverige/cantersten1648/avskrift/A/` respektive `B/` i TSV-format (`rad\ttyp\ttal\ttolkning`, där `typ` är `CT` eller `C` för otolkade rader) för:
- `009_L.tsv`, `009_R.tsv`, `010_L.tsv`, `010_R.tsv`, `011_L.tsv`, `012_L.tsv`, `032_R.tsv`.

---

## 4. Förregistrerade grindar (`seed = 20261206`)

### Grind A — Hållprov på separat depesch (`032_R`, 4 nov 1648)
- Forward-Backward Soft EM / bokstavslinjering på bokstavsregistret (`1–110`) tränas **enbart** på `CT`-blocken i Brev 1 (`009`–`012`), utan insyn i `032_R`.
- **Krav för PASS:**
  - `difflib.SequenceMatcher(None, pred, facit, autojunk=False).ratio() >= 0.70` på de avkodade chifferblocken på `032_R`
  - **OCH** strikt bättre än `max` av 20 frekvensmatchade nollpermutationer (`np.random.default_rng(20261206)`), plus `sv17` 5-gram `z >= 5`.

### Grind B — Oberoende blind `sv17`-kontroll (0 glosor)
- Homofonisk blindlösare på `1–110`-tokens (utan en enda sedd glosa) utvärderad med `sv17` 5-gram mot 20 frekvensmatchade nollpermutationer + symbol-för-symbol-jämförelse mot EM-nyckeln.

### Grind C — Ny avkodning av de otolkade chifferraderna (`C`)
- Vid PASS tränas slutnyckeln på samtliga `CT`-sidor (`009`–`012` + `032_R`) och avkodar samtliga otolkade rader (`C`).
- Utvärderas med `sv17` 5-gram mot 20 frekvensmatchade nollpermutationer (`z >= 5`).

---

## 5. Leverabler
- `skript/cantersten_1648.py`
- `rapporter/cantersten_1648/RESULTAT.md`, `nyckel_1648.tsv`, `avkodning_otolkade.txt`, `resultat.json`
- Uppdatering av `mal/cantersten-polonica-1648.md` och `mal/README.md`.

---

## Utfall

*(fylls i efter körning)*
