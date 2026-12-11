# Höpken & Carlson, Secret Riksdag Relation, Constantinople 20/31 October 1740: Code 3, pages 418L-421R

Source: Riksarkivet R0003582 (catalogue 1771). Files: `transcription_418_421.txt` (blind pass plus `?`-flagged post-decode digit revisions), `marked_418_421.txt` (marked reading against `key.tsv`, 665 entries, passes `verify_code3.py`), `decryption_418_421.txt` (written by the checker).

Checker result (`verify_code3.py --chunk 418_421 --write-decryptions`, key_v4):

```
PASS (EXACT PER-LINE MATCH: 0 unmarked departures, 14 ?-edits) [418_421]
  Lines: 152 | Groups: 807/890 (90.67%, raw=92.25%)
  Raw words: 438 | Verbatim: 353 (80.6%) | No-?: 338 (77.2%) | Rep: 6 | Guess: 23 | Holes: 56
  Rejoined:  417 | Verbatim: 332 (79.6%) | No-?: 317 (76.0%)
```

Convention: square brackets are used only for `[?guess]` (a context guess for one unattested group) and `[NNNN]` (an unread group). Editorial comments are in plain parentheses as `(editorial note: ...)`. In the English, every word that rests on a guess or a repair is followed by the Swedish form in parentheses, so each `[?guess]` appears identically in both languages; holes stay holes.

## Summary of pages 418L-421R

- **Ottoman public treasury (Miri).** The relation lists the income: tribute from Egypt (paid after the Egyptian expenses are covered), the head tax (Haratze/koppskatt) paid by Christians, excise on goods, customs farmed out in Constantinople and Smyrna ([?smy]rna), tribute from Moldavia (moldavien) and Wallachia ([?valach]iet), and the tribute that "the little Republic" of Ragusa pays for the Porte's protection, which two Ragusan envoys bring. The envoys note that the Porte's revenue has grown since the recovery of Serbia, part of Bosnia (bo{exped/sni}en) and Little Wallachia ([?lill]a [?valach]iet) at the Peace of Belgrade (1739). Those provinces are so badly handled, however, that it will be some time before the Porte gains anything from them.
- **Casual revenue and the Sultan's private treasury.** The Sultan inherits from anyone who dies childless, and from officials even when they leave children. One example is the massacre in Cairo, where 15 or 16 notables killed one another, and the estate of Achmet Aga, a former chief customs officer. The Sultan's privy treasury (Has Hasne Kalem), kept by the eunuch Hasnadar, is fed by presents, confiscations and avanias. It lends to the Miri in wartime.
- **War finance.** Grand Vizier Yeghen Mehemed Pasha fought the war without touching the inner treasury and relied on extortion instead. His successor followed the same method and collected the head tax and other dues two years in advance (in 1740 the payments counted for 1742). The long Persian war and the war just ended against the Emperor and Russia had damaged trade and property, but in this "military despotic" government the ruin of private persons is little felt at court.
- **Why Sultan Mahmud I hoards.** Apart from his avarice, he reigns against the will (villia) of his subjects and against the "fundamental law" under which a Sultan who has given the empire no heir for [2662] years is deposed. He is publicly known for impotence and has reigned nearly [2428] years, so he expects to be forced (blifva tvungen) from the throne and hopes to avert (afböja) the danger with money. The envoys think the hoard will rather hasten his fall: the common people resent the cash buried in the Seraglio, and rebels would be encouraged by the prospect of the customary accession gift (so much per Janissary, with extra discretions for officers).
- **Army.** The standing forces are [2508]–[2198] thousand(?) Janissaries, about as many Spahis (cavalry), [2320]–[2428] Topçis (artillery), [2662]–[2760] Cebecis, [2662] Humbaracıs (bombardiers), plus Bostancis, Çavuşes, Zaims and Timariots. The irregular forces are levied province by province and joined by volunteers who live off plunder; in the last war so many came that some had to be sent home for lack of provisions.

## Post-decode changes & doubts

**Digit revisions in `transcription_418_421.txt`.** All were checked on the code3_crops and all carry `?`. In this hand the 8 is written as a looped "2" (like "&"), which explains most of them.

