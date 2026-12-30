# Bertram Philip Sigismund Albrecht graaf van Gronsveld, Dutch envoy at Berlin, October-December 1747: six dispatches in a reconstructed three-series numerical code

Status: already solved (contemporary office clear copies survive in the same folder; the 1747 cipher key itself was absent and the values used across these six letters are reconstructed here from the ciphertexts and clear copies, with split-key cross-dispatch and alphabetical permutation controls).

**Result.** Count van Gronsveld-Diepenbroick-Impel served as Envoy Extraordinary of the Dutch Republic to Frederick II of Prussia at Berlin during the closing year of the War of the Austrian Succession. Nationaal Archief, The Hague, 1.10.29 (Fagel papers), [inv. 3940](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/3940) holds six enciphered dispatches and postscripts from Berlin to Griffier Hendrik Fagel between 28 October and 28 December 1747 (19 enciphered pages, 4,301 code groups), together with contemporary clear copies made in Fagel's office. Because the original 1747 key sheet does not accompany the folder, we reconstructed the 463 key values used by these six letters (`key.tsv`), ran an initial blind split-key test before opening four held-out clear copies, later re-audited all 19 cipher pages digit by digit (including a 3600-px re-check of `0042`, every line of `slips.tsv`, and low-frequency codes across all 16 cipher scans, re-running the split-key controls on the revised post-audit files), and verified every reading mechanically (`decode.py --check`, `count.py --check`, and `replay.py`).

| document | scans (cipher) | code groups | words from key | what it says |
|---|---|---:|---:|---|
| Berlin, 28 Oct 1747 (P.S.) | 11R, 12L, 14R, 15L | 672 | 247 of 249 (0.992) | Dismissed Prussian cuirassier captain van der Dollen (a nephew of Field Marshal Schwerin) and officer van Pletz offer to serve the Republic and reveal Prussian cavalry methods |
| Berlin, 12 Dec 1747 | 17R, 18L, 20R | 548 | 216 of 224 (0.964) | Palatine and Bavarian efforts to obstruct Russian auxiliary troops in the Empire; Saxony's warning against hindering the Empress; Frederick's cooler displeasure; Count Podewils ill with kidney-stone colic after harsh words over the *Uitlegger* affair |
| Berlin, 19 Dec 1747 (P.S.) | 21R, 22L | 569 | 241 of 247 (0.976) | Headed with a clear warning to have only a trusted person decipher it; reports Frederick's guarded reception, the pro-French party pushing him back to war, and begs for urgent Anglo-Dutch action |
| Berlin, 23 Dec 1747 | 25R, 26L | 455 | 155 of 160 (0.969) | Field Marshal Schwerin summoned to Berlin and dining with Frederick; Frederick's gloomy mood; Andrié secretly advising Britain and the Republic not to lose heart |
| Berlin, 26 Dec 1747 | 28R, 29L, 31R | 740 | 314 of 323 (0.972) | Prussia plans to strike Vienna while the French army takes Maastricht (whose plans were sent from Berlin to France); urges recruiting dismissed Prussian officers and Count Seckendorff; whispered warning from a Prussian general that Marshal Saxe will take Zeeland unless defended with flatboats and galleys |
| Berlin, 28 Dec 1747 | 41R-43R | 1317 | 541 of 556 (0.973) | Detailed Prussian three-army war plan (Berlin 30 battalions, Prussia 20-25k, Neisse 40k); Olmütz, Brünn, and Vienna using Schmettau's 1741 map; Keith's map of Finland's frontier; Walrave's plan of Maastricht; Chanclos and Aylva; Keyserling, Golowkin, and Bernes on Russian and Austrian counter-moves |
| **all six** | **19 pages** | **4301** | **1714 of 1759 (0.974)** | |

Every word containing a clerk slip, omitted letter, omitted caret, wrong whole-word number, or unvalued code (`slips.tsv`) is bracketed in `*_reading.md` and counted strictly as a hole in `count.py`. On `docs/_replay.py`, all six dispatches reproduce with zero silent departures and zero dropped words.

## How the cipher works

The 1747 Berlin cipher is a numerical homophonic nomenclator in three distinct series (distinct from the later 1754 States General key of `gronsvelt1754`). `key.tsv` records only the 463 code values attested across these six letters; the full size of the original 1747 key sheet is not known because the key sheet itself does not survive in `inv. 3940`.

