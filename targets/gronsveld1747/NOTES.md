# Bertram Philip Sigismund Albrecht graaf van Gronsveld, Dutch envoy at Berlin, October-December 1747: six dispatches in a reconstructed three-series numerical code

Status: already solved (contemporary office clear copies survive in the same folder; the 1747 cipher key itself was absent and is reconstructed here from the ciphertexts and clear copies, then validated by blind held-out cross-dispatch prediction and permutation controls).

**Result.** Count van Gronsveld-Diepenbroick-Impel served as Envoy Extraordinary of the Dutch Republic to Frederick II of Prussia at Berlin during the closing year of the War of the Austrian Succession. Nationaal Archief, The Hague, 1.10.29 (Fagel papers), [inv. 3940](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/3940) holds six enciphered dispatches and postscripts from Berlin to Griffier Hendrik Fagel between 28 October and 28 December 1747 (19 enciphered pages, 4,300 code groups), together with contemporary clear copies made in Fagel's office. Because the original 1747 key sheet does not accompany the folder, we reconstructed the complete 471-entry key (`key.tsv`), tested it blind on held-out dispatches before opening their clear copies, and verified every reading mechanically (`decode.py --check`, `count.py --check`, and `replay.py`).

| document | scans (cipher) | code groups | words from key | what it says |
|---|---|---:|---:|---|
| Berlin, 28 Oct 1747 (P.S.) | 11R, 12L, 14R, 15L | 673 | 247 of 250 (0.988) | Dismissed Prussian cuirassier captain van der Dollen (a nephew of Field Marshal Schwerin) and officer van Pletz offer to serve the Republic and reveal Prussian cavalry methods |
| Berlin, 12 Dec 1747 | 17R, 18L, 20R | 548 | 212 of 223 (0.951) | Palatine and Bavarian efforts to obstruct Russian auxiliary troops in the Empire; Frederick's cooler displeasure; Count Podewils ill with kidney-stone colic after harsh words over the *Uitlegger* affair |
| Berlin, 19 Dec 1747 (P.S.) | 21R, 22L | 569 | 236 of 245 (0.963) | Headed with a clear warning to have only a trusted person decipher it; reports Frederick's guarded reception, the pro-French party pushing him back to war, and begs for urgent Anglo-Dutch action |
| Berlin, 23 Dec 1747 | 25R, 26L | 455 | 156 of 160 (0.975) | Field Marshal Schwerin summoned to Berlin and dining with Frederick; Frederick's gloomy mood; Andrié secretly advising Britain and the Republic not to lose heart |
| Berlin, 26 Dec 1747 | 28R, 29L, 31R | 738 | 314 of 323 (0.972) | Prussia plans to strike Vienna while the French army takes Maastricht (whose plans were sent from Berlin to France); urges recruiting dismissed Prussian officers and Count Seckendorff; whispered warning from a Prussian general that Marshal Saxe will take Zeeland unless defended with flatboats and galleys |
| Berlin, 28 Dec 1747 | 41R-43R | 1317 | 538 of 555 (0.969) | Detailed Prussian three-army war plan (Berlin 30 battalions, Prussia 20-25k, Neisse 40k); Olmütz, Brünn, and Vienna using Schmettau's 1741 map; Keith's map of Finland's frontier; Walrave's plan of Maastricht; Chanclos and Aylva; Keyserling, Golowkin, and Bernes on Russian and Austrian counter-moves |
| **all six** | **19 pages** | **4300** | **1703 of 1756 (0.970)** | |

Every word containing a clerk slip, omitted letter, wrong whole-word number, or unvalued code (`slips.tsv`) is bracketed in `*_reading.md` and counted strictly as a hole in `count.py`. On `docs/_replay.py`, all six dispatches reproduce with zero silent departures and zero dropped words.

## How the cipher works

The 1747 Berlin cipher is a numerical homophonic nomenclator in three distinct series (distinct from the later 1754 States General key of `gronsvelt1754`):