| Line | Blind | Revised | Key value, and why |
|---|---|---|---|
| 418L_03 | 1325 | 1385? | `ri`: "förtäring". The crop shows the looped 8. |
| 418L_04 | 2137? | 2187? | `under`: "underhåld". The crop reads 2187. |
| 418L_09 | 2272 | 2278? | `rik`: "konungariket". Looped 8. |
| 418L_09 | 1672 | 1678? | `e`: "Egyptens", as in 418L_13 (1678 1081 1317). Looped 8. |
| 418L_16 | 1033 | 1053? | `ra`: "bortarrenderade". The crop reads 1053. |
| 418L_19 | 1742 | 1748? | `n`: "årligen". The crop shows the looped 8. |
| 418R_07 | 1162 | 1168? | `te`: "ducate/r". Looped 8. |
| 418R_08 | 1742 1162 | 1748? 1168? | `n te`: "presenterade". Looped 8s. |
| 418R_14 | 2272 | 2278? | `rik`: "konungariket". |
| 418R_17 | 2372 1322 | 2378? 1328? | `med`, `rne`: "illa medfarne". Looped 8s. |
| 418R_19 | 1742 | 1748? | `n`: "någon". |
| 420R_03 | 1612? | 1618? | `ot`: "emot". Looped 8. |

**Upgrade from key_v3 to key_v4 (`key.tsv`, 665 entries, strictly gloss-attested from 10,852 glossed groups):**
- 418L_03, 418L_08: 1508 = `tze` (was the guess `[?tz]`): "hofvetze", "Haratze", now verbatim.
- 418L_08: 1412 `p` → `pp`: "kopp[?skatt]" (2266 is still unattested and stays the guess `[?skatt]`).
- 418L_17: 2086 = `moldav` (was the guess `[?moldav]`): "Moldavien", now verbatim.
- 418R_02: 2620 `stor` → `storvizir`: "storviziren", now verbatim. The old supplied `{+vizir}` is gone.
- 418R_05, 418R_09: 2172 = `republique` (was the guess `[?republique]`): "lilla republique Ra[?gu]sa", "bem: republiques", now verbatim.
- 418L_15, 418R_12: 2020 `war` → `var` (same reading after folding w/v).
- 419L_12: 1738 = `ste` in key_v4, but here 1738 is the clear year (CLEAR_YEARS), so the reading is unchanged.
- 420L_15, 421L_10: 1030 `as` → `rnas`: "undersåtarnas", "officerarnas", now verbatim. The old repairs `{as/rnas}` are gone.
- 421L_10: 1622 `cre` → `r` (key_v4: `r` 3 of 4 glosses, `cre` 1). Mechanically "disrtioner"; marked as the repair `dis{r/cre}tioner` ("discretioner").
- 420R_03: key_v4 also attests 1612 = `ot`, so "emot" reads the same whether the group is the blind 1612 or the revised 1618?. The digit revision is left as it is.

**Earlier upgrade from key_v2 to key_v3 (kept for the record; 418R_02 and 420L_15/421L_10 are superseded above):**
- 418L_04: 2639 = `sio`, "siömachtens" (was the guess `[?sjö]`).
- 418L_15: 2888 = `constantinople` (was the hole `[2888]`); 1488 = `bo`, "bortarrenderade" (was a guess).
- 418L_17, 418R_17: 1328 `rne` → `rna`: "desrna", "illa medfarna".
- 418R_02: 2620 `storvizir` → `stor`. Mechanically "storen"; marked `stor{+vizir}en` ("storviziren") with supplied letters.
- 418R_15: 1488 = `bo`, 1241 = `exped`. The crop clearly shows 1241, but "boexpeden" makes no sense where "Bosnien" is required, so it is marked as the repair `bo{exped/sni}en`. The single gloss for 1241 may be wrong, or the clerk used the wrong group.
- 418R_16: 1800 = `il`, "så illa" (was a guess).
- 420L_15, 421L_10: 1030 `rnas` → `as`. Mechanically "undersåtaas", "officeraas"; both marked `{as/rnas}` ("undersåtarnas", "officerarnas"). 2307 = `offic` (421L_10, was a guess).
- 420R_02, 420R_14, 421L_02: 2045 `penninge` → `penninga`.
- 420R_04: 2786 `a` → `villia`: "emot alla undersåtares villia" (against the will of all subjects), which fills the former gap "a(?)".
- 420R_11, 421L_02: 1787 = `blifva` (was the hole `[1787]`): "innan ko[?rt] blifva tvungen", "penninga blifva i seraglien".
- 420R_13: 1755 `borahafv` → `bo`: "afböja" (to avert), now verbatim. The old repair `af{borahafv/vär}ia` is gone.
- 420R_17: 1573 `v` → `va`: "conservation", now verbatim. The old supplied `{+a}` is gone.
- 421L_03: 1772 (`mu`) is dropped from key_v3 and is now the guess `up[?mu]ntras`.
- 421L_06: 1493 = `nce` (was the hole `[1493]`): "compencen" (the compensation). The transcription has a stray dot after 1493 ("1493. 1748"), which is read as a point inside the word.

