# Höpken & Carlson, Secret Riksdag Relation, Constantinople 20/31 October 1740 — pages 446L–447R (Code 3)

Riksarkivet R0003582. Cipher decoded with `key.tsv` (strictly gloss-attested, 665 entries, built from 10,852 glossed groups) on `transcription_446_447.txt`; every departure is marked in `marked_446_447.txt`.
`verify_code3.py --chunk 446_447`: **PASS (EXACT PER-LINE MATCH: 0 unmarked departures, 4 ?-edits) [446_447]**. 68 lines, 473/484 groups attested (97.73%), 255 raw cipher words: 239 verbatim (222 excluding ?-digits), 5 repaired, 9 guessed, 2 holes (rejoined: 238 words, 222 verbatim, 205 excluding ?-digits). Words split across manuscript lines are broken with `-` at the exact line break in `marked_446_447.txt` and rejoined in `reading_446_447.md`.

Conventions (as in `marked_446_447.txt`): `[?x]` = context-deduced value for a group not in `key.tsv` (a guess; the English gives its gloss followed by the same Swedish token, e.g. `murder (mo[?rd])`); `[NNNN]` = unread group, left as a hole in the English as well; `{mech/read}` = marked repair where the key value does not fit; `{+x}` = letters the cipher does not give.

## Summary of pages 446L-447R

- **Grand Vizier and Reis Effendi (446L, cipher):** The Grand Vizier pretends friendship with the Reis Effendi, who does not trust such a friendship and keeps strengthening himself with the Seraglio's protection. A Porte minister tells the envoys that Yeghen Mehmed Pasha made the Reis Effendi dance (da[?ns]a) and this Grand Vizier makes him sweat, but the Grand Vizier is more likely to dismiss him as Reis Effendi than he is to dismiss the Grand Vizier as Vizier.
- **Rivalries (446L, cipher):** The jealousies ([?jalou]sier) between the ministers harm the empire, since each thinks only of his own preservation and his rival's downfall.
- **The Grand Vizier (446R, mostly cipher):** A sensible, able minister with a sound grasp of the empire's interests and fair knowledge of other powers. He hates the Russians, openly attacked the Russian peace when he was [2145], and was incensed at the murder (mo[?rd]) of the late Major [1963] Sinclair.
- **The Reis Effendi (447L, cipher):** Able and experienced but boundlessly greedy, which will bring his downfall; still, once paid, he does the service.
- **Other ministers (447L–447R):** Only the Defterdar, a Seraglio favourite, has credit; he looks for every means to save money, cut the establishment ([?stat]en) and enlarge the Sultan's treasury ([?skatt]kamare). Closing formula and signatures.

## Historical Notes (kept separate from the translation)

- `[2145]` (446R_11): unread title or office the Grand Vizier held before his elevation on 12/23 June 1740. Earlier in the same volume (image 370 left) the envoys name the new Grand Vizier *Nischangin Achmed Pascha, som förut war Kaimacan*, so the hole may stand for an office such as Kaymakam or Nişancı; it is left unread.
- `[1963]` (446R_16, also 417R_06): unread word before *Sinclair*. Contemporary Swedish usage often calls Major Malcolm Sinclair (murdered 1739) *Baron Sinclair*, though he held no baronial patent; it is left unread.
- `Storvizir`: `key.tsv` attests group 2620 as *storvizir* (in `key_v3.tsv` it was *stor*, which needed a marked repair `{Stor/Storvizir}` at each of the four occurrences). It is now read verbatim.

## Post-decode changes & doubts

**key_v4 upgrades applied (from `key_v3.tsv`, 605 → 665 entries):**
- 446L_08, 446L_11, 446L_12, 446R_17: 2620 = *storvizir* (was *stor*): all four `{Stor/Storvizir}` repairs → verbatim `Storvizir` (English `{Grand Vizier}` → Grand Vizier).
- 446R_12: 2516 = *ryska* (was *rysk*): `rysk{+a}` → `ryska` (verbatim; no supplied letters).
- 446R_11, 446R_17: 2020 = *var* (was *war*): same word under v/w folding (`war`, `warit`), still verbatim.
- 446R_02: 1870 = *t* (was *all*): mechanically *söt*, which gives no sense; the repair is now `sö{t/?ker}` (English {?seeks}). The repair stays, only its mechanical value changes.
- `marked_446_447.txt` now passes the strict per-line check: every word that runs across a manuscript line break is split there with `-`, e.g. 446L_01–02 `di-`/`ssi[?mu]lera`, 446L_08–09 `Effe-`/`ndin`, 446R_15–16 `af-`/`ledne`, 447L_16–17 `bespa-`/`ra`.

