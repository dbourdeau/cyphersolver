# Plan: Drottning Lovisa Ulrikas hemliga korrespondens (K 259) — C. W. von Dübens *Chiffre n° 1* (S:t Petersburg 1764)

- **Datum:** 2026-12-05
- **Status:** **LÖST (2026-12-05)** — Grind A1 (`SM = 0,8833`, `z_SM = +21,58`, `z_bpt = +12,32` mot förseglat facit `00116–00117`), Grind A2 (`SM = 0,8616`, `z_SM = +15,80`), Grind B blind `fr17` (`svag`, `z = +2,16`). Se `rapporter/lovisa_ulrika_k259/RESULTAT.md`.
- **Källa:** Riksarkivet, Kungliga arkiv, Svenska drottningars arkivaliesamlingar, Drottning Lovisa Ulrika, Utgångna skrivelser, `SE/RA/710003/02/008/b/K 259`, IIIF `A0073297` (Public Domain Mark).
- **Korrespondens:** Sveriges minister i S:t Petersburg **Carl Wilhelm von Düben** i hemlig chifferkorrespondens med greve **Nils Philip Gyldenstolpe** och **drottning Lovisa Ulrika** våren–sommaren 1764 (inför riksdagen 1765–66, under Katarina II:s och Fredrik II:s hemliga närmande mot hattpartiet).
- **Förkontroll (2026-12-05):**
  - Listad som **olöst** i Cyphersolver (*Unsolved Catalogue*, poäng 8,4); 0 publicerade lösningar eller nycklar i Cyphersolver/DECODE.
  - Nyckeltabeller på andra håll i volymen (`00161–00168`: `1–2900` Düben–Borcke; `00218`: `751–999+`; `00219`: Lovisa Ulrika–Kronprinsen 1771; `00220`: `###`) öppnas **inte** och har andra kodrum än `Chiffre n° 1` (`1–731`).

## Kodsystem (observerat före avskrift)
- **Chiffre n° 1:** Punktavgränsade 1–3-siffriga tal i intervallet `1–731` (med enstaka frassnedstreck `/`) på franska. Typiska högfrekventa koder över hela korrespondensen: `578, 552, 499, 218, 170, 540, 107, 448, 579, 610, 608, 7, 257, 401`.
- Volymen innehåller även ett separat system `Chiffre n° 2` (`00118–00124L`, `1–792`) samt Lovisa Ulrika ↔ Fredrik II (`00059–00060`); dessa lämnas utanför denna plan för separat behandling.

## Strikt datauppdelning och försegling
1. **Träningskorpus (`T`) — ENDAST för nyckelrekonstruktion (noll handkodade nyckelpar):**
   - **Brev T1 (`mars–maj 1764`):** chiffer `00096` + `00097L` ↔ samtida fransk renskrift `00097R` + `00098L–00099L` (exakt sidgräns fastställs mekaniskt vid avskrift).
   - **Brev T2 (`ce 6 de Mars 1764`):** chiffer `00101R` + `00102L` ↔ samtida fransk renskrift `00102R` + `00103L–R`.
   - **Brev T3 (`ce 15/4 de May 1764`):** chiffer `00105R` + `00106L` ↔ samtida fransk renskrift `00106R` + `00107L` (*"Till chifferbrevet av den 15/4 maj 1764"*).
   - **Brev T4 (`N° 4, St Petersbourg ce 15 Juin 1764`):** chiffer `00108R` + `00109L` ↔ samtida fransk renskrift `00109R` + `00110L` (*"Till chifferbrevet av den 15 juni 1764"*).
2. **Förseglat utelämnat testbrev (`H`, Grind A):**
   - **Brev H (`00114R + 00115` ↔ `00116 + 00117`):** `00116` och `00117` hålls **förseglade** (ej lästa) tills träningsnyckeln från `T` är helt fryst. Chiffersidorna `00114R–00115` avskrivs blint av två oberoende läsare.
   - `00094–00095` hålls också helt förseglat.
3. **Helt oöversatta originalbrev (`U`, Grind C — noll samtida dechiffrering i arkivet):**
   - **Brev U1 (`00107R + 00108L`):** chifferbrev maj/juni 1764 följt av Dübens egen klartextvädjan *"garder cette lettre entre vos mains... sans cela je n'oserai continuer"*.
   - **Brev U2 (`00112L + 00112R`, `St Petersbourg ce 29 Juin 1764`):** två hela sidor chiffer utan någon samtida översättning i `K 259`.

## Avskriftsprotokoll
- Två oberoende läsare (`Lovisa Reader A` och `Lovisa Reader B`) skriver var för sig av chiffertalen (rad för rad, med `/` markerade men rensade i talströmmen) och de franska renskrifterna i `T`.
- Alla avvikelser mellan A och B avgörs visuellt i 4×-zoom till guldkorpus `D` under `data/cache/sverige/lovisa_ulrika_k259/avskrift/D/`.
- Efter att träningsnyckeln är fryst bryts förseglingen på `00116–00117` enbart för avskrift av facit till Grind A.

## Förlåsta godkännandegrindar
Alla slumptest körs med fast `numpy.random.default_rng(20261205)` och `difflib.SequenceMatcher(None, ..., autojunk=False)`.

1. **Grind A (utelämnat brev `H = 00114R–00115` mot förseglat facit `00116–00117`):**
   - Med nyckel inlärd **strikt** på `T` (utan att någonsin se `H` eller `00116–00117`):
   - `SequenceMatcher >= 0,70` på normaliserad fransk klartext (`a–z`, accentvikta till ASCII).
   - `z_SM >= +5,0` och `fr17` 5-grams-bpt bättre än 20/20 slumppermuteringar av nyckeln (`z_bpt >= +3,0`).
2. **Grind B (blind 1-bokstavs-`domare` på `fr17`, 0 renskrifter):**
   - Kör `chiffer.domare.utvardera` (`fr17`, 20 nollor) på ren chiffertext från `Chiffre n° 1` (utan renskrifter). Dokumenterar ärligt om 1764 års franska 730-kodsnomenklator ger `stark`, `svag` eller `ingen` för en blind 1-bokstavslösare (jämförelse med Celsing 1763 och Höpken 1735).
3. **Grind C (nydechiffrering av oöversatta `U1 = 00107R–00108L` och `U2 = 00112L–00112R`):**
   - Både strikt träningsnyckel (`T`) och fullständig nyckel (`T+H`, först efter att Grind A är låst och rapporterad) körs på `U1` och `U2`.
   - **Krav:** `fr17` 5-grams-bpt slår 20/20 slumppermuteringar med **`z_bpt >= +5,0`** på `U1+U2` (samt separat på `U2`), med sammanhängande och historiskt begriplig 1760-talsfranska.

## Reproducerbarhet
- Ett fristående skript `skript/lovisa_ulrika_k259.py` kör hela kedjan (inlärning på `T`, Grind A, Grind B, Grind C, export av nyckeltabeller + avkodade brev + `resultat.json`).
- Alla tillfälliga beskärningar läggs i `data/cache/_tmp/lovisa_ulrika/` och raderas innan slutcommit.
