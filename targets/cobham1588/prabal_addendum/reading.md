# Strict reading addendum: Lord Cobham to Sir Francis Walsingham (May to June 1588)

Addendum to `targets/cobham1588` (BL Harley MS 287, DECODE `R8490`, `R8492`, `R8495`, `R8496`). Builds on Daniel Bourdeau's `signs.tsv` and clear-text transcriptions (`texts/R849*_reading.md`) and Brice Dudout's held-out f. 78v test, code identifications, and two-pass hashed sign transcriptions (`dudout/frozen/R849*_chiffre.tsv`, untouched). No DECODE image or crop is included.

## Strict marking conventions

- Clear secretary hand is in roman type.
- Cipher words are in **bold**.
- Glossed name and number codes from `f. 75r`, `f. 78r`, and `f. 79` appear in square brackets with their code number: `[7: Queen Elizabeth I]`, `[15: Duke of Parma]`, `[22: Sir James Croft]`, `[27: Dr Valentine Dale]`, `[square: the States]`. Unvalued code `[.V.]` on `R8492` stays open.
- **Every departure, polyphonic `L` (`[l]` / `[p]`) choice, derived-B/C sign, hesitation, scribal error, query, dual reading, or unresolved word is explicitly bracketed as a hole** (`[...]`, `[?word]`, `[l]`, `[p]`, `dem[a]nde`, `f[l]ace [false]`, `ev[e]r`, etc.).
- Unedited mechanical output of `key.tsv` sits strictly separate in `decode_dudout_frozen.txt` and `decode_scan_checked.txt`, produced by `scripts/decode.py`.
- All 166 cipher-word slots match Brice Dudout's exact denominator (`43 + 55 + 38 + 30 = 166`, codes excluded) and are verified mechanically against `key.tsv` by `scripts/count_sure_words.py`.

## Verified sure cipher-word counts

| Record | Total slots | Prior strict (14 Nov 2026) | Untouched `dudout/frozen` + `key.tsv` (no `L` poly) | Untouched `dudout/frozen` + `key.tsv` (`L=l/p` firm) | Scan-checked rows (ultra-strict: `L=[l]/[p]` = hole) | Scan-checked rows (`L=l/p` firm, departures/queries = hole) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `R8490` | 43 | 21/43 (48.8%) | 26/43 (60.5%) | 27/43 (62.8%) | 26/43 (60.5%) | 27/43 (62.8%) |
| `R8492` | 55 | 7/55 (12.7%) | 12/55 (21.8%) | 12/55 (21.8%) | 16/55 (29.1%) | 20/55 (36.4%) |
| `R8495` | 38 | 7/38 (18.4%) | 11/38 (28.9%) | 13/38 (34.2%) | 16/38 (42.1%) | 23/38 (60.5%) |
| `R8496` | 30 | 7/30 (23.3%) | 8/30 (26.7%) | 12/30 (40.0%) | 11/30 (36.7%) | 18/30 (60.0%) |
| **Pooled** | **166** | **42/166 (25.3%)** | **57/166 (34.3%)** | **64/166 (38.6%)** | **69/166 (41.6%)** | **88/166 (53.0%)** |

Every letter remains well below the 95% read bar; the target class stays **decoded, not read**. Earlier claims of "142/166 resolved" counted words with queries, dual readings, or sign departures and are replaced by the strictly verified table above.

## 1. DECODE R8490 (BL Harley MS 287, ff. 80r to 80v, Ostend, 5 May 1588)

Sure cipher words (verified mechanically): **26/43** (60.5%) without polyphonic `L`, **27/43** (62.8%) with `L = {l, p}` firm, **all on Brice Dudout's untouched rows**. The single diff in `transcription_diffs.tsv` (`C05c` `Y -> M`, hooked-stem `rho` contrasting directly with tilted `gamma` in `C05d` `ther`) yields `demnde` (`dem[a]nde`, still a hole because `a` is omitted). `T = e` (attested on `f. 89r`) newly unlocks **tretes** (`C06`) and **trete** (`C07a`) on Brice's untouched rows.

