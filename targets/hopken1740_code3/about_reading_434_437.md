# Reading of bare Code 3 pages 434L-437R (Riksarkivet R0003582, Höpken & Carlson, Secret Riksdag Relation 20/31 Oct 1740)

Sources: `transcription_434_437.txt` (post-decode copy of the frozen blind pass; no digit changes, one clear-text fix), `marked_434_437.txt`, key `key.tsv` (665 strictly gloss-attested entries, built from 10,852 glossed groups), mechanical decode `decryption_434_437.txt`.
Mechanical check: `verify_code3.py --chunk 434_437 --write-decryptions` → `PASS (EXACT PER-LINE MATCH: 0 unmarked departures, 0 ?-edits) [434_437]` — 1587/1650 groups attested (96.18%, raw EM 96.67%), 888 cipher words: 826 verbatim (815 excluding ?-digits), 1 repaired, 20 guessed, 41 holes.

Conventions (identical in the Swedish reading and the English translation): `[?xxx]` = context guess for a group not in `key.tsv` (in English written `[?xxx: gloss]`, the Swedish guess first); `[NNNN]` = unread group, never filled in; a trailing `?` on a clear word = uncertain reading of the clear text. Everything else is either clear text or read verbatim from the key, except the one marked repair `ambassade{ser/secre}terarn` (435R_16), marked identically in `marked_434_437.txt` and `reading_434_437.md`.

## Summary of pages 434L-437R

- **The French ambassador's conduct in the camp (summer 1739).** The envoys charge the French ambassador with wanting a person such as Cangioni with him at the army, with hiding Major [1963] Sinclair's mo[?rd] (murder) from the turkarna (Turks), and with not telling them of it, although the Marquis de Mirepo[?ix] had asked him to. He also failed to use the pretext that no Russian plenipotentiary was present to postpone the negotiation until "en sådan plenipotent" (such a plenipotentiary) could arrive.
- **The Belgrade treaties.** After [2126] N[?eu]perg signed on 18 Sept. the treaty between [2317] and the Porte, the Russian treaty was signed the same day, with the borders left to a separate [1847]tion at Nissa. The ambassador obtained three months for the Russian court to accept or reject the peace, took no hostages from Russia for Azov's demolition, gave Russia a long delay to execute the tracta[?ten] while [2317] had to execute its own terms at once, and left Russia "frie händer" (free hands) in Polish affairs. (editorial note: 2317 is guessed [?Kejsar] (the Emperor) in 426_429 but is a hole here and in 430_433 and 438_441; N[?eu]perg is presumably Neipperg and Nissa is Niš.)
- **Sweden shut out.** In December 1738 the envoys asked him to favour Sweden's interest and to have the crown included in the coming peace. He answered that "wi kommo för [?sen]t" (we came too late); the peace was made par surprise and concluded hastily. Faced with the envoys' detailed knowledge, he asked them to inform their court and Öfwerin[?ten]den[?ten] Count Tessin of the "fatale och ounwike conioncturer". When they refused, he sent his own relation to his court around March 1740, was reproached, and was ordered to clear himself. His embassy secretary said it would "ofelbart blifwa" [1689]icerat to the King of Sweden. He then began spreading hostile insinuations against the envoys at his court.
- **Ottoman mood after the peace.** The peace was little liked by the Ottoman people and was a large part of the cause of rebellions that were begun but put down in time; their leaders complained about the minister and the French amb:. Count Liewen can report on this. Far from removing the hatred of Russia, the peace increased it, above all while "de crimeska tartarerna" (the Crimean Tartars) [2756]sistera, a people living by plunder and their usual "winter courser" (winter raids). The Porte's mini[1681]r are beginning to "blifwa otålige" (become impatient) with Russia, and might have "manifester(at)" it if the French ambassador had not excused Russia.
- **Sweden's standing with the Turks.** Given the Porte's hatred and [?jalou]sie towards Russia, and since no nation has suffered more from Russia than Sweden, Swedish and Ottoman interests go together. This "gemensamma interesse", together with the renown of Charles XII and his suite's conduct in Turkey, explains the Turks' esteem for the King and Kingdom of Sweden. The sentence "Och hwad som ej allenast under-" runs on to 438L ("…hålles? utan…").

## Post-decode changes & doubts

**Digit changes: none.** `transcription_434_437.txt` has the same cipher digits as the frozen blind pass (`verify_code3.py`: 0 ?-flagged digit edits).

