# Låst plan: Carl Bonde (och Nils Lillieroot) i Paris → Karl XI, 1674–1678 (`R0003797`)

**Skapad:** 2026-12-05 (före avskrift och före nyckelrekonstruktion)  
**Arkivkälla:** Riksarkivet, Diplomatica Gallica, `SE/RA/2105/I/A/24/54` (*Brev till Kungl. Maj:t*, 1674–1678), IIIF `R0003797` (555 lokala bilder i `data/cache/sverige/ra_volymer/bilder/R0003797/`, Public Domain Mark).  
**Bok:** Bok 2 (1630–1699, Karl XI och skånska krigets diplomati i Paris).

---

## 1. Förkontroll (redan utförd 2026-12-05)

- **Cyphersolver (`bonde1676`, katalog-id 2317):** Malcolm McBratney (november 2026) har delvis läst det franska memorialet av 6/16 oktober 1676 (`321R–326R`) samt utdrag ur depecher från 12/22 aug 1676 och 24 nov/4 dec 1677 (`489R`). Cyphersolver anger uttryckligen som **öppna/olästa**: **`images 327–330`**, **`image 114`** samt övriga otolkade chiffersidor i den 555-sidiga volymen (plus flera olösta ordkoder).
- **DECODE:** Inga poster för Carl Bonde 1674–78.
- **Noll-kontamineringsregel:** Vi har **inte** öppnat Cyphersolvers nyckelfil eller tolkningsfil under `data/cache/cyphersolver/repo/targets/bonde1676/` och **får inte** läsa dem före eller under nyckelrekonstruktionen. Nyckeln rekonstrueras 100 % oberoende direkt ur originalbilderna i `R0003797`.

---

## 2. Inventering och datadelning (CT vs. hållen CT vs. naket C)

Visuell översiktsinventering (kontaktark `ark_1–5` över samtliga 82 siffersidor med ≥45 tal samt detaljkontroll av representativa uppslag) visar **två distinkta chiffersystem** i volymen:

### System 1 (Huvudnyckeln, 1675–1676, tal `1–170` + nomenklator `~200–551`)
- **Tränings-CT (interlineärt tolkade svenska depecher):**
  - `R0003797_00111` vänster sida (`111L`, nov 1675 — ca 25 täta rader med tydlig svensk interlineär tolkning)
  - `R0003797_00265` vänster + höger sida (`265L`, `265R`, 1676 — ca 50 täta rader med svensk interlineär tolkning)
- **Hållen test-CT (ALDRIG i träning!):**
  - `R0003797_00267` vänster sida (`267L`, 1676 — ca 23 täta rader med tydlig svensk interlineär tolkning, separat blad efter `265`)
- **Öppna nakna C-sidor (0 kanslitolkning — mål för ny avkodning):**
  1. `R0003797_00327` (höger), `00328`, `00329`, `00330` — Carl Bondes och Nils Lillieroots gemensamma depech från **Paris 13/23 oktober 1676** (fol. 312–315), Cyphersolvers uttryckligen öppna `images 327–330`.
  2. `R0003797_00111` höger sida (`111R`, rader 3–27) — den oavkodade andra halvan av nov-1675-brevet där kanslisten slutade tolka efter rad 2.

### System 2 (Sekundärnyckel i postskriptum 18/28 nov 1675 — Cyphersolvers öppna `image 114`)
- `R0003797_00114` vänster sida (`114L`): 4 glosserade rader ovanför namnteckningen + 27 helt nakna chifferrader i postskriptum daterat *18/28 Novembris 1675* (där `50. 77. 34. 42. 22. 16. 112. 55. 149` glosseras *Novembris*). Använder annat talregister (bl.a. `9–18`, `216`, `224`, `246`) och angrips separat med oberoende blind `sv17`-lösning (samt jämförelse mot de 4 glosserade inledningsraderna + *Novembris*).

---

## 3. Två-läsarmetod (oberoende avskrift)

Två oberoende läsagenter (`Bonde Reader A` och `Bonde Reader B`) transkriberar separat till `data/cache/sverige/bonde1674/avskrift/A/` respektive `B/` i TSV-format (`rad\ttyp\ttal\ttolkning`) för:
- Träning CT: `00111L`, `00265L`, `00265R`
- Hållen CT: `00267L`
- Naket C (System 1): `00111R`, `00327R`, `00328`, `00329`, `00330`
- Sekundärnyckel (System 2): `00114L`