- f. 80r, ll. 9 to 12: "...to drawe our forces from **[...]**, hoping theym **[?in] the** [square: the States] **[...ances]**, for what chaunges so ever yow bestowe (and that muste be great) yt will **not be ke[p]t, the haven is [...]**."
- f. 80r, ll. 18 to 21: "Touching **hostages**, yt ys honorable for [7: Queen Elizabeth I] **to dem[a]nde ther surti to thes t[e]rmes**, as usuall yn all **tretes** insomuch that at the **trete of Breda**, which was the 20, and the **subiect** ther were delivered Julio Romeo, Cristophero Mondragon, Mor Daussy..."
- f. 80r, ll. 31 to 35: "[22: Sir James Croft] is so **forw[a]rde** yn the **a[c]tion** that he promised Q[ueen] to **send to Bruges** [27: Dr Valentine Dale] to begyn the **open[-]ning of the [?bookes]**, which myght bee to the **[?son/ton] of [?Yorike]**, that a **brot[h]er** about [15: Duke of Parma], who promised the mayor **[?Rains[p]ort]** a **haven** to open."
- f. 80v, ll. 1 to 2: "[22: Sir James Croft] hath a **[?desire] to retorn** from theym, yf he be not more **r[e]strain[ed]**."

Notes on marked holes: `C05c` `dem[a]nde` (`D 7 M N O E` = `demnde`, `a` omitted); `C05h` `t[e]rmes` (`c` is `o,a`, not `e`); `C09` `forw[a]rde` (`v = a` is `derived_B`); `C10` `a[c]tion` (`X = c` is `derived_C`); `C12a` `open[-]ning` (line-break hyphen `B`); `C12d` `[?bookes]` (letters spell `bookes`, sense unestablished per Brice Dudout); `C13a` `[?son/ton]` (two competing readings); `C13c` `[?Yorike]` (unconfirmed name); `C14` `brot[h]er` (`h` omitted); `C15` `[?Rains[p]ort]` (unidentified place name and `L = [p]`); `C17b` `[?desire]` (1st and 5th signs `v` unexplained); `C18` `r[e]strain[ed]` (`j` `derived_C` and `B 8` unexplained).

## 2. DECODE R8492 (BL Harley MS 287, f. 88r, undated 1588)

Sure cipher words (verified mechanically): **12/55** (21.8%) on untouched `dudout/frozen/R8492_chiffre.tsv` (newly adding **entised** via `T = e`), **16/55** (29.1%) on scan-checked rows without polyphonic `L`, **20/55** (36.4%) with `L = {l, p}` firm.

- f. 88r, ll. 1 to 7: "Ther ys captayne Mongomery gone of latt ynto Schotland. **[...] [...]** with 40 men of **acont** have promised **the haven** of **[?Rain] [?s[p]ort]** yn **[...] ther** to [15: Duke of Parma]: of latte ther ys comyng of 30 **[...] [...]** whoo have **a gret [p]ens[i]on month[l][y]**. Ther **[...] Ita[l]ian [?starving] at [...] [...]**, the ony **is n[a]mid Antonio**, the other **[...]** [.V.: open] they be boothe **[...]** yn good **[...]**; they have promised they **de[l]iver [...] the ton** to [15: Duke of Parma] by menes of our aboade."
- f. 88r, ll. 8 to 14: "Here are comyng of others hethere **divers [?on] [...] so[l]d[i]ers [?ar a[l][l]uerid]** away to the **number of** fortty; of latt they have suche **[l]arge [p]romisis [?mebd]** unto theyr 500 **entised [...]** whoo have with them two or fyve more / our aboade dothe no good here, such ys the goyng up and down; and such **inte[l][l]igens** ther ys in the **enim[.]e** [15: Duke of Parma] **[...] [...]** to **[...] [...] [...]** **in Fr[a]nce** they say that he wyll have **[?a [l]isur]** to deale with **[...]** the D. of Parmas commissioners..."
- f. 88r, ll. 19 and 21: "(interlinear) 2000 **[...]** Lotey ... **[?Ewing]** and **Winter** woolde send mony to theyr wyfes, yt ys desired to be knowen whether yt maye be taken and sent over."