**Retained as written (clerk forms or key gaps, repaired in the marked file):**
- 421L_10: 1622 `r` gives "disrtioner", marked `dis{r/cre}tioner` (see the key_v4 upgrade above).
- 420L_13: 1625 `ispo` gives "deispotique", marked `de{ispo/spo}tique`.
- 420R_04: 1222 `sva` (a single gloss) after "riket", marked `riket{sva/s}`. Doubtful.
- 418R_19: `häm{+ta}` ("hämta").
- 421L_05: 1742 here really shows a plain 2 (unlike 418L_19, 418R_08 and 418R_19), so the key value `skap` stays: "vä{+n}skapligere".
- 420R_18: `sku` is kept, giving the archaic "skunda" (hasten).

**Clear-text fixes (applied identically in `transcription_418_421.txt`, `marked_418_421.txt` and `reading_418_421.md`):**
- 418R_06: `ytterre?` → `gifwer` (clear cursive "gifwer").
- 419R_08: `öfver för?` → `ohngefär`, and `hungen?` → `pungar`. The crop clearly shows "Pungar", and "ohngefär" in the same form as 421L_13.
- 418L_05: `flera?` → `alla`. p418_L_top.jpg shows "samt alla andra nödiga och", the same short word as "som alla" in 418L_08.
- 418L_16: `2134000.` is written as `2134 000.`, and 418R_07: `2952000` as `2952 000`. In each the first four digits are a cipher group (unattested, so a hole) and `000` is clear text: marked `[2134][CLEAR: 000.]` and `[2952][CLEAR: 000]`, read `[2134]000` and `[2952]000`. The figures are NOT expanded to "2,134,000" or "2,952,000", because 2134 and 2952 are code groups, not digits.
- 419L_12: `besteg den` replaces the earlier `bestegde{+de}n`, matching `marked_418_421.txt` ("besteg den samma [CLEAR: sig] til"). The year 1738 is now clear text (it is in the checker's CLEAR_YEARS).
- The stale crop note (lines 6-8) is removed from the head of the transcription. The crops have since been regenerated as ordinary quarters.

**Guesses (`[?guess]`), one per group (each also carried in the English):**
- 2476 = land/länd (418L_04, 420R_16)
- 1922 = in
- 1004 = dla
- 2266 = skatt
- 1211 = cont (418L_10, 418R_05, 420R_16, 421L_01). 418L_19 is left as the hole `[1211]nt`, because "i cont-nt" would need a supplied `a`; probably "contant".
- 1206 = smy
- 2972 = sum
- 2340 = valach (twice)
- 1282? = gu (Ragusa)
- 1878 = skrif
- 2423 = lill
- 1048 = rd (420L_15 `välfa[?rd]`); 1040 = rt
- 2091 = regera (twice)
- 2355 = ned
- 2391 = hjelp
- 1772 = mu (dropped from key_v3)

**Open doubts:**
- 2012, 2011, 2182, 2283, 2222, 2428, 2508, 2198, 2320, 2662, 2760, 2568, 2284, 2503, 2967, 2403, 2134 and 2952 are almost certainly numeral or "thousand" groups. They are left as holes.
- 418L_13: "meara" is perhaps Mecka.
- 418R_01 and 418R_16: "kun(e)r" from 2955 is unexplained.
- 418R_15: 1241 = `exped` contradicts the context ("Bosnien"); see above.
- 418L_16–17: "[1425]a cours" is unexplained. 1631 is clear in the crop.
- 418L_17: "begge[1170]n desrna" is perhaps "Furstendömerne", but 1682 = `des` doesn't fit.
- 420R_16 `1325?` is left as the unread hole `[1325]` (`[?cont][1325]=`); the crop is ambiguous between 1325 and 1385, so the blind digit is kept unchanged.
- Other clear-text `?` words remain uncertain: ömande, utus, Dessa, lagl/arfslösa/förrådet, besedo, lidelsat, ägeliga gälagorna, hvarl emot, lidirne, and the hwilket in 421L_06 (the crop looks more like "förledet").
