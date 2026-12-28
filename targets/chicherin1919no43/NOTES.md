# Petrograd to Litvinov (Copenhagen), series 43 (9 December 1919)

Status: read in part.

Catalogue 12151 is an intercepted Soviet diplomatic radiogram sent from Petrograd (`ptg`) to Maxim Litvinov in Copenhagen (`oxe`) on 9 December 1919 under indicator `20368`. After 67 five-letter groups (335 of 368 cells), the Polish operator recorded that Petrograd abruptly broke off transmission (`st. "ptg" nagle przerwała nadawanie`).

The surviving text concerns a Polish request and an exchange, at the time of Julian Marchlewski's Red Cross talks at Mikaszewicze: a heavily restored opening (`12` of `18` words bracketed) reports that the possible name `[?Marchlewski]` `[?agreed]` with the possible name `[?Zuckermann]` (conjectural initial), who `[is going]` to `[?Berlin]` and there `[?tells]` Weinberg (name received in full, person not identified) `[?that]` `[?Poland]` lets `[…]` through to `[us]`; the Poles asked that "we" not `[?send]` radio `[about]` this, or `[else]` the Entente `[?would find out]`; the sender asks Litvinov to `[inform]` specifically on `[an exchange]` `[of Frenchmen]`, `[?Dutchmen]`, etc., and promises word on what `[?England]` `[?demands]` (7-cell `trebu?a` + 6-cell `angli?`; alternatively truncated `[?требуется]` / `[?Англии]`) for a transit pass `[of medical supplies]`.

[Russian reading](reading_ru.md) · [English translation](translation_en.md) · [Mechanical decryption](decryption.txt) · [Alignment and word counts](alignment.tsv) · [Prior-art search](PRIOR_ART.md).

## Cipher and key

The message uses single columnar transposition of Latin-script Russian (Polish/German `w` for Cyrillic `в`, `x` as a word and name delimiter). Indicator `20368` encodes key prefix `20` and grid length `368 = 16 × 23` cells. Padding the 33 unreceived trailing cells with `?` restores the 16×23 rectangle.

**Column identifiability:**
- **21 wire columns (`0..20`) are fixed by evidence:** columns `0..19` carry 16 received letters each and wire column `20` carries 15 received letters (`335` cells total). Their plaintext positions `{0..13, 15..21}` are fixed by 4-gram structure and Russian words bridging the two one-letter `?` gaps (`у[с]ловился`, `п[о]следний [е]дет`, `к[о]гда гово[р]ите`, `го[л]ландцев`, `ближай[ш]ие`), with the start/end boundary (`x` before `Мархлевский` at cell 0, `завтр[а]` at cell 367) placing the second missing column at plaintext column `22`.
- **2 wire columns (`21` and `22`) were never received and can be exchanged without loss:** both consist solely of 16 `?` placeholders (occupying plaintext columns `22` and `14`). Swapping `order[21] <-> order[22]` yields an identical 368-character decryption.

**How the order was recovered (`key recovered from ciphertext-only`):** Because the two all-`?` columns break every 4-gram across plaintext columns `14` and `22`, automated simulated annealing alone (`w -> v`, `x`-masked out-of-sample Russian 4-gram model) converges deterministically across fresh random seeds to a cross-row block-wrapped permutation (`-1.14564`) containing the exact contiguous blocks `[10, 1, 16, 2, 18, 3, 14]`, `[7, 17, 0, 9, 12, 15, 5, 8]`, `[11, 6, 4, 20, 13]`, and `[19]`. Reading by a language model across the two one-letter `?` gaps unwrapped those solver-recovered blocks into the 23-column order in [key.json](key.json). On five letter-shuffled copies run through the same annealer, the real ciphertext beats the best shuffle by `+0.231` (`-1.14564` vs `-1.37686`), and a locked 3-row holdout on the initial blind transcription scores `-1.28113` against a random mean of `-1.968`. On the full collated grid, the order beats 2,000 random width-23 orders (`z = 12.20` on the out-of-sample DVP IV–VI model; `z = 11.02` on the Stomoniakov held-out Wikipedia model in `check_order.py`, where only `1/252` non-tail swaps — `(3, 21)`, shifting an all-`?` column across a row break — edges higher on raw 4-gram score while `21 <-> 22` is an exact zero-loss invariant). Exhaustive comparison against all key and order files in `targets/` found no matching earlier order.