Notes on marked holes and corrections against earlier draft:
- `E09a` (`B 7 A I R`) has inverted-T `I` on the scan, not `W`; the earlier reading "be two" is withdrawn and `E09a` stays `[...]`.
- `E18b-c` (`L V d M I A I A | M 7 + O`): `L V d M I A I A` mechanically gives `[p]romisis`, whereas `M 7 + O` genuinely shows `7 + O` (`mebd`) on the scan, not `made`; it stays a hole (`[p]romisis [?mebd]`), directly explaining why Brice Dudout's untouched row gave `promisismebd`.
- `E08d` (`M R N A h L T`) ends in `T` (`Gamma = e`, `monthle`), not `X`; kept marked `month[l][y]`.
- `E10a` (`I A N 7 M I O`) has `7 = e` (`is nemid`); kept marked `is n[a]mid`.
- `E15c` (`A R L D T 7 V A`) has `T 7 = ee` (`soldeers`); kept marked `so[l]d[i]ers`.
- `E21a` (`7 N I M . T`) has a dot and final `T` (`enim.e`); kept marked `enim[.]e`.
- `E24b` (`F V v N 8 E`) uses `derived_B` `v = a`; kept marked `Fr[a]nce`.
- All clusters containing the unglossed sign `K` (`E01`, `E09f`) and the single-occurrence code `[.V.]` (`E11`) remain open.

## 3. DECODE R8495 (BL Harley MS 287, f. 92r, "Belgia", 27 May 1588)

Sure cipher words (verified mechanically): **11/38** (28.9%) on untouched `dudout/frozen/R8495_chiffre.tsv` without `L` (**13/38** = 34.2% with `L = l/p`, including `captein Boyce`, `inprisoned at Bridgis`, `versis to thee`), **16/38** (42.1%) on scan-checked rows without polyphonic `L`, **23/38** (60.5%) with `L = {l, p}` firm.

- f. 92r, ll. 12 to 22 (following clear report of the Armada still at Lisbon and 200 Hamburg mariners returning from Sluys to Dunkirk): "**[?Jemis] [?[L]ighmen]** and **[?Edward] Ionson** seent by yor **[...]** are imprisoned **[?at] Bridges**. It ys reported that they have **charged Stan[l]eys [l]iftenant** of receyte of **[l]etters**, wheruppon he hathe byn condemned and executed **on Mon[d]ay [l]ast [...] ner Dismuyde**. That daye was **there [?ex][?ecutid] [a]n [a]n[c]ient of New[p]ort, for [?wr[it]ing] of versis to thee [p]reis[t]**. **Ca[p]tein Boyce** ys also **in[p]risoned at Bridgis**, the cawse ys not knowen: Of latte ther are com to **St[a]n[l]iy** som **Ir[i]sh nob[l]e men**."

Notes on marked holes:
- `R02a`: on Brice Dudout's untouched row `v 8 B W v V O` mechanically decodes to `acbward`. On the scan-checked row `7 D W v V O` (`edward`), three signs are visually re-read (`v->7`, vertical infinity `8->D`, `B W->W`) and `v = a` is `derived_B`, so `[?Edward]` stays marked as a hole.
- `R08b` (`M d N v 7 X` = `monaey`, missing `d` and `v = derived_B`): `Mon[d]ay` stays a hole.
- `R09a` (`7 A h R A` = `e(s/t)ho(s/t)`): stays unresolved `[...]`.
- `R10b-e` (`A R 8 u A + O | 7 N | 7 N d I 7 N A` = `tocutbd`, `en`, `enoient`): all stay marked as holes.
- `R11a` (`F d V W . V T N G` = `for w.reng`): `for` is exact, `w.reng` omits `it` -> stays marked as a hole.
- `R11e` (`L V 7 I n T` = `preise`): final `T` (`Gamma = e`) does not give `t` -> `[p]reis[t]` stays a hole.
- `R14` (`A n N L I X` = `stnliy`): omits `a` -> `St[a]n[l]iy` stays a hole.
- `R15` (`I V . E A h | N R B L 7` = `ir.esh noble`): `ir.esh` has a dot and `E = e` -> stays marked as a hole.