| series | notation | entries in `key.tsv` | structure |
|---|---|---:|---|
| 1. Letter/digraph alphabet | plain `1`-`200` (dot-separated) | 130 | Static homophonic substitution covering `a`-`z` plus digraphs `en` (`22, 33, 66, 95, 132, 150`) and `ij` (`6, 50`). No table switches occur across the six dispatches. |
| 2. Alphabetical word/syllable list | caret `^2`-`^733` (plus `_262`) | 277 | One-part alphabetical 18th-century Dutch list (`^2 aan` to `^733 ze`), using period spelling (`C` for `Coning / Coninglijke`, `S` for `Saak / Sal / Seer / Senden / Sijn / Soo / Soude`, and verb stems for `ge-` participles such as `^369 gehoort` under `H`, `^494 genomen` under `N`, and `^584 gezonden` under `S`). `_262` (`even`, on 43L.14) carries an underline instead of a caret and sits in its exact alphabetical slot between `^249 en` and `^268 Furst van`. Pairwise alphabetical concordance is 0.9904 (37,860 of 38,226 pairs; shuffled null mean 0.5012, z = +23.22, p < 0.002). Many entries double as syllables inside spelled words (`^244 eer`, `^388 in`, `^520 om`, `^622 te`). |
| 2b. Numerals, extra word, and Imperial/German entities | caret `^735`, `^737`-`^773`, `^778`, `^791`-`^978` | 36 | `^735 Zee-Mogentheden`, caret numerals `^737 een` through `^773 duisend` (`^742 vier`), one post-numeral word (`^778 geenen`, verified on 21R.15), and Imperial, Austrian, and German courts, estates, armies, and cities (`^791 Duitschland`, `^792 het Duitsche Rijk`, `^798`/`^799 de Keizerinne`, `^809 Keizerlijke Hof`, `^812 Keijzerlijke Troupes`, `^819 den Keizerlijken Extraordinaris Envoyé`, `^841 het Rijk van Oostenrijk`, `^855 Weenen`, `^870 Stenden van het Rijk`, `^872 Keurvorsten van het Rijk`, `^919 Keurvorst van Beijeren`, `^925 Beijeren`, `^930 Koning van Polen Keurvorst van Saxen`, `^934 Saxen`, `^941 Koning van Pruijssen`, `^942 Sijne Koninglijke Majesteit`, `^952 Pruijsse Troupes`, `^954 Pruissische Cavallerije`, `^958 Pruijssen`, `^961 Berlin`, `^978 Het Paltsische Hof`). |
| 3. Unmarked 3-digit non-German entities | plain `367`-`974` (no caret) | 20 | Political and military entities outside the German Empire—Dutch Republic, France, Great Britain, Sweden/Finland, and Russia—written with **no caret** (`367 de Maze`, `377 Staat`, `498 Holland`, `499 Zeeland`, `528 Maestrigt`, `563/564 Vrankrijk`, `566 den Koning van Vrankrijk`, `600 Minister van Vrankrijk`, `613 Frans Leger`, `742 Groot Brittannien`, `743 Engeland`, `856 Zweeden`, `892 Finland`, `917 Rusland`, `926 Minister van Rusland`, `932 Troupes`, `933 Russe Troupes`, `938 St. Petersburg`, `974 de Vereenigde Nederlanden`). Because these carry no caret, they never collide with `^377 ik hebbe`, `^498 niet`, `^499 nodig`, or `^742 vier`. |

Where Series 2 ends: the one-part Dutch alphabetical word list runs from `^2` (`aan`) through `^733` (`ze`). `^735` (`Zee-Mogentheden`) and the numeral block `^737`-`^773` follow immediately, then `^778` (`geenen`, verified at 4x zoom on 21R.15) sits between the numerals and the Imperial/German political list (`^791`-`^978`). On 17R.12, `^799` stands for `de Keizerinne` (confirmed by the contemporary office clear copy on scan 0018R), immediately adjacent to `^798` (`de Keizerinne` on 43L.10) inside the Imperial block.

Worked line, 28 December 1747, scan 43 left, line 9 (`1747dec28_transcription.txt`):

    ^675. 14. 45. 52.,  ^179. ^146.  ^247. 16. 17. 11. 48. 40. 45. 71. 74. ^183. ^441.  [16. on next line]
    voor  z   i   e     dat   bij de eerst e   h   o   s   t   i   l   e   de    marsch [e]

    ... voorzie, dat bij de eerste hostile demarsche ...

## Where the cipher differs from the contemporary clear copies

The mechanical decode recovers damaged text and exposes small encipherment slips smoothed over by Fagel's clerk:

