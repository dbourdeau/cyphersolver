# morganmary1586: Thomas Morgan to Mary Queen of Scots, 21 March 1586 (TNA SP 53/17 nos. 32-33; DECODE R3884, R3886; key leaf SP 53/22 f. 43, R3949)

Status: in progress (filing package FILE-MQS-MORGAN v1.0, 25 Dec 2026: target folder only; no page, ledgers, claims review or DECODE queue entry yet). Filed 25 Dec 2026 on Malcolm McBratney's standing filing say-so. Text class: decoded, not read here; known in clear (deciphered by Thomas Phelippes in 1586; printed by Murdin 1759). New here, as far as the checks reach: a frozen held-out decode of one cipher block with the known key, a blind second transcription, and a line-by-line comparison of the cipher against both period decipherments, which finds two small omissions in Phelippes's fair copy.

Citation: TNA SP 53/17 no. 32 (cipher, with interlinear decipherment) and no. 33 (fair-copy decipherment); DECODE records 3884 and 3886; key leaf TNA SP 53/22 f. 43 (DECODE record 3949), endorsed "An addition to the alphabet between the [Q. of Scots] and Morgan".

Zenodo deposit: https://doi.org/10.5281/zenodo.25620910 (CC BY-NC 4.0, dataset, 25 Dec 2026; zip md5 ad107c9f43fd4b6c8cb551484958b879).

Licence of the files in this folder: CC BY 4.0 for text and MIT for code (scripts/). **No images are included.** TNA images are Crown copyright under the Open Government Licence; DECODE holds the photographs used.

The work was done by Claude agents (Opus 5.5) for Malcolm McBratney on 25 Dec 2026. Every step is stamped (RFC 3161 x4 and OpenTimestamps) and listed in `LEDGER.md`.

AI-checked; no person has checked this by hand. The checks were done with AI tools.

| Document | Date | Shelfmark | What it is |
|---|---|---|---|
| no. 32 (R3884, 14 images) | 21 Mar 1586 (Murdin: "Ultimo Martii, 1586"; Cecil Papers III no. 260: "Mar. 31/Apr. 10") | SP 53/17 no. 32 | Morgan's cipher letter with an interlinear decipherment above every line (Thorpe 1858: "with interlinear explanation by Mr. Phelippes") |
| no. 33 (R3886, 23 images) | same | SP 53/17 no. 33 | Phelippes's fair-copy decipherment of the letter and of the Arundel instructions |
| key leaf (R3949) | - | SP 53/22 f. 43 (f. 372 old foliation) | "An addition to the alphabet between the [Q. of Scots] and Morgan"; identified by Tomokiyo as the key of no. 32 |

## Prior work

Full record: `PRIOR_ART.md`. In short:

1. The text is known: Phelippes deciphered it in 1586 (nos. 32 interlinear and 33); Murdin (1759) prints it in full from the Hatfield copy; Boyd, CSP Scotland VIII no. 305 (1914) calendars it.
2. The key is known: Tomokiyo (Cryptiana, mary.htm) names SP 53/22 f. 43 as the key of no. 32.
3. **No published, human, line-by-line comparison of the cipher against its decipherment was found**, and no published note of the two omissions. An independent outside literature search (a separate Claude account, run blind to this project, stamped 2026-12-25T04:52:35Z) reached the same verdict. Its gaps (Boyd viii unread there, Hicks 1964 unread there, Hatfield CP 164/30-40 unseen) are listed in `PRIOR_ART.md`; our own check read Boyd viii in local OCR and Hicks 1964 by search-inside only.

## Key

`key.tsv` (36 rows: 28 letter signs, 6 word signs, 2 nulls), with the evidence for each. The frozen original is `KEY_MORGAN_v1.0_25Dec2026.tsv` (md5 3e86fa75a208519a737dacfd27edec81, frozen 2026-12-25T03:40:15Z). Sources: the key leaf f. 43, read by eye, and training on f. 213 cipher lines 1-3 against their interlinear decipherment (a different passage from the test block).

- A homophonic letter cipher of graphic signs (three signs for a, two for e), word signs for of, with, and, that, not, to, and a null list.
- Not in the frozen key: the doubling sign DBL, the Howard sign, the French-ambassador sign, h-bar, dagger, beta. One label (DL) covers the f and k delta-forms, so f decodes as k.
- Method (Lasry): read with known key. The key leaf survives; the training lines only filled in sign values the leaf drawing left unclear. Not a ciphertext-only break.

