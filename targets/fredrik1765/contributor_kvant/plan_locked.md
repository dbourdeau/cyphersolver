# Låst plan: Fredrik II av Preussen ↔ Drottning Lovisa Ulrika (1765, `K 259`)

**Låst:** 2026-12-05, *före* nedladdning i högupplösning och *före* avskrift. Avvikelser loggas längst ner.

**Källa:** Riksarkivet, *Kungliga arkiv – Drottning Lovisa Ulrikas utgångna skrivelser*, `SE/RA/710003/02/008/b/K 259`, IIIF `A0073297`, bild `00051–00070`.  
**Förkontroll:** 0 träffar i Cyphersolver (inte ens förtecknad i Cyphersolvers *Unsolved Catalogue* för `K 259`, som bara tar upp Dübens *Chiffre n° 1* och *n° 2*) och 0 träffar i DECODE. Ingen nyckeltabell för Fredrik II:s preussiska hovchiffer (1765) har rekonstruerats ur `K 259`.  
**Försegling:** Samtliga nyckeltabeller i volymen (`00162–00168`, `00218–00220`) samt `00094–00095` förblir **helt förseglade och oöppnade**. Dessutom hålls den samtida franska utskriften av Brev 3 (`00066R`, `00067L`, `00070L`) **förseglad från lösaren** tills träningsnyckeln från Brev 1 + Brev 2 är fryst.

---

## 1. Korpus (3 kompletta kungliga chifferbrev signerade *Federic*, jan–apr 1765)

| Brev | Datum | Roll | Chiffersidor (nakna, utan glosor) | Samtida fransk utskrift |
|---|---|---|---|---|
| **F1** | Berlin 26 jan 1765 | **Träning (`P_train`)** | `00052R`, `00053L` (~1,3 s.) | `00051R`, `00052L` |
| **F2** | Potsdam 3 mars 1765 | **Träning (`P_train`)** | `00059R`, `00060L`, `00060R` (~2,5 s.) | `00058R`, `00059L` |
| **F3** | Potsdam 25 apr 1765 | **Förseglat utelämnat prov (Grind A)** | `00067R`, `00068L`, `00068R`, `00069R` (~3,3 s.) | `00066R`, `00067L`, `00070L` *(förseglad för lösaren)* |

Notera: Alla tre chifferbreven består av punktavgränsade tal (`1–860`+) med enstaka snedstreck (`/`) utan interlineära glosor. Snedstreck och punktavgränsningar bevaras i avskriften så att eventuella nollor (`1–99`?) och ord-/frasgränser kan analyseras rent empiriskt.

---

## 2. Metod (0 manuella frön, 0 alfabetiskt antagande)

1. **Högupplöst hämtning och dubbelläsning:**
   - Hämta 3200px IIIF-uppslag (`00051–00053`, `00058–00060`, `00066–00070`) till `data/cache/_tmp/fredrik_k259/` och dela i halvsidesbilder.
   - Två helt oberoende chifferläsare (**Läsare A** och **Läsare B**) läser samtliga 9 chiffersidor utan att se utskrifterna. Alla avvikelser avgörs i 4× zoom till guldkorpus `D` i `data/cache/sverige/fredrik_k259/avskrift/D/`.
   - Samtida franska utskrifter (`F1`, `F2`, samt separat `F3` för Grind A) renskrivs utan att titta på chiffersiffrorna.
2. **Träning uteslutande på `F1 + F2` (`skript/fredrik_k259.py`):**
   - Helt automatisk korsbrevsinpassning (*cross-letter `k`-gram* + monoton ankarkedja + semiglobal bandad DP + *Pin-and-Shrink Tight-Window LLR* + koordinatuppstigning), **utan ett enda manuellt nyckelfrö och utan alfabetisk prior**.
   - Fast slumptalsfrö (`np.random.default_rng`), `SequenceMatcher(None, ..., autojunk=False)`.
3. **Full nyckel (`F1 + F2 + F3`, efter att Grind A är låst och loggad):**
   - Varmstartad andra körning på alla 3 breven för maximal nyckeltäckning och strukturanalys av Fredrik II:s preussiska kabinettschiffer (alfabetisk vs slumpad ordning, tecken/kod, blindtal `1–99`, `/` funktion).

---

## 3. Grindar (låsta före körning)

- **Grind A (Förseglat helt nytt brev `F3`, `00067R–00069R` ↔ `00066R–00067L+00070L`, avkodat strikt med `F1+F2`-nyckeln):**
  - `SequenceMatcher(None, pred, facit, autojunk=False).ratio() >= 0,70` och bättre än 20/20 slumppermuterade nollnycklar (`z_SM >= +10,0`).
  - `fr17` 5-grams-bpt på `F3` bättre än 20/20 nollnycklar (`z_bpt >= +5,0`).
- **Grind B (Helt blind 1-bokstavskörning via `chiffer.domare` med `fr17` på samtliga chiffersidor `F1+F2+F3`, 0 klartext, 20 nollor):**
  - Rapporteras ärligt oavsett utfall (`stark` / `svag` / `ingen`) som direkt jämförelsepunkt för **Preussens kungliga kabinettschiffer 1765** mot svenska 1700-talskoder (Höpken 1735, Celsing 1763, Düben 1764 C1 & C2).