- **28 December 1747 (scan 43L, line 9):** the cipher spells out `eerste hostile demarsche` ("first hostile move"). On the office clear copy (scan 40 right, line 13) a physical paper tear and hole destroys the text between `bij de eerst[...]` and `[...] de[m]arsche` (and damages `tegen` and `niet` in the lines below), so the cipher restores the lost word `hostile`.
- **28 December 1747 (scan 43L, line 14):** Gronsveld wrote underlined `_262` (`even`, followed by `^707 wel` = *even wel*, "nevertheless"). On scan 40 right, line 18, the 1747 clerk first decoded `262` as *Brunswyk* (the Series 3 value of unmarked `262`), struck *Brunswyk* out, and wrote `eeven` interlinearly above it.
- **23 December 1747 (scan 26L, line 4):** Gronsveld wrote `^32` (*aangewend*) where `^321` (*heeft*) was meant; on the clear copy (scan 26 right) the 1747 clerk noted `^32` above *heeft*.
- **28 October 1747 (scan 11R, line 4 and line 10):** on line 4 Gronsveld wrote `^288 ^431 ^588` (`geweest maar zijn`, omitting `is` and `Ed:` of the clear copy `geweest is, maer zijn Ed:`); on line 10 he wrote `^436` (*Majesteit*) by mistake inside *veldmarschalk*, which the office clerk silently wrote as *Veldmarschalk*.

## Held-out cross-dispatch validation and controls

**Important note on blind vs. post-audit files:** In the initial submission (commit `47fa881`), a training key (`key_train.tsv`: 127 letter codes and 190 caret codes, 317 entries) was frozen from 28 October Sheet 1, 23 December, and 26 December before opening the clear copies of 28 October Sheet 2, 12 December, 19 December, and 28 December (2,774 tokens). After the maintainer reviews of scans 17R and 0042, all 19 cipher pages were re-audited digit by digit (including 3600-px IIIF checks across all 16 cipher scans) after all clear copies had been seen, and `key_train.tsv` was revised accordingly (305 entries: 125 letter codes and 180 caret codes), alongside re-audited held-out transcriptions (2,773 tokens). **Accordingly, the current `control.py` / `control_results.txt` output reflects the post-audit revised `key_train.tsv` and re-audited transcriptions after clear copies had been seen, and is not a pre-inspection blind test.** Both sets of figures (current post-audit files and earlier pre-audit frozen files from commit `47fa881`) are reported side by side below (500 random permutations per test, seed `20261229`):

**Current post-audit revised files (`control_results.txt`, 305-entry revised `key_train.tsv`, 2,773 re-audited held-out tokens):**

| held-out text | tokens | real 4-gram cos | shuffled letter null (mean / max / z) | shuffled caret null (mean / max / z) | joint null (mean / max / z) |
|---|---:|---:|---|---|---|
| 28 Oct Sheet 2 | 339 | 0.4168 | 0.1699 / 0.2081 / +24.41 | 0.1984 / 0.3004 / +7.01 | 0.0906 / 0.1946 / +10.52 |
| 12 Dec 1747 | 548 | 0.6803 | 0.2977 / 0.3404 / +33.25 | 0.3883 / 0.4600 / +11.09 | 0.1664 / 0.2860 / +16.15 |
| 19 Dec 1747 | 569 | 0.7142 | 0.3861 / 0.4410 / +24.70 | 0.4310 / 0.5397 / +8.35 | 0.2315 / 0.3872 / +11.77 |
| 28 Dec 1747 | 1317 | 0.6864 | 0.3510 / 0.3934 / +27.38 | 0.3952 / 0.5034 / +8.86 | 0.2513 / 0.3539 / +13.30 |

**Earlier pre-audit frozen blind run (commit `47fa881`, 317-entry `key_train.tsv` frozen before opening the four held-out clear copies, 2,774 pre-audit held-out tokens):**

| held-out text | tokens | real 4-gram cos | shuffled letter null (mean / max / z) | shuffled caret null (mean / max / z) | joint null (mean / max / z) |
|---|---:|---:|---|---|---|
| 28 Oct Sheet 2 | 340 | 0.4113 | 0.1796 / 0.2128 / +25.39 | 0.1940 / 0.3025 / +6.83 | 0.0910 / 0.1993 / +10.21 |
| 12 Dec 1747 | 548 | 0.6669 | 0.3069 / 0.3614 / +31.90 | 0.3694 / 0.4530 / +9.81 | 0.1747 / 0.2686 / +14.64 |
| 19 Dec 1747 | 569 | 0.7094 | 0.3843 / 0.4521 / +24.07 | 0.4319 / 0.5321 / +8.30 | 0.2338 / 0.3641 / +11.69 |
| 28 Dec 1747 | 1317 | 0.6680 | 0.3543 / 0.3945 / +27.42 | 0.4022 / 0.4807 / +8.37 | 0.2674 / 0.3538 / +11.88 |