## Test: f. 217 cipher lines H1-H5, held out (first pass, figure of record)

Block: SP 53/17 no. 32, f. 217 (DECODE R3884 image P4, 2322x3239 px), the five cipher lines from about y = 1400 px whose interlinear begins "place I have written also to the Lo. H. Howard". 370 units (measured: `python docs/_check_profile.py --measure transcription/TRANSCRIPTION_MQSCMP02_v1.0.txt --drop-first`).

Order (stamped, `verification/`): key frozen 03:40:15Z; transcription and decoder frozen 03:43:44Z; reference (the interlinear on the same lines) written and frozen 03:44:22Z; one decode 03:44:31Z; controls 03:45:39Z.

Grades per unit: S = its letters fall in matching blocks of one alignment of the whole decoded block against the whole reference; E = not; N = no value in the frozen key. Nulls are left out of the base.

| line | units | S | E | N | nulls | S share |
|---|---|---|---|---|---|---|
| H1 | 81 | 69 | 4 | 5 | 3 | 69/78 = 88.5% |
| H2 | 71 | 66 | 3 | 0 | 2 | 66/69 = 95.7% |
| H3 | 70 | 55 | 7 | 6 | 2 | 55/68 = 80.9% |
| H4 | 71 | 61 | 6 | 3 | 1 | 61/70 = 87.1% |
| H5 | 77 | 65 | 9 | 3 | 0 | 65/77 = 84.4% |
| all | 370 | 316 | 29 | 17 | 8 | **316/362 = 87.3%** |

Sums: 69+66+55+61+65 = 316; 4+3+7+6+9 = 29; 5+0+6+3+3 = 17; 3+2+2+1+0 = 8; 316+29+17+8 = 370. Valued units only: 316/345 = 91.6%. The per-line split is derived from the single first-pass grade string (`controls/DECODE1_firstpass.txt`); the grading was run once over the whole block, not per line.

Controls (`scripts/controls.py`, reproduces `controls/CONTROLS_MQSCMP02_v1.0.txt` exactly, rerun 25 Dec 2026): real score 0.8235 (difflib ratio, 370 tokens, 441 reference letters).
- key shuffles, 5,000 at seed 20261112: 0 at or above real, best 0.2929, mean 0.1587; seed 7: 0, best 0.2979, mean 0.1599;
- shuffled ciphertext with the real key, 5,000 at seed 20261112: 0, best 0.3354, mean 0.1667; seed 7: 0, best 0.3129, mean 0.1666.
- Real rank 1 of 5,001 in all four.

## Blind second reading

A separate agent (BLIND-MQS-02c) transcribed f. 217 from the image with its own labels, without our key, transcription or reference, and froze it (stamped 04:08:13Z) before opening our files. Its labels were mapped onto ours after (`blind/LABELMAP_v1.0.tsv`; the map was made after seeing our labels, mechanically, and recorded).

- Agreement (difflib on label sequences, per line, 2M/(a+b)): 156/160, 138/143, 134/142, 134/142, 144/153; total 706/740 = **95.4%** (353 of 370 units each side). Three of the 17 disagreements are label-set artefacts (Hbar x2, beta), not reading differences.
- Frozen key run once on the blind transcription: **S 311, E 36, N 15 = 311/362 = 85.9%** (valued 311/347 = 89.6%), against 87.3% on ours.
- The blind reader's line 1 is our H1 (one-line offset in its own numbering, recorded before scoring); its sixth line has no counterpart and was not scored.

## The comparison (COMPARISON_v1.0.md)

The block in the fair copy is at f. 393 (R3886 image P22, right leaf). Both DECODE records are out of folio order; the folio map is in `COMPARISON_v1.0.md`.

| # | Cipher (frozen decode) | Interlinear (f. 217) | Fair copy (f. 393) | Weight |
|---|---|---|---|---|
| D1 | "alreadi" (A 5 EPS E A CO RHO, all graded S) | "alredy" | "I have given him some addresse": no "alredy" | omission, sense-neutral |
| D2 | "your [z-sign] frendes": the sign glossed "ma[jes]ties" in H1 | "your ma[jes]ties frendes", with a stroke that seems to strike "ma[jes]ties" | "your frendes": no "majesty's" | omission, small shift; needs a person's eye |
| D3 | "until your selfe had" | "untill your selfe had" | "till your ma[jes]ty had" | wording |
| D4 | Howard sign x3 | "the Lo. H. Howard" x2, "him" | "the L. H. Howarde", "the L. Harry", "him", "that L. Harrye" | editorial |
| D5 | French-ambassador sign x2 | "wth the Fr. Embassador" x2 | second: "wth the sayd Embassador" | editorial |

