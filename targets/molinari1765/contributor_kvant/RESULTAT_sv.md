# Resultatrapport: Tunisien 1765–1770 – Konsul J. A. Molinaris franska konsulatchiffer (`Diplomatica Tunisica`, `R0003585`)

**Datum:** 2026-12-07  
**Låst plan:** [2026-12-07-tunis-1765-1770.md](file:///Volumes/2TB/Antigrvity/Chifferverkstad/planer/2026-12-07-tunis-1765-1770.md) (committad i `8e0b28b` före avskrift och analys)  
**Arkiv & signum:** Riksarkivet, `Diplomatica Tunisica` (under `Diplomatica Turcica`), `SE/RA/2112/I` (`R0003585`, 1764–1778, Public Domain Mark)  
**Förkontroll:** 0 träffar i DECODE och 0 träffar i Cyphersolver (`tunis`, `molinari`, `R0003585`, `SE/RA/2112`)  
**Reproducerbart skript:** `skript/tunis_1765.py`  
**Rekonstruerad nyckel (289 koder, 0 manuella frön):** `rapporter/tunis_1765/nyckel_tunis_1765.tsv`  
**Maskinläsbar utdata:** `rapporter/tunis_1765/resultat.json`

---

## 1. Sammanfattning

Konsul **J. A. Molinaris** helt okatalogiserade, osegmenterade franska chifferkorrespondens från Tunis 1765–1770 (`R0003585`) har nu kartlagts, rekonstruerats med **noll manuella frön** av projektets egen motor (`chiffer.nomenklator.hitta_ankare_automatiskt` + `dela_med_ankare` + `trana_stavelse_em`) och prövats mot samtliga förhandsregistrerade grindar.

Tre huvudresultat framkom:

1. **Kryptoarkitekturen bevisad (Grind 0 + dubblettkorskontroll):** Molinaris nyckel är en osegmenterad, prefixfri **3-siffrig fransk stavelse-, bokstavs- och helordsnomenklator** där alla egentliga koder ligger inom **`[1–6][1–9][1–7]`** (aldrig `0` på någon position; samt blockmarkören `698` och punktmarkören `255`), kombinerad med **ensiffriga blindtecken `0` och `9`** som gör sifferströmmen självsynkroniserande utan mellanrum. Korskontrollen mellan originalet `00364_R` och kanslidubbletten `00366_R` (7 juli 1770) bevisar blindtecknens funktion bortom allt tvivel: skrivaren kastade om `09` ↔ `90` mellan exemplaren och utelämnade fria `0`:or och `9`:or på flera ställen utan att ändra ett enda kodord.
2. **Rekordresultat på 100 % blint hållprov (Grind A, 0 manuella frön):** På de helt orörda sidorna `R0003585_00172_L + 00172_R` (`360` koder, `99,2 %` täckning) nådde den frysta träningsnyckeln:
   - **`SM = 0,9441`** (`94,41 %` teckenlikhet mot normaliserad samtida franska, `autojunk=False`) mot 1 000 slumppermutationer `0,1542 ± 0,0389` (max `0,2586`) → **`z_SM = +20,28` (`1 000 / 1 000` slagna)**.
   - **`fr17 bpt = 2,7301`** (facit `2,3752`) mot 1 000 slumppermutationer `5,2085 ± 0,2127` → **`z_bpt = +11,65` (`1 000 / 1 000` slagna)**.
3. **Ärlig granskning av `C1–C4` – och avslöjandet av en 256 år gammal omvänd felöversättning i Stockholm:**
   - Vid den visuella förgranskningen såg de ”tomma” slutraderna utan överskrift på `00364_R` (rad 7–10), `00150_L` (rad 2–3), `00156_L` (rad 6) och `00133_R` (rad 14) ut som om sekreteraren i Stockholm slutat dechiffrera i förtid. **Den blinda avkodningen (`fr17 bpt = 3,0387`, `z = +7,59`, `1 000/1 000` slagna) bevisade i stället att detta var en radförskjutning:** Stockholmssekreteraren skrev helt enkelt sin franska klartext tätare än Molinaris sifferrader (t.ex. 6 klartextrader över 10 sifferrader på `00364_R`), så att chifferraderna fortsatte nedanför texten. Passagerna `C1–C4` ska därför **inte** hävdas vara aldrig tidigare dechiffrerade meddelanden.
   - **Men** den blinda kod-för-kod-läsningen av `00364_R` (och dubbletten `00366_R`) avslöjade samtidigt en **dramatisk, 256 år gammal felöversättning i det svenska kansliet** den 7 juli 1770: där Stockholmssekreteraren på rad 6 skrev att Divanen saknade inflytande *”et que le Bey **manque d'autorité**”* (”och att Bejen saknar auktoritet” – motsatsen till resonemanget!), står det i själva verket i Molinaris siffror på båda exemplaren (`142 673 123 331 155 517 384 594 557 617 665 364 275`): ***”et que le Bey a toute l'autorité”*** (**”och att Bejen har all auktoritet”**).

---

## 2. Oberoende dubbelläsning (`A` mot `B` → `D`)

19 beskärningar i full IIIF-upplösning (`4 832–4 938 px` breda uppslag) transkriberades helt oberoende av fyra isolerade läsarsubagenter (`Tunis W1/W2 Reader A` mot `Tunis W1/W2 Reader B`) utan insyn i varandras filer:

- **Totalt omfång:** `182` chifferrader, **`13 361` siffror**.
- **Överensstämmelse före domare:** **`13 350 / 13 361` siffror identiska (`99,918 %`)**.
- **12 av 19 filer** hade **`100,00 %`** identiska siffror på första försöket (`00108_L`, `00108_R`, `00133_L`, `00134_L`, `00138_L`, `00149_L`, `00150_L`, `00153_L`, `00156_L`, `00158_L`, `00172_L`, `00364_R`, `00366_R` – 13 av 19 filer felfria!).
- Samtliga 11 enskilda radavvikelser (inkl. ett litet pappershål på `00155_R` rad 3) granskades visuellt av domare på inzoomade bildremsor (`domare_diff1–4.jpg`) samt mot dubbletten `00176_R` för `00172_R` rad 6 (`245261`), och sparades i `data/cache/sverige/tunis1765/avskrift/D/`.

---

## 3. Grind 0 – Struktur, blindtecken och dubblettkorskontroll

Blindtalssökning (`chiffer.segmentering.sok_blindsiffror`) över de 7 sammanhängande breven visar ett skarpt entropifall så fort `0` tas bort vid kodgräns:

| Blindtalsmängd | Koder | Unika koder | Blindtecken | Entropi `H` (bit) | Restlängder per brev |
|---|---:|---:|---:|---:|---|
| Inga (ren 3-siff) | 4 037 | 645 | 0 | 8,804 | `[1, 2, 1, 0, 1, 0, 2]` |
| `{0}` | 3 824 | 352 | 642 | 7,367 | `[0, 0, 1, 2, 1, 0, 0]` |
| `{0, 9}` | 3 810 | 338 | 685 | 7,341 | `[0, 0, 0, 0, 1, 2, 0]` |

Positionstestet på `00108` och `00172` bekräftar att alla reguljära koder följer `[1–6][1–9][1–7]` (`pos0 ∈ 1..6`, `pos1 ∈ 1..9`, `pos2 ∈ 1..7`, plus blockmarkören `698` och punktmarkören `255`). Korskontrollen mellan `00364_R` (original) och `00366_R` (dubblett) ger det direkta handskriftsbeviset för blindtecknen `0` och `9`:
- `00364_R` rad 4–5: `...314 9 122...` vs `00366_R`: `...314 122...` (`9` fritt utelämnad).
- `00364_R` rad 6: `...32687 09 114...` vs `00366_R`: `...32687 90 114...` (`09` ↔ `90` omkastade).
- `00364_R` rad 8: `...537 0 244...` vs `00366_R`: `...537 244...` (`0` fritt utelämnad).
- `00364_R` rad 10: `...665 364 275` vs `00366_R`: `...665 364 90 275 7860` (`90` inskjuten + blindsvans `7860`).

---

## 4. Nyckelrekonstruktion (0 manuella frön) och Grind A

Med noll manuella frön fann `chiffer.nomenklator.hitta_ankare_automatiskt` **22 högprecisionsankare** över träningsbreven (bl.a. `('496',) ↔ votreexcellence`, `('296',) ↔ consul`, `('655',) ↔ avoir`, `('675',) ↔ article`, `('476',) ↔ envoye`, `('137',) ↔ point`, `('414','171','364','275') ↔ traite`, `('673','617','673') ↔ quelque`). Efter `dela_med_ankare` (`148` delblock, `3 108` koder, `6 088` bokstäver, snitt `1,96` bokst./kod) rekonstruerade `trana_stavelse_em` **289 koder**:

- **Vanliga bokstäver/stavelser:** `224/687 = s`, `531 = de`, `123 = le`, `673 = que`, `132 = es`, `691 = en`, `617 = l`, `364 = te`, `142 = et`, `111/517 = a`, `144 = re`, `261 = au`, `275/557 = e`, `697 = t`, `637 = n`, `113 = la`, `443 = on`, `421 = ce`, `572 = il`, `122 = er`, `183 = me`, `414 = tr`, `114 = qu`, `533 = oit`, `642 = is`, `244 = se`, `623 = pr`, `677 = r`, `553 = pa`, `561 = du`, `683 = qui`, `264 = so`, `384 = to`, `594 = ut`.
- **Helord/långa nomenklatorkoder:** `296 = consul`, `655 = avoir`, `675 = article`, `476 = envoye`, `137 = point`, `496 = votre excellence`, `665 = autori` (`665 364 275 = autorité`).

| Prov | Omfång | Utfall (fryst nyckel) | 1 000 slumppermutationer | Status |
|---|---:|---|---|---|
| **Grind A** (`00172_L + 00172_R`, 100 % blint) | 360 koder (`99,2 %` täckn.) | **`SM = 0,9441`** · **`fr17 bpt = 2,7301`** (facit `2,3752`) | `SM = 0,1542 ± 0,0389` (max `0,2586`) · **`z_SM = +20,28`** (`1 000/1 000`) · `bpt = 5,2085 ± 0,2127` · **`z_bpt = +11,65`** (`1 000/1 000`) | **GODKÄND** |
| **Grind B** (`C1–C4` utan överskrift ovanför raderna) | 189 koder (`95,8 %` täckn.) | **`fr17 bpt = 3,0387`** (`C1`: `2,9004`) | `5,2197 ± 0,2874` (min `4,1855`) · **`z = +7,59`** (`1 000/1 000`); `C1`: **`z = +6,72`** (`1 000/1 000`) | **AVKODAD** (visade radförskjutning + 1770 års kanslifel) |

---

## 5. Rättelsen av Stockholmskansliets felöversättning 7 juli 1770 (`00364_R` / `00366_R`)

Mitt under Frankrikes flottblockad och bombardemang mot Tunisiens hamnar sommaren 1770 rapporterar konsul Molinari om spänningen mellan Bejen och Divanen (rådet):

- **Stockholmssekreterarens tolkning på `00364_R` rad 4–6:**
  > *”Deja le public Se plaint et le Divan encore plus de ce qu'il n'a pas eté consulté dans les formes requises : C'est qu'il n'est point consideré et que le Bey **manque d'autorité**.”*
- **Kod-för-kod-avkodning av slutet på `00364_R` rad 10 (identisk i dubbletten `00366_R` rad 10):**
  `142` (`et`, 48×) · `673` (`que`, 58×) · `123` (`le`, 62×) · `331` (`be`, 9×) · `155` (`y`, 33×) · `517` (`a`, 20×) · `384` (`to`, 11×, säk `0,99`) · `594` (`ut`, 8×, säk `0,86`) · `557` (`e`, 43×, säk `0,86`) · `617` (`l`, 50×, säk `0,92`) · `665` (`autori`, verifierad 2× i `00149` som `grande autorité` / `l'autorité des Algeriens`) · `364` (`te`, 48×) · `275` (`e`, 44×, säk `0,80`):
  > ***”... c'est qu'il n'est point consideré et que le Bey a toute l'autorité.”***

Kanslisten i Stockholm vände därmed Molinaris rapport rakt uppochner: skälet till att Divanen inte tillfrågats om kriget mot Frankrike var inte att Bejen *saknade* auktoritet, utan tvärtom att Bejen *hade all auktoritet* och helt körde över Divanen.
