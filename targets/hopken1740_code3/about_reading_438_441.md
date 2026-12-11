# Reading of bare Code 3 pages 438L-441R (Riksarkivet R0003582, Höpken & Carlson, Secret Riksdag Relation 20/31 Oct 1740)

Sources: `transcription_438_441.txt` (the blind pass with 7 post-decode digit revisions, each flagged `?`, plus 2 crop-checked clear-text fixes and 3 added ring marks), `marked_438_441.txt` and `key.tsv` (665 strictly gloss-attested entries, built from 10,852 glossed groups).
`verify_code3.py --chunk 438_441 --write-decryptions`: **PASS (EXACT PER-LINE MATCH: 0 unmarked departures, 7 ?-edits) [438_441]**; 1263/1293 groups attested (97.68%), 668 cipher words: 625 verbatim (615 excl. ?-digits), 13 repaired, 14 guessed, 16 holes.

## Summary of pages 438L-441R

- **The Porte's high opinion of Sweden.** The page opens mid-sentence (from 437R_19 "ej allenast under-"): something "not only maintains but also increases that same friendship", namely the Porte's high idea of the King's deeds and Swedish valour. Above all, Sweden's firm handling of the war preparations on the Russian border over the past year has raised Sweden's standing and credit in Constantinople, and the readiness Sweden showed to assist the Porte moved it to seek a close alliance. The envoys admit that for some years past the Porte had thought Sweden lukewarm, because of the long delays and drawn-out time in getting answers from Stockholm to its repeated offers. They insist this was owed to "fatalities", not to any lack of good will and sincerity on the Swedish side.
- **Value of the defensive alliance.** The envoys repeat (from their relation of 15/26 January) that the alliance would pay off most if the Porte were drawn into a quarrel (démêlé) with Russia, through Russia's conduct or the minister's own inclination. Sweden could then set its own terms. The Porte is assured that if Sweden should be attacked by Russia, it will honour what it stipulated in the defensive alliance.
- **France's warnings rebutted.** France has insinuated to the King that the Porte's word is unreliable. The envoys trace this to the French ambassador's (Villeneuve's) grudge after failing during the last Polish war to bring the Porte in for King Stanislaus. They give the real reasons the Porte stayed out: the Persian war, and its fear that France would make a separate peace and leave it "in the lurch" (the ambassador refused a written assurance). Thirdly there was the dread of the power of [2317] (probably the Emperor), which had held superiority over the Turks in the two previous wars. None of these reasons applies to Sweden: the alliance bars a separate peace with Russia, and [2317]'s position has changed. Sweden's army on the Russian border is credited with making Russia eager for peace with the Porte.
- **France's credit at the Porte.** France is the Porte's oldest Christian friend. Its credit has grown through help in the Hungarian wars, presents, and above all its mediation of the Peace of Belgrade, rewarded by renewed French trade capitulations. The envoys advise that if the French ambassador has orders and good will to assist the Swedish minister at the Porte, the two together can achieve almost anything.
- **The maritime powers and Naples.** The sea powers ([2019] and [2709], probably England and Holland) have little credit beyond their Levant trade. Their mediations at Carlowitz and Passarowitz were later undone by their ministers' pro-Russian stance, and the mediation has now been taken out of their hands. The year's peace and commerce treaty with the King of the Two Sicilies, negotiated through Count Bonneval, is meant to free Ottoman Greek, Morean and Albanian coasts from Neapolitan and Maltese corsairs.

## Post-decode changes & doubts

### key_v4 polish (this pass)

Upgraded from `key_v3.tsv` to `key.tsv` (665 entries). Group deltas in this chunk, all now read verbatim:

- `2516` = ryska (was rysk): 438L_08 and 440R_08 `ryska gräntzen` (the `rysk{+a}` repairs are gone); 441L_08 "vid detta ryska" (as written; probably for "hof").
- `2525` = nne (was ne): 438L_11 "bevet nne", 438L_12 "förmått nne", 438R_02 "öfverväga nne", 440R_06 "vara nne". In 438L_12 and 440R_06, *nne* reads well as an abbreviation of *henne* ("her", the Porte), but the Swedish keeps the key value.
- `1508` = tze (was a hole): 438L_11 "[1462] tze lo", 438R_08 "den samma [1604] tze". Still unclear in context.
- `1371` = dro (was a hole): 438R_05 `drögsmål` (dröjsmål, "delays"), now read verbatim.
- `2020` = var (was war): 438R_05 and 440R_09 "varit", 439R_16 "hon var". Spelling only.
- `1622` = r (was cre): 439L_14 `vilkor` (the `vilko{cre/re}` repair is gone).
- `1184` = us (was a hole): 439R_13 "konung Stanislaus".
- `1063` = ra (was era): 440L_10 `[?sub]sistera` (the `siste{e/}ra` repair is gone; `2756` stays a guess).
- `2394` = san (was a hole): 440R_08 "öfversändande".
- The other key_v4 upgrades (`2620` storvizir, `1030` rnas, `2172` republique, `2962` publique, `1675` om) do not occur in this chunk.
- Square brackets are now used only for `[?guess]` and `[NNNN]`. The 437R_19 run-on and *arou* are plain text, and no ellipsis omission marks remain.

### key_v3 polish (earlier pass)

Groups now read verbatim from `key_v3.tsv` (previously holes, guesses or other values under `key_v2.tsv`):

- `2858` = krig (438L_07 krigs-, 439R_06, 439R_07, 439R_14, 439R_15, 440L_08). This was a hole everywhere; "war" in the English is no longer marked as a guess.
- `1488` = bo: 438L_10 rede-bo-genhet, 438L_16 bo-rt. These were `[?bo]` guesses and are now verbatim.
- `1741` = assist: 438L_11 and 441L_12 `assistera` (previously the `[1741]era` hole).
- `1523` = dra: 438L_19 `utdra{+g}ter` (utdrägter, "drawing-out"); the `g` is supplied, so it counts as a repair.
- `2241` = sadan: 438R_08 `sadane conioncturer`. `1098` is now `conioncture` (key spelling, read verbatim).
- `2786` = villia: 438R_04 "go-d villia" (previously "go-da"), 441L_12 "god villia", 441L_15 "hvad de villia och åstunda" (previously "de å och").
- `1755` = bo: 439L_11 is now `böielse` ("the minister's inclination"), not the garbled "borahafvielse".
- `1787` = blifva: 439L_16 "skulle blifva af ryssland fienteligen angripen".
- `2608` = sidst: 439R_06 "det sidsta polska krig".
- `2927` = ord: 439R_02 and 440L_19 "portens ord", so the old `or{+d}` repair is gone.
- `1322` = b: 440L_01 `1142 1322:` now reads verbatim `amb:` (ambassadeuren), not "am: em:".
- `1621` = ach: this gives 439R_14 "trerade ach det kriget", which makes no sense. It is kept as the marked repair `{ach/uti}` (previously `{tu/uti}`).
- `1328` = rna: 438L_07 til-rust?-ningarna, 440L_08 farna, 440L_09 turkarna, 441L_18 freds-1496-erna, 441R_05 händerna.
- `1273` = sk: 438R_02 `åtsk{+i}lli-` (supplied i, a repair); 440L_10 and 440L_19 "skäl" (verbatim, previously "skiäl").
- `1077` = upp (438L_18 uppskof); `2630` = nation (440R_02); `1573` = va (441L_17 `le{vades/vante}n`, still a repair for Levanten).
- `2137` = mediat: 441L_19 and 441R_04 "mediation", not the garbled "nmediation".
- `2639` = sio and `2376` = hand: 441L_16 `siömachterne 2019 och 2709 hafva, förutan deras handel` and 441R_05 `händerna`. These were `[?sjö]`/`[?hand]`/`[?händ]` guesses and are now verbatim.
- `2171` = resolu: 440R_08 "dess armees resolu och öfver[2394]dande". It is read verbatim as written; probably short for "resolution", but the English does not fill this in.
- `1223` = ed is now in the key. The 439R_19 revision `1223` → `1225?` (si) is kept, because "med ed ne fiender" makes no sense and "med sine fiender" does. It stays ?-flagged.
- `1584` = skri, `2369` = pohlen and `2003` = marche do not occur in this chunk.

New context guess:

- `2021` = `[?rust]` (438L_07): "krigs til[?rust]ningarna å den ryska gräntzen", the war preparations on the Russian border. The compound "krigs-til-rust?-ningarna" makes this all but certain, but `2021` is unattested, so it stays a guess.