No sense change in the interlinear decipherment of this block. The printed witnesses agree with the fair copy: Murdin (1759) p. 488 and Boyd VIII p. 266 lack "already"; Murdin reads "your Frendes"; Boyd leaves the "further offred" sentence out.

## Transcription doubts

- D2 sign in H5 (the big z-form between "your" and "frendes") - read: 3 (= c in the frozen key); checked: transcription, decode, interlinear gloss at 3x, blind reader (agrees on a sign there); whether the gloss "ma[jes]ties" is struck is not certain. Unresolved: needs a person's eye on f. 217.
- DL delta-forms (f and k) - read: one label DL = k; checked: decode; f-words decode with k ("kor", "kurther", "okered", "selk"). Key/label limit, counted E. Unresolved.
- "/" slash - read: always E = e; checked: blind reader reads short strokes as I in four places. Unresolved.
- EPS in "alredy" (H3) - read: EPS = r; checked: decode, blind reader (agrees: EPS); the key value rests on one training place. Weak.
- "spectiall" (an RC read inside "speciall", H1) - read: RC; checked: transcription only. Unresolved.
- "to doue hit" (H5) - read: DOT and HH after "doe"; checked: decode against both decipherments ("to doe it"). Probably our misreading. Unresolved.
- "Nichlas" (H2) - one sign possibly missed; checked: decode. Unresolved.
- Blind-reader disagreements (17 units): I vs E x4, DL G vs Hbar x2, EPS vs c x2, o vs DOT, CO vs DOT x2, I vs G, B vs beta, two signs only in ours (H1), one E and one E/DOT one-sided. Listed in `blind/ALIGN_OUT_v1.0.txt`.

## Remaining gaps

- D2: whether the gloss "ma[jes]ties" on f. 217 H5 is struck through - blocker: needs a person's eye on the image (AI reading is not certain)
- signs not in the frozen key (DBL, Howard sign, French-ambassador sign, h-bar, dagger, beta) - blocker: workable; a key v1.1 frozen before any new block
- the f/k split of DL - blocker: workable; split the label and test on a new block
- the rest of the 14-page letter and the Arundel instructions (R3885) - blocker: workable; untranscribed here
- Hatfield copy CP 164/30-40 (the copy behind Murdin): whether it has "already" and "Majesty's" - blocker: needs-physical-access
- Boyd viii read only in our own local OCR; Hicks's articles in The Month and Studies, Alford's chapters, Bossy, Akkerman and Langman 2024 - blocker: workable; not read
- a non-Anthropic prior-art check - blocker: workable; not done

## Escalation

- [x] siblings: the Arundel instructions (R3885) and the fair copy (R3886) located; the fair copy used as the second witness.
- [x] clear-pages: the interlinear (no. 32) and the fair copy (no. 33) are the decipherments; Murdin prints the Hatfield copy.
- [x] known-keys: the key leaf SP 53/22 f. 43 read and used.
- [x] print: Murdin (1759), Boyd VIII (1914), Cecil Papers III, Thorpe (1858), Pollen (1922), Hicks (1964) search-inside.
- [ ] key-rebuild: key v1.1 (DBL, f/k split) not made.
- [ ] retry: not run on a new block.

## Caveats

1. **Single key-builder.** One agent built the key, made the transcription and wrote the reference. The blind reader checked the transcription only, not the key.
2. **Not blind to the decipherment.** The interlinear decipherment is written above every cipher line and was visible while transcribing; glosses were read to find lines and words. No label was changed to fit a gloss, but bias cannot be excluded, so 87.3% leans high. The blind reader also saw the glosses (it reports not reading them for content; under 5% of tokens touched by them, none decided by their content) and scores 85.9%.
3. Before the transcription freeze the decoder was run once without a reference as a syntax check, output discarded.
4. One block of about 370 units; the rest of the letter is not tested.
5. Boyd viii (subscription on BHO) and Hicks (1964) were not read by the outside check; our own reading of Boyd is from local OCR, of Hicks by search-inside. The Hatfield copy is unseen.
6. Every transcription, alignment and reading here was made by AI agents. No person has checked a sign against the image.
