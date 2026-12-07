# Höpken & Carlson, secret relation of 20/31 October 1740 — Code 3, pages 426L–429R

Sources: `transcription_426_429.txt` (post-decode copy of the frozen blind pass), `marked_426_429.txt`, key `key.tsv` (665 strictly gloss-attested entries, built from 10,852 glossed groups), mechanical decode `decryption_426_429.txt`.
Mechanical check: `verify_code3.py --chunk 426_429 --write-decryptions` → `PASS (EXACT PER-LINE MATCH: 0 unmarked departures, 1 ?-edits) [426_429]` — 1788/1845 groups attested (96.91%), 945 cipher words: 879 verbatim, 12 repaired, 29 guessed, 25 holes.

Conventions (identical in the Swedish reading and the English translation): `[?xxx]` = context guess for a group not in `key.tsv` (in English written `[?xxx: gloss]`, the Swedish guess first); `[NNNN]` = unread group, never filled in; `{mech/read}` = repair of a key value; `{+x}` = supplied letters; a trailing `?` on a clear word = uncertain reading of the clear text. Everything else is either clear text or read verbatim from the key. Square brackets are used only for `[?xxx]` guesses and `[NNNN]` holes.

## Summary of pages 426L-429R

- **The [?Kejsar] (Emperor) and the Porte.** The [?Kejsar] will regret having joined this "unfortunate" krig (war) for Russia's sake; he has lost his standing at the Porte. Border disputes arise daily, and the present [2423]e ambassador is received worse than his predecessors, while the Turkish ambassador presents himself haughtily in [?Wien]. The Turks say they lost the two previous wars because those wars were begun against treaties and against the equity of their storvizirer (Grand Viziers), so that [2851]danckn stood by the enemy; this time, attacked by the [?Rom]erska [?Kejsar], they expected to win, and the [2423]e themselves admit the Turks' unprecedented valour. (Editorial note: the Kejsar is presumably Emperor Charles VI and the last war the Austro-Turkish war of 1737–39 ended at Belgrade; these identifications rest on context guesses, not on the key.)
- **The Republique ([2010]).** This republic once kept the Porte busy while it held Candia and [?Cy]pern; now, reduced in borders and rikedom (wealth) and weakened in the last war, it is held in contempt, but because it refused the [?Rom]erska [?Kejsar]'s request to join the war it is treated somewhat better; its ambassador still settles border quarrels with presents and money. (Editorial note: Candia and Cyprus point to Venice; 2172 *Republique* is now attested in key_v4, but 2010 is not in the key.)
- **Pohlen (Poland, now attested).** The Porte pays little attention to the "Republiquen Pohlen", weakened by internal quarrels. It dislikes the Russians' free entry into Poland since the [?död] (death) of King [?Au][?gu]sti the Second, but blames it on Polish weakness and on the friendship between the Russian and Dresden courts, as it learns through correspondence with Polish magnates. The Porte's "sio" (unclear) are heard wishing that Poland could regain [?U]kraine. The Porte's present coolness towards Poland is policy: it serves to delay the exchange of embassies with Russia (which would have to cross the Republique's territory) and to excuse the minister who, in the last peace with Russia, [1637]tzeligen [1938]nerat Poland's interest; that peace rested on corruption and Russian money. (Editorial note: "Augustus II" (d. 1733) and "Stanislaus" are historical identifications; "Stanislai" is clear text, "Au-gu-" is guessed.)
- **Russia at the Porte.** Russia is the most hated and despised neighbour. Formerly no Russian minister could reside; only one could stay with the Chan of the Tartars (now attested). After the [2019]ska and [2709]ska ambassadors had acted as Russia's advocates since the Carlo[?witz] negotiations, the [?Pru]tska peace allowed a Russian resident to stay permanently; the last peace concluded at [?Belgrad] provides for solemn embassies and a minister of whatever [1100] Russia wishes. Russia's rise has added an indescribable [?jalou]sie to the old hatred, and the Ossman Ki[1795]has blamed for the [?Pru]tska treaty is the most hated man here. (Editorial note: the 2019/2709 ambassadors are perhaps the English and Dutch mediators of Carlowitz (1699), and Ki[1795]has perhaps a kâhya (Kiahia); both are unread groups.)
- **The envoys' assessment.** Foreign ministers had worked for such a project, which would have been carried out had the persian war not kept the Porte busy and had Russia not attacked first. The best opportunity to carry out a sådan (such) plan was last year, when the Porte ended its krig with the [?Rom]erska [?Kejsar] so advantageously. The envoys begin listing the reasons for the "unexpected" peace; the first ([2049]) concerns the Porte's position in carrying out a plan to push Russia back within its old borders.