**Measured word share:** **28 of 65 cipher words exact (43.1%)**, with 37 holes (32 words cut by the 33-cell transmission cutoff — including `[стоп]` at `264:268` separated after exact `konkretno` — 4 single-copy Morse or copying slips on intact words, and the unread single letter `d`; `x` delimiters excluded). Among the 33 words untouched by the 33-cell cutoff, **28 of 33 (84.8%)** stand exact. (`replay.py` and `translation_en.md` count `d` with the cut words and so give 28 of 32.)

**Proper-name uncertainty:** `[?Zuckermann]` (`x mukermanom x`, initial `m` repaired to `c`) is unattested in DVP SSSR Vol. II and remains a marked guess. Weinberg (`x weinbergu x`) is received exactly, but is also unattested there, and we do not know who it is. `[?Marchlewski]` (`x mardlewskii x`, `d` for `ch`) is historically supported by the following Polish talks clause (`поляки просили`) but stays bracketed.

Run `python3 targets/chicherin1919no43/replay.py --check` to rebuild the 368-cell stream from `page065.txt`, `page066.txt`, and `edits.tsv`, verify `collation.tsv` against `initial/blind_transcription.txt`, decrypt and re-encipher the grid, audit `alignment.tsv` against `reading_ru.md` and `profile.json`, and verify `SHA256SUMS.txt`.

## Transcription doubts

Six letters were corrected on 28 December 2026 in the review of this folder; each is in [collation.tsv](collation.tsv). The maintainers read r for n in groups 28, 30 and 46 and i for r in group 64, and asked for another look at the last letter of group 66. We then compared every n, r and u on both pages with sure examples in the same hand and agree on all five; that pass also changed v to o in group 33.

- aurat (p. 65, group 28), airar (p. 65, group 30), irhay (p. 65, group 46) - read: r as the third, third and second letter; checked: image, decode, transcription; one downstroke and a shoulder, as in `dirri`, where n has two downstrokes (`nuknn`, `wmanb`). The first gives `fra?cuzow` and the second `weinbergu`; the third falls in `pcredr?t` and does not help that word.
- lsmoe (p. 65, group 33) - read: lsmoe; checked: image, decode, transcription; the fourth letter is an open-topped o like the second o of `toosh`, while v is pointed in the clear words soviet, governement and litvinoff. It gives `eh?o`, read `[?что]`, the same shape as `eht?` later in the text. This is the least certain of the six.
- omuie (p. 66, group 64) - read: omuie; checked: image, decode, transcription; u with its breve, then a separate short stroke, an i without its dot. It gives `medi?amentow`.
- iotmo (p. 66, group 66) - read: iotmo; checked: image, decode, transcription; the last letter is an o written over an erased letter, as are the last letters of `elkyo` and `eowbo`. It gives `ob`.
- fmxex (p. 65, group 20) - read: fmxex; checked: image, decode, transcription; three downstrokes without u-breve indicate `m` rather than `u` (initial blind reading `fuxex` corrected in collation.tsv).
- ibdws (p. 65, group 29) - read: ibdws; checked: image, decode, transcription; `d`-oval with tall stem rather than `el`, confirmed by the five-letter group length.
- hrsgc (p. 65, group 34) - read: hrsgc; checked: image, decode, transcription; open C-curve without an inner `e` loop (compare `cooxx` vs `lsmoe`).
- ttooc (p. 65, group 47) - read: ttooc; checked: image, decode, transcription; wide open C-curve without an inner `e` loop.
- eowbo (p. 66, group 60) - read: eowbo; checked: image, decode, transcription; closed inner loop matching `e` in `elkyo` directly to its left (kept as `eowbo` rather than editing to `cowbo`).
- eobaa (p. 65, group 35) - read: eobaa; checked: image, decode, transcription; pos 1 is a darkly retouched `e` loop (lands on `[далее]` hole).
- aeben (p. 65, group 44) - read: aeben; checked: image, decode, transcription; pos 2 is a darkly retouched `e` loop over an earlier stroke (already read blind as `aeben`; touches exact `imeete`), and pos 5 is Wilner's cup-shaped final `n` without `u`-breve matching `copenhagen` in the header (touches exact `konkretno`).
- tbwrs (p. 66, group 57) - read: tbwrs; checked: image, decode, transcription; pos 3 is an overwritten `w` (lands on `[?голландцев]` hole); pos 1 `t`, pos 4 `r`, and pos 5 `s` touching exact words are clear.
- ruweo (p. 66, group 65) - read: ruweo; checked: image, decode, transcription; pos 2 is a cup-shaped `u` lacking the breve Wilner writes over the other nine `u` glyphs (lands on `[?Цукерманом]` hole); pos 3 `w` and pos 5 `o` touching exact `w` and `propuskaet` are clear.
- doxnp (p. 66, group 67) - read: doxnp; checked: image, decode, transcription; final received group before Petrograd abruptly broke off transmission, leaving 33 unreceived cells.

