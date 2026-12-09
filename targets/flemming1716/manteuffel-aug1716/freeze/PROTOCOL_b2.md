# Batch 2 reading protocol, flemming1716 (written 9 Dec 2026, before any unit below was transcribed or decoded)

AI agent (Claude Opus 5.5), local only; nothing posted. Same standard as round 5 (`output/flemming_decode_2026-12-09/freeze/PROTOCOL_r5.md`).

## Key, scripts, measure, pass mark (fixed now)
- **Key v1 unchanged**: the frozen `output/new_targets_2026-12-03/manteuffel1716/scripts/key_v1.py`, with the frozen
  `decode.py`, `score.py`, `test.py`, `compare.py` and the lexicon `fr_words.json` (hashes in MANIFEST.sha256; identical to
  the round-5 manifest). No value is added or changed. Values outside the key (96, 101-106, 128-130, name codes) stay
  holes in the score.
- Measure: `test.py <settled.tsv> 1000 1716`: strict word cover of the decoded letters; null = 1,000 keys made by
  shuffling the key's values over its numbers (seed 1716).
- **Pass mark: strict cover >= 0.85 AND above the maximum of the 1,000 shuffled keys.** Below 0.85 is a miss, reported as
  a miss even if it reads as French by eye. Each unit is scored on its own.

## How the batch was chosen (rule)
Candidates: cipher items of Loc. 00695/03-04 with no reading anywhere (upstream targets/flemming1716 incl. may/, june/,
july/, september/; PR 1585; local packages). Unit = one letter or enclosure with its own heading. Rule: take the units
**in archive order from 695/03 file 0249** (the first untried item after the July papers already read upstream), keeping
French units with cipher runs and leaving out (listed, not read): units in German (the scorer is French), papers in clear,
and the key worksheet at 0361-0362 (not a letter; examined after the freeze for the question of earlier readers). Each unit is
read whole, except that a unit longer than about 450 groups is read to the end of a page fixed below from the
text-recognition digit counts (`output/manteuffel1716_r2_2026-12-05/ocr.tsv`), the rest listed as unread. Batch = the first
eight such units; units not reached in this session are reported as not reached.

| Unit | Heading as seen (heading only, before transcription) | Frames read |
|---|---|---|
| U1 | Manteuffel to Flemming, "A Berlin ce 8. d'Août 1716" (p. 200, no. 31) | 695/03 0249R-0256R (whole letter) |
| U2 | "Extrait de la lettre à 449. datée à Berlin le 8. d'Août 1716" (p. 208) | 695/03 0257R-0259L (whole) |
| U3 | Manteuffel to Flemming, "à Berlin ce 20. d'Août 1716" (p. 236, no. 35) | 695/03 0295R-0300R (pp. 236-240; 0301-0302 not read) |
| U4 | the same letter, "Duplicat ... à Berlin ce 20. d'Août 1716" (p. 252) | 695/03 0318R-0321R (pp. 252-255; 0322-0325 not read) |
| U5 | Manteuffel to Flemming, "à Berlin le 29. d'Août 1716" (p. 282, no. 37) with its P.S. | 695/03 0356R-0360 (whole) |
| U6 | "Copie de la lettre à S.E. Mr. le C. de Wertern [?] datée à Berlin le 29. d'Août 1716" (p. 286) | 695/03 0363R-0364 (whole) |
| U7 | "Copie d'un billet à Mr. le C. de [name to be read] le 29 d'août 1716" (p. 289) | 695/03 0368R-0369L (whole) |
| U8 | "Copie de la lettre de Mr. le B. de Loss à S.E. Mr. le B. de Manteuffel datée à Coppenhague le 18 d'août [1716]" (p. 297) | 695/03 0377R-0378L (whole) |

Left out by the rule: 0361-0362 (worksheet), 0365R-0367 ("Copia" in German, Berlin 29 Aug), 0369R (clear copy, 24 Aug),
0370-0376 (German, "Actum Berlin den 25 Aug."), 0378R-0379 (German report of 27 Aug). Units after U8 not in this batch.

## Per unit
1. Transcription A by the lead agent from enlarged crops of the archive frames (`sources/raw/manteuffel1716_r2/`).
   Transcription B by one helper agent that never sees the key, any decode, any earlier transcription or A, working from the
   same frames with its own crops. Format: TSV `run_no frame page anchor_words numbers`; a run = the figures between two
   clear words; `{a|b}` for a doubt, `?` for an illegible group; struck groups written `{struck:NN}` (left out of the
   score); interlinear groups inserted at a caret are read in place and noted.
2. Both raw files hashed before comparison (`compare.py`).
3. Settling rule: a disagreement is settled when the lead agent, looking at an enlarged crop of that one group on the
   image without decoding it, reads it as A or as B with confidence; otherwise it stays `{a|b}`, unread. Runs one reader
   saw and the other missed are checked on the image the same way. Settled file hashed before decoding.
4. Decode once (`decode.py`), score once (`test.py ... 1000 1716`). No re-settling after decoding; any later doubt is
   reported as a note, not changed in the scored file.
5. Read the clear French around the cipher on the image; names exactly as the page has them; identifications of people
   and name codes only with evidence, otherwise marked as guesses.

## Supplement (not part of the pre-freeze test)
S1: Loss to Flemming, Copenhagen 25 Aug 1716, Loc. 00695/04 f. 46r-v (files 0062R-0063L), two passages (78 groups), packaged
locally on 6 Dec 2026 (`output/loss_august25_2026-12-06`). It was decoded on 6 Dec and the lead agent read that decode
today before this protocol, so any score it gets here is retrospective, not a pre-freeze result. If time allows: a blind
B transcription by the helper, settlement, frozen scorer; reported separately and labelled retrospective.

## Disclosure (written now)
- The lead agent knows key v1 (it is published upstream: nulls 1-10, letters in alphabetical blocks). It has decoded no
  group of U1-U8.
- While cropping headings to fix the units, the first line of figures of U6 (about 18 groups after "de tacher de") was
  visible at a legible size, and three lines of figures of an excluded German unit (0375R); neither was decoded. Contact
  sheets at small size showed the other pages; figures there are not legible. The worksheet at 0361-0362 (letters
  written over figures) was seen at contact-sheet size only.
- This is the application of a known key (Feldman 1925 plus our second alphabet), not a held-out test of a break.