## Post-decode changes & doubts

**Digit changes (all keep `?` in `transcription_426_429.txt`)**
- 429L_02: `1783` → `1785?` (1785 = *efter*). The crop shows a 5 in the last place. This gives "blef efter den [?Pru]tska freden". This is the only digit changed from the frozen blind pass.

**Clear-text fixes against the frozen blind pass (crop re-check; applied identically in `transcription_426_429.txt`, `marked_426_429.txt` and `reading_426_429.md`)**
- 426L_18: "nödvändigt" → "märkeligit?". 426L_19: "Kriget?" → "knapt?".
- 427R_04: "sändebud?" → "särdeles?". 427R_13: "inrikt?" → "warit?".
- 428L_02: "öfverligit?" → "önskeligit?". 428L_04: "Zanda?" → "Tanka?". 428L_09: "förvärfvar?" → "härrörer?".
- 428R_03: "emellan?" → "nemlig:?". 428R_12 and 428R_13: "från?" → "skal?".
- 429L_15: "dementi?" → "menniska?". 429L_16: "fördelaktig" → "förhatlig". 429L_18: "Minister" → "Ministrer".
- These 15 words are the only clear-text differences from the blind pass. Still doubtful and left as in the blind pass: 426L_08 "ombrela?", 426R_15 "Wi? Bestunde?", 426R_17 "hemlighet", 426R_18 "afsomnade?", 427R_06 "illa? utan?", 427R_12 "sändt?", 427R_16/17 "intet?" and "på det nu, gärdes?", 429L_06 "nu? allmänst?", 429R_01 "ehuruwäl?" and "skyldighet?". The "c:" after *dag* (426L_09, 427L_18) is clear text as written; perhaps "dagl:" (= dagliga), but this was not changed.

**key_v3 → key_v4 upgrades now read verbatim (no repairs, guesses or holes left for them)**
- 2172 *republique* (6×: 426R_15, 427L_02, 427R_01, 427R_03, 428L_14; was the guess `[?Republique]`), 1588 *blo* (426L_02 "han blott"; was the hole `[1588]tt`), 2620 *storvizir* (426R_04 "des storvizir-er"; the repair `{stor/storvizir}` is dropped), 1030 *rnas* (428L_13 "machternas"; the repair `machte{+rn}as` is dropped), 1458 *envoye* + 1622 *r* (428R_15 "envoyer"; was "oyecre"), 1067 *gd* (2×, "missnögd"; was the guess `[?jd]`), 2394 *san* (428R_01 "i san-ning"; was a hole), 1508 *tze* (428L_19 "[1637]tzeligen"; was a hole), 1752 *ska* (429R_19 "räcskar[2814]"; was a hole).
- Changed values read as the key now gives them: 1412 *pp* (426R_13 "tapperhet"), 1622 *r* (426R_14 "[1516]r", was "[1516]cre"), 2525 *nne* (6×; glossed once as *henne*; "emot nne", "satt nne ut", "försvagat nne", "förekommit nne", "angri[?pi]t nne"), 2516 *ryska* (7×; "det ryska hofvet", "ryska penninga", "någon ryska minister", "ryska hofvet", "den ryska sidan"), 1679 *ki* (429L_16 "Ossman Ki[1795]has", was "Cki"), 2020 *var* (4×; same reading after folding v/w).
- 429L_03: 2516 *ryska* followed by the separate group *r* gives "ryskar resident"; the redundant *r* stays marked as a repair: `en ryska{r/} resident`.
- 1675 *om*, 1238 *altid*, 1949 *ur* and 1448 *de* are new in key_v4 but do not occur in this chunk.
- The two bracketed English grammar fillers ("leave", "we have") are now plain English, the editorial notes in the summary are in parentheses, and the ellipsis marks at the start and end of the reading and translation are removed, so square brackets are used only for `[?xxx]` guesses and `[NNNN]` holes.

**key_v2 → key_v3 upgrades now read verbatim (no longer guessed or holes)**
- 2858 *krig* (11×), 2109 *turk* (3×), 2369 *pohlen* (7×), 2608 *sidst* (6×; "sidsta" replaces the guess "sista"), 1488 *bo* (3×), 2241 *sadan* (4×), 1603 *di*, 1152 *divers*, 1223 *ed*, 2331 *gammal* (2×; "efter gammal vanligheten", "detta gammal hatet", left unrepaired), 2399 *chan*, 2300 *tartar*, 1584 *skri*, 1260 *ak*, 2338 *resident*, 1787 *blifva*, 1800 *il*, 1458 *oye*, 2639 *sio*.
- Changed values: 2630 *nation* (was nationen), 1512 *dag* (was dagel), 1273 *sk* (was ski), 1328 *rna* (was rne), 2620 *stor* (was storvizir), 1179 *bra* (was ies), 1755 *bo* (was borahafv), 2045 *penninga* (was penninge), 2786 *villia* (was a), 1077 *upp* (was op), 1676 *ex* (was x), 1030 *as* (was rnas), 1148 *tfa* (was fa).
- The 1603 and 1488 notes from the previous pass ("clerk slip", "context guess") are withdrawn: both are now gloss-attested.

