# Låst plan: Tunisien 1765–1770 – Konsul J. A. Molinari (`Diplomatica Tunisica`, `R0003585`)

**Datum:** 2026-12-07 (låst och committad före avskrift och analys)  
**Arkiv & signum:** Riksarkivet, `Diplomatica Tunisica`, `SE/RA/2112/I` (`R0003585`, 1764–1778, Public Domain Mark)  
**Förkontroll:** 0 träffar i DECODE och 0 träffar i Cyphersolver (`tunis`, `molinari`, `R0003585`, `SE/RA/2112`).

---

## 1. Dubblettkontroll och måltexter

Visuell kontroll mot arkivbilderna i `R0003585` bekräftar att flera helt oöversatta sidor i volymen är kanslidubbletter av närliggande dechiffrerade exemplar (`00015` = `00011`, `00077` = `00070`, `00137–138` = `00133–134`, `00144` = `00140`, `00152` = `00149`, `00158` = `00156`, `00176` = `00172`, `00366` = `00364`). Dessa utesluts helt som påstått ”olästa”.

Däremot visar korskontrollen mellan original och dubblett **fyra genuint oavkodade chifferpassager `C1–C4`** som helt saknar samtida tolkning i volymen:
- **`C1` (`00364_R`, korskontrollerad mot `00366_R`, *A Tunis le 7e Juillet 1770*):** 5 hela, tätt skrivna oavkodade slutrader (~370 siffror) efter *”point considere et que le Bey manque d'autorite.”* och före *”Je suis au surplus, Monseigneur, dans l'attente d'une gracieuse reponse à l'égard de la Commission cy dessus…”*.
- **`C2` (`00150_L`, korskontrollerad mot `00153_L`, *A Tunis le 8e de Juin 1765*):** 2 hela oavkodade slutrader (~145 siffror) direkt efter *”secrettement executés dans le Bardo”*.
- **`C3` (`00156_L`, korskontrollerad mot `00158_L`, *A Tunis le 14e de Juin 1765*):** 1 helt oavkodad slutrad (~45 siffror) direkt efter *”qu'ils pourront faire sur les françois.”*.
- **`C4` (`00133_R`, korskontrollerad mot `00137_R`/`00138_L`, *A Tunis le 18e d'Avril 1765*):** 1 helt oavkodad rad (~70 siffror) nederst på sidan mellan *”que je suppose se trouver dans les”* och *”Archives de la Cour…”*.

---

## 2. Strikt uppdelning: Träning, Hållprov och Oavkodad måltext

Samtliga utvalda uppslag hämtas i full IIIF-upplösning (`full/max`), beskärs i rena L/R-sidor och dubbelläses oberoende av två isolerade läsare (`A` och `B`) → domare (`D`).

- **Träningsmängd (12 halvsidor med samtida fransk överskrift, används för nyckelrekonstruktion):**
  - `00062_R` (22 jan 1765, inkl. sekreterarens kodgränsmarkeringar)
  - `00108_L`, `00108_R` (1765)
  - `00133_L`, `00133_R` (övre dechiffrerade rader, 18 april 1765)
  - `00134_L` (18 april 1765)
  - `00149_L`, `00149_R` (8 juni 1765)
  - `00155_R`, `00156_L` (övre dechiffrerade rader, 14 juni 1765)
  - `00364_L`, `00364_R` (övre 5 dechiffrerade rader, 7 juli 1770)
- **Blint hållprov (`Grind A` — 100 % orörd under träning och parameterval):**
  - `00172_L` + `00172_R` (separat brev, 1765; full samtida fransk överskrift)
- **Oavkodad måltext (`Grind B`):**
  - `C1` (`00364_R` + `00366_R` slutrader), `C2` (`00150_L` + `00153_L` slutrader), `C3` (`00156_L` + `00158_L` slutrad), `C4` (`00133_R` + `00138_L` rad).

---

## 3. Förhandsregistrerade grindar

1. **Grind 0 (Struktur & segmentering):** Prefixfri konstruktion (hypotes: `[1-9]xx` = 3-siffrig kod, `0xxx` = 4-siffrig kod, inga mellanrum) prövas mot sekreterarens gränsmarkeringar på `00062_R` och radgränser i hela korpusen via `chiffer.segmentering`.
2. **Grind A (Blint hållprov på `00172_L + 00172_R` med fryst träningsnyckel):**
   - Teckenlikhet `SequenceMatcher(..., autojunk=False)` mot normaliserad samtida fransk klartext `>= 0,70`.
   - 1 000 slumppermutationer: `z_SM >= 8,0`, `1 000/1 000` slumppermutationer slagna, och `fr17` 5-grams `bpt` med `z_bpt >= 5,0`.
3. **Grind B (Oavkodade måltexter `C1–C4` med fryst träningsnyckel):**
   - Kodtäckning `>= 85 %`.
   - `fr17` 5-grams `bpt` över sammanlagda `C1–C4` signifikant under 1 000 slumppermutationer (`z >= 4,0`, `>= 995/1 000` slagna).
   - Sammanhängande, grammatiskt och historiskt läsbar 1765–1770-franska i direkt kontinuitet med respektive brevs kända klartext.
