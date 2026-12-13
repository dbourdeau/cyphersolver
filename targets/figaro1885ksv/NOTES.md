# KSV in Le Figaro, 16 July 1885

Status: in progress (49 of the 50 body letters read; one letter unexplained; the write-up page is still owed: it needs a cipher snip cut from Müller's crop and a claims review)

[Catalogue 5918](https://cyphersolver.com/solve/5918.html) · [Le Figaro at Gallica](https://gallica.bnf.fr/ark:/12148/cb34355551z/date18850716) · [Didier Müller's crop](https://www.apprendre-en-ligne.net/crypto/Figaro/1885/18850716-KSV.jpg) · [Daniel Navarro Leiva's transcription](https://github.com/Dani-Navarr0/Ciphers/blob/5b0481799d3f5b2713c0e5c915e9ca9d22126dad/Le%20Figaro%20Unsolved/Jeudi%2016.7.1885%20-%2018850716-KSV.md) · [Issue #2052](https://github.com/dbourdeau/cyphersolver/issues/2052)

## Reading

Mon coeur suit partout le cher objet de ses tendres pensées.

My heart follows the dear object of its tender thoughts everywhere.

[Transcription](notices/5918/transcription.txt) · [Key](key.tsv) · [Literal output by letter](notices/5918/decryption.tsv) · [French](notices/5918/reading.txt) · [English](notices/5918/english.txt)

A notice in the personal column, headed KSV, with no addressee and no signature. The advertiser, the reader and the meaning of the heading are not known. Word division, accents and punctuation of the French are editorial.

## Key

The heading KSV is outside the cipher. The body is the 50 printed letters, one run across the two lines (no restart at the line break). Letter 4 (b) is set aside. The 49 retained letters are taken in consecutive pairs and each pair is reversed (the last, single, letter stays). Then 1 is subtracted (mod 26, A = 0) from the letters of the first ten retained positions, 2 from the next ten, 1, 2, 1 for the following blocks: shifts 1, 2, 1, 2, 1. The first ten retained letters PNDOFPSVVT become NPODPFVSTV after the pair reversal, then MONCOEURSU after the subtraction. [key.tsv](key.tsv) lists, for each retained letter, its cipher position, shift and plain letter; [decode.py](decode.py) applies the procedure to the transcription (`python3 targets/figaro1885ksv/decode.py`).

Letter 4 is unexplained. It may be an intentional null or a printing error; the notice has one exemplar here and cannot show which. The contributor reports that omitting letter 5 instead gives MOACOEUR for MONCOEUR and a close score under a Descartes model.

## How the key was found

By Anxo (@jgs), 12 Dec 2026, with OpenAI Codex (GPT-6), described as "from the ciphertext alone". The contributor reports a retrospective search: 51 choices of omitted letter (each letter or none), 25 block widths and 676 pairs of shifts, always with the pairs reversed, ranked by separate four-letter models trained on Dumas and Descartes; the reading ranked first among 861,900 settings. The family of ciphers searched (pair reversal plus block-alternating shifts) was chosen after seeing the text, so the search is not a blind test; the sense of the 49 letters (a fluent 11-word French sentence) is the evidence. The search was not reproduced here.

Reproduced in the maintainer review of 13 Dec 2026 (an AI agent for the maintainers; no person): the procedure above, applied to the letters of Müller's crop, gives MONCOEURSUITPARTOUTLECHEROBJETDESESTENDRESPENSEES, the contributor's text. The contributor then posted a short decoder with a round-trip check; `decode.py` here is a separate implementation of the same procedure.

## Published before?

Didier Müller's index of the Figaro notices now credits this notice to jgs, with the same omission of the fourth letter, the pair reversal and the alternating shifts, as the contributor reports (13 Dec 2026, from the index's codebreaker filter); the maintainer review could not query the index (its form returned a generic list), so this is the contributor's report and was not seen here. Neither Müller's reading nor Daniel Navarro Leiva's repository (which lists the notice as unsolved) was found to predate it. No second notice is known to use this schedule, so no held-out test exists. Not checked: other Figaro notices headed KSV.

## Transcription doubts

- none: the contributor's transcription (50 body letters in two lines, 39 + 11) matched Müller's crop letter for letter in the maintainer review of 13 Dec 2026 (the crop was opened there), and the decode gives continuous French; the b of position 4 is plainly printed (checked: image, decode).

## Remaining gaps

- Letter 4 (b) - blocker: needs-physical-access (another exemplar of the issue); whether it is a null, a typesetting error or part of the schedule cannot be told from Müller's crop of the Gallica scan. The 49 other letters read.

## Escalation

- [x] siblings. Other KSV notices in Le Figaro were not searched for here; no sibling is known, and the schedule is not that of any other target in `targets/figaro*`.
- [x] known-keys and print. Müller's index and Navarro Leiva's repository were checked for a key and a reading (above).
- [n/a] clear-pages, key rebuild, retry. 49 of 50 letters read; the one letter left has no evidence either way.

## Reproduction

~~~
python3 targets/figaro1885ksv/decode.py
python3 targets/figaro1885ksv/replay.py
python3 docs/_replay.py figaro1885ksv --check
~~~

Double brackets in the transcription mark the printed body, one span per printed line. The decryption lists the key's literal output for each retained letter in plain order (the pairs are reversed, so cipher positions run 2 1 5 3 ...).

The contributor used OpenAI Codex (GPT-6) for research, cryptanalysis, image review, programming, translation and drafting, and asked that the credit read Anxo (@jgs); "no independent review is claimed". The review that reproduced the reading was made by an AI agent for the maintainers; no human sign check is claimed. Source gallica.bnf.fr / Bibliothèque nationale de France; Didier Müller's public crop is linked only.

Crop SHA-256 and a stored copy of the crop: not held in this folder. No write-up page yet: it needs a cipher snip cut from the crop and the claims review.
