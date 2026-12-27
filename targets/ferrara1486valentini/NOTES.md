# ferrara1486valentini: the cipher of Cesare Valentini, Ferrarese envoy at Pozsony, to Ercole I d'Este, 1486 (DECODE R1119, R1121)

Status: in progress (submitted 25 Dec 2026 as a target folder; no page, ledgers, claims review or DECODE queue entry yet). Outcome: key recovered from adjacent plaintext; decoded, not read (clean share 0.291 by `docs/_check_reading.py`, target-wide; R1119 files 0.2 and 0.4). Text class: known in clear (contemporary clear texts of 1486: slip 46 for R1121, slip 9a for R1119). New here: the key, rebuilt from one letter and its contemporary decipherment and tested once on a second letter.

Archivio di Stato di Modena (ASMo), Archivio Segreto Estense, Cancelleria, Carteggio Ambasciatori, Ungheria, b. 1/13. Photographs: DECODE (R1119: 2 images; R1121: 1 image) and the Vestigia database (vestigia.hu). DECODE states that its images are not in the public domain and may be published only with the archive's permission, so **no image is reproduced in this folder**. Record numbers "Vestigia NNNN" are Vestigia's; "DF" numbers are the MNL OL photocopy numbers Vestigia gives.

| Document | Date | Shelfmark | Cipher | Decipherment of the time |
|---|---|---|---|---|
| R1121 (training) | Pozsony, 7 Oct 1486 | b. 1/13 no. 22 (Vestigia 1512, DF 294584) | 11 lines at the foot of the recto; 468 tokens (measured, `transcription/R1121_cipher_tokens.txt`) | slip foliated 46 pasted on the verso (no. 22c, Vestigia 4011, DF 294584-c); a second clear extract, slip 45 (no. 22b, Vestigia 4010) |
| R1119 (held out) | Pozsony, 4 Aug 1486 | b. 1/13 no. 9 (Vestigia 1425, DF 294499) | one paragraph on p. 3; 138 tokens (measured, `transcription/R1119_cipher_tokens.txt`) | no. 9a (Vestigia 1426, DF 294499-a), catalogued as a "simple copy": a contemporary clear text of the cipher passages; hand attributed to Giovanni Maria Parenti (Valentini's chancellor) by Kuffart, Verbum 23/2 (2022), App. II p. 325; a Ferrarese origin is not excluded (the hand resembles 20a, DF 294575-a); originals at ASMo not seen (see Correction) |

Kuffart (2022) says Valentini's report of 4 Aug 1486 to the duke is in his own hand (PRIOR_ART.md); the hand of R1121 was not checked. The work was done by Claude agents (Opus 5.5) for Malcolm McBratney on 25 Dec 2026; every step is stamped (RFC 3161 x4 and OpenTimestamps) and listed in `LEDGER.md`.

## Prior work

Full record with quotations: `PRIOR_ART.md`. In short:

- Both passages survive in contemporary clear text: slip 46, the decipherment pasted on the verso of R1121, and slip 9a with R1119, a contemporary clear text of the cipher passages (hand attributed to Giovanni Maria Parenti (Valentini's chancellor) by Kuffart, Verbum 23/2 (2022), App. II p. 325; a Ferrarese origin is not excluded (the hand resembles 20a, DF 294575-a); originals at ASMo not seen). The readings are therefore not new. The slips have no bibliography on Vestigia, and DECODE shows "Inline Plaintext No" and no key for either record.
- Printed edition: Nagy and Nyáry, *Magyar diplomácziai emlékek Mátyás király korából* (MDE) III (1877), searched page by page over pp. 110-208 (HathiTrust full text), and MDE IV (1878) supplement over pp. 361-396: neither letter is printed, and none of the distinctive cipher words occurs ("cinquemilia", "vintemilia", "Bernardino", "Soldano", "promittens", "saldare", "offerisse"). MDE III prints Valentini's letters of 3 and 4 Aug 1486 in his secretary Parenti's hand (nos. 100 and 101, pp. 137-152) and no. 121 of 7 Oct 1486 (pp. 189-190), all different letters. At p. 168 the editors mark an omitted cipher passage of another letter as "(..... titkos jegyekkel)", "in secret signs".
- No key for this cipher was found in print, on DECODE, in Cyphersolver (`sadoleto1482` and `costabili1491` hold other Ferrarese keys of 1482 and 1491; their values differ, see Escalation), in Tomokiyo's Cryptiana, in Lasry's GL.htm and papers, on Zenodo, arXiv or GitHub.
- Not excluded: a period key sheet in ASMo, Cancelleria, Cifrario, "Cifre con Ambasciatori e Agenti Estensi all'Estero, B. 4 (XV century)" (cited from Ilardi 1962 by NoAutopilot/cipher-lab; not online, not examined).

## Key

`key.tsv` (52 rows: 41 letter signs with at least two witnesses, 2 letter signs with one, 9 word and name signs and groups), with the slip words in which each sign stands. The frozen original with token descriptions is `KEY_R1121_v1.0.md` (md5 7c354826e068e3b0efbfd8d0fe2dadbe, frozen 2026-12-25T02:46:31Z). The sign labels are this project's ASCII names for graphic signs (described in KEY_R1121_v1.0.md); they are not a published standard.

- A homophonic letter cipher of graphic signs: e has 3 signs, i 4, p 3, u/v 3; a, c, d, l, m, n, o, q, r, t 2 each; one sign for ss.
- Word signs: et (two forms), con/com/cum (trident), che, perche; name signs for the Queen, the King of France and a four-sign group for the King of Hungary; the code word "ambigo", written in clear letters, for Oratore/Ambasciatore.
- Word division is kept; clear words stand inside the cipher.
- Method: key recovered based on adjacent plaintext (the decipherment pasted on the same leaf). Not a ciphertext-only break.

## Test: R1119, held out (first pass, figure of record)

Order (stamped, `verification/`): key and R1121 alignment frozen 2026-12-25T02:46:31Z; R1119 transcription frozen 02:47:44Z; one decode; only then was slip 9a opened and used as the reference. Honest limits: an overview image of R1119 was looked at before the key freeze to find the cipher block, and slip 9a's catalogue incipit was known from metadata. The reference (which slip letter each cipher token should give) is our own alignment, made after the decode.

| row | tokens | S right | E wrong | N not in key |
|---|---|---|---|---|
| A | 34 | 26 | 5 | 3 |
| B | 7 | 4 | 3 | 0 |
| D | 44 | 38 | 3 | 3 |
| E | 26 | 22 | 3 | 1 |
| F | 27 | 21 | 3 | 3 |
| all | 138 | 111 | 17 | 10 |

111 / 138 = 80.4% of tokens; 111 / 128 = 86.7% of tokens whose sign is in the key. Sums: 26+4+38+22+21 = 111; 5+3+3+3+3 = 17; 3+0+3+1+3 = 10. Script: `scripts/controls.py` (reproduces `controls/CONTROLS_R1119.txt` exactly).

Controls (same script):
- key shuffle, 5,000 at seed 20261112: 0 at or above 111, max 37, mean 6.4; seed 7: 0, max 31, mean 6.3;
- shuffled ciphertext with the real key, 5,000 at seed 20261112: 0 at or above 111, max 21, mean 8.9; seed 7: 0, max 19, mean 8.9.

Second pass, labelled as such and not the figure of record: adding the three values slip 9a gives for signs missing from the key (EQ = a x4, PHI = con, f4x = per x2) brings it to 118 / 138 = 85.5%. Those values are not in key.tsv; they have not been tested on a new passage.

`docs/_validate.py` was not run (it needs the `lang/` models, which the sparse clone did not fetch). `tools/holdout/` was not used: the freeze order rests on our RFC 3161 stamps of the manifests in `verification/`, which README Conventions accepts as a publication of the freeze, but the measurement was made with `scripts/controls.py`, not `tools/holdout/measure.py`.

## Blind second reading of R1119

A separate agent transcribed R1119 from the two DECODE images only, without the key, the slips or our transcription (`blind/BLIND_TRANSCRIPTION_v1.0.md`, stamped 2026-12-25T03:14:05Z). A label map from its sign names to ours was frozen before alignment (`blind/LABEL_MAP_v1.0.tsv`, 03:15:42Z); the mapper saw both transcriptions, and 9 map lines are marked weak.

- Agreement (Needleman-Wunsch per row, `scripts/align_blind.py`): 114 of the 132 positions where both readers have a sign = 86.4% (112 / 130 = 86.2% without the two markers; 114 / 146 = 78.1% counting one-sided positions). 17 disagreements, 9 of them in row F.
- The frozen key run once on the blind transcription: S 97 / E 31 / N 10 of 138 = 70.3% (97 / 128 = 75.8% of in-key signs).

## Reading

- R1119: `R1119_decryption.txt` (unedited key output), `R1119_reading.txt` (holes marked), `R1119_en.md`. Strict word count (`scripts/count_words.py`): 25 cipher words, 13 holes, 12 read = 48.0%. Under the 60% line of README Conventions, so R1119 is **decoded, not read** here. Its text is known from slip 9a.
- R1121: `R1121_decryption.txt` is the key applied to its own training text (not a test). The text is the decipherment of the time, `R1121_slip46_contemporary.txt` (our reading of slip 46), translated in `R1121_en.md`.
- Content: R1119 (4 Aug 1486): the papal confirmation of Ippolito d'Este at Esztergom is said to cost 5,000 ducats; Count Bernardino says the Esztergom revenue does not exceed 20,000 ducats and that Ferrara should put its own man over it. R1121 (7 Oct 1486): Queen Beatrice tells Valentini that a French envoy is coming with a commission concerning "the friend", whom the King of France holds; a Hungarian priest has spoken with him; the friend offers to be held by the King of Hungary and says he would become a Christian; the envoy also seeks a league against Duke Maximilian. "The friend" fits Prince Cem; the name is not in the text (our identification; MDE III nos. 108 and 116 concern the "Andreolo" plan for Djem's escape the same autumn).

## Transcription doubts

- b / d6 / bv (R1119 rows D and F; R1121 throughout) - read: s / d / i as in the key; checked: decode, transcription; the blind reader splits this family differently (D#26, D#34, F#6, F#10), and the web copy (3072x4096) does not settle it. Unresolved; marked in the gaps.
- 8 vs S5 (R1119 A, D, E: "confirmaTione", "conTe", "vinTe") - read: 8 = c (key value); checked: decode, transcription; the slip has t in all three places, so either a look-alike of the crossed-S t or an unrecorded homophone of t. Counted as E in the test. Unresolved.
- Row F, nine signs (R1119 F#1, 2, 6, 7, 8, 10, 22, 23, 24) - read: ours S5, f4x, b, S5, gl, b, q9, L, S5; checked: transcription; the blind reader has S12, S02, S06, S42, S16, S24, S13, S08, S42. Not checked on a better image. Unresolved.
- "o o t" (R1119 B) and "sg o" (R1119 E) where the slip has "li" / "l" in "milia" - read: u u e / a u; checked: decode; possibly a ligature misread as separate signs. Unresolved.
- lt in "ducati" (R1119 A) - read: q; checked: decode; a stray sign where the slip has nothing. Unresolved.
- gl in "offerisse" (R1121 l. 5) - read: r (its value in 3 other places); checked: decode against the slip, which has ff here. Unresolved.
- z vs crossed f in "senza" (R1121 l. 1) - read: f with a bar, value z uncertain; checked: decode. Unresolved.
- Row G of the blind transcription ("S46 ? S22 S09 S38") - read: clear text by us; checked: transcription; the blind reader also doubted it. Not counted as cipher.

## Remaining gaps

- R1119 row F, nine signs read differently by the two readers - blocker: workable; needs a better image or a fresh look at the Vestigia copy at full size
- signs EQ, PHI and f4x (R1119), values from slip 9a only - blocker: workable; test on a new held-out passage before adding them to the key
- the b / d6 / bv family and the 8 / S5 pair - blocker: workable; settle on the image
- R1121 line 1 opening three signs, line 7 flourish and reversed c, line 10 four signs between "anche" and "per" - blocker: workable; no counterpart on the slip, possibly nulls or name signs
- R1121 line 3, seven signs before "bu.regni" (a place where the King of France holds "the friend") - blocker: workable; the slip word is not read
- the split of the four-sign "King of Hungary" group (R1121 ll. 1, 5, 10) - blocker: open-codes
- name signs BOX and YCROSS (R1119 D, the slip's "La Mta del Re de Napoli") and the markers OVAL and BOX - blocker: open-codes
- R1119 as a reading: 12 of 25 cipher words - blocker: workable; most holes come from the doubtful signs above
- the other Valentini cipher passages among his roughly eighty reports (Kuffart 2022) - blocker: workable; not searched, and the real use of the key
- a period key sheet in ASMo Cifrario B. 4 - blocker: needs-physical-access

## Escalation

- [x] siblings: R1119 and R1121 both used (one to build, one to test); their slips 9a, 22b and 22c located on Vestigia. Other Valentini letters not yet searched for cipher.
- [x] clear-pages: the slips give the clear text (Vestigia catalogues them as "simple copy" and "extract-copy"); slip 46 is pasted on R1121, slip 9a is a separate strip.
- [x] known-keys: compared with the Ferrarese keys in this repository. sadoleto1482 (1482): 8 = f, 7 = s, pi = l, 4 = m, against ours 8 = c, 7 = d, pi = t, f4 = f. costabili1491 (1491): 8 = m, 7 = f, L = h, T = d, + = a, against ours 8 = c, 7 = d, L = a, T = m, f4 = f. Different alphabets, as far as shape labels made by different readers can show. buda1489 and buda1490 are Milanese. No key of Beatrice's 1486 ciphers (beatrice1486, beatrice1486b) is held, so the May 1486 letter R1143 was not tried.
- [x] print: MDE III pp. 110-208 and MDE IV pp. 361-396 (HathiTrust full text); Kuffart 2022; Kuffart and Neumann 2021; Vestigia 4 (2023). Nothing printed of either cipher passage.
- [ ] key-rebuild: only the labelled second pass (EQ, PHI, f4x).
- [ ] retry: not run.

## Filing (25 Dec 2026)

- Per-letter figures: R1119 held out, frozen key on our transcription 111 / 138 = 80.4%; on the blind transcription 97 / 138 = 70.3%; blind agreement 114 / 132 = 86.4%; controls 0 of 5,000 at seeds 20261112 and 7 (key shuffle and shuffled ciphertext). R1121 is the training text and has no test figure.
- Caveats: a single key-builder (one agent made the key and the reference alignment); an overview image of R1119 was seen before the key freeze; ASMo Cifrario B. 4 (a possible period key sheet) is unchecked.
- Prior art was re-checked on filing day (GitHub issues, pull requests and code; positive controls run). The outside non-Anthropic prior-art check was waived by the project owner because the available models refused; the waiver is recorded.

## Correction (25 Dec 2026): slip 9a

- OUR ERROR (an assumption stated as fact). The filed text called slip 9a (DF 294499-a, Vestigia 1426) a contemporary chancery decipherment made in Ferrara. Nobody had shown that. It is now described as a contemporary clear text of the cipher passages; hand attributed to Giovanni Maria Parenti (Valentini's chancellor) by Kuffart, Verbum 23/2 (2022), App. II p. 325; a Ferrarese origin is not excluded (the hand resembles 20a, DF 294575-a); originals at ASMo not seen.
- Hand comparison of the Vestigia web images (one reader, no palaeographer): inconclusive. 9a is not Valentini's hand; it shares at least five letter forms with 20a (DF 294575-a), which Kuffart (Művészettörténeti Értesítő 72, 2023, n. 15) calls the Ferrarese chancery decipherment of DF 294575. Only the originals or a palaeographer can settle it.
- The held-out figures do not change (111 / 138 = 80.4% ours, 97 / 138 = 70.3% blind, controls 0 of 5,000 at both seeds): the test needs only that 9a is an independent contemporary clear text of the cipher passages, and it is one either way.
- NOT FIRST for the plaintext stands: slip 9a is public on Vestigia.
- Kuffart newness check (10 works searched, 9 in full text, Kuffart 2014 by summary only, 1 not reached): none prints slip 9a or uses the cipher content of DF 294499; the content of the cipher passage is not in print as far as these checks reach (small residual risk).
- The frozen comment in `scripts/controls.py` still says "chancery slip Vestigia 1426"; the script is not edited, so that it matches its stamped copy.

## Caveats

1. Every transcription, alignment, map and reading here was made by AI agents. No person has checked a sign against the image.
2. Our transcription and the reference alignment to slip 9a are single-reader. The blind reader's text scores 70.3%, ten points under ours.
3. Images are the Vestigia web copies (3072x4096) and DECODE photographs taken at an angle; small signs are about 25 px tall.
4. The key is partial: it gives no value to 10 of the 138 R1119 tokens and leaves the R1121 items above open.
