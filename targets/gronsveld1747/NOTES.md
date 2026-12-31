# Bertram Philip Sigismund Albrecht graaf van Gronsveld, Dutch envoy at Berlin, October-December 1747: six dispatches in a reconstructed three-series numerical code

Status: already solved (contemporary office clear copies survive in the same folder; the 1747 cipher key itself was absent and the values used across these six letters are reconstructed here from the ciphertexts and clear copies, with split-key cross-dispatch and alphabetical permutation controls).

**Result.** Count van Gronsveld-Diepenbroick-Impel served as Envoy Extraordinary of the Dutch Republic to Frederick II of Prussia at Berlin during the closing year of the War of the Austrian Succession. Nationaal Archief, The Hague, 1.10.29 (Fagel papers), [inv. 3940](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/3940) holds six enciphered dispatches and postscripts from Berlin to Griffier Hendrik Fagel between 28 October and 28 December 1747 (19 enciphered pages, 4,301 code groups), together with contemporary clear copies made in Fagel's office. Because the original 1747 key sheet does not accompany the folder, we reconstructed the 464 key values used by these six letters (`key.tsv`), ran an initial blind split-key test before opening four held-out clear copies, later re-audited all 19 cipher pages at 3600-px IIIF resolution — including a blind second copy of the numbers alone across all 15 remaining pages (without the key or clear text), scripted token-by-token comparison against the files, and scan verification of every difference (`work/readers.tsv`) — and verified every reading mechanically (`decode.py --check`, `count.py --check`, and `replay.py`).

| document | scans (cipher) | code groups | words from key | what it says |
|---|---|---:|---:|---|
| Berlin, 28 Oct 1747 (P.S.) | 11R, 12L, 14R, 15L | 672 | 241 of 249 (0.968) | Dismissed Prussian cuirassier captain van der Dollen (a nephew of Field Marshal Schwerin) and officer van Pletz offer to serve the Republic and reveal Prussian cavalry methods |
| Berlin, 12 Dec 1747 | 17R, 18L, 20R | 548 | 214 of 224 (0.955) | Palatine and Bavarian efforts to obstruct Russian auxiliary troops in the Empire; Saxony's warning against hindering the Empress; Frederick's cooler displeasure; Count Podewils ill with kidney-stone colic after harsh words over the *Uitlegger* affair |
| Berlin, 19 Dec 1747 (P.S.) | 21R, 22L | 569 | 234 of 247 (0.947) | Headed with a clear warning to have only a trusted person decipher it; reports Frederick's guarded reception, the pro-French party pushing him back to war, and begs for urgent Anglo-Dutch action |
| Berlin, 23 Dec 1747 | 25R, 26L | 455 | 154 of 160 (0.963) | Field Marshal Schwerin summoned to Berlin and dining with Frederick; Frederick's gloomy mood; Andrié secretly advising Britain and the Republic not to lose heart |
| Berlin, 26 Dec 1747 | 28R, 29L, 31R | 740 | 312 of 323 (0.966) | Prussia plans to strike Vienna while the French army takes Maastricht (whose plans were sent from Berlin to France); urges recruiting dismissed Prussian officers and Count Seckendorff; whispered warning from a Prussian general that Marshal Saxe will take Zeeland unless defended with flatboats and galleys |
| Berlin, 28 Dec 1747 | 41R-43R | 1317 | 541 of 557 (0.971) | Detailed Prussian three-army war plan (Berlin 30 battalions, Prussia 20-25k, Neisse 40k); Olmütz, Brünn, and Vienna using Schmettau's 1741 map; Keith's map of Finland's frontier; Walrave's plan of Maastricht; Chanclos and Aylva; Keyserling, Golowkin, and Bernes on Russian and Austrian counter-moves |
| **all six** | **19 pages** | **4301** | **1696 of 1760 (0.964)** | |

Every word containing a clerk slip, omitted letter, omitted caret, extraneous caret, wrong whole-word number, or unvalued code (`slips.tsv`) is bracketed in `*_reading.md` and counted strictly as a hole in `count.py`. On `docs/_replay.py`, all six dispatches reproduce with zero silent departures and zero dropped words.

## How the cipher works

The 1747 Berlin cipher is a numerical homophonic nomenclator in three distinct series (distinct from the later 1754 States General key of `gronsveld1754`). `key.tsv` records only the 464 code values attested across these six letters; the full size of the original 1747 key sheet is not known because the key sheet itself does not survive in `inv. 3940`.

