# Cold-check reading protocol for the two Loss letters of 25 August 1716 (written 9 Dec 2026, before I transcribed or decoded any group)

AI agent (Claude Opus 5.5), independent checker; I built none of the 6 December work. Local only; nothing posted.
Same standard as the merged `targets/flemming1716/manteuffel-aug1716/freeze/PROTOCOL_b2.md`.

## Units (headings seen on overview images only)
| Unit | Heading as seen | Frames |
|---|---|---|
| L1 | "Copie de la lettre de Mr. de Loss, à S.E. Mgr. le C. de Flemming, datée à Cop. le 25 d'août 1716" | Loc. 00695/04 file 0062 R (f. 46r) and the cipher that continues on 0063 L (f. 46v) |
| L2 | "Copie d'une lettre de Mr. le B. de Loss, datée à Coppenh. le 25 d'août 1716" | Loc. 00695/04 files 0035 R (f. 25r) to the end of the letter (0036-0038) |

Every run of figures in each unit is transcribed, whole letter.

## Key, scripts, measure, pass mark (fixed now)
- **Key v1 unchanged**: upstream `targets/flemming1716/verification/r1_2026-12-05/scripts/key_v1.py` with the frozen
  `decode.py`, `score.py`, `test.py`, and the lexicon `fr_words.json` (an-array-of-french-words 2.0.0); hashes in
  `MANIFEST.sha256`. No value is added or changed. Values outside the key (for example 888 and name codes) stay holes.
- Measure: `test.py <settled.tsv> 1000 1716` (strict word cover; null = 1,000 keys made by shuffling the key's values over
  its numbers, seed 1716).
- **Pass mark: strict cover >= 0.85 AND above the maximum of the 1,000 shuffled keys**, each letter on its own. Below
  either is a miss, reported as a miss even if the decode reads as French by eye.
- Secondary, exploratory, not a pass mark (prompted by the maintainer's note on PR 1617): the same score with group 11
  treated as a null; and a count of every place where 11 falls, with whether its letter is needed.

## Transcription and settlement
1. Transcription C by me, from enlarged crops of the full-size frames (`sources/raw/manteuffel1716_r2/695-04/`), before I
   open the builder's transcriptions, groups, decodes or package. Format as upstream: TSV
   `run_no frame page anchor_words numbers`; `{a|b}` for a doubt, `?` illegible, `{struck:NN}` for struck groups (left out).
   Interlinear contemporary glosses over figures are recorded in a separate notes file, not in the numbers.
2. C is hashed before comparison with the builder's transcriptions of 6 Dec 2026 (whatever readers they contain).
3. Settling rule: a disagreement is settled when I, looking at an enlarged crop of that one group without decoding it,
   read it as one value with confidence; otherwise it stays `{a|b}`, unread. Runs one reader saw and another missed are
   checked on the image the same way. The settled file is hashed before decoding.
4. Decode once, score once. No re-settling after decoding; later doubts are reported as notes, not changed in the
   scored file.
5. Read the result as French. In the reading, every departure from the unedited decryption is marked (square brackets
   for supplied or replaced text, with the decrypted letters given), so that no reading departs silently from the
   decryption. Contemporary glosses over the figures are compared with the decode and reported; where the reading of
   a word rests on a gloss, it says so.

## Disclosure (written now)
- Both letters were decoded on 6 Dec 2026 by an earlier agent of ours (`output/loss_august25_2026-12-06`). I have not
  opened that folder's transcriptions, decodes, readings or patch. I have read its one-line summary in our lead register,
  which states: L1 has 78 groups (two readers, 77 agree), groups 64 and 67 both yield o, a group 888 is unexplained;
  L2 has 203 glossed and deciphered as Kniphausen at four places, 195 as Berlin / la cour de Berlin, 137 as V.E.; a
  "known-key language check" of 1.000 against a maximum of 0.750. A protocol of 9 Dec upstream (PROTOCOL_b2, S1) also
  names L1 and says it was decoded on 6 Dec.
- Key v1 is published upstream (nulls 1-10, letters in blocks); I know its structure. I have decoded no group of L1 or L2.
- Overview images at about a quarter of full size were opened to find headings; at that size the figures are not
  reliably legible, and none was transcribed or decoded from them. The overview of 0035 R shows contemporary glosses
  over some runs (for example a name over a figure group, and a phrase over a run).
- This is the application of a known key, not a held-out test of a break.
