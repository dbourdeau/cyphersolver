# villeneuve1737maurepas — Villeneuve (Constantinople) to Maurepas, 18 Feb and 2 Apr 1737: the two undeciphered cipher letters of Archives nationales AE/B/I/414 (catalogue 538)

Source: Archives nationales, AE/B/I/414 (correspondance consulaire, Constantinople), reproduction ordered by Brice Dudout (26 JPEG, received 20 Nov 2026). Images are not distributed; cite « Archives nationales, AE/B/I/414 ».

## Pieces
- T1 — Villeneuve to Maurepas, Constantinople, 18 Feb 1737 (frames 0060-0062): inventory « Lettre chiffrée — lettre non déchiffrée ». 350 cipher groups, clear passages between them.
- T2 — Villeneuve to Maurepas, 2 Apr 1737 (frames 0092-0096 L): inventory « Lettre partiellement chiffrée, non transcrite ». 1,194 cipher groups. (Frames 0093-0097 also show the header strip of a sheet dated 10 Apr 1737 lying behind; it is not a separate cipher letter.)
- Key witnesses (same volume, period interlinear decipherment): 9 Jul 1737 (frames 0197-0202) and 29 Jul 1737 (frames 0230-0231).

## The code
A numeric nomenclator, groups 1-499: single letters with homophones (n = 78, 409, 182; e = 10; r = 164; t = 220, 400 ...), many syllables (co 26, so 469, pe 374, re 51, se 27, ro 292, la 203, de 441/495, que 117, ...) and some words (dans 189, nostre 461, commerce = 410 + ..., roy 447, bien 462). 318 is very frequent and behaves as a null, often between words. It is not the 1737 Villeneuve -> Otter key read by George Lasry (targets/villeneuve1737). Test (2 Dec 2026, `otter_test/`, not pre-registered): page 1 of his key (144 codes, typed from `key_1.png`) was compared with K2, code by code. 69 codes are valued in both keys; 2 values agree (10 = e, 24 = al), and 1 of the 42 codes with status S in K2. The best of 200 random re-pairings also gives 2. So the agreement is at chance level: a different key. Examples: 2 = n there and le here; 78 = ce there and n here; 283 = je there and s here. Pages 2 and 3 of his key were not typed.

## Transcription
Two blind passes (A, B; AI agents without key; B in reverse page order) of targets and witnesses, a blind arbiter on the 62 disagreements (blind/), and a separate careful re-reading of the period glosses (key_source/gloss_careful.txt). Agreement before arbitration: 1,498/1,544 target groups, 1,712/1,781 witness groups. Main confusions: this hand's 3 and 5; groups lost in the binding at the end of left-page lines.

## Key and measure (pre-registered, prereg/)
- PREREG-0 (20 Nov, before any key): TRAIN = witness frames 0197-0199 + 0230-0231; HELD-OUT = 0200-0202 (598 groups); one measure; pass iff >= 0.85 and >= best of 200 controls + 0.30.
- K1 (prereg/KEY-K1-frozen.txt, 218 codes): fitted on TRAIN glosses only (coordinate ascent on edit distance + hard-EM majority + manual curation from repeated words; tools/solve.c, tools/align.py). In-sample 0.858.
- Measure (prereg/MEASURE-RESULT.json): **0.661 vs best control 0.263 (mean 0.120) — FAIL at the 0.85 bar**; margin over controls met. Held-out burnt. Causes: 31 held-out groups absent from TRAIN and 56 seen once; the gloss is often written a little ahead of or behind its number line.
- K2 (key.tsv, frozen before decoding the targets, PREREG-2): same fit on all glossed witness frames; each code marked S (supported) or W (weak). Not separately validated.

## Result
**Decoded, not read** (T1 and T2). The class was decided by Daniel Bourdeau on 1 Dec 2026, on the read bar alone. Outside the opening clause of each letter and a few clauses of T2, the decode does not build sentences. `reading.md` gives fragments joined by "...". It is not a continuous reading, and we do not file one: to make one, most of each letter would have to be restored.

Mechanical count by the rule of #728 (`count728_detail.txt`): T1 108 of 255 cipher words "sure" (0.424); T2 355 of 841 (0.422); both 463 of 1,096 (0.422). Before the sign check of 23 Nov 2026 the counts were 106/255 and 348/838.
- These figures are an **upper bound** of a mechanical count, not a share of text read.
- The counter takes syllables for words: of the 463 "sure" words, 318 have one or two letters, 70 have three and 75 have four or more. For example, `‹po› se si on de` (possession) gives three sure words, and `de le si ‹ci›` (des Siciles) two.
- A recount on a reading was not made, since there is no continuous reading.