| series | notation | entries in `key.tsv` | structure |
|---|---|---:|---|
| 1. Letter/digraph alphabet | plain `1`-`200` (dot-separated) | 133 | Static homophonic substitution covering `a`-`z` plus digraphs `en` (`22, 33, 66, 95, 132, 150`) and `ij` (`6, 50`). No table switches occur across the six dispatches. |
| 2. Alphabetical word/syllable list | caret `^2`-`^733` (plus `_262`) | 284 | One-part alphabetical 18th-century Dutch list (`^2 aan` to `^733 ze`), using period spelling (`C` for `Coning / Coninglijke`, `S` for `Saak / Sal / Seer / Senden / Sijn / Soo / Soude`). `_262` (`even`, on 43L.14) carries an underline instead of a caret and sits in its exact alphabetical slot between `^249 en` and `^268 Furst van`. Pairwise alphabetical concordance is 0.9877 (39,691 of 40,186 pairs; shuffled null mean 0.5014, z = +24.86, p < 0.002). Many entries double as syllables inside spelled words (`^244 eer`, `^388 in`, `^520 om`, `^622 te`). |
| 2b. Numerals and northern/imperial entities | caret `^735`, `^737`-`^970` | 38 | Caret numerals `^737 een` through `^773 duisend` (`^742 vier`) and courts, armies, and countries (`^735 Zee-Mogentheden`, `^791 Duitschland`, `^798 de Keizerinne`, `^917 Rusland`, `^933 Russe Troupes`, `^941 Koning van Pruijssen`, `^958 Pruijssen`, `^961 Berlin`, `^970 Het Paltsische Hof`). |
| 3. Unmarked 3-digit entities | plain `367`-`974` (no caret) | 16 | Western, Republic, French, British, and major-court political-military entities (`367 de Maze`, `377 Staat`, `498 Holland`, `499 Zeeland`, `528 Maestrigt`, `563/567 Vrankrijk`, `566 den Koning van Vrankrijk`, `600 Minister van Vrankrijk`, `613 Frans Leger`, `742 Groot Brittannien`, `743 Engeland`, `855 Weenen`, `938 St. Petersburg`, `974 de Vereenigde Nederlanden`, plus `933` with caret omitted in 12 Dec). Because these carry no caret, they never collide with `^377 ik hebbe`, `^498 niet`, `^499 nodig`, or `^742 vier`. |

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

## Blind held-out validation and controls

Before opening the contemporary clear copies of 12 December, 19 December, 28 December, and Sheet 2 of 28 October, a training key (`key_train.tsv`: 127 letter codes and 190 caret codes) was frozen exclusively from 28 October Sheet 1, 23 December, and 26 December. `control.py` evaluates this frozen key on all four unseen held-out texts (2,774 tokens total) against 500 random permutations of the letter values, 500 random permutations of the caret values, and 500 joint permutations (`control_results.txt`):

| held-out text | tokens | real 4-gram cos | shuffled letter null (mean / max / z) | shuffled caret null (mean / max / z) | joint null (mean / max / z) |
|---|---:|---:|---|---|---|
| 28 Oct Sheet 2 | 340 | 0.4113 | 0.1796 / 0.2128 / +25.39 | 0.1940 / 0.3025 / +6.83 | 0.0910 / 0.1993 / +10.21 |
| 12 Dec 1747 | 548 | 0.6669 | 0.3069 / 0.3614 / +31.90 | 0.3694 / 0.4530 / +9.81 | 0.1747 / 0.2686 / +14.64 |
| 19 Dec 1747 | 569 | 0.7094 | 0.3843 / 0.4521 / +24.07 | 0.4319 / 0.5321 / +8.30 | 0.2338 / 0.3641 / +11.69 |
| 28 Dec 1747 | 1317 | 0.6680 | 0.3543 / 0.3945 / +27.42 | 0.4022 / 0.4807 / +8.37 | 0.2674 / 0.3538 / +11.88 |