**key_v3 upgrades applied earlier (from `key_v2.tsv`):**
- 446L_04: 2241 = *sadan* (newly attested): `en [?falsk] wänskap` → `en sådan wänskap` (verbatim; English "false ([?falsk]) friendship" → "such a friendship").
- 446L_13, 446L_14: 1273 = *sk* (was *ski*), 1223 = *ed* (newly attested): `afski[?ed]` → `afsked` (verbatim). The mechanical spelling is *afsked*, not *afskied*: key_v3 1273 is *sk*, so no *i* is enciphered.
- 446L_15: 2460 = *vizir* (newly attested): `[?Vizir]` → `Vizir` (verbatim).
- 447L_02: 1218 = *ssion* (newly attested): `hufwudpa[?ssion]` → `hufwudpassion` (verbatim).
- 446L_02: 1772 (*mu* in key_v2) was dropped from key_v3 under the zero-leakage rule: `dissimulera` → `dissi[?mu]lera` (guess; English "dissemble (dissi[?mu]lera)").
- 446L_08, 446L_11, 446L_12, 446R_17: 2620 was *stor* in key_v3 (was *storvizir* in key_v2), so these were marked repairs `{Stor/Storvizir}`; key_v4 restores *storvizir* (see above).
- 446R_09: 1328 is now *rna* (was *rne*): `Ryssarne` → `Ryssarna` (verbatim; both are period forms).
- 447L_06, 447L_17: 2045 is now *penninga* (was *penninge*): `penninge{+r}` → `penninga` (verbatim; *penninga* is a normal period plural, so no insertion is needed).
- 446R_10: 1628 is now attested as *attaque* (a single gloss), but *för·attaque·rja* gives no sense. The crop clearly shows `1628'` followed by `1522` (the 5 has the same form as in `1597`), so the digits are kept and the group is marked as a repair: `för{attaque/?spö}rja` ("let be plainly {?perceived}"). Either the single gloss is wrong for this context or the encipherer slipped.
- 447L_18: 1311 = *fin* is attested, so the earlier reading's `[?fin]na` is now `finna` (verbatim), as in `marked_446_447.txt`.

**Digit changes in `transcription_446_447.txt` (all flagged with `?`):**
- 446L_10: blind `1956?` → `1958?` (*ko*, "kom"); the blind pass already doubted the 4th digit (6 vs 8).
- 446R_11: blind `1366?` → `1360?` (*ba*, "uppenba[?rt]"); 4th digit 6 vs 0 per the blind doubt.
- 446R_15: blind `1369?` → `1389?` (*af*, "afledne"); 3rd digit 6 vs 8 per the blind doubt.
- 447L_15: blind `2376?` → `2378?` (*med*, "alle medel"); 4th digit 6 vs 8 per the blind doubt.

**Clear-text fixes:**
- 446R_03: blind `efter?` → `ehuru` ("ehuru nyttige och berömlige de och wara månde"); the crop shows *ehuru* with a tick.

**Retained repairs and guesses:**
- 446L_05: `Sera{sta/gli}ens`: 1526 (*sta*) is clear on the crop, but the sense needs *Seraglien* (encipherer slip).
- 446R_02: `sö{t/?ker}`: 1870 (*t* in key_v4) gives *söt*, no sense; *söker* is forced by context.
- 447L_06: `ta{va/?ger}`: 1169 (*va*) does not fit; *tager* is forced by "när han tager penninga".
- 447L_10: `för {sva/si}g`: 1222 (*sva*) does not fit; *sig* is forced.
- Guesses for unattested groups: 1772 [?mu], 1729 [?ns], 2247 [?jalou], 1040 [?rt], 1602 [?m], 1048 [?rd], 2667 [?stat] (twice), 2266 [?skatt].
- Holes: 2145 and 1963 (see Historical Notes).