## 4. DECODE R8496 (BL Harley MS 287, f. 96v, Bourbourg, 9 June 1588)

Sure cipher words (verified mechanically): **8/30** (26.7%) on untouched `dudout/frozen/R8496_chiffre.tsv` without `L` (**12/30** = 40.0% with `L = l/p`, including `written`, `passed`, `Ro[p]er`, `[p]reyst`, `[l]etters`, `witte`, `so`), **11/30** (36.7%) on scan-checked rows without polyphonic `L`, **18/30** (60.0%) with `L = {l, p}` firm.

- f. 96v, ll. 1 to 12: "**the er[l][l]e of Westmur[l]a[n]d [p]assed by**, ys himself newe arryved **with[i]n Fr[a]nce [?servas]** o[f] theyr comynge hath informed yow, of **Ro[p]er** and of his **servant I[h]on [p]reyst**, a deller in **[?tre[a]ter]**, and a carier **of [l]etters for the [L]adi Wauc[e]**, and that privily ... that he had **written [i]nto Eng[l]and** ys fynlay [?] ... and rather **crafti treter[?]**, theyr **witte**, they can shet a good face, how **f[l]ace [false] so ev[e]r** yt ys / I pray let me know by yor nexte whether yow have receyd the cypher that I sent yow: what order yow have geven for **ca[p]tan [?Barrin...]** I pray let me here from yow: he woold doo much good servis."

Plain English postscript at the lower left of f. 96v (under Cobham's signature, verified directly on the 7,200 px scan of DECODE `R8496` P2):

> "my good frynde Sir M[...] went over + / and leeveth thys letter at the / post of Dover to be sent unto / yow : **w^t hym comyth one roper** / yt ys thought here that her ma^ty / doo revoke us home : for all / our frendes and followers / are very hevy"

This clear postscript independently corroborates `C03` (`V c L 7 V` = `Roper`, already yielded by Brice Dudout's untouched row with `L = p`).

Notes on marked holes and corrections against earlier draft:
- `C01d` (`W 7 A A M u V L Q I O` = `Westmurlaid`): pos 10 on the scan is `I`, not `N`; kept marked `Westmur[l]a[n]d`.
- `C02b-d`: `R N` (`on` for `[i]n`), `F V r N 8 E` (`r` is `derived_B`), and `A {Q|7} V u c A` (`[?servas]`) all stay marked as holes.
- `C04b` (`I S R N`): `S = h` is `derived_C`; kept marked `I[h]on`.
- `C05` (`A V 7 A A {Q|7} Y`): final sign on the scan is `gamma` (`Y = r`, giving `tretter` / `tre[a]ter`), not `R N`; the earlier reading "treason" is withdrawn and `C05` stays `[?tre[a]ter]`.
- `C06d` (`L Q O I | W U u 8 R` = `Ladi Wauco`): final `R = o` does not spell `e`; kept marked `[L]adi Wauc[e]`.
- `C07b` (`N A R` = `nto`, missing `I`), `C08b` (`A V T A 7 V {P|Y}` = `treter[?]`), `C10a` (`F L Q 8 E` = `flace`, scribal metathesis for `false`), `C10c` (`7 u V` = `evr`, missing `e`), and `C11b` (`B {Q|7} V V {I|W} N r X`, surname) all stay marked as holes.
