# monterrey1674: the Count of Monterrey to the Duke of Villahermosa, Brussels 1674 (BNE Mss/2408, lead 2253)

Status: in progress. The write-up is held (decision by Daniel Bourdeau, 3 Dec 2026, at the integration of PR #1199) until the translated letters of 2 Apr and 1, 6 and 7 Sep are aligned and the bare letters re-decoded, or those gaps are given outside blockers; see "Maintainer review". Read in part as it stands: the key was recovered from the period decipherments in the same volume ("key recovered based on adjacent plaintext") and passed two frozen held-out tests on letters it was not built from. Eight further letters with no clear text were read with it in draft: 848 of 1,288 words read strictly (0.658), counting every emended, supplied or disputed word and every unread stretch as a hole.

AI agents did all of this work on 2 Dec 2026, from about 17:54 to about 22:10 Eastern time (about 03:10 UTC on 3 Dec). Times of the stamps and tests are given in UTC, so some fall on 3 Dec. No person has checked any of it: not the transcriptions, the key, the tests, the readings or the translations.
- A lead agent (Claude Opus 5.5) built the keys, wrote the protocols, settled the reader differences on the images, ran the tests, and wrote this folder.
- Helper agents (Claude Opus 5.5), each blind to the key and to the other readers' files when transcribing:
  - 30 Mar cipher: T1, T2 (both cipher copies each). 30 Mar decipherment: C1, C2.
  - 8 Apr cipher: H1, H2. 8 Apr clear copy: H3, and R_B later the same evening.
  - Bare letters: R1 to R5 (two readers per letter, except as stated in the table below), and R_A later the same evening for 23 Sep copy 2.
  - 27 Sep cipher and clear: R_A and R_B later the same evening.
  - Readings of the bare letters: W1 and W2. English translations: R_A, after the second test was measured.
- A cold check by a further agent of ours (Claude Opus 5.5) that did no other part of the work is recorded under `## Checks`.

## The volume

- **Holder and shelfmark.** Biblioteca Nacional de España (BNE), Madrid, Mss/2408, volume 1 of letters to the Duke of Villahermosa. Catalogue: Inventario general de manuscritos de la Biblioteca Nacional, vol. VII (Mss/2408-2415, pp. 259 ff.).
- **Images.** BNE Digital record https://bnedigital.bne.es/bd/card?oid=0000010219; viewer of volume 1: `https://bnedigital.bne.es/bd/es/viewer?id=c8c4fef0-4231-43f0-9270-c8a6f84a4215&page=N` (each page is also served as a one-page PDF, `.../bd/es/pdf?id=c8c4fef0-4231-43f0-9270-c8a6f84a4215&page=N`). BNE Digital gives the licence as CC BY 4.0. Image numbers below are the viewer's page numbers; no image is in this folder.
- **Image and folio.** Each image is a double page: the left page is a verso, the right page a recto. Up to about image 270, image N shows f. (N-5)v on the left and f. (N-4)r on the right; by image 275 the stamped folio numbers run one higher (image 275 right is stamped 272, image 277 right "27?", most likely 274, image 279 right 276, image 340 right 337, image 343 right 340). Folios below follow the stamps where they were read.
- **The letters in this key.** Letters of the Count of Monterrey from Brussels in 1674, signed "El Conde de Monterrey" (that he was then governor of the Spanish Netherlands is background not from the sources and not checked here). They are in one cipher system: numbers of one to three digits standing for letters, syllables and some words, plus letter-like signs, many with a bar. Other ciphers in the volume (Monterrey's own letters from Madrid, 1675; the Constable of Castile) are different systems: decoded with this key, 40-63% of their groups are not in it and the rest gives nonsense. They are not part of this folder.

| Letter | Folios (images) | Clear of the time | Used for |
|---|---|---|---|
| 30 Mar 1674, to the Maestre de Campo General | cipher copies ff. 190r-191r and 194r-195r (images 194-195, 198-199); decipherment ff. 192r-193v (images 196 R-198 L) | the Duke of Villahermosa's decipherment, "Copia de carta ... [descifra]da por el Duque", Bruges 1 Apr 1674 | training key v1 and v2 |
| 8 Apr 1674 | cipher f. 253r-v (images 257 R, 258 L); clear copy ff. 249r-250r (images 253 R, 254) | clear copy | held-out H1; then training key v2 |
| 27 Sep 1674 | cipher f. 274r-v by stamp (images 277 R, 278 L); clear ff. 272r-v (images 275 R, 276 L) | clear text headed "Bruselas 27 de Sept.e 1674", no signature | held-out H2 |
| 9 May 1674 | ff. 156-157 (images 160 R, 161) | none seen | read with key v2 |
| 29 Jun 1674 | f. 188 (image 192 R) | none seen | read with key v2 |
| about 16 Sep 1674 | f. 174r-v (images 178 R, 179 L) | the Inventario mentions a translation; not found on the pages held | read with key v2 |
| 16 Sep 1674 | f. 176r (faded) and f. 177r (fresh-ink copy) (images 180 R, 181 R) | none seen | read with key v2 |
| April 1674, probably 27th | f. 337r-v by stamp (images 340 R, 341 L) | a faint second copy on images 341 R / 343 L may be clear; not read | read with key v2 |
| September 1674, day lost in the gutter | f. 247r-v (images 251 R, 252 L) | none seen | read with key v2 |
| 23 Sep 1674 | copy 1 ff. 260r-v (images 264 R, 265 L); copy 2, marked "Dupp.do", ff. 262r-v (images 266 R, 267 L) | a note on f. 261v says it was deciphered on the 25th ("Descifrado en el campo a 25 del d[ic]ho", two readers; the third reads "mal amigo?" for "en el campo"); the decipherment is not on the pages held | read with key v2 |
| undated fragment | f. 340r by stamp (image 343 R; runs on to image 344, not held) | none | read with key v2 |

The images relied on are pages 194-199, 253-254, 257-258, 275-278 (training and tests) and 160-161, 178-181, 192, 251-252, 264-267, 340-341, 343 (bare letters) of the viewer above.

## The cipher

- A syllabic nomenclator with homophones: 184 codes in key v2, 16 of them nulls. Numbers stand for letters or syllables (58 n, 67 r, 87 de, 47 que), some for words or names (172 regimiento, 152 Ypre, 120 Bruxas, 159 para). Letter-like signs are codes too (x s, g a, t to, t^ mo).
- A bar through a number usually marks another code (~36 la, ~39 lo, ~87 Neoporte, ~90 holand-, ~53 Dixmuda); a few barred groups are nulls. 8 is a null. Several letters open with nulls (7 . 9 . 8).
- The two copies of 23 Sep were enciphered separately: only 81% of their groups are the same, yet their decodes agree on 91.8% of letters. The differing groups are homophones that decode to the same text.
- All these statements are inferred from the alignment, not from a key sheet of the time; none was found.

## Method

1. **Upstream check.** Lead 2253 was found by Brice Dudout (4 Nov 2026; issue #254) and vetted upstream on 6 Nov (`research/vetting_2026-11/leads_2253_2254.md`, verdict open). [Corrected at the integration, 3 Dec 2026: "open" was the provisional verdict of that file. On main the lead's vetting verdict is `partly_read`, closed with the note that by the one-key rule the rest should go back as four leads, one per system; the three systems other than this one are re-issued as leads 3981-3983.] On 2 Dec (17:54 EST) and again before packaging (about 21:40 EST): no target folder, claim or pull request on lead 2253, Mss/2408, Monterrey 1674 or Villahermosa; nothing on it in issue #542.
2. **Transcription.** Cipher groups transcribed by blind AI readers under one set of conventions and a sign chart of shapes only (`verification/SIGN_CHART.md`). 30 Mar: two readers on each of the two cipher copies, settled position by position (`verification/consensus2.py` -> `transcription/0330_cipher_settled.tsv`). The Duke's decipherment: two readers, settled by the lead agent; letters hidden in the gutter are supplied in braces (`transcription/0330_decipherment_cipherparts.txt`).
3. **Key v1** (153 codes, 13 nulls; `verification/key_v1.tsv`): monotone EM alignment of the settled 30 Mar cipher to the decipherment (`scripts/em_align.py`, about 15 hand anchors); each code's value is its majority segment.
4. **Held-out test H1** (2 Dec): key v1 frozen and stamped by FreeTSA (RFC 3161) at 23:47:30 UTC before any held-out text was read; scored once with upstream `tools/holdout/measure.py` on the 8 Apr letter.
5. **Key v2** (184 codes, 16 nulls; `key.tsv`, frozen as `verification/key_v2.tsv`): the same alignment on 30 Mar plus 8 Apr (`scripts/build_pairs.py`, `key_build/`, `scripts/build_key.sh`).
6. **Bare letters** (2 Dec): key v2 applied unchanged to the two blind readings (`scripts/decode.py`, `scripts/decode_all.sh` -> `decryption/`), then read as sentences by W1 and W2 (`reading/`), every departure marked.
7. **Held-out test H2** (3 Dec UTC): protocol written and key v2 frozen and stamped (02:19:13 UTC) before any page of the 27 Sep letter was opened; two blind readers on the cipher and on the clear; disputes settled on the image by the lead agent, without opening the key file, though it had built key v2 and seen it earlier, so the settling was not blind to the key; manifest stamped 02:38:57 UTC; measured once.
8. **Statistical validation** (`docs/_validate.py`, `validation.tsv`): key v2 applied to the 27 Sep held-out (723 read tokens, 111 types) scores -2.111 per letter on the es-golden-age-nospace model, against -3.55 for random keys (z 10.0) and -2.326 at best for keys annealed onto shuffled ciphertext (z 8.7): pass.
9. **Translations** of the period clears and of the readings into English (`translation/`).

## Held-out tests

Both use upstream `tools/holdout/` (copied at origin/main 01bfbaf22b), metric `char`, 200 shuffled-key controls, seed 1674, bar 0.70 with a margin of 0.30 over the best control. The bar of 0.70 rather than the README example's 0.85 was set in the protocol before H1, with the reason written down (on the training letter alone a key from one half scored 0.837 on the other half; a new letter brings unseen codes and new transcription noise). Order of events: RFC 3161 stamps from FreeTSA (`.tsr` files) on every manifest. The manifests were first committed in a local repository; those commits are not in this history, so `check.py` shows the order by the stamps.

| Test | Key | Held-out | Groups | Score | Best control (mean, z) | Verdict |
|---|---|---|---|---|---|---|
| H1 (2 Dec) | v1 (30 Mar only) | 8 Apr, f. 253r-v against ff. 249r-250r (1,151 letters) | 578 | 0.7750 | 0.2496 (0.1588, 17.97) | passed |
| H2 (3 Dec UTC) | v2 (30 Mar + 8 Apr) | 27 Sep, f. 274r-v against ff. 272r-v (1,376 letters) | 764 | 0.7907 | 0.2267 (0.1447, 20.53) | passed |

- Both scores are under the README example's 0.85; no control reached either score (0 of 200).
- Strict counts: H1: 578 groups, 4 illegible, 534 with a code in key v1 (17 of them nulls), 40 groups (31 codes) not in key v1. H2: 764 groups, 3 illegible, 723 with a code in key v2 (38 nulls), 38 groups (31 codes) not in key v2. (`scripts/count.py`.)
- **H1 departures** (`verification/PROTOCOL_v1_ADDENDUM.md`, written before the run): only one cipher copy of 8 Apr exists, so the held-out was settled from two readers of one copy (pivot H1, H2 fills only H1's lost groups); the clear copy had one reader (H3). The addendum's header gives its time as about 00:20 UTC on 3 Dec; it was written about 23:55 UTC on 2 Dec, before the stamp of 23:59:18 UTC. Later a second blind reader (R_B) transcribed the clear copy: 1,149 of the 1,151 reference letters match.
- **H2 departures** (`verification/PROTOCOL_v2_ADDENDUM.md`, before the run): the protocol named f. 275r (image 279 right) as the clear; both readers found it is another letter (7 Jan 1673), and under the protocol's fallback found the clear on images 275 R-276 L (f. 272r-v). The readers' cipher files were copied and hashed at 02:29 UTC before either opened a clear page (hashes in the addendum's folder, `verification/h2_readings/`). Cipher: 728 of 764 positions identical; 35 places differ: 21 settled on the image (8 for the non-pivot reader R_A, 13 for the pivot R_B), 1 partly (place 2), 13 left to the pivot (`verification/h2_settle_decisions_v2.tsv`). The frozen addendum says 19, 8 and 16: a miscount in the frozen file, left there; the decisions file is right. Clear: 16 word differences, 11 settled on the image (`verification/h2_settle_clear_v2.tsv`). `PROTOCOL_v2.md` says key v2 has 185 codes; it has 184 (the slip is in the frozen file and is left there).
- **What the tests show.** The code-to-value assignment of each key is far from random on letters it never saw. They do not show that every value is right, and they do not test the emended or supplied words of the readings. Values proposed in the readings (`reading/proposed_values_W1.tsv`, `reading/proposed_values_W2.tsv`) are not in key v2 and are untested.

## The bare letters, read with key v2

| Letter | Groups | Strict decode | Strict words | Words with a departure | Unread stretches | Read share |
|---|---|---|---|---|---|---|
| 9 May (ff. 156-157) | 573 | 473 | 153 | 79 | 9 | 0.635 |
| 29 Jun (f. 188) | 93 | 74 | 30 | 14 | 1 | 0.667 |
| about 16 Sep (f. 174) | 403 | 311 | 94 | 60 | 17 | 0.550 |
| 16 Sep (ff. 176-177) | 116 | 78 | 25 | 22 | 2 | 0.510 |
| April, probably 27th (f. 337r-v) | 319 | 255 | 90 | 31 | 12 | 0.677 |
| September, day lost (f. 247) | 636 | 536 | 197 | 74 | 22 | 0.672 |
| 23 Sep, copy 2 (f. 262) | 735 | 642 | 232 | 66 | 19 | 0.732 |
| undated fragment (image 343 R) | 87 | 74 | 27 | 11 | 1 | 0.692 |
| **Total** | **2,962** | **2,443 (0.825)** | **848** | **357** | **83** | **0.658** |

- "Strict decode": both readers agree on the group, it is in key v2, and it is not a null. "Departure": a reader dispute settled by sense, an emended key value or a supplied value, each marked in the reading. Read share = strict words / (strict + departures + unread stretches), each unread stretch counted as one word: a lower bound.
- Readers: 9 May, 29 Jun, f. 174: R1 and R4. Ff. 176-177: R4 on the fresh copy, R1 on the faded copy (two copies, one reader each). April and f. 247: R2 and R5. 23 Sep: R3 on both copies (copy 1 read separately, `reading/0923_copy1_reading.md`); R_A read copy 2 again, blind: 683 of 729 groups identical (0.937), 696 ignoring strikes (`scripts/second_readers.py`; points and interlinear signs left out). Fragment 343 R: R2 only.
- The words of these letters rest on key v2 alone. No period clear of them was seen.

## What the letters say

Spring and summer 1674: troop moves between Ypres, Nieuwpoort, Dixmude, Bruges, Ghent and Dendermonde as Dutch regiments arrive; the Prince of Condé at Tournai; news of the French in Franche-Comté (Besançon); the imperial army under Souches and the Marquis of Grana; the Prince of Orange. September 1674: the Spanish tercios to be taken from the allied army for Flanders and Brabant; Monterrey's quarrel with the Prince of Orange (27 Sep, in the period clear: a copy of the Prince's letter sent so that Villahermosa and the Baron of Hoensbroeck, as eyewitnesses, may say in secret whether it fits the facts). Per-letter summaries are at the head of each file in `translation/`. Identifications in round brackets there are ours and are not checked against a printed source.

## Remaining gaps

- 31 codes of the 27 Sep held-out are not in key v2; in the eight bare letters (counting 23 Sep once, copy 2) 188 groups are codes not in key v2 - blocker: open-codes; the proposals in `reading/proposed_values_*.tsv` are untested, and the translated letters of 2 Apr (ff. 303 and 333) and 1, 6 and 7 Sep (ff. 283-297), whose images are held (pages 287-310, 337-340), have not been aligned
- 83 unread stretches in the eight bare letters (listed in each reading as `[?: ...]`) - blocker: open-codes; most hold a code not in key v2 or a reader dispute the sense does not settle
- 16 Sep, f. 176r: the faded copy - blocker: illegible; 29 of its groups are doubtful; the fresh copy f. 177r carries the text
- the rest of the fragment on image 343 R, which runs on to image 344 - blocker: not-attempted; image 344 was not fetched
- the period decipherment of 23 Sep (made "on the 25th", note on f. 261v) and the translation of f. 174 that the Inventario mentions - blocker: not-attempted; not on the pages held (images 268-274 and others were not fetched)
- the translated letters of 2 Apr (ff. 303 and 333) and 1, 6 and 7 Sep (ff. 283-297) - blocker: not-attempted; their images are held (pages 287-310, 337-340) but they have not been aligned with their cipher, so they have not extended key v2 (recorded separately at the integration of PR #1199, 3 Dec 2026)
- the eight bare letters re-decoded with a key that includes the 27 Sep letter and the aligned translated letters - blocker: not-attempted (Escalation "retry"; recorded at the integration of PR #1199)
- printed editions beyond the upstream vetting of 6 Nov and the Inventario - blocker: not-attempted (Escalation "print"; recorded at the integration of PR #1199)

## Escalation

- [x] siblings: the volume's other systems sampled (Monterrey 1675, Constable of Castile): different keys
- [x] clear-pages: clear of 27 Sep found on f. 272 (used as held-out H2); 23 Sep decipherment and f. 174 translation not on the pages held
- [n/a] known-keys: no key of this system is known in DECODE, the repository or print (upstream vetting of 6 Nov)
- [ ] print: no edition searched beyond the upstream vetting of 6 Nov and the Inventario
- [x] key-rebuild: EM alignment on two letters (key v2), tested on a third; the 27 Sep letter and the translated letters of 2 Apr and 1, 6, 7 Sep not yet added
- [ ] retry: the bare letters have not been re-decoded with a key that includes 27 Sep

## Maintainer review (3 Dec 2026, PR #1199)
Integrated from PR #1199 (Andrew Beling) with these fixups, each a decision by Daniel Bourdeau, 3 Dec 2026, applied by
Claude (AI agent) for Daniel Bourdeau:

- **Reading reviews**, by Claude (AI agent) for Daniel Bourdeau: **A** for the three letters with a period clear (30 Mar
  from the Duke's decipherment, 8 Apr and 27 Sep from the clear copies of the time), whose text is that of the period;
  **B** for the eight bare letters read with key v2: coherent sentences in context (for example 29 Jun continues the
  clear sentence on Marignian's regiment, "marche azia la Villa de «Diesmude»"), every departure marked in place, but
  heavy with supplied values and settled disputes (strict read shares 0.51-0.73). The readings were read as sentences
  against their translations; the transcriptions were not compared with the images here.
- **Held-out tests.** H1 0.775 against a best control of 0.250 and H2 0.791 against 0.227, each against a bar of 0.70
  fixed in its protocol beforehand. Neither freeze was posted to the freeze registry (issue #1023), so under
  CONTRIBUTING both freezes count as notices; the FreeTSA (RFC 3161) stamps show the time independently.
- **Headers.** `key.tsv` and five reading files (04xx, 0509, 0629, 0916_f174, 0916_f176) called key v2 "untested"; they
  were written before H2 and now say that key v2 passed H2. The frozen copies (`verification/key_v2.tsv` and the
  manifests) are unchanged.
- **Method step 1** corrected: lead 2253's verdict is `partly_read` (see the bracketed note there).
- **Credit.** The `new cipher` credit for lead 2253 now names issue #254, where the lead was reported, beside issue
  #969, the rule for finders' credits.
- **Write-up held**: Status is in progress. The gaps on the translated letters, the re-decode, image 344, the 23 Sep
  decipherment images and print have no outside blocker, so under the stopping rule "read in part" is not yet a
  stopping point; they are listed under Remaining gaps as not-attempted, and Andrew Beling is asked on the pull request
  whether he plans to align the translated letters and re-decode.
- **Lead 2253** stays closed (`partly_read`), its note amended through `docs/_check_catalogue.py --close`; the other
  three systems are re-issued as leads through `research/issue_leads_2026-12-03_lead2253_split/candidates.json` and
  `merge.py`: 3981 Constable of Castile (Madrid 1673-75), 3982 Monterrey (Madrid/Aranjuez 1675), 3983 Borja (Madrid
  1673/1679).

## Transcription doubts

- 4 or 9 (all letters) - read: as each reader wrote it, `?` kept; checked: image (H2 places), decode, both transcriptions; the hand's 9 with a straight tail looks like its 4 (e.g. 27 Sep 277 R 21 first group, 54 or 59, left to the pivot reader).
- 7 written ")" (all letters) - read: 7; checked: image; "27" against "77" at 277 R 11 not decided, pivot reader's 27 kept.
- t / ~t, t^ / ~t^ (27 Sep, five places) - read: unbarred where the crossbar is the normal short one; checked: image (277 R 7, 17; 278 L 14); a t with a double bar read ~t (278 L 18).
- barred n-shaped sign (27 Sep, five places) - read: ~n (one reader wrote ~k); checked: image (277 R 10).
- ~a / ~o, ~d / ~o, ~x / x (27 Sep 277 R 6, 277 R 20, 278 L 4) - read: ~a, ~d, ~x; checked: image.
- 13 places (and half of a 14th) of the 27 Sep cipher not decided on the image (strike or not on g and t; 97 or 47; 57 or 53; ~t, ~z or #tl) - read: pivot reader R_B; checked: image, both transcriptions; listed with "pivot" in `verification/h2_settle_decisions_v2.tsv`.
- 8 Apr and bare letters: reader differences are listed and settled in each reading file (`disp` entries) and in `verification/heldout_settled_raw_v1.txt`'s source `settle_heldout.py`; not re-checked on the image here.

## Credit

- **Lead.** Brice Dudout found lead 2253 (4 Nov 2026, issue #254), with the period translations noted for the 30 Mar and 8 Apr letters.
- **Period readings.** The Duke of Villahermosa's decipherment of 30 Mar, and the clear copies of 8 Apr and 27 Sep, are readings made at the time. Every word of those three letters rests on them, not on our key; the keys were rebuilt from them.

## Checks

- `sh scripts/check_all.sh`: reruns the settling of 30 Mar and 8 Apr from the raw readings, the H1 and H2 held-out and reference files, the H2 settling, the four manifests, the key v2 alignment input and the decryptions, and compares each with the file kept here; then prints the counts (`scripts/count.py`).
- `sh scripts/build_key.sh`: reruns the EM alignment (about 6 minutes) and compares the code-to-value table with `key.tsv`: every value is the same; the agreement counts in column 4 differ by one or two at seven codes.
- `python tools/holdout/check.py monterrey1674`.
- **Cold check** (2 Dec, about 21:58-22:05 EST) by an independent AI agent of ours (Claude Opus 5.5, which did none of the work), from the commit alone: all the checks above pass; the key, held-out, decode and agreement counts, scores, z values and stamp order recompute; the 27 Sep cipher lines 1-2, three image decisions, the 27 Sep clear's date line and image 279 R were checked on the images and match. It found four faults, all corrected in this version: the April reading's strict words (90, not 112), the H2 settling counts, a missing `.gitattributes`, and this record. It also corrected folio numbers (April letter, fragment) and the start of the folio shift.

## Files

- `key.tsv`: key v2 (code, value, occurrences, agreeing, other values). `verification/key_v1.tsv`: key v1.
- `verification/`: protocols, addenda, manifests with RFC 3161 stamps, held-out and reference files, results, settling scripts; `h2_readings/` the two blind readings of the 27 Sep cipher and clear.
- `transcription/`: the settled 30 Mar cipher and decipherment; `raw/` every blind reading (`<date>_<image>_<reader>.tsv`).
- `decryption/`: unedited output of key v2 on the bare letters and on the 27 Sep held-out.
- `reading/`: the readings as sentences (W1, W2), with the decode beside each line where W2 read it. Paths inside them (`reading/0509.txt`, `bare_R1/...`) are those of the working folder: `reading/X.txt` is `decryption/X.txt` here, and `bare_Rn/<file>.tsv` is `transcription/raw/<file>_Rn.tsv`.
- `translation/`: English translations.
- `scripts/`, `key_build/`.
