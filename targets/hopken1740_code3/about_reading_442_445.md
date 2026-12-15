# Höpken & Carlson, Secret Riksdag Relation, Constantinople 20/31 October 1740 — pages 442L–445R (Code 3)

Riksarkivet R0003582. Cipher decoded with `key.tsv` (strictly gloss-attested, 665 entries, built from 10,852 glossed groups) on `transcription_442_445.txt`; every departure is marked in `marked_442_445.txt`.
`verify_code3.py --chunk 442_445`: **PASS (EXACT PER-LINE MATCH: 0 unmarked departures, 1 ?-edits) [442_445]**. 152 lines, 682/697 groups attested (97.85%), 355 raw cipher words: 335 verbatim (319 excluding ?-digits), 5 repaired, 4 guessed, 11 holes (rejoined: 329 words, 309 verbatim, 293 excluding ?-digits).

Conventions (same in Swedish and English): `[?x]` = context guess for a group not in `key.tsv` (the English gives its gloss followed by the same Swedish token); `[NNNN]` = unread group (hole), left as a hole in the English as well; `{mech/read}` = marked repair; `{+x}` = supplied letters; `(?)` = clear-text word not read; `word?` = uncertain clear-text reading. Verbatim key values that are odd or unexplained are kept and given in quotation marks in the English.

## Summary of pages 442L-445R

- **Naples and the Levant trade (442L, cipher):** The envoys expect France to stir up trouble against the new Neapolitan–Ottoman peace, because Neapolitan trade and shipping in Turkey hurt French commerce: the Neapolitans sail for much lower [1578]s, and their fa[?bri]ques can drive out the [2293]s the French bring, through better prices and quicker turnover.
- **Swedish Levant trade (442L_17–444R_10, clear):** The envoys recall their memorial of 2 Oct. 1734 and Consul Henric Hackson's 1737 journey from Smyrna to Sweden. They complain that the privileged Swedish Levant Company has sent only one ship this year (goods worth 15–16,000 piastres), although nails could have been sold and the English withdrawal during the Anglo-Spanish war left freights open; the Company should not shut other Swedish subjects out of a trade it neglects itself. Iron and steel reach Constantinople via Marseille and Holland. They want the *mesteria* duty (about 1½ %) waived for Swedes under § 9 of the Defensive Alliance, as France has it through its renewed Capitulations, but will not ask before Swedish goods arrive, since the firman would cost more than a year's saving. France's Levant trade is the model; the Levant trade brings in raw materials, takes out finished goods, and trains seamen.
- **How the Ottoman court works (444R_11–445L, cipher):** When power (*wäl det*, i.e. *wäldet*) lies within the Seraglio, namely with the [1902] [1425]ngs, affairs go [1768] (unless a brave Sultan takes power himself). Under the weak Sultan, the favourite Kızlar Ağa (Kislar Agan) cares only for riches and for keeping his master on the throne (*patronen*, i.e. *på tronen*), puts weak creatures in the vizierate, deposes any able vizier once the crisis is past, and sets espioner on him among the other ministers of the Porte.
- **Grand Vizier Ahmed Pasha (445R, cipher):** The present Grand Vizier, "Acachmed Baschare" (Hacı Ahmed Pasha), got the seal at a dangerous time of hard ferment in Constantinople, after two rebellions. He restored calm. The Seraglio set [?cont]rollers and espioner on him [2568] other ministers, namely the Reis Effendi, the Vizir "Ki[1795]han" and the [2061]bachi. He has got rid of the two former and put in his own creatures, but the [2568], namely the Reis Effendi, keeps him busier.

## Post-decode changes & doubts

**key_v4 upgrades applied (from `key_v3.tsv`, 605 → 665 entries; read verbatim):**
- 444R_16: 1412 = *pp* (was *p*): `ta{+p}per` → `tapper` (no supplied letters).
- 445L_02 / 445L_03: 1679 = *ki* (was *cki*) and 2350 = *aga* (was a guess): `Ckisla-` and the guessed *aga* → `Kisla-`/`r Agan`, "Kislar Agan" (Kızlar Ağa) verbatim.
- 445R_13: 1679 = *ki*: `Cki[1795]han` → `Ki[1795]han`.
- 445L_04: 2076 = *tank* (was *tian*): `omtiant` → `omtänkt` verbatim. 1900 = *betydt* (was *bety*): `betyla` → `betydtla` (see doubts).
- 445L_12: 1622 = *r* (was *cre*): the repair `fa{cre/r}lig` is gone, `farlig` is verbatim.
- 445L_19: 1612 = *ot* (was a hole): "och ot C:u? raportera" (see doubts).
- 445R_02: 2620 = *storvizir* (was *stor*): the repair `{Stor/Storvizir}en` is gone, `Storviziren` is verbatim.
- 445R_12 / 445R_18: 1579 = *is* (was a guess): the guessed *is* → `Reis`, "Reis Effenden" verbatim both times.
- 445L_03, 445L_09, 445L_15, 445R_04, 445R_07: 2020 = *var* (was *war*): same word under v/w folding (`warit`, `war`), still verbatim.
- 1030 *rnas*, 2394 *san* and 1508 *tze* are new in key_v4 but do not occur in 442L–445R.