**New repairs forced by the key_v3 values**
- 426L_10 `grantze-sk{+i}llnaderna` (1273 is now *sk*). 426R_04 `des {stor/storvizir}er` (2620 is glossed StorVizir 6 times out of 12 in key_v3's "other" column; "stor-er" is not a word). 427R_14 `{upp/op}ponera` (1077 *upp* + 1712 *po*). 428L_12 `utvä{ex/x}li[?ng]en`. 428L_13 `machte{+rn}as` (1030 is now *as*). 428R_13 `en {tfa/få} vara` (1148 *tfa* is a single gloss). 429L_03 `rysk {r/}resident` (the separate *r* before 2338 *resident* is redundant).
- Kept from before: `inbo[?rd]es` (now no repair, only 1048 guessed), `{i/chri}stne`, `puissancer{i/s} ministerne`, `{nn/in}om`, `bo{o/}`, `ursä{+k}ta`, `tan{+k}ar`, `po{+l}ska`, `var{+a}`.

**Guesses withdrawn to honest holes (they contradicted other chunks or were not forced)**
- 1588 (`[?blo]tt` → `[1588]tt`): read *ma* at 424L_14.
- 2423 (`[?kejserlig]e` → `[2423]e`, 426L_12 and 426R_12): read *lill* (lilla Valachiet) at 418R_15.
- 1768 (`[?aldrig]` → `[1768]`): read *icke* at 438R_02 and 440L_14.
- 1729 (`te[?rr]itori`, `co[?rr]uption` → `[1729]`): read *ns* at 446L_10 and a hole at 421L_01.
- 1040 (`hö[?r]de` → `hö[1040]de`): read *rt* in four other chunks, which does not fit "hörde".
- 2391 (`för[?må]as` → `för[2391]as`): read *hjelp* at 421L_07.
- 2639 `[?ministrer]` is withdrawn: key_v3 attests 2639 = *sio* (single gloss), read verbatim ("Portens sio"), meaning unclear.

**Digits kept as written (verified on the crops)**
- 426R_04 `1604` (not in key; 1504 = *ig*): kept as `bill[?ig]heten`. 1604 is a hole at 425R_07 and 438R_08, not a different value.
- 428L_08 `1964?`: third digit 6 or 5 (1954 = *at*); guessed `[?At]`. 428L_12 `1532?`: 1532 or 1552 (= *ng*); guessed `[?ng]`. 426R_12 `1271?`: hole.
- 429R_18 `1926?` (= *nn*): runs off the right edge; repaired `{nn/in}om` (1928 = *in*), digit not changed.

**Remaining context guesses** (all marked `[?xxx]` in both Swedish and English; checked against all other chunks, none contradicts a different reading elsewhere)
- Recurring: 2317 Kejsar (7×; holes in other chunks), 2060 Rom (3×), 2101 puissan (2×, also 438R_15), 1801 Pru (2×). (2172 Republique and 1067 are now attested in key_v4 and no longer guessed.)
- Once here: 2519 Wien (also 432L_18, 433L_12), 1811 witz (also 425R, 441L), 2810 Belgrad, 1044 Cy, 1955 Au, 1288 gu (also 444R_19), 1826 död, 1264 U, 1671 r, 1770 um, 1048 rd, 1604 ig, 1532 ng, 1964 At, 2247 jalou (also 446L_16), 1587 bri (also 424R_05, 438R_03, 442L_13), 1425 pi.
- Holes left on purpose: 2010, 2851, 1987, 2019, 2709, 1938, 1795, 1100, 1610, 2405, 2156, 2049, 2814, 2826, 1637, 1664, 1282, 1516, 1271, plus the demoted 2423, 1768, 1729, 1040, 2391. (1588, 1508, 2394 and 1752 are now attested in key_v4.)

**Verbatim forms left unrepaired though odd**
- "anckn", "öfvervagade", "alld", "saifierad", "kunr", "afvo", "dag c:", "gammal" before a definite noun, "nations villia", "vatil lå vara" (427R_07: 1800 *il* gives "vatil"; meaning unclear), "Portens sio", "nne" (2525, for *henne*), "någon ryska minister", "räcskar" (429R_19; meaning unclear).