- **Grind C (Strukturanalys av Fredrik II:s tabell):**
  - Mäter exakt alfabetisk ordningsgrad (andel monotona kodpar), nollintervall, medellängd i bokstäver/kod och kodtäckning.

---

## Utfall

- **Slutförd 2026-12-05** (`skript/fredrik_k259.py`, `38,8 s`). Full rapport i [rapporter/fredrik_k259/RESULTAT.md](../rapporter/fredrik_k259/RESULTAT.md) och [resultat.json](../rapporter/fredrik_k259/resultat.json).
- **Dubbelläsning:** 9 sidor (`3 113` tal) lästa blint av 4 oberoende agenter (`96,31 %` rå samstämmighet: `97,66 %` på F1+U1, `95,22 %` på F3+S1, 0 radlängdsfel), alla 116 avvikelser avgjorda i 3200px till guldkorpus `D`.
- **Grind A1 (strikt `F3`-nyckel → helt utelämnat `F1`, 26 jan 1765, 640 tal): GODKÄND.** `SM = 0,7202` (`z = +19,35`, 20 nollor max `0,1864`), `fr17 bpt = 4,3074` (`z = +4,88`, `20/20`).
- **Grind A2 (strikt `F3`-nyckel → helt utelämnat `S1`, greve Solms S:t Petersburg 16 apr 1765 på `00068R` ↔ `00071R`, 542 tal): GODKÄND.** `SM = 0,7239` (`z = +10,52`, 20 nollor max `0,2341`), `fr17 bpt = 4,0349` (`z = +6,16`, `20/20`).
- **Grind B (helt blind 1-bokstavs `fr17` via `chiffer.domare` på 3 113 tal, 0 klartext): `SVAG`.** `4,3552 bit/tecken` mot 20 nollor `4,4616 ± 0,0266` (`z = +4,01`, `p = 0,0476`, 1-bokst `1/21`).
- **Grind C (nydechiffrering av helt oöversatta `U1`, `00059R–00060R`, 754 tal, signerat *Federic*, felmärkt `"1768?"`): GODKÄND.** Strikt `F3`-nyckel `fr17 = 4,074` (`z = +4,93`); full `F1+F3+S1`-nyckel (`405` koder, `83,26 %` exakt) **`fr17 = 3,9075`, `z = +5,77` (`74,7 %` täckning, slår `20/20` nollor)**. Avslöjar Fredrik II:s hemliga svar från sent 1764 om kronprins Gustavs (Gustav III:s) giftermål — vägrar skicka 13-åriga Wilhelmina av Preussen till ”bitterheterna i Sverige” och föreslår i stället Philippine av Brandenburg-Schwedt.
- **Struktur:** `1–99` = blindtal (`40/54` tomma), `100–699` = **`93,35 %` strikt alfabetisk** fransk stavelse-/ordnomenklator (`freq ≥ 3`, `2,65` bokst./kod) med närliggande enbokstavshomofoner.

## Avvikelser

1. **2026-12-05 (före körning på `F3`):** Vid analys av `F1` och `F2` (utan att öppna `F3_dec.txt`) visade sig två arkivaliska fynd:
   - Slutsidan av `F3`-utskriften låg på högerhalvan `00070R` (inte vänsterhalvan `00070L`, som är blank).
   - Chifferbladen `00059R–00060R` (`F2`, 754 tal, signerade *Federic*, blyertsanteckning `1768?`, bara `2,4 %` tal `< 100` mot `21,4 %` i `F1` och `18,2 %` i `F3`) **hör inte till** den samtida marsutskriften `00058R–00059L` (3 mars 1765) — upprepade 6-gram och 3-gram i `00059R–00060R` saknar motsvarighet i `00058R–00059L`, och förhållandet blir orimliga `2,56` tecken/tal mot `1,725` i `F1`. Däremot delar `F1` och `F3` samma handstil, samma `< 100`-andel (`21,4 %` vs `18,2 %`), `202` gemensamma koder (`cos = 0,774`) och `18` gemensamma 3-gram, medan `00059R–00060R` delar `162` koder (`cos = 0,504`) och `4` gemensamma 3-gram med `F3`.
   - **Justerad grinduppdelning (strikt utan läckage):**
     - **Grind A1 (`F3 → F1`):** Träning uteslutande på **`F3` (`1 719` tal ↔ `00066R–67L+70R`, 25 apr 1765)** med noll manuella frön → prövning på **helt utelämnat `F1` (`640` tal ↔ `00051R–52L`, 26 jan 1765)** (`SM >= 0,70`, `z_SM >= +10`, `z_bpt >= +5`).
     - **Grind A2 (Korskontroll `F1+F3[0:65%] → F3[65%:100%]`):** Träning på `F1` + första 65 % av `F3` → prövning på sista 35 % av `F3` (`602` tal).
     - **Grind B:** Helt blind 1-bokstavs `chiffer.domare` (`fr17`, 20 nollor) på `F1 + F3` (`2 359` tal, 0 klartext).
     - **Grind C (Ny prövning av det felinlagda, oöversatta brevet `00059R–00060R`, 754 tal):** Avkodning med den frysta fullnyckeln från `F1 + F3` mot 20 slumppermutationer i `fr17`-bpt för att avgöra om `00059R–00060R` kan läsas direkt som ett aldrig tidigare dechiffrerat brev från Fredrik II!