| series | notation | entries in `key.tsv` | structure |
|---|---|---:|---|
| 1. Letter/digraph alphabet | plain `1`-`200` (dot-separated) | 130 | Static homophonic substitution covering `a`-`z` plus digraphs `en` (`22, 33, 66, 95, 132, 150`) and `ij` (`6, 50`), including `164` (`w` on 31R.01). No table switches occur across the six dispatches. |
| 2. Alphabetical word/syllable list | caret `^2`-`^733` (plus `_262`) | 278 | One-part alphabetical 18th-century Dutch list (`^2 aan` to `^733 ze`), using period spelling (`C` for `Coning / Coninglijke`, `S` for `Saak / Sal / Seer / Senden / Sijn / Soo / Soude`, and verb stems for `ge-` participles such as `^369 gehoort` under `H`, `^494 genomen` under `N`, and `^584 gezonden` under `S`). Includes `^52` (`allen`, completing *uitvallen* on 42R.19 right after `^50`/`^51 alle`), `^400` (`Konde`, 22L.17), and `^458` (`men`, 17R.09 right after `^455 men`). `_262` (`even`, on 43L.14) carries an underline instead of a caret and sits in its exact alphabetical slot between `^249 en` and `^268 Furst van`. Pairwise alphabetical concordance is 0.9903 (38,128 of 38,503 pairs; shuffled null mean 0.5006, z = +24.44, p < 0.002). Many entries double as syllables inside spelled words (`^52 allen`, `^244 eer`, `^388 in`, `^520 om`, `^622 te`). |
| 2b. Numerals, extra word, and Imperial/German entities | caret `^735`, `^737`-`^773`, `^778`, `^791`-`^978` | 36 | `^735 Zee-Mogentheden`, caret numerals `^737 een` through `^773 duisend` (`^742 vier`), one post-numeral word (`^778 geenen`, verified on 21R.15), and Imperial, Austrian, and German courts, estates, armies, and cities (`^791 Duitschland`, `^792 het Duitsche Rijk`, `^798`/`^799 de Keizerinne`, `^809 Keizerlijke Hof`, `^819 den Keizerlijken Extraordinaris Envoyé`, `^832 Keijzerlijke Troupes`, `^841 het Rijk van Oostenrijk`, `^855 Weenen`, `^870 Stenden van het Rijk`, `^872 Keurvorsten van het Rijk`, `^919 Keurvorst van Beijeren`, `^925 Beijeren`, `^930 Koning van Polen Keurvorst van Saxen`, `^934 Saxen`, `^941 Koning van Pruijssen`, `^942 Sijne Koninglijke Majesteit`, `^952 Pruijsse Troupes`, `^954 Pruissische Cavallerije`, `^958 Pruijssen`, `^961 Berlin`, `^978 Het Paltsische Hof`). |
| 3. Unmarked 3-digit non-German entities | plain `367`-`938` (no caret) | 20 | Political and military entities outside the German Empire—Dutch Republic, France, Great Britain, Sweden/Finland, and Russia—written with **no caret** (`367 de Maze`, `374 de Vereenigde Nederlanden`, `377 Staat`, `498 Holland`, `499 Zeeland`, `528 Maestrigt`, `563/564 Vrankrijk`, `566 den Koning van Vrankrijk`, `600 Minister van Vrankrijk`, `613 Frans Leger`, `742 Groot Brittannien`, `749 Engeland`, `856 Zweeden`, `892 Finland`, `917 Rusland`, `926 Minister van Rusland`, `932 Troupes`, `933 Russe Troupes`, `938 St. Petersburg`). Because these carry no caret, they never collide with `^374 ik`, `^377 ik hebbe`, `^498 niet`, `^499 nodig`, or `^742 vier`. |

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
- **28 October 1747 (scan 11R, line 4 and line 10):** on line 4 Gronsveld wrote `^288 ^431 ^588` (`geweest maar zijn`, omitting `is` and `Ed:` of the clear copy `geweest is, maer zijn Ed:`); on line 10 he wrote `^430` (*maar*) inside *veldmarschalk*, which the office clerk silently wrote as *Veldmarschalk*.

## Held-out cross-dispatch validation and controls

**Important note on blind vs. post-audit files:** In the initial submission (commit `47fa881`), a training key (`key_train.tsv`: 127 letter codes and 190 caret codes, 317 entries) was frozen from 28 October Sheet 1, 23 December, and 26 December before opening the clear copies of 28 October Sheet 2, 12 December, 19 December, and 28 December (2,774 tokens). After the maintainer reviews of scans 17R, 0042, 0043, and 25R and the 3600-px blind second-copy audit across all 15 remaining pages, `key_train.tsv` was revised accordingly (304 entries: 125 letter codes and 179 caret codes), alongside re-audited held-out transcriptions (2,773 tokens). **Accordingly, the current `control.py` / `control_results.txt` output reflects the post-audit revised `key_train.tsv` and re-audited transcriptions after clear copies had been seen, and is not a pre-inspection blind test.** Both sets of figures (current post-audit files and earlier pre-audit frozen files from commit `47fa881`) are reported side by side below (500 random permutations per test, seed `20261229`):