**Clear-text fix against the frozen blind pass (crop re-check; applied identically in `transcription_434_437.txt`, `marked_434_437.txt` and `reading_434_437.md`)**
- 437R_19 (`p437_R_bot.jpg`, last line): "som wij allenast under-" → "som ej allenast under-". This is the independent audit's reading, checked on an enlarged crop. The word is a two-minim Kurrent *e* followed by a dotted *j*, not *w*. Every *Wij* on these pages is capitalised, and the sentence goes on at 438L_01 with "…hålles utan och förökar…", giving "ej allenast … utan" (not only … but also). This is the only clear-text difference from the blind pass. The other `?`-flagged cursive words keep their blind-pass readings, among them "äfwenwäl?", "sedan?", "at?", "afswar?", "må?", "med?", "Wij?", "twifwels?", "medelst?", "nogsamt?", "händelsen?", "ända mest?", "underrättat?", "ömtåliga?", "hwilka?", "hwar? wilse?", "nu?", "så har?", "Excellencer?", "märkelige?", "åtwigne?", "kanske?", "hon? derföre? wunnit? ...?" and "ständeligen?".

**key_v3 → key_v4 upgrades (`key.tsv`, 665 entries) now read verbatim**
- 1030 *rnas* (was *as*): 434L_11 "turkaas" → verbatim "turkarnas" (1034 *a* + 1030 *rnas*); 434R_16 "[2209]eas" → "[2209]ernas".
- 2516 *ryska* (was *rysk*, ×8): 434L_16 "ryska r plenipotent", 434R_03 "den ryska", 434R_07 "de ryska", 434R_09 "ryska plenipotent", 434R_10 "det ryska hofwet", 435L_03 "de ryska affairerne", 436L_19 "ryska[1668]ens", 437R_05 "inge ryskas". Read as the key gives them even where the grammar wants *rysk*.
- 2020 *var* (was *war*, ×6): 434L_07, 434L_16, 435R_05 ("varit"), 435R_19, 436R_03 and 436L_07 (where 2020° + 1443 *de* gives "wärde"; the v/w fold makes this the same value).
- 2394 *san* (was a hole, guessed `[?sän]`): 435R_13 "sände" is now verbatim (a/ä fold); the guess is withdrawn in Swedish and English.
- 1508 *tze* (was the hole `[1508]`): 437R_06 "mötze" (perhaps *mötes* or *mötas*; kept verbatim, italic in English).
- 1063 *ra* (was *era*): 436L_03 "meera mod" → "mera mod".
- 1622 *r* (was *cre*): 435R_16 "ambassadesecreterarn" no longer decodes verbatim (mechanically "ambassadeserterarn"), so it is now the chunk's only marked repair, `ambassade{ser/secre}terarn`.
- 435L_09 1738 (key_v4 *ste*) stays clear text: it sits inside the clear phrase "med? 1738 /: som Wij? …", is listed in the verifier's `CLEAR_YEARS`, and reads naturally as the year 1738.
- The other key_v4 upgrades (2620 *storvizir*, 2172 *republique*, 1675 *om*, 2076 *tank*, 1067 *gd*, 1752 *ska*, 1588 *blo*) do not occur on these pages.

**key_v2 → key_v3 upgrades now read verbatim (no longer `[?…]` or `[NNNN]`)**
- New entries: 2109 *turk* (434L_05 "turkarna"; 434L_11 "turkaas"), 2241 *sadan* ("en sådan plenipotent"), 1584 *skri* (×4: underskrifvet, underskrif-wen, skrida, skrifvas), 2376 *hand* (×2: "händerna på porten", "frie händer"), 1493 *nce* (emportance), 1505 *pri* (par surprise), 2039 *noie* ("at det noie oss"), 1787 *blifva* (×2: "ofelbart blifva", "begynna … at blifva otålige"), 2220 *crime* + 2300 *tartar* ("de crimeska tartarerna"), 2799 *vinter* ("winter courser"), 2290 *manifest* ("manifester").
- Changed values: 1179 *bra* (was ies: "förbradde", was "föriesdde"), 1328 *rna* (was rne, ×9: turkarna, limiterna, deerna, händerna, orsakerna, uphofsmännerna, tartarerna, machterna, ryssarna), 1030 *as* (was rnas: "turkaas", "[2209]eas"; restored to *rnas* in key_v4, see below), 1273 *sk* (was ski: skäliga, upskuta, skäl), 2137 *mediat* (was nmediat), 1512 *dag* (was dagel), 1077 *upp* (was op: "uppnat", "uppfinnas"), 2927 *ord* (was or: "et enda ord"), 1573 *va* (was v: "miste wa", "allwa", "revangera" ×2), 1098 *conioncture* (was coniuncture), 2630 *nation* (was nationen: "nation i gemen", "ingen nation lidit"), 1322 *b* (was em: 436R_08 now verbatim "amb:", formerly "amem:"), 2729 *inter* (was er: "gemensamma interesse").
- Upgrades that leave a garbled word, kept verbatim without repair: "uppnat" (435L_03; 1077 carries an umlaut tick, so "öpnat" = öppnat was probably meant, but the key says *upp*), "miste wa", "allwa".
- The withdrawn guesses `[?turk]`, `[?skri]`, `[?nce]` and `[?pri]` are confirmed by key_v3, so none had to be changed in value.