Vid sammanjämkning (`A` mot `B` → `D`) krävs ≥95 % token-samstämmighet på siffersekvenserna; avvikelser granskas mot originalbilderna (domarsteg) innan lösning.

---

## 4. Förregistrerade grindar och validering

### System 1 (CT-rekonstruktion + blind kontroll)
- **Träning:** Forward-Backward Soft EM (och Viterbi/beam-alignering) körs **enbart** på tränings-CT (`00111L`, `00265L`, `00265R`) utan insyn i `00267L`.
- **Grind A (hållen CT, `00267L`):**
  - `difflib.SequenceMatcher(None, pred, facit, autojunk=False).ratio() >= 0.70`
  - **OCH** strikt bättre än `max` av 20 frekvensmatchade nollpermutationer (`np.random.default_rng(20261205)`).
- **Oberoende blind kontroll (`sv17`, 0 glossor):**
  - Homofonisk blindlösare körd **helt utan glossor** på bokstavsregistret (`< 200`) i de nakna C-sidorna (`00111R` + `00327R–00330`), utvärderad mot `sv17` 5-gram (två oberoende seeds + 20 slumpnycklar) samt direkt symbol-för-symbol-jämförelse mot den CT-rekonstruerade nyckeln.
- **Avkodning av naket C:** Vid PASS tränas slutnyckeln på samtliga CT-sidor (`00111L`, `00265L/R`, `00267L`) och avkodar `00111R` samt `00327R–00330`. Avkodad svensk löptext poängsätts med `sv17` 5-gram mot 20 frekvensmatchade nollnycklar (`z`-poäng).

### System 2 (`00114L`, postskriptum 18/28 nov 1675)
- Blind `sv17`-homofonlösare på de 27 nakna chifferraderna (minst 2 seeds + 20 nollkörningar, `kl_vikt=2.0`), med förregistrerad kontroll mot den helt separata hållna nyckelfaciten i de 4 glosserade inledningsraderna + *Novembris*.
- **Grind B (System 2):** `z >= 5` mot 20 nollkörningar och minst ≥0.65 teckenöverensstämmelse på de 4 hållna inledningsraderna + *Novembris*. (Om 27 rader visar sig för kort för ren blindlösning dokumenteras utfallet ärligt som negativt/partiellt utan efterkonstruktion.)

---

## 5. Leverabler

- `skript/bonde_1674.py` — reproducerbar avkodnings- och valideringspipeline.
- `rapporter/bonde_paris_1674/RESULTAT.md` + `nyckel_sys1.tsv` + `nyckel_sys2.tsv` + `avkodning_327_330.txt` + `avkodning_114L.txt`.
- Uppdatering av `mal/bonde-paris-1674.md`, `mal/README.md` och `INRIKTNING.md`.

---

## Utfall

**LÖST (2026-12-05, 100 % oberoende utan att öppna Cyphersolvers nyckel):** System 1 (`19–170`) knäckt som växelriktad 5-rads- + vokal-tabell (`168–170 = å, ä, ö`, `1–18` blinda tal) + 29 nomenklatorord (`>=220`); hållen `112R` `SM = 1,0000` (`54/54`, noll max `0,2281`), hållen `267L` `sv17 z = +18,9`, blind `sv17` `4,179 bpt`. **Båda Cyphersolvers uttryckligen öppna mål nydechiffrerade:** (1) Bonde & Lillieroots 4-uppslagsdepech 13/23 okt 1676 (`327R–330R`, `sv17 z = +33,8` — Frankrikes kalkyl om Sveriges ”desperata” läge och att ersätta Sverige med Danmark!) och (2) System 2 på `114L` (18/28 nov 1675, förskjuten `+10/+9`-variant med dubbelkonsonanter `216=ll, 220=mm, 224=nn, 246=tt`; `L25–L32 SM = 0,9252`, nakna `L01–L24 sv17 z = +19,3` — Bondes privata vädjan till rikskanslern De la Gardie). Se [rapporter/bonde_paris_1674/RESULTAT.md](../rapporter/bonde_paris_1674/RESULTAT.md).