**Current post-audit revised files (`control_results.txt`, 304-entry revised `key_train.tsv`, 2,773 re-audited held-out tokens):**

| held-out text | tokens | real 4-gram cos | shuffled letter null (mean / max / z) | shuffled caret null (mean / max / z) | joint null (mean / max / z) |
|---|---:|---:|---|---|---|
| 28 Oct Sheet 2 | 339 | 0.3942 | 0.1714 / 0.2131 / +21.75 | 0.1810 / 0.2787 / +6.65 | 0.0870 / 0.1919 / +10.36 |
| 12 Dec 1747 | 548 | 0.6738 | 0.2961 / 0.3371 / +32.41 | 0.3829 / 0.4631 / +10.22 | 0.1646 / 0.2664 / +15.76 |
| 19 Dec 1747 | 569 | 0.7041 | 0.3797 / 0.4329 / +25.41 | 0.4393 / 0.5364 / +7.95 | 0.2361 / 0.3648 / +11.57 |
| 28 Dec 1747 | 1317 | 0.6830 | 0.3474 / 0.3895 / +28.04 | 0.4001 / 0.4873 / +9.01 | 0.2524 / 0.3512 / +13.30 |

**Earlier pre-audit frozen blind run (commit `47fa881`, 317-entry `key_train.tsv` frozen before opening the four held-out clear copies, 2,774 pre-audit held-out tokens):**

| held-out text | tokens | real 4-gram cos | shuffled letter null (mean / max / z) | shuffled caret null (mean / max / z) | joint null (mean / max / z) |
|---|---:|---:|---|---|---|
| 28 Oct Sheet 2 | 340 | 0.4113 | 0.1796 / 0.2128 / +25.39 | 0.1940 / 0.3025 / +6.83 | 0.0910 / 0.1993 / +10.21 |
| 12 Dec 1747 | 548 | 0.6669 | 0.3069 / 0.3614 / +31.90 | 0.3694 / 0.4530 / +9.81 | 0.1747 / 0.2686 / +14.64 |
| 19 Dec 1747 | 569 | 0.7094 | 0.3843 / 0.4521 / +24.07 | 0.4319 / 0.5321 / +8.30 | 0.2338 / 0.3641 / +11.69 |
| 28 Dec 1747 | 1317 | 0.6680 | 0.3543 / 0.3945 / +27.42 | 0.4022 / 0.4807 / +8.37 | 0.2674 / 0.3538 / +11.88 |

All twelve held-out permutation tests in both runs yield `p < 0.0020` (0 of 500 random permutations reach the real score). The separate one-part alphabetical concordance test on all 278 word-list entries (`^2`-`^733`, including `_262 = even`) in the current `key.tsv` gives 0.9903 versus 0.5006 +/- 0.0200 (`z = +24.44`, `p < 0.0020`; pre-audit 284-entry `key.tsv` in commit `47fa881`: 0.9877 vs 0.5014 +/- 0.0196, `z = +24.86`, `p < 0.0020`).

## Historical context

Bertram Philip Sigismund Albrecht graaf van Gronsveld-Diepenbroick-Impel (1715-1772) was dispatched by Stadtholder William IV and the States General to Berlin in late 1747 as the War of the Austrian Succession entered its decisive winter. After French armies overran Dutch Flanders and took Bergen op Zoom in September 1747, the Republic feared both a spring 1748 French siege of Maastricht (which indeed fell to Marshal Maurice de Saxe in May 1748) and a simultaneous Prussian re-entry into the war against Maria Theresa's Austria. Gronsveld's December dispatches report urgent intelligence from his Berlin contacts, including Count Keyserling (Russian envoy), Count Bernes (Austrian envoy), Prussian diplomat Andrié, and an unnamed Prussian general warning of Marshal Saxe's plans against Zeeland and of Frederick's mobilisation at Berlin, East Prussia, and Neisse.

## Source

Nationaal Archief, The Hague, 1.10.29 (Fagel papers), [inv. 3940](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/3940), scans 0001-0045 (open public-domain scans; no images are included here). The exact Nationaal Archief IIIF image URL (`.../full/3600,/0/default.jpg` for all 17 cipher scans and `.../full/1600,/0/default.jpg` for clear-only scans), pixel dimensions, and SHA-256 hash of every downloaded file are recorded in `sources.tsv` and `SHA256SUMS.txt`.