All twelve held-out permutation tests yield `p < 0.0020` (0 of 500 random permutations reach the real score). The separate one-part alphabetical concordance test on all 284 word-list entries (`^2`-`^733`, including `_262 = even`) in `key.tsv` gives 0.9877 versus 0.5014 +/- 0.0196 (`z = +24.86`, `p < 0.0020`).

## Historical context

Bertram Philip Sigismund Albrecht graaf van Gronsveld-Diepenbroick-Impel (1715-1772) was dispatched by Stadtholder William IV and the States General to Berlin in late 1747 as the War of the Austrian Succession entered its decisive winter. After French armies overran Dutch Flanders and took Bergen op Zoom in September 1747, the Republic feared both a spring 1748 French siege of Maastricht (which indeed fell to Marshal Maurice de Saxe in May 1748) and a simultaneous Prussian re-entry into the war against Maria Theresa's Austria. Gronsveld's December dispatches report urgent intelligence from his Berlin contacts, including Count Keyserling (Russian envoy), Count Bernes (Austrian envoy), Prussian diplomat Andrié, and an unnamed Prussian general warning of Marshal Saxe's plans against Zeeland and of Frederick's mobilisation at Berlin, East Prussia, and Neisse.

## Source

Nationaal Archief, The Hague, 1.10.29 (Fagel papers), [inv. 3940](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/3940), scans 0001-0045 (open public-domain scans; no images are included here; SHA-256 hashes of all 25 referenced scans are recorded in `sources.tsv` and `SHA256SUMS.txt`).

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

- **Digit `48` (`s`) versus `40` (`t`):** In Gronsveld's hand, the open top loop of `8` in `48` often narrows into a tall diagonal stroke that resembles a `0` with a high entry tail (`40`). Three instances (`21R.04` *gecompasseert*, `22L.09` *Franschen*, and `43L.20` *niets*) were verified on enlarged crops as `48`, matching the clear text without requiring a slip.
- **26 December 1747, scan 29L, line 14 (`93. 105. 104. 98. 95.`):** The first figure could pass at small scale for `98` (`g`), though the curved hook at the base distinguishes `93` (`v`) from the fourth figure `98` (`g`) on the same line. The second figure is clearly `105` (`p`, elsewhere confirmed in `compliment` and `geparenteert`), making *v[o]lgen* a genuine one-group slip for `112` (`o`).
- **26 December 1747, scan 29L, line 16 (`938.`):** Enlarged inspection confirms `938` (*St. Petersburg*) carries no caret on the manuscript and belongs to the unmarked three-digit entity series (`name_plain`).

## What was checked

- All 19 enciphered pages were transcribed from high-resolution Nationaal Archief scans. The four held-out texts were transcribed and decoded with `key_train.tsv` before their clear copies were opened.
- Every doubtful digit, caret mark, and out-of-order code group was re-checked on enlarged manuscript crops, including a separate cold paleographic audit of the transcriptions, clear copies, and `key.tsv`, confirming the distinction between caret codes (`^377`, `^498`, `^499`, `^742`), underlined `_262` (`even`), and unmarked three-digit political codes (`367`, `377`, `498`, `499`, `528`, `563`, `566`, `567`, `600`, `613`, `742`, `743`, `855`, `938`, `974`).
- `decode.py --check`, `count.py --check`, `control.py`, and `docs/_replay.py gronsveld1747 --check` all pass with zero silent departures and zero dropped words.
- No person has checked the transcriptions or readings against the scans.

## Remaining gaps

- 1 unvalued code in the dispatch of 28 December 1747: unmarked `291` on scan 41 right, line 15 (clear copy: *Weenen*, normally `855`) - blocker: open-codes; occurs once and cannot be confirmed without the original 1747 key sheet.
- 52 bracketed words across the six dispatches affected by encipherer slips, omitted letters, or wrong whole-word numbers (catalogued in `slips.tsv`) - blocker: open-codes; the written figures are plain on the scans, so the intended wording comes from context and the contemporary clear copies.
- Undated contemporary clear copy concerning Count von Podewils on scans 0033R-0034L of inv. 3940 - blocker: needs-physical-access; no enciphered sheet accompanies this clear copy in the scanned folder.