All twelve held-out permutation tests in both runs yield `p < 0.0020` (0 of 500 random permutations reach the real score). The separate one-part alphabetical concordance test on all 277 word-list entries (`^2`-`^733`, including `_262 = even`) in the current `key.tsv` gives 0.9904 versus 0.5012 +/- 0.0211 (`z = +23.22`, `p < 0.0020`; pre-audit 284-entry `key.tsv` in commit `47fa881`: 0.9877 vs 0.5014 +/- 0.0196, `z = +24.86`, `p < 0.0020`).

## Historical context

Bertram Philip Sigismund Albrecht graaf van Gronsveld-Diepenbroick-Impel (1715-1772) was dispatched by Stadtholder William IV and the States General to Berlin in late 1747 as the War of the Austrian Succession entered its decisive winter. After French armies overran Dutch Flanders and took Bergen op Zoom in September 1747, the Republic feared both a spring 1748 French siege of Maastricht (which indeed fell to Marshal Maurice de Saxe in May 1748) and a simultaneous Prussian re-entry into the war against Maria Theresa's Austria. Gronsveld's December dispatches report urgent intelligence from his Berlin contacts, including Count Keyserling (Russian envoy), Count Bernes (Austrian envoy), Prussian diplomat Andrié, and an unnamed Prussian general warning of Marshal Saxe's plans against Zeeland and of Frederick's mobilisation at Berlin, East Prussia, and Neisse.

## Source

Nationaal Archief, The Hague, 1.10.29 (Fagel papers), [inv. 3940](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/3940), scans 0001-0045 (open public-domain scans; no images are included here). The exact Nationaal Archief IIIF image URL (`.../full/3600,/0/default.jpg` for all 16 cipher scans and `.../full/1600,/0/default.jpg` for clear-only scans), pixel dimensions, and SHA-256 hash of every downloaded file are recorded in `sources.tsv` and `SHA256SUMS.txt`.

| document | cipher scans (reading order) | contemporary clear copy scans |
|---|---|---|
| 28 Oct 1747 (P.S.) | 0011R, 0012L, 0014R, 0015L | 0012R, 0013L |
| 12 Dec 1747 | 0017R, 0018L, 0020R | 0018R, 0019L |
| 19 Dec 1747 (P.S.) | 0021R, 0022L | 0022R, 0023L |
| 23 Dec 1747 | 0025R, 0026L | 0026R |
| 26 Dec 1747 | 0028R, 0029L, 0031R | 0029R, 0030L |
| 28 Dec 1747 | 0041R, 0042L, 0042R, 0043L, 0043R | 0039R, 0040L, 0040R, 0041L |

Inv. 3940 also contains a clear letter of 11 November 1747 (scans 0015R-0016R) and an undated office clear copy concerning Count von Podewils (scans 0033R-0034L) whose enciphered original is not in the folder.

## Who deciphered it before

- **The office of Griffier Hendrik Fagel (1747):** contemporary clear copies of all six dispatches survive in `inv. 3940` and are transcribed in `*_clear_copy.txt`.
- No printed edition of these six dispatches or reconstruction of the 1747 key was found in a short web search.

## Transcription doubts