**Groups dropped from key_v3 (strict zero-leakage), now marked as guesses**
- 435L_04 `1772` (key_v2 *mu*, raw EM *mun*): "sin [?mu]n för oss" (sin mun, "his mouth"). It is forced by "öppnat sin mun" and by 1748 = *n* after it.
- 436L_05 `1164` (key_v2 *ap*, from a single July 1740 gloss "approbation"): "welat [?ap]probera". It is forced by "approbera hans conduit".

**Guesses withdrawn to honest holes**
- 1689 (`[?commun]` → `[1689]`, 435L_06, 435R_15, 435R_17): the audit found it contradicted, since 439R_12 reads it as `[?go]d` and 432L_19/432R_04 leave it as a hole. "commun" and "go" cannot both be right, and nothing in key_v3 decides between them. It is now "[1689]icerat" / "[1689]ication" in both Swedish and English.
- 2965 (`[?kun]` → `[2965]`, 434R_08): the crop shows 2965, which is not in the key, and 423R_06 has "[2965]serna", where *kun* does not fit. "kunnat" is contextually likely (2955 = *kun*), but it is not a forced homophone, so it is left as "[2965]nat".

**Guess added for consistency with other chunks**
- 2247 `[?jalou]` (437L_18 "den [?jalou]sie som porten har för ryssland"): the same guess as 429L_13 ("obeskrifvelig [?jalou]sie") and 446L_16 ("[?jalou]sier och owänskaper").

**Remaining context guesses (20 words; each carried identically in Swedish and English)**
- Recurring: 1634 *ten* (tractaten ×5, öfwerintendenten ×3; also 439R, 440L, 444R), 1793 *eu* (Neuperg, onereuse ×2).
- Once here: 1048 *rd* (mord; also 420L, 427R, 446R), 1032 *ix* (Mirepoix), 1433 *ut* (utbetingat; the crop shows 1433, probably a clerk slip for 1483 = *ut*), 1825 *si* (melerade sig; the crop shows 1825, not 1225 = *si*), 2870 *sen* (kommo för sent), 2167 *under* (underrättade), 1602 *m* (förnämste; also 446R_14 "de[?m]"), 1772 *mu*, 1164 *ap*, 2247 *jalou*.

**Holes left on purpose (41 words), with notes only where context suggests something (not filled in)**
- `2317` (×3): probably the Emperor; guessed [?Kejsar] only in 426_429 and a hole in 418_421, 422_425, 430_433 and 438_441, so it is left as a hole here.
- `1768` (×3): reads *icke* elsewhere (438R_02, 440L_14), and that would suit "[1768] nogon säkerhet" and "kan således [1768] afstå", but the group is not in the key, so it is a hole.
- `1773` (×3), `1847` (conven-?), `2209`, `1681` (ministrar?), `2756` (sub-?), `1363`/`1227` (expedient?), `1462`, `1689`, `2965`, `1963`, `2126`, `1668` (×2), `2337`, `1937`, `2156`, `2568`, `2923` (crop: clearly 2923, not 2928), `1559`, `1085`, `1809`, `1853`, `2760`, `2106`, `2915`, `1739`, `2212`, `2465`, `1103`, `1010`, `2143`.

**Digits kept as written (verified on the crops in the previous pass)**
- 434R_06 2923, 434R_08 2965, 434R_15 1433?, 435L_01 1414? (= *ir*), 435L_03 1825, 437L_07 1363 and 437R_05/06 1602, 1462, 1508 are all as transcribed. 435L_18 2039 is now gloss-attested (*noie*). The overwritten 437L_03 1747?, 437L_08 1503? and 435L_13 2665? decode sensibly (f, di, kom).

**Garbled decodes kept verbatim and unrepaired:** "bederärt", "förbradde", "omhet", "plan ru på a", "mediat so", "fred sva tractaten", "ttt", "derfwa", "underskriftel", "hanlik wal nu säwa", "noie", "förkrade", "desawo rikra", "förha, llit", "förot", "näppe högen", "efterkom g plan", "miste wa", "allwa", "ryska r plenipotent", "inge ryskas", "mötze".
