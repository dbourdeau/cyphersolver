# Reading of bare Code 3 pages 430L-433R (Riksarkivet R0003582, Höpken & Carlson, Secret Riksdag Relation 20/31 Oct 1740)

Sources: `transcription_430_433.txt` (the blind pass with no digit changes; clear-text fixes logged below), `marked_430_433.txt` and `key.tsv` (665 entries, built from 10,852 glossed groups).
`verify_code3.py --chunk 430_433`: **PASS (EXACT PER-LINE MATCH: 0 unmarked departures, 0 ?-edits) [430_433]**; 1739/1804 groups attested (96.40%), 947 cipher words: 877 verbatim, 6 repaired, 11 guessed, 53 holes.

## Summary of pages 430L-433R

- **The Russo-Ottoman peace (Belgrade, Sept 1739).** The envoys defend themselves against the charge of being kept out of the peace. The Porte had written through the Grand Vizier's own letters that it would not make peace without Sweden. Then it signed with Russia before Sweden's full powers arrived, through ministers known for their greed, above all the Reis Effendi, who ran all affairs.
- **Money and mediation.** Russia's large sums of money bought the peace and sped it up. A negotiator (*negociaturen* [1302]angioni, later "Cangioni", a Russian assessor) brought cash and an open credit with full powers. The peace was "coloured" by France's mediation, and the French ambassador (Villeneuve) took up Russia's interest.
- **Suspicion of the French ambassador.** From 1737 the envoys had asked for orders and warned the King and the Chancery College. The French ambassador's manner changed: from his earlier confidence he grew reserved. He wrote to Russia, sent a French officer there, and wanted no reliable witness of his doings.
- **Conferences and denials.** At the end of 1738 conferences were opened between the ambassador and Ottoman commissioners. The envoys asked the ambassador, and through their dragoman the Grand Vizier, whether Sweden's interest would be included and were told it came "too late". Through the Swedish minister in Vienna they learned the ambassador had written there blaming Sweden for blocking peace. The English ambassador showed them Villeneuve's letter of 7 Sept (New Style) announcing the peace.
- **Austria and the Ottoman camp.** The new Grand Vizier called the peace a surprise that the French ambassador had obtained. The Viennese court's sudden change of system (Neipperg's signing of the treaty) was said to be to blame. The French ambassador had written to friends in Marseille that he hoped to conclude the Russian peace soon. Ottoman people who had been in his suite reported things about Neipperg and Russia's affairs.

## Post-decode changes & doubts

**Digit changes in `transcription_430_433.txt`: none** (the checker reports 0 ?-flagged digit edits). The blind pass is unchanged.

**Clear-text fixes (applied the same way in `transcription_430_433.txt`, `marked_430_433.txt` and `reading_430_433.md`):**

- **430L_02** `hemlt?` → `samt` (`p430_L_top.jpg`: long-s + "amt", clearly "samt").
- **430L_11** `det hör? uppenbar?, nemligen? att` → `at här uprepa, nemligen? at` (`p430_L_top.jpg`/`p430_L_bot.jpg`). The words are "at här uprepa" with a superscript correction over "här". The word before "Eders" is "at", not "att". The sentence now reads "omständigheter hwilken? Wij förbiuda oss at här uprepa" ("which we forbear to repeat here").
- **`Dij` → `Wij`, all 15 occurrences on 14 lines** (430L_10, 430L_13, 430R_08, 430R_14, 431L_05, 431L_10, 431L_19, 431R_03 ×2, 431R_13, 431R_17, 432L_02, 432L_17, 432R_14, 433R_02). On the crops (`p430_L_top`, `p430_R_bot`, `p431_R_top`, `p432_L_bot`), the clerk's capital W has a looped left stroke that looks like a D. "Wij" (we) is also the only reading that makes sense: "hwarom Wij och hade den nåden", "Så kunna Wij". The English now says "we" where the old version said "they".

**Earlier key_v3 upgrades, still read verbatim:** 1584 `skri` (underskrifven, skrifvit, skrifvet ×2); 1505 `pri` (Printz, surprise); 1545 `per` (Neuperg); 1873 `entreti`; 1755 `bo` (431L_13 "bo-ra" = böra; 433R_14 "borian" = början); 2858 `krig` (kriget); 2241 `sadan` ×4; 2377 `herr` ×2; 1787 `blifva`; 1241 `exped`; 2307 `offic` ×2; 1800 `il` (marseille); 1912 `yr` (yrkade); 1223 `ed` (eder); 2638 `nam` (namn); 1043 `consul`; 1272 `o` (omöieligit); 1322 `b` (amb:); 1652 `ng` (gå-ng); 2045 `penninga`; 1328 `rna`; 1179 `bra`; 1077 `upp`; 2137 `mediat`; 1273 `sk` (skälet); 2927 `ord` (et ord om).

**key_v4 upgrades on these pages, now read verbatim (key_v3 → key_v4):**