- **Gronsveld's open-loop `8` (`8` vs `0`, `5`, `9`, `3`, `1`):** Gronsveld writes `8` as an open-topped loop that narrows at the top and is easily misread at small scale as `0`, `5`, `9`, or `3`. A full 19-page digit-by-digit re-audit on enlarged crops resolved every open-loop `8` confusion across all six dispatches (including `^978`, `^870`, `^48`, `68`, `81`, `98`, `^388` on 17R; `^872` on 18L.08; `^648` on 11R.01, 29L.12, and 41R.08; `^338` on 11R.02; `^588` on 12L.08; `128` and `88` on 31R; `28` and `48` on 43L).
- **Angular `4` vs `9` and `7`, and `3` vs `6`/`8`:** 3600-px 1-bit crops confirmed `^484` (`na`, all 8 occurrences—resolving all six earlier `^489` readings on 21R.01, 41R.04, 41R.14, 42L.09, 42R.03, and 43L.17), `^144` (`bij`, 28R.01, eliminating `^149`), `^324` (`Heer`, both 11R.01 and 14R.03, replacing `^329`), `^676` (`voor en al`, 12L.06, replacing `^696`), `^277` (`geen`, 42L.19, eliminating `^317`), `564` (`Vrankrijk`, 42R.03, beside `563` on 22L.07), `^511` (`of`) and `^189` (`der`) on 42L.09 (completing *verlof* and *beordert*, eliminating `^54`), `65` (`i`, 42L.13), `54` (`k`, clerk slip for `44 = f` in *che[f]s*, 42L.18), `61` (`i`, completing *zig*, 42L.20), `^567` on 42R.10 (left open `[?^567]` as a clerk slip for `^597 = zo`, while `21R.07`, `28R.14`, and `42R.16` are all verified `^597`), `60` (`e`, 43L.17), `^284` (`gemelde`, all four occurrences), `^364`, `^184`, `^799`, `^930`, `73`, `42`, `^369`, `130`, `^389`, `^641`, and `^812`.
- **Caret marks and omitted carets:** 3600-px inspection confirmed carets on `^455` (42L.07), `^958` (41R.06), and `^773` (43R.04), as well as `^33` (`af`, three times), `^55`, `^65`, `^129`, and `^855`, and confirmed that `856`, `892`, `917`, `926`, `932`, and `933` never carry a caret. Genuine scribal caret omissions (`455` three times on 17R.12, 18L.05, 29L.10; `2`, `236`, `312`, `337`, `396`) are transcribed verbatim without carets and counted as holes in `slips.tsv` and `count.py`.
- **12 December 1747, scan 18L, line 15 (`^88.`):** Two open-loop `8`s under a caret (`^88.`), where the clear copy reads *als voorlede week* before `25. 16. 8. 52.` (`lede`). Left unvalued in `key.tsv` and counted as an open code.
- **28 December 1747, scan 42L, line 12 (`179.`):** Unmarked `179.` (no caret) after `58. 52. ^190.` (`zeder-`) where clear copy has *zedert*. Left unvalued in `key.tsv` because a single occurrence cannot distinguish an unattested Series 1 homophone for `t` from an omitted-caret slip for `^179` (`dat`).
- **26 December 1747, scan 29L, line 14 (`93. 105. 104. 98. 95.`):** The first figure is `93` (`v`) and the second is clearly `105` (`p`), making *v[o]lgen* a genuine one-group slip for `112` (`o`).
- **23 December 1747, scan 25R, line 18 (`22.`) and 28 December 1747, scan 43L, line 12 (`49.`):** Enlarged crops confirm the ink reads `22.` (`en`) in *geintenti[o]neert* and `49.` (`u`) in *o[o]k*; both are preserved verbatim and counted as genuine writer slips.

## What was checked

- All 19 enciphered pages were transcribed and re-audited on Nationaal Archief IIIF scans (upgraded to `3600` px wide JPEGs for all 16 cipher scans; URLs and hashes in `sources.tsv`). The four held-out texts were initially transcribed and decoded with the pre-audit frozen `key_train.tsv` (commit `47fa881`) before their clear copies were opened; both `key_train.tsv` and the held-out transcriptions were later updated during the post-review 19-page ink re-audits after all clear copies had been seen.
- Following AI-drafted maintainer reviews of scans 17R and 0042, all 16 cipher scans were inspected at 3600-px resolution, checking every line of `slips.tsv`, every occurrence of `^489`, `^597`, and `567`, and all 1-2-occurrence codes and alphabetical outliers in `key.tsv`.
- `decode.py --check`, `count.py --check`, `control.py`, and `docs/_replay.py gronsveld1747 --check` all pass with zero silent departures and zero dropped words.
- No person has compared the numbers with the images (AI-drafted maintainer reviews spot-checked scans 17R and 0042 against the Nationaal Archief images; the other 17 cipher pages were not inspected in review).

## Remaining gaps

- 5 unvalued single-occurrence codes (`^88` on 18L.15 for *als voor*, `179` on 42L.12 for *t* in *zedert*, `291` on 41R.15 for *Weenen*, unmarked `312` on 15L.05 for *hebbe* beside `^311 hebbe`, and `^567` on 42R.10 for *zo*, likely a 1747 clerk slip for `^597 = zo`) - blocker: open-codes; none can be confirmed without the original 1747 key sheet.
- 4 caret-series codes written without a caret on 6 tokens (`455` three times on 17R.12, 18L.05, 29L.10; `236` on 31R.07; `337` on 28R.17; `396` on 42L.01), plus 34 other bracketed words affected by encipherer slips, omitted letters, or wrong whole-word numbers (all catalogued in `slips.tsv`) - blocker: open-codes; the written figures are plain on the 3600-px scans, so the intended wording comes from context and the contemporary clear copies.
- Undated contemporary clear copy concerning Count von Podewils on scans 0033R-0034L of inv. 3940 - blocker: needs-physical-access; no enciphered sheet accompanies this clear copy in the scanned folder.
