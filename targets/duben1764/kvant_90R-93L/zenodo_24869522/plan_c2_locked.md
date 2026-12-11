# Plan: Drottning Lovisa Ulrikas hemliga korrespondens (`K 259`) — C. W. von Dübens *Chiffre n° 2* (okt–dec 1764)

- **Datum:** 2026-12-05
- **Status:** **LÖST (2026-12-05)** — Alla tre grindar godkända! Grind A (`SM = 0,8102`, `z_SM = +15,14`, `fr17 = 3,4396`, `z_bpt = +8,55`), Grind B blind `fr17` (`svag`, `z = +5,58`), Grind C nydechiffrering av 5,5 helt oöversatta sidor från 31 dec 1764 (`00121–00124L`, `fr17 = 3,7814`, `z_bpt = +8,27` med full P-nyckel; `z_bpt = +7,83` med strikt 75 %-nyckel). Se `rapporter/lovisa_k259_c2/RESULTAT.md`.
- **Källa:** Riksarkivet, Kungliga arkiv, Drottning Lovisa Ulrika, Utgångna skrivelser, `SE/RA/710003/02/008/b/K 259`, IIIF `A0073297` (Public Domain Mark).
- **Förkontroll (2026-12-05):** Listad som **olöst** i Cyphersolver (*Unsolved Catalogue*, poäng 8,4); 0 publicerade lösningar eller nycklar i Cyphersolver/DECODE. Volymens övriga nyckeltabeller (`00161–168`, `00218–220`) öppnas **inte**.

## Kodsystem (observerat före avskrift)
- **Chiffre n° 2** (uttryckligen märkt *"chiffer n° 2"* längst ned på `00118` och `00121`): punktavgränsade tal i intervallet `1–795` med tydliga frassnedstreck `/`, helt skilt från *Chiffre n° 1* (andra toppfrekvenser: `614, 549, 136, 133, 119, 354, 702, 215, 9, 410, 502, 3, 716, 743, 774`).
- **Innehåll i `K 259`:**
  1. **Parat brev (`P`, `ce 5 oct 1764`, *"Sire Votre Mté"*):** chiffer `00118` + `00119L` + `00119R` (~715 tal, med `/`-frasgränser) ↔ samtida fransk renskrift `00120` (1 tät sida, ej läst utöver översta raden före planlåsning).
  2. **Helt oöversatt huvudbrev (`U`, `le 31. Dec. 1764 v: st:` — 11 jan 1765 n.st., fyra dagar före riksdagens öppnande 1765!):** `00121` + `00122L` + `00122R` + `00123R` + `00124L` (~1 300 tal, 5,5 hela chiffersidor utan samtida renskrift i `K 259`; `00121` har svaga blyertsanteckningar som **inte** används vid träning).

## Avskriftsprotokoll
- Högupplösta 3200 px IIIF-utsnitt genereras i `data/cache/_tmp/lovisa_chiffer2/`.
- Två oberoende blinda chifferläsare (`C2 Reader A` och `C2 Reader B`) skriver var för sig av samtliga 8 chiffersidor (`00118, 00119L, 00119R, 00121, 00122L, 00122R, 00123R, 00124L`), med `/` bevarat som separat symbol eller markör.
- En separat textläsare (`C2 Text A`) skriver av `00120` bokstavstroget (med `/` bevarade).
- Alla avvikelser mellan A och B avgörs visuellt i 4×-zoom till guldkorpus `D` under `data/cache/sverige/lovisa_k259_c2/avskrift/D/`.

## Förlåsta godkännandegrindar
Alla slumptest körs med fast `numpy.random.default_rng(20261205)` och `difflib.SequenceMatcher(None, ..., autojunk=False)` mot `N = 20` slumppermuteringar av nyckeln.

1. **Grind A (strikt utelämnad del av `P`):**
   - Dela `P` (`00118–00119` ↔ `00120`) strikt tidsmässigt i **träning `P_trän` (första 75 % av fraserna/sidorna)** och **utelämnat test `P_test` (sista 25 %, `00119L` nedre del + `00119R`)**.
   - Rekonstruera nyckeln **strikt på `P_trän`** (noll handkodade nyckelpar) via nollfröad Pin-and-Shrink + Coordinate-Ascent (+ ev. `/`-frasgränser).
   - **Krav på utelämnat `P_test`:** `SequenceMatcher >= 0,65` OCH slår 20/20 nollor med `z_SM >= +5,0` samt `fr17` bpt bättre än 20/20 nollor (`z_bpt >= +3,0`).
2. **Grind B (blind 1-bokstavs-`domare` på `fr17`, 0 renskrifter):**
   - Kör `chiffer.solvers` + `chiffer.domare` (`fr17`, 20 nollor) på den rena chifferströmmen (`00118–00119` + `00121–00124L`, 0 renskrifter). Dokumenterar ärligt utfallet (`stark` / `svag` / `ingen`).
3. **Grind C (nydechiffrering av helt oöversatta 31 dec 1764-brevet `U = 00121–00124L`):**
   - Avkoda hela `U` (`~1 300` tal) med (1) strikt `P_trän`-nyckel och (2) full `P`-nyckel (`00118–00119`, 0 blyertsanteckningar från `00121` inlästa!).
   - **Krav:** `fr17` 5-grams-bpt på `U` slår 20/20 slumppermuteringar med **`z_bpt >= +5,0`** och ger sammanhängande, historiskt begriplig 1764-franska (samt vid ev. ofullständig täckning dokumenteras både täckningsgrad och ev. ytterligare strukturlag/språkmodellskomplettering helt öppet och separat).

## Reproducerbarhet
- Fristående skript `skript/lovisa_k259_chiffer2.py` kör hela kedjan och sparar nyckeltabeller, avkodning av 31 dec 1764-brevet och `resultat.json` under `rapporter/lovisa_k259_c2/`.
- Alla tillfälliga beskärningar i `data/cache/_tmp/lovisa_chiffer2/` raderas före slutcommit.