Clear-text fixes (crop-checked on `p438_L_top.jpg` and `p440_L_top.jpg`, applied in `transcription_438_441.txt`, `marked_438_441.txt` and `reading_438_441.md`):

- **438L_01:** `hålles utan och förökar förordas? den samma misstagen?, är den` → `hålles utan och förökar den samma wänskapen, är den`. Joined with 437R_19 "ej allenast under-", it reads "ej allenast underhålles utan och förökar den samma wänskapen" ("not only maintains but also increases that same friendship").
- **440L_06:** `Hwartill förde? Swenske kom?` → `Hwartill för det tredie kom` ("To this, thirdly, came"). This removes the spurious "the Swedes (?) came (?)" from the English and fits the "for the first" and "for the second" sequence on 439R_16–440L_02.
- **Ring marks added** after zooming in on the crops: 438L_13 `1673°`, 438R_05 `1867°` and 438R_07 `1673°`. Diacritics only, no digit change.

English fixes from the audit:

- `[2094]et` (439R_03) is no longer translated as "little"; it is kept as an unread hole.
- 438R_05 was then the hole `1371` + gsmål; with key_v4 it is read verbatim as `drögsmål` (delays).
- Every `[?guess]` and `[NNNN]` in the Swedish reading appears with the same token in the English.

### Earlier digit revisions

Digit revisions in `transcription_438_441.txt` (each carries `?` and is excluded from the strict verbatim count; each checked on the crops in `code3_crops/`):

- **438L_16 `2382` → `2388?` (vara).** The last digit has the same looped form as the clerk's 8 in `1488` on that line.
- **438L_19 `1742` → `1748?` (n).** The same closed 8 as `2868` on that line. It gives "ifrå+n Sverige".
- **438R_06 `1008` → `1005?` (s).** "Utaf denn porten+s färdighet".
- **438R_07 `1922` → `1928?` (in).** "ingå en så kraftig def: alliance".
- **439L_06 `1008` → `1005?` (s).** "af denne des omtal{er/te} def: alliance".
- **439R_19 `1566` → `1568?` (fred).** "en separat fred med sine fiender".
- **439R_19 `1223` → `1225?` (si).** "med si+ne fiender" (see `1223` = ed above).

Kept as written after the crop check: 439R_12 `1689` (guessed `[?go]`), 440L_09 `1346` (guessed `[?pe]`), 438L_14 `1742` (vänskap).

### Remaining repairs, guesses and holes

Marked repairs: 438L_08 `för{ke/ök}at`; 438L_19 `utdra{+g}ter`; 438R_01 `re{i/it}er{re/}rade`; 438R_02 `åtsk{+i}lli-`; 438R_15 `{i/chri}sten`; 439L_06 `omtal{er/te}`; 439R_04 `omtanka{ll/}n`; 439R_05/06 `mi{+ss}ly{+c}kades`; 439R_14 `{ach/uti}`; 440L_13 `inga{+n}gna`; 440L_19 `go{gt/dt}`; 441L_17 `le{vades/vante}n`.

Guesses for single unattested groups: `2021` = rust; `1768` = icke (twice); `1587` = bri; `2101` = puissan; `1693` = acht; `1689` = go; `1634` = ten (three times); `1346` = pe; `2756` = sub; `1811` = vitz (twice).

Honest holes, kept as holes in both the Swedish and the English: `2005`, `1462`, `1604`, `1064`, `1729`, `2801`, `1394`, `2094`, `2317` (twice; probably käjsare, but not forced by the grammar), `1839`, `2991`, `2391`, `2019`/`2709` (probably England/Holland), `1496`.

Remaining clear-text doubts (`?` in the transcription): 438L_08, 438L_17, 438R_12–13, 439L_03, 439L_15, 439R_15, 440L_09, 440R_06, 441L_13, 441R_01, 441R_03 and 441R_19.

Doubtful garbles left verbatim: "bevet nne til allar [1462] tze lo" (438L_11), "öfverväga nne" (438R_02), "den samma [1604] tze" (438R_08), "arou försäkrade" (439L_15), "de, tst at" (439R_16), "nefram farna" (440L_08), "vara nne" (440R_06), "detta ryska" (441L_08; probably for "hof"), "bevada" (441R_07; probably "bevaka"). The flourish "C=" after `2366` (skriftel) on 439R_17 is treated as clear text.