**Earlier key_v3 upgrades (kept):** 2376 *hand*, 2109 *turk*, 1328 *rna*, 1505 *pri*, 2638 *nam*, 1755 *bo*, 1652 *ng*, 2377 *herr*, 2460 *vizir*, 2241 *sadan*, 1098 *conioncture*, 1216 *espi*, 1621 *ach*, 2250 *baschare*, 2809 *hard*, 2888 *constantinople* (445R_04, replacing an earlier wrong guess *svang*), 1273 *sk*, 1488 *bo*. 1734 on 442R_01 is the clear year, not a cipher group.

**Clear-text fixes (all three files):**
- 445R_03, 445R_12, 445R_18: `emell:n` / `emell:` / `emell:n` → `neml:` (*nämligen*, "namely"). The crops p445_R_top.jpg and p445_R_bot.jpg show the same abbreviation, n-e-m-l with a superscript flourish, all three times.
- Earlier fixes kept: 444R_12 `men` → `mer`; 445L_18 `läggas?` → `lägga`; 445R_02 `fred?` → `fick?`; 445R_08 `efter?` → `åter?`; 445R_14 `De komma? sällan?` → `De twenne? förra?`.
- The unread clear words in 443L_07 ("fullkomlig? [?]") and 445L_03 ("hwilken [?] wij") are kept as `[?]` in `reading_442_445.md` and `translation_442_445.md`, matching `marked_442_445.txt`.

**Digit changes in `transcription_442_445.txt` (flagged with `?`):**
- 445L_16: `2329?` → `2389?`. The crop shows the third digit as a closed 8. 2389 = *samma*, giving "deponerat densamma". No digits were changed for key_v4.

**Repairs (5, marked):**
- 445L_08 and 445R_18 `{r/cre}atur`: key_v4 gives 1622 = *r* (3 of 4 glosses; *cre* 1), which makes "farlig" on 445L_12 verbatim but leaves "ratur" here. Context needs "creatur" (creatures) both times, so the encipherer used 1622 for *cre* on these lines.
- 445R_07 `sk{+i}ckeligaste`: 1273 is *sk*, so the *i* is supplied.
- `{+ll}` in "rebe{+ll}ioner" (445R_05), `{+d}` in "sån{+d}t" (445R_16).

**Verbatim doubts (key values kept, not repaired):**
- 445L_04 "betydtla": 1900 = *betydt* is a single attestation, and *betydt* + 1450 *la* gives no known word; the sense needed is "amass (riches)". Kept as the key gives it.
- 445L_19 "ot": 1612 = *ot* (5 of 5) stands alone between "och" and the clear "C:u?"; its sense here is not clear.
- 445R_02/06–07 "Acachmed Baschare": 1112 *ac* + 1621 *ach* + 1899 *me* + 1710 *d*; 2250 *baschare* (single). Clearly Ahmed Pasha; the spelling is left as the key gives it.
- 445L_05 "patronen sin herr" (2377 *herr*: *på tronen sin herr*, "keep his master on the throne").
- Also kept: "cepaas" (442L_06, 1620? clearly 1620 on the crop), "tawa" (444R_17), "Kislar", "nogon", "des", "tilsfördt", "innom", "raportera".

**Retained manuscript digits:**
- 445R_12 / 445R_18: `1579` reads as 1579 both times; key_v4 now attests 1579 = *is*, so "Reis" is verbatim.
- 444R_19: `1288?` (could be 1268) is unattested either way; the guess *gu* gives "figur".
- 444R_17: `2787?` (*sielf*) keeps the blind reading.
- 445R_16: `1488?` (last digit blotted) is attested *bo*, giving "bort".

**Guesses (4 words, unattested groups):** 1587 *bri* (442L_13), 1634 *ten* (444R_17), 1288 *gu* (444R_19), 1211 *cont* (445R_11).

**Remaining holes (11):** 1578, 2293, 1902, 1425, 1768, 2091, 1693, 2568 (×2), 1795, 2061.

**Checker:** `verify_code3.py` lists the clear numerals `("442R_01","1734")`, `("442R_04","1737")` and `("443L_08","2000")` in `CLEAR_YEARS`, so they are not decoded as cipher. `decryption_442_445.txt` is regenerated by the checker from key_v4.

## Additional editorial notes

("sån{+d}t" spans 445R_15/16; in `marked_442_445.txt` the `{+d}` stands on 445R_16 as `n{+d}t`. "i bland" in 445L_11/12 is split "i bla-|nd" in the cipher.)
