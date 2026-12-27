# KSV in Le Figaro, 16 July 1885

Status: read (49 of the 50 body letters, 11 of 11 words; key recovered from ciphertext-only by Anxo (@jgs); letter 4 unexplained; [write-up](https://cyphersolver.com/figaro1885ksv.html))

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

By Anxo (@jgs), 12 Dec 2026, with OpenAI Codex (GPT-6), described as "from the ciphertext alone". The contributor reports a retrospective search: 51 choices of omitted letter (each letter or none), 25 block widths and 676 pairs of shifts, always with the pairs reversed, ranked by separate four-letter models trained on Dumas and Descartes; the reading ranked first among 861,900 settings. The family of ciphers searched (pair reversal plus block-alternating shifts) was chosen after seeing the text, so the search is not a blind test; the sense of the 49 letters (a fluent 11-word French sentence) is the evidence.

The search was rerun here on 22 Dec 2026 with a separate script and another French corpus (`python -X utf8 targets/figaro1885ksv/search_control.py lang/corpora/fr-gutenberg.txt 20`). Of the same 861,900 settings the reading ranks first (mean log-probability per four letters -1.628), ahead of omitting letter 5 (MOACOEUR, -1.747), letter 3 (-1.891) and letter 6 (-1.926), all with width 10 and shifts 1 and 2. The same search on 20 random orders of the 50 letters reaches -4.064 at best (mean -4.340). This shows that the reading is not a product of the size of the search. It does not make the family a prediction: the family was still chosen after seeing the text.

Reproduced in the maintainer review of 13 Dec 2026 (an AI agent for the maintainers; no person): the procedure above, applied to the letters of Müller's crop, gives MONCOEURSUITPARTOUTLECHEROBJETDESESTENDRESPENSEES, the contributor's text. The contributor then posted a short decoder with a round-trip check; `decode.py` here is a separate implementation of the same procedure.

## Published before?

No earlier reading was found. Checked on 22 Dec 2026:

- Didier Müller's index (queried by date): the notice is credited to jgs, with the same omission, pair reversal and alternating shifts. The index gives no date for the entry.
- Reinhard ([aureleindicia/figaro-cryptogrammes](https://github.com/aureleindicia/figaro-cryptogrammes), last commit 29 Nov 2026): holds the image; the notice is absent from the catalogue of readings and from the transcriptions, and the inventory of 29 Nov lists it as without a published clear text.
- Daniel Navarro Leiva ([repository](https://github.com/Dani-Navarr0/Ciphers/blob/e66b9ca7591839b3f04c0b76ce95624f79ad9e95/Solved/Le%20Figaro/1878-1896%20decrypted%20by%20others/Jeudi%2016.7.1885%20-%2018850716-KSV.md)): listed as unsolved until 21 Dec 2026, then moved to "decrypted by others" and credited to Anxo (jgs).
- The HCPortal AI register (local copy, 2,184 records): no Figaro record. A web search for the French sentence found only issue #2052.

No other notice headed KSV is among the 4,054 crops in Reinhard's copy of Müller's collection (file names searched), so no second message tests the schedule.

## Transcription doubts

Copied again without sight of our transcription by twocool with Claude (issue #4404, 27 Dec 2026), from the same crop: 50 of 50 letters the same, also the b of position 4. The hash of the copy and its decode were checked here. The copyist had seen the length (50 letters) in `profile.json`. No person compared the letters.

- none: the contributor's transcription (50 body letters in two lines, 39 + 11) matched Müller's crop letter for letter in the maintainer review of 13 Dec 2026 (the crop was opened there) and again on 22 Dec 2026 (AI agent), and the decode gives continuous French; the b of position 4 is plainly printed (checked: image, decode).

## Remaining gaps

- Letter 4 (b) - blocker: needs-physical-access (another exemplar of the issue); whether it is a null, a typesetting error or part of the schedule cannot be told from Müller's crop of the Gallica scan. The 49 other letters read.

## Escalation

- [x] siblings. No other notice headed KSV is among the file names of Müller's crops (22 Dec 2026). The GIVE notice of 20 July 1883 (`targets/figaro1883jul20`) also alternates shifts of 1 and 2, but in blocks of five, on an alphabet without w and with no pair reversal; nothing else links the two notices.
- [x] known-keys and print. Müller's index and the repositories of Reinhard and Navarro Leiva were checked for a key and a reading (above).
- [n/a] clear-pages, key rebuild, retry. 49 of 50 letters read; the one letter left has no evidence either way.

## Reproduction

~~~
python3 targets/figaro1885ksv/decode.py
python3 targets/figaro1885ksv/replay.py
python3 docs/_replay.py figaro1885ksv --check
~~~

Double brackets in the transcription mark the printed body, one span per printed line. The decryption lists the key's literal output for each retained letter in plain order (the pairs are reversed, so cipher positions run 2 1 5 3 ...).

The contributor used OpenAI Codex (GPT-6) for research, cryptanalysis, image review, programming, translation and drafting, and asked that the credit read Anxo (@jgs); "no independent review is claimed". The review that reproduced the reading was made by an AI agent for the maintainers; no human sign check is claimed. Source gallica.bnf.fr / Bibliothèque nationale de France; Didier Müller's public crop is shown on the write-up page with its source (`docs/figaro1885ksv_notice.jpg`, SHA-256 bae9705641abc0822a30a6b5d220bde0a6856c7928b244cf61c8d4ad374f4ba1).