186 target groups use codes absent from K2 (186 groups of 1,544, plus one unreadable group). The earlier figure of 234 was counted against K1.

## Historical gist
The Porte intends to conclude a treaty of commerce with the King of the Two Sicilies (Charles of Bourbon); Villeneuve warns Maurepas that it must not harm French Levant trade, reports in April a conference where he was asked about it, the line he took, and the risk that the maritime powers would use the occasion to obtain advantages. The Ottoman-Neapolitan treaty was signed in 1740.

## Remaining gaps
- T1 and T2: no continuous reading; the decode builds sentences only in the opening clause of each letter and a few clauses of T2 - blocker: open-codes (186 target groups with codes absent from K2, 209 groups on the 99 weak codes, values fitted on two glossed letters only).
- Key K2 not validated: the single held-out test of K1 failed (0.661 against 0.85), and the held-out portion is burnt - blocker: needs-physical-access (other glossed letters of 1737 in AE/B/I/414, or the register copy at La Courneuve, would give a fresh held-out portion; not ordered).
- Line ends lost in the binding on frames 0061 L, 0062 L and 0093-0096 L (marked `[G]`) - blocker: illegible (on the reproduction received; the volume itself was not seen).
- Pages 2 and 3 of George Lasry's Otter key not compared - blocker: not-attempted (page 1 already gives agreement at chance level).
- Print: whether Kuneralp's edition of Villeneuve's reports (named in the catalogue 538 vetting, 2 Nov 2026) prints these two letters - blocker: not-attempted (not checked; Vandal 1887 checked, nothing).

## Transcription doubts
- digits 3 and 5 of this hand, which look alike (passim, the main source of the 62 disagreements of the blind passes) - read: as decided by the blind arbiter, `blind/arbiter_decisions.txt`; checked: image (by the arbiter), decode, transcription
- groups at the fold or under the archive stamp (left-page line ends; 0094L, 0062L and others) - read: digits marked `?` in `transcription.txt`; after arbitration, 48 target groups remain unsettled, 16 are probable and 4 unsure, and one is left with two readings (`a|b`); none of these counts as sure - checked: image (passes and arbiter), decode
- nine doubtful digits settled by the blind sign check of 23 Nov 2026 (marked `!`) - read: 304, 239, 318, 2, 495, 32, 203, 366, 270 (see Sign check below); checked: image, decode, transcription
- the interlinear glosses of the witness letters (key source, not the targets) - read: `key_source/gloss_careful.txt`, a separate careful re-reading of 23 Nov; checked: image, transcription

## Escalation
- [x] siblings: the volume's glossed letters of 9 and 29 Jul 1737 used as key witnesses (frames 0197-0202, 0230-0231); the others not ordered
- [x] clear-pages: the clear passages of T1 and T2 used only as context, never to fix a value
- [x] known-keys: George Lasry's Villeneuve -> Otter key of 1737 compared (page 1): agreement at chance level, a different key (`otter_test/`)
- [x] print: Vandal 1887 has no letter of 1737 to Maurepas; Kuneralp's edition of Villeneuve's reports not checked (claims review of the write-up, 2 Dec 2026)
- [x] key-rebuild: K1 fitted on TRAIN and measured once (failed at 0.85); K2 fitted on all glossed frames, frozen before decoding
- [ ] retry: a new held-out test needs more glossed letters of 1737 (reproduction not ordered)

## Tools
`tools/` reads the files of this folder:
- `blind/merged_cipher.json`: the merged transcription frozen on 20 Nov 2026, sha256 9f9ff8ee..., as listed in `prereg/SHA256SUMS.txt`. Added on 2 Dec 2026.
- `blind/` and `key_source/`: the passes and the glosses.
- `key.tsv`: columns `code`, `value_K2` and `status`.
- `sign_check/sheet-V-results.tsv`: the nine confirmed groups, which `load_merged(sign_check=True)` applies as the integration clause says.

Run from this folder:
- `python3 -I tools/count728.py tools - out.txt tools/lexicon-extra.txt`. The second argument is no longer used. On 2 Dec 2026 this gave `count728_detail.txt` byte for byte.
- `python3 -I tools/decode_targets.py tools - <frames>`. Run for T1 and then T2, this gave `decryption.txt` byte for byte.

## Sign check, 23 Nov 2026