- 2620 `stor` → `storvizir` (430L_03 "storvizirers", 432R_07, 432R_08).
- 2076 `tian` → `tank`: 431R_06 is now verbatim "misstanka" and 432L_04 "[?mi]sstanka" (the old "misstiana" is gone).
- 1622 `cre` → `r`: 430L_15 "berättelser", "entretianckr" at 430R_04, 432L_05 and 432L_08 (matching the existing "entretianckr" at 432L_16).
- 1675 `men` → `om`: 431L_01 "om den samma", 431R_16 "ombrageto-go" (= ombrage togo, "took umbrage"), 432R_05 "honom" (the old repair `hon{men/om}` is gone), 433L_19 "tracta[1634]om".
- 1051 `dr` → `dro` and 1424 `ogue` → `gue`: 430L_15 "androm" (the old repair `{andrm/androm}` is gone), 430R_02 and 433R_03 "drogue-".
- 2394 hole → `san` (431R_18 "sanda", i.e. sända); 1508 hole → `tze` (432L_02 "hofvetze"); 1067 hole → `gd` (433R_10, "la-gd" = lagd); 1949 hole → `ur` (430R_15 "negociat-uren").
- 1069 `uti` → `y` (430L_06 `nöyactige` = *nöjaktige* "satisfactory"; only the preceding `förnne` remains unexplained).
- 1679 `cki` → `ki` (430L_02 "tilkian"); 2525 `ne` → `nne` (430L_06, 430L_08); 1412 `p` → `pp` (430L_18 "näppeligen", 433R_15 "hoppades"); 2516 `rysk` → `ryska` ×4; 1045 `dige` → `gre` (431L_06 "någre"); 1063 `era` → `ra` (432R_15 "sur[?pre]nerade"); 2020 `war` → `var` (no change in reading after v/w folding).
- 1030 `rnas`, 2172 `republique`, 1612 `ot`, 1184 `us` and 1727 `dechiffrera` do not occur on these pages.

**Repairs (marked `{mech/read}`):**

- 430R_16 `{upppet/öppet}`: 1776 `et`, then 1077' `upp` + 1345 `pe` + 1370 `t`, gives "upppet" for "öppet".
- 432L_19 `reside{consul/ra}nde`: the `1043?` group is overwritten (3 over 5 on `p432_L_bot.jpg`). 1043 = `consul` gives nonsense, while the context needs "residerande". This is a clerk slip, marked as a repair instead of a digit change.
- 432R_07 `{behag/dro}guement`: 1061 is clearly 1061 (`behag`) on the crop. "drogue-" is 1051 1424 at 430R_02 and 433R_03, so this is a slip for 1051 `dro`.
- 433R_03 `ambassade{ser/secre}terarn`: with 1622 now `r`, the key gives "ambassadeserterarn"; the sense is "ambassadesecreterarn". 1622 here fits the old `cre` value, so this is marked as a repair, not silently read.
- 433L_10 `de{nnd/nn}es` and 431R_01 `al{ll/l}a` are unchanged.
- Removed as obsolete: `{andrm/androm}` (430L_15), `hon{men/om}` (432R_05), `drogue{ment/man}` (433R_03 now verbatim "droguement", as at 432R_07).

**Holes:**

- **1689** (432L_19, 432R_04): `fin[1689]` in both Swedish and English; "fingo" is plausible but has no gloss support.
- **1768** (433L_07) stays the hole `[1768]`.
- Holes filled by key_v4: 1949, 2394, 1508, 1067 (see above). 1738 at 432L_05 is the clear year "1738.", not a cipher group.

**Guesses still kept (unattested in key_v4, forced by context, carried as the same `[?guess]` token in Swedish and English):** `[?cha]` 1035' (chagrin), `[?xa]` 1546 (Alexander Ghika), `[?ob]` 1092 (obligationer), `[?mi]` 1961 (clearly 1961 on the crop; a slip for 1951 `mi`), `[?commis]` 1060 (commissarier), `[?Wien]` 2519 ×3, `[?pre]` 1446 (a slip for 1445 `pre`), `[?skri]` 1684 (433L_15; a slip for 1584 `skri`), `[?rt]` 1040 (hört). Every `[NNNN]` hole in `marked_430_433.txt` appears as the same `[NNNN]` in the English.

**Doubts:**

- 430L_06 `förnne nöyactige` (2525 `nne`, 1069 `y`): `nöyactige` = *nöjaktige* ("satisfactory"); the preceding `förnne` remains unexplained.
- 432L_02 "ryska hofvetze interesse" (1508 `tze`): the sense is "the Russian court's interest" (hofvets); `tze` here is unexplained.
- `entreti anck r` (1873 1990 1622) is surely French *entretiens* (conferences); 1990 `anck` is weakly attested.
- 432R_02 "för herr erhållas" (2377 = herr): the sense is "could be obtained", and `herr` here is unexplained.
- 430R_15 "brat" (1179 `bra` + 1354 `t`) is presumably "bracht/brakt" (brought).
- 2317 is probably "Kejsaren" (the Emperor) and 2810 probably "Belgrad"; 2126 before "Neuperg" is probably "Grefve"/"General". All three are left as holes.
- 433L_15 "ändra" could also be read "under" ("skulle under[?skri]fva"); it is kept as "ändra".

## verify_code3.py result

```
PASS (EXACT PER-LINE MATCH: 0 unmarked departures, 0 ?-edits) [430_433]
  Lines: 152 | Groups: 1739/1804 (96.40%, raw=96.78%)
  Raw words: 947 | Verbatim: 877 (92.6%) | No-?: 866 (91.4%) | Rep: 6 | Guess: 11 | Holes: 53
  Rejoined:  885 | Verbatim: 815 (92.1%) | No-?: 804 (90.8%)
```