| document | cipher scans (reading order) | contemporary clear copy scans |
|---|---|---|
| 28 Oct 1747 (P.S.) | 0011R, 0012L, 0014R, 0015L | 0012R, 0013L |
| 12 Dec 1747 | 0017R, 0018L, 0020R | 0018R, 0019L |
| 19 Dec 1747 (P.S.) | 0021R, 0022L | 0022R, 0023L |
| 23 Dec 1747 | 0025R, 0026L | 0026R |
| 26 Dec 1747 | 0028R, 0029L, 31R | 0029R, 0030L |
| 28 Dec 1747 | 0041R, 0042L, 0042R, 0043L, 0043R | 0039R, 0040L, 0040R, 0041L |

Inv. 3940 also contains a clear letter of 11 November 1747 (scans 0015R-0016R) and an undated office clear copy concerning Count von Podewils (scans 0033R-0034L) whose enciphered original is not in the folder.

## Who deciphered it before

- **The office of Griffier Hendrik Fagel (1747):** contemporary clear copies of all six dispatches survive in `inv. 3940` and are transcribed in `*_clear_copy.txt`.
- No printed edition of these six dispatches or reconstruction of the 1747 key was found in a short web search.

## Transcription doubts

Following maintainer reviews of scans `17R`, `0042`, `0043` (7 fixes), and `25R` (1 fix), every remaining cipher page (15 pages, 3,226 code groups, including full `42R` and `17R` at 3600 px) was copied a second time blindly from 3600-px 1-bit strips (numbers and carets only, without key or clear text), compared by script against the files, and every difference checked on enlarged 3600-px crops (`work/readers.tsv`):

| page | doc | tokens | raw blind-copy diffs | verified ink fixes applied |
|---|---|---:|---:|---:|
| 11R | 1747oct28 | 152 | 6 | 1 (`^436 -> ^430`) |
| 12L | 1747oct28 | 181 | 3 | 0 |
| 14R | 1747oct28 | 212 | 19 | 6 (`65 -> 62`, `^206 -> 206`, `45 -> 49`, `35 -> 38`, `16 -> 18`, `47 -> ^347`) |
| 15L | 1747oct28 | 127 | 9 | 1 (`65 -> 67`) |
| 17R | 1747dec12 | 242 | 12 | 1 (`^451 -> ^458`) |
| 18L | 1747dec12 | 278 | 9 | 1 (`73 -> 70`) |
| 20R | 1747dec12 | 28 | 2 | 1 (`17 -> 14`) |
| 21R | 1747dec19 | 277 | 33 (incl. 11 left-crop clips) | 8 (`^178 -> ^170`, `^181 -> ^481`, `^249 -> ^240`, `54 -> ^54`, `45 -> 46`, `^374 -> 33`, `^178 -> ^180`, `48 -> 8`) |
| 22L | 1747dec19 | 292 | 14 | 5 (`^622 -> ^322`, `^64 -> 64`, `^374 -> ^344`, `^410 -> ^400`, `743 -> 749`) |
| 26L | 1747dec23 | 148 | 3 | 1 (`974 -> 374`) |
| 28R | 1747dec26 | 316 | 22 | 3 (`68 -> 89`, `^85 -> 85`, `76 -> 70`) |
| 29L | 1747dec26 | 280 | 7 | 2 (`29 -> 23`, `^585 -> ^505`) |
| 31R | 1747dec26 | 144 | 13 | 2 (`184 -> 164`, `66 -> 86`) |
| 41R | 1747dec28 | 230 | 19 | 1 (`40 -> 73`) |
| 42R | 1747dec28 | 319 | 69 (22 on lines 13-20) | 3 (`^388 -> 388`, `34 -> 54`, `52 -> ^52`) |
| **15 pages** | **blind copy** | **3226** | **240** | **36 (+ 8 review fixes on 0043 & 25R = 44 total)** |