Level sought: "AI decipherment, human-checked on a sample of signs" (`outcome.sign_check`, held in `sign_check_pending.json`
until the field is in profile.schema.json; files in `sign_check/`). It checks how nine doubtful digits are written, not the
key as a whole, and it changes neither the class nor the state (then read in part; decoded, not read since 1 Dec 2026).

**Sheet.** Twelve questions: nine targets and three controls. Each question boxes one digit and offers three shapes cut from
sure code groups of the same hand (same letters), plus "none / other shape", "cannot tell", "illegible" and "not a sign". No
gloss, reading, value, place or date was shown. The three controls are digits of sure groups with a known answer (8 of 238,
3 of 318, 5 of 495); **all three correct (3 of 3)**. The nine targets are digits of groups that the transcription had left
unsettled (two blind passes disagreeing, "?" in both, or an arbiter reading marked probable) and whose other digit forms
would give a different word: **all nine answered with the shape that makes the word** (V1 3, V2 9, V3 1, V4 2, V5 5, V6 3,
V7 3, V8 6, V9 0), i.e. confirmed in the expected direction; no target was corrected or left open.

**Who did what.** The checker is Brice Dudout (a member of the project, not an independent reader). An AI model (Claude Opus 5.5)
built the selection rule, cut the thumbnails, built the sheet, scored the answers and read the remarks. The answer key
(which option is which) stayed private until the answers were exported. No image, crop or thumbnail is committed: the
images are Archives nationales study images, not reproduced.

**Rule.** `sign_check/sheet-V-rule.md` (in French, as written), SHA-256
833589ddccc9c3e29834bfae32ef099fee6ba15fda96b043457e1d772e09a653, written and hashed before the thumbnails were cut and
before any answer. It has a written integration clause (section "Intégration"), applied as written, with no change.
Answers: `sign_check/sheet-V-answers.json`, exported 2026-11-23T19:36:44Z, SHA-256
3266f96cd9a331a2f78f2e7227434fa7d257562e2002f2dc62654add081edd77; results: `sign_check/sheet-V-results.tsv`.

**Effect (by the clause, on a copy; merged_cipher.json, key K2 and prereg/ were not touched).** The nine groups become
"planche-sure" (marked `!` in transcription.txt) and the #728 count was redone with tools/count728.py (one change: status
`planche-sure` is accepted like `agree`). New sure words: le (0094L L06, "que le traitt..."), port (0094L L06), le (0094L L13),
de (0093L L12), quel, de and la (0095L L06, "quel on fera au pr[ès] de la"), par (0061L L03), a (0062L L04); the null
318 of 0094L L11 stops being a hole. The nine groups fit the context we already had; the sign check settles the digit, it
does not add values to the key.
- T1: 106 -> **108** sure words of 255 (0.416 -> **0.424**).
- T2: 348 -> **355** sure words of 841 (0.415 -> **0.422**; the word segmentation of two lines changes the number of cipher words from 838 to 841).
- Both: 454 of 1,093 -> **463 of 1,096** (0.415 -> **0.422**). Then still read in part (decoded, not read since 1 Dec 2026, see Result); key still not validated at the 0.85 bar.

**Limits.** One checker inside the project; three controls; the digits were chosen because they were doubtful and the options
were built from the same hand: a diagnostic, not a sample of the text. No person has audited the model's part. This is not a
`human_check`. The check does not touch the 186 groups with codes absent from K2.


## Integration check (2 Dec 2026, PR #913)

By Claude (AI agent) for Daniel Bourdeau; decisions by Daniel Bourdeau, 1 and 2 Dec 2026.

- Points 2-7 of the review of 24 Nov are met at the contributor's commit of 2 Dec: the class (decoded, not read), the "upper bound" wording of 0.422, the 186 groups absent from K2, the NOTES sections, the Otter-key test (`compare.py` read: an exact match after normalising accents, j/i and u/v; 2 of 69 codes agree, the same as the best of 200 random re-pairings, so a different key) and `blind/merged_cipher.json`, which hashes to the value in `prereg/SHA256SUMS.txt`.
- Fixed at the merge: the sign-check limits said "234 groups with codes absent from the key"; now 186 against K2. The OpenAI Codex grades of 28 Nov on T1 and T2 are kept as author notes in `profile.json`, not as reading reviews: a text decoded but not read takes none.
- Not done here: `count728.py` and `decode_targets.py` were not rerun (contributor's scripts; on 24 Nov our own code reproduced the decryption and the #728 count); the transcription and the typing of Lasry's page 1 were not compared with the images.