## Remaining gaps

- 33 unreceived trailing cells hitting 32 words across plaintext columns 14 and 22 plus row 15 column 3 (`st. "ptg" nagle przerwała nadawanie`) - blocker: illegible; Petrograd cut off transmission after group 67, and no second reception or retransmission was found in CAW I.301.8.653 or 665/1.
- 4 single-copy Morse or copying-slipped words on intact positions (`mardlewskii`, `mukermanom`, `eerlin`, `obmeme`), including the conjectural name `[?Zuckermann]` - blocker: needs-physical-access; we read these letters as written on the only sheet found (the doubtful ones are listed above), so confirming the original spellings requires another intercept, UK TNA HW 12, or the Moscow AVP RF sending copy.

## Escalation

- [x] siblings — Swept all digitized pages of CAW I.301.8.653/1–6, 660/1–8, and 665/1 by header keywords and cipher 4-gram overlap; confirmed Station 1 (653/2 pp. 65–66) is the sole surviving copy.
- [x] clear-pages — Checked clear headings, indicator `20368`, operator break-off note, and adjacent pages in 653/2; no key table or contemporary decipherment survives.
- [x] known-keys — Compared the 23-column order against all published key and order files across `targets/` on `upstream/main` under all symmetries and shifts; no earlier match exists.
- [x] print — Searched DVP SSSR Vol. II, Lenin PSS, Nowik, `ww1ciphers.com`, DECODE, Cryptiana, Zenodo, and GitHub (see [PRIOR_ART.md](PRIOR_ART.md)); no printed text of this dispatch surfaced.
- [x] key-rebuild — Screened widths 12–30 with locked 3-row blind holdout and 5 letter-shuffled controls, unwrapped solver-recovered width-23 blocks across the two missing columns, and checked all 253 single column swaps.
- [x] retry — Re-examined all 67 groups on native unwatermarked crops of pp. 65–66, keeping group 60 as `eowbo` where the manuscript ink showed a closed `e` loop, and aligned Russian and English brackets 1-to-1. After the maintainers' review, compared every n, r and u again (28 December 2026): six letters changed.

## Sources and credit

Central Military Archive, Military Historical Bureau (CAW-WBH), Warsaw, Division II of the Polish Supreme Command, I.301.8.653/2, PDF pp. 65–66 (field radio station no. 1, L. 896, Cpl. K. Wilner, 9 December 1919 06:45). [Page 65](https://web.archive.org/web/20200703160304id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_2.pdf#page=65) · [Page 66](https://web.archive.org/web/20200703160304id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_2.pdf#page=66) · [Cyphersolver catalogue 12151](https://cyphersolver.com/solve/12151.html).

Public archived CAW-WBH PDFs are linked; no scan reproductions are included in this folder. Daniel Bourdeau and contributors catalogued the Polish intercept (`12151`). The columnar search and Wikipedia-corpus control build on the Stomoniakov study by `tttzqw` with Gemini 4 Carbon.

**AI disclosure:** Read and packaged with Google Gemini 4 Neon; internal model review by Google Gemini 4 Carbon (blind re-transcription of all 67 groups, scan audit reversing group 60 to `eowbo`, upstream key sweep, and column-identifiability audit). Letters read again and files renewed after the maintainers' review with Anthropic Claude Opus 5.6. All model reviews were internal. No person has checked the full reading yet. Craig Vander Galien directed the work and takes responsibility for the submission.
