# Batch 3 reading protocol, flemming1716 (written 11 Dec 2026, before any unit below was transcribed or decoded)

AI agent (Claude Opus 5.5), local only; nothing posted. Same standard as batch 2
(`output/flemming_batch2_2026-12-09/freeze/PROTOCOL_b2.md`, DigiCert stamp 9 Dec 2026 09:52:26 GMT), which this
protocol continues: its units U5-U8 were "not reached", and the maintainers' round-31 review of PR 1617 lists them,
with the rest of the 20 Aug Duplicat and its first copy, as untried items of key v1.

## Key, scripts, measure, pass mark (fixed now; unchanged from batch 2)
- **Key v1 unchanged**: the frozen `output/new_targets_2026-12-03/manteuffel1716/scripts/key_v1.py`, with the frozen
  `decode.py`, `score.py`, `test.py`, `compare.py` and the lexicon `fr_words.json` (hashes in MANIFEST.sha256, identical
  to the batch-2 and round-5 manifests). No value is added or changed. Values outside the key stay holes in the score.
- Measure: `test.py <settled.tsv> 1000 1716`: strict word cover of the decoded letters; null = 1,000 keys made by
  shuffling the key's values over its numbers (seed 1716).
- **Pass mark per unit: strict cover >= 0.85 AND above the maximum of the 1,000 shuffled keys.** Below 0.85 is a miss,
  reported first, even if it reads as French by eye. A unit with fewer than 60 scored letters is reported with its score
  but called "too short to test" whatever the score.

## Units (archive order; the four after U4 are batch 2's U5-U8 with the same headings and frames)
| Unit | Paper | Frames read (Loc. 00695/03) |
|---|---|---|
| V1 | Manteuffel to Flemming, Berlin 20 Aug 1716, Duplicat (p. 252), **the rest after the part read in PR 1617**: from the end of the last run of `03-0318_settled.tsv` (0321R, "qu'il étoit faux, que ...") to the end of the letter | 0321R (rest)-0325 |
| V1c | the same letter's first copy (p. 236), the same stretch: from "qu'il étoit faux que" to the end | 0299R (rest)-0302 |
| V2 | Manteuffel to Flemming, "à Berlin le 29. d'Août 1716" (p. 282, no. 37) with its P.S. | 0356R-0360 (whole) |
| V3 | "Copie de la lettre à S.E. Mr. le C. de Wertern [?] datée à Berlin le 29. d'Août 1716" (p. 286) | 0363R-0364 (whole) |
| V4 | "Copie d'un billet à Mr. le C. de [name to be read] le 29 d'août 1716" (p. 289) | 0368R-0369L (whole) |
| V5 | "Copie de la lettre de Mr. le B. de Loss à S.E. Mr. le B. de Manteuffel datée à Coppenhague le 18 d'août [1716]" (p. 297) | 0377R-0378L (whole) |

V1 is scored; V1c is a second manuscript copy of the same cipher, used only for a collation count (groups equal /
differing, after alignment) and to settle V1 groups that are illegible or disputed in V1 (each such use listed). Units
not reached in this session are reported as not reached. Images: `sources/raw/manteuffel1716_r2/695-03/<frame>.jpg`.

## Per unit
1. Transcription A by the lead agent from enlarged crops of the frames. Transcription B by one helper agent that never
   sees the key, any decode, any earlier transcription or A, working from the same frames with its own crops. Format:
   TSV `run_no frame page anchor_words numbers`; a run = the figures between two clear words; `{a|b}` for a doubt, `?`
   for an illegible group; struck groups `{struck:NN}` (left out of the score); interlinear groups inserted at a caret are
   read in place and noted. For V1c, B's existing blind transcription of 9 Dec (`helperB/B_U3.tsv`, runs 33-36, to
   0300R) is used, and the lead reads the rest of V1c (0300R-0302) once.
2. Both raw files hashed before comparison.
3. Settling rule: a disagreement is settled when the lead, looking at an enlarged crop of that one group on the image
   without decoding it, reads it as A or as B with confidence; otherwise it stays `{a|b}`, unread. Every settlement,
   including a keep of A against B, is written to a decisions file. Runs one reader saw and the other missed are checked
   on the image the same way. Settled files hashed before decoding.
4. Decode once (`decode.py`), score once (`test.py ... 1000 1716`). No re-settling after decoding; later doubts are notes.
5. Strict word count as the repository counts (cipher words read of all cipher words; every supplied letter, guessed
   word, unvalued code and doubtful group a hole), made after scoring, with the script that makes it.

## Disclosure (written now)
- The lead knows key v1 (published upstream) and has, in this session, read none of the decodes of batch 2 or of the
  units above. It read the batch-2 RESULTS.md (which names subjects: Ilgen, Seckendorff, Kirchman, "449") and the last
  lines of `results/U4_settled.tsv` and `helperB/B_U3.tsv` runs 23-36 (figures and anchors only, no decode) to fix where
  V1 starts. It has not looked at any frame of V1-V5 in this session.
- This is the application of a known key (Feldman 1925 plus our second alphabet), not a held-out test of a break.