Key graphic findings from the 3600-px blind copy and review spots:
- **Key replacements (6 out, 7 in -> 464 entries, 0 unused):** `^812 -> ^832` (*Keijzerlijke Troupes*, 43R.03), `^451 -> ^458` (*men*, 17R.09), `^410 -> ^400` (*Konde*, 22L.17), `743 -> 749` (*Engeland*, 22L.17), `974 -> 374` (*de Vereenigde Nederlanden*, 26L.06, placing it directly between `367 de Maze` and `377 Staat`), `184 -> 164` (`w`, 31R.01), and newly discovered caret `^52` (`allen`, 42R.19, completing *uitvallen den belegeraar* and removing `uitveden` from `slips.tsv`).
- **False slips cleared (3 removed from `slips.tsv`):** `43L.02` `38 -> 35` (*commando* exact), `29L.04` `29 -> 23` (*oock* exact), and `42R.19` `52 -> ^52` (*uitvallen* exact).
- **Sense and homophone fixes:** `21R.02` `^181 -> ^481` (*mijne*, matching clear copy), `21R.10` `^374 -> 33` (*en*, matching clear copy), `29L.09` `^585 -> ^505` (*nog*, fixing *gene nog te bekomen*), `28R.10` `68 -> 89` (*overtuigd*), `43R.10` `59 -> 54` (*kunnen*), plus homophone corrections on `43L.04` (`25`), `43L.15` (`^586`), `43L.17` (`16`), and `21R.12` (`^180`).
- **Newly exposed genuine clerk slips preserved verbatim:** extraneous carets `^18` (25R.05) and `^54` (21R.04); omitted carets `206` (14R.05), `64` (22L.10), `85` (28R.10), and `388` (42R.04); wrong-code slips `^430` (11R.10), `^322` (22L.03), `^344` (22L.12), and `^180` (43L.19); unvalued open slips `^347` (14R.08), `^170` (21R.01), and `^240` (21R.02); and letter slips `62` (14R.04), `49` (14R.06), `38` (14R.06), `18` (14R.08), `67` (15L.03), `70` (18L.04), `14` (20R.02), `46` (21R.08), `8` (21R.14), `70` (28R.13), `86` (31R.08), `73` (41R.12), and `54` (42R.16). All are catalogued in `slips.tsv` and bracketed in `*_reading.md`.
- **Handwriting notes (`8`, `3`, `6`, `4`):** Gronsveld's `8` is normally an open-topped loop; his `3` often closes its upper-left loop on the baseline (distinct from descending-tail `9` and open-top `8`); his `6` sweeps an arch over the next digit whose thin stem can drop out at low thresholds; and repeated/final `4`s often close at the top with a straight parallel stem. All 15 remaining pages were checked on dual-threshold local-Otsu crops where any blot or fade occurred.

## What was checked

- All 19 enciphered pages were transcribed and audited on `3600`-px Nationaal Archief IIIF scans (all 17 cipher scans downloaded at `3600,` px; URLs, dimensions, and SHA-256 hashes in `sources.tsv` and `SHA256SUMS.txt`).
- Following AI-drafted maintainer reviews of scans `17R`, `0042`, `0043`, and `25R`, all 8 catches on `0043` and `25R` were verified and applied, and a blind second copy of the numbers alone (without key or clear text) was produced across all 15 remaining pages (`3,226` tokens, `240` raw diffs), with every difference adjudicated on 3600-px crops (`work/readers.tsv`).
- `decode.py --check`, `count.py --check`, `control.py`, and `docs/_replay.py gronsveld1747 --check` all pass with zero silent departures and zero dropped words.
- No person has compared the numbers with the images (AI-drafted maintainer reviews spot-checked scans `17R`, `0042`, `0043`, and `25R` against the Nationaal Archief images; the other 14 cipher pages were not inspected in review).

## Remaining gaps

- 10 unvalued single-occurrence codes (`^88` on 18L.15 for *als voor*, `179` on 42L.12 for *t* in *zedert*, `291` on 41R.15 for *Weenen*, unmarked `312` on 15L.05 for *hebbe* beside `^311 hebbe`, `^567` on 42R.10 for *zo*, `^347` on 14R.08 for *p* in *verpligten*, `^170` on 21R.01 for *dat*, `^240` on 21R.02 for *en*, extraneous-caret `^54` on 21R.04 for `54 = k`, and extraneous-caret `^18` on 25R.05 for `18 = n`) - blocker: open-codes; none can be confirmed without the original 1747 key sheet.
- 6 caret-series codes written without a caret on 8 open tokens (`455` three times on 17R.12, 18L.05, 29L.10; `206` on 14R.05; `236` on 31R.07; `337` on 28R.17; `388` on 42R.04; `396` on 42L.01), plus 3 caret-series codes written without carets that collide with letter codes (`2` on 18L.07, `64` on 22L.10, `85` on 28R.10) and 43 other bracketed words affected by encipherer slips, omitted letters, or wrong whole-word numbers (all catalogued in `slips.tsv`) - blocker: open-codes; the written figures are plain on the 3600-px scans, so the intended wording comes from context and the contemporary clear copies.
- Undated contemporary clear copy concerning Count von Podewils on scans 0033R-0034L of inv. 3940 - blocker: needs-physical-access; no enciphered sheet accompanies this clear copy in the scanned folder.
