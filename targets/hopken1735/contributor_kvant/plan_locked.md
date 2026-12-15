# Låst plan: Höpken & Carleson i Konstantinopel 1735–1737 – Första koden (`SE/RA/2119/2119.1/I/9/20`, `R0003581`)

**Datum:** 2026-12-05  
**Status:** LÖST & AVSLUTAD (2026-12-05) – Grind A PASS (`00186` `SM=0,7509`, `z=+14,0`, `sv17=3,595 bpt`), Grind B blind `sv17` `svag` (`z=+5,06`, slår 20/20 nollor), Grind C PASS (`00110–00112L` bar C `sv17=3,559 bpt`, `z=+8,4`, `99,2 %` täckning)  
**Bok:** Bok 3 (*Gåspennans skymning*, 1721–1815) + *Chiffermakarna*

---

## 1. Arkivkälla och originalitetskontroll

- **Volym:** Riksarkivet, *Diplomatica Turcica*, `SE/RA/2119/2119.1/I/9/20` (`R0003581`, 398 sidor, Public Domain Mark, lokalt i `data/cache/sverige/ra_volymer/bilder/R0003581/`).
- **Författare:** Chargés d'affaires Carl Fredrik von Höpken och Edvard Carleson i Konstantinopel till Kungl. Maj:t (1734–1738).
- **Originalitetskontroll:** Cyphersolvers `hopken1740` (WAINUT) avser den **andra koden (1740–1742)** i volymen `R0003582` (`I/9/21`). Denna tidigare volym **`R0003581` (1734–1738, första koden)** har **0 träffar i Cyphersolver**. Inga nyckel- eller lösningsfiler i Cyphersolver har öppnats.
- **Chiffersystem:** 4-siffriga, mellanslags-/punktseparerade tal (`1000–1999`, ca 1,5–2,0 bokstäver per kod) varvade med löpande svensk klartext. Depeschen den **17 november 1735 (`00110–00112L`)** innehåller långa, **helt oglosade chifferpartier** (bar C) som aldrig tolkats mellan raderna i Stockholm.

---

## 2. Låst uppdelning av korpus (FÖRE avskrift)

1. **Träningsmängd (enda sidor som får användas för att rekonstruera nyckeltabellen):**
   - `R0003581_00166` (`L` och `R`, 11 mars 1736, CT)
   - `R0003581_00194` (`L` och `R`, 17 maj 1736, CT)
   - `R0003581_00282` (`L` och `R`, 23 mars / 3 april 1737, CT)
2. **Utelämnad svensk CT-testmängd (ALDRIG använd vid träning eller handjustering):**
   - `R0003581_00186` (`L` och `R`, våren 1736, CT)
3. **Odekrypterat mål (bar C + spridda glosade kontrollrader, 17 november 1735):**
   - `R0003581_00110` (`L` och `R`)
   - `R0003581_00111` (`L` och `R`)
   - `R0003581_00112L` (de inledande chifferraderna högst upp på sidan)
   - De spridda glosade partierna på `00110–00111` utgör en extra utelämnad kontroll; de långa **helt oglosade C-partierna** avkodas och statistiskt valideras med `sv17` mot 20 frekvensbevarande nollpermutationer.

---

## 3. Avskriftsprotokoll

- Två oberoende läsarsubagenter (**Hopken Reader A** och **Hopken Reader B**) transkriberar samtliga 6 uppslag (`00166`, `00194`, `00282`, `00186`, `00110`, `00111` + toppen av `00112L`) oberoende av varandra till:
  - `data/cache/sverige/hopken1735/avskrift/A/<sida>.tsv`
  - `data/cache/sverige/hopken1735/avskrift/B/<sida>.tsv`
- Format: tab-separerat `sida\trad\ttyp\tkoder\ttolkning` där:
  - `typ`: `CT` (chiffersegment med interlineär glosa), `C` (rent obeglossat chiffersegment), `T` (ren klartext i brevet).
  - `koder`: mellanslagsseparerade 4-siffriga chiffertal (t.ex. `1403 1062 1630`).
  - `tolkning`: exakt interlineär glosa (för `CT`) eller klartext (för `T`), tom för ren `C`.
- Tillfälliga beskärningar enbart i `data/cache/_tmp/hopken_A/` resp. `hopken_B/` (aldrig på `/`), raderas efter avslutad läsning.
- Sammanjämkning `A` mot `B` ger guldkorpus `D` (`data/cache/sverige/hopken1735/avskrift/D/`). Rå kodöverensstämmelse rapporteras och varje avvikelse avgörs i högupplöst bildkontroll.

---

## 4. Förhandsregistrerade acceptansgrindar

Alla slumpkontroller använder `numpy.random.default_rng(20261205)` och `difflib.SequenceMatcher(None, pred, truth, autojunk=False).ratio()`.

- **Grind A (Utelämnad svensk CT: `00186`):**
  - Nyckel tränad enbart på `00166 + 00194 + 00282` ska uppnå `SequenceMatcher >= 0.70` mot den normaliserade kansliglosan på `00186` OCH slå samtliga 20 frekvensbevarande nollpermutationer (`noll_max`), samt slå 20 nollor i `sv17` `bpt`.
- **Grind B (Blind `sv17`-kontroll, 0 glosor, via `chiffer.domare`):**
  - Kör `chiffer.solvers.los("homofon", ...)` + `chiffer.domare` på 4-siffersströmmen (0 glosor) mot 20 nollpermutationer för att fastställa hur långt ren 1-bokstavs blind kryptoanalys når på 1735 års kod (jämförs direkt mot Celsing 1763 i *Chiffermakarna*).
- **Grind C (Odekrypterade bar-C-partier på `00110–00112L`, 17 nov 1735):**
  - Den låsta nyckeln (eventuellt utökad med `00186` först *efter* att Grind A är avgjord och rapporterad, tydligt åtskilt) avkodar de helt oglosade C-partierna på `00110–00112L` till läsbar 1700-talssvenska som slår 20 frekvensbevarande nollpermutationer i `sv17` med `z >= 5.0`.

---

## 5. Leverabler

- `skript/hopken_1735.py`
- `rapporter/hopken_1735/RESULTAT.md` + `nyckel.tsv` + `avkodning_1735_nov17.txt` + `resultat.json`
- Uppdatering av denna plan, `mal/hopken-carleson-1734.md`, `mal/README.md` och `bok/chifferboken/IDE.md`
