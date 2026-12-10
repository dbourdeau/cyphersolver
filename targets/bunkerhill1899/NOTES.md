# Bunker Hill and Sullivan Mining Co., coded telegrams of May-August 1899 in McNeill's Code (University of Idaho, MG 367; catalogue 5468-5472)

Status: in progress. The 11 December source check confirms all eight code words of #5469 and “interests” in #5471, bringing the total to **48/59 (81.4%)**. See [the August witnesses](august_witnesses.md) for the manuscript decoding, the Carlin correspondence and the two proceedings in #5470.

At the round-33 review (10 Dec 2026): The five telegrams decode with McNeill's Code (1895) and three
glossed words of the company's private addenda; by the read bar four are read (three of them under the short-text
floor) and the fifth (5470, 7 Aug 1899) is under 60%. Nothing could be compared with the originals or the codebook
pages from here: objects.lib.uidaho.edu and the Internet Archive's page servers are refused by this session's network
proxy (not an outside blocker), so the transcriptions, the glosses and the code numbers are the contributor's.

University of Idaho Library, Special Collections, Bunker Hill Company records MG 367 (Bunker Hill labor collection,
digitised as `bunkerhill<N>` items): telegrams of the 1899 Coeur d'Alene troubles between Frederick Burbidge (Wardner),
F. W. Bradley (San Francisco) and Alexander Granger. Catalogue 5468 (bunkerhill72, 1 Aug 1899), 5469 (bunkerhill92,
5 Aug), 5470 (bunkerhill97, 7 Aug), 5471 (bunkerhill262, 3 Jul), 5472 (bunkerhill280 with the cover copy bunkerhill268,
21 May). One codebook for all five, so one folder.

**Contributed by Viktor Kvant (GitHub Precatio, ORCID 0009-0005-3886-6007, Tydverk), PR #1695 and issue #1696,
10 Dec 2026**, with AI agents. Files originally contributed: `README.md`, `KEY.md`, `SOURCES.md`, `relabel_checks.md`,
`key.tsv` (49 entries), `alignment_5468.tsv` ... `alignment_5472.tsv`, `alignment_5472_sister268.tsv`,
`reading_5468.md` ... `reading_5472.md`, `blind_pass1_reader_a.txt`, `blind_pass1_reader_b.txt`, `verify_replay.py`,
`verification/` (four pre-registered held-out tests of an OCR index of the codebook, all not validated).

## The codebook: edition

- The contributor's copy is Internet Archive `mcneillscodearra00mcnerich`. Its metadata (read 10 Dec 2026): *McNeill's
  code. Arranged to meet the requirements of mining, metallurgical and civil engineers ...*, Bedford McNeill, **New
  York, American Code Company, 1895**. `KEY.md` gives the imprint as London, Whitehead, Morris & Co.: the scan used is
  the New York issue.
- 1895 is the code's first edition and the telegrams are of 1899, so the edition fits in date; the codeword numbers in
  `key.tsv` (e.g. 43505 Supineness = Will be, 13381 Decolleter = Dynamite explosion) are the contributor's readings of
  that scan. The page images could not be opened here, so no entry was checked against the book. Whether the company
  used the London or the New York issue makes no difference if the two are page-for-page the same (not checked).
- Method: a published commercial codebook applied (README brief for this round: read with known key). The
  identification of McNeill's as the company's code is the contributor's; catalogue lead 1425 had found no match on
  Cryptiana.

## Round 34 (10 Dec 2026): imprint corrected (PR #1733)

- Viktor Kvant corrected the imprint in `KEY.md`, `SOURCES.md`, `README.md` and the `key.tsv` header to New York,
  American Code Company, 1895, as asked in round 33. No value, count or class changes.

## Current count (read bar: only sure words count)

Cipher words are the code words (clear words not counted). A garbled code word corrected by a period source (a
pencil correction on the form, the same word typed in the same-day cover letter, the amount stated in a clear follow-up
letter) is read; one corrected only because the codebook has a word one or two letters away is a hole (the one-digit
rule does not cover a group that stands for a whole word). Unglossed private addenda words are holes.

| Item | Words | Holes | Read | Notes |
|---|---|---|---|---|
| 5468 (bunkerhill72) | 8 | 2 | 6 | Annatestic (addenda, unglossed); supiness (two letters short of Supineness). billor -> debir read (period pencil correction). Short-text floor. |
| 5469 (bunkerhill92) | 8 | 0 | 8 | Naimonetes = protest, confirmed by the full handwritten decoding on bunkerhill93. |
| 5470 (bunkerhill97) | 18 | 8 | 10 | Hannibal, Judah, consolations x2, Edward, dumah x2 (addenda, unglossed; referents suggested by the clear letter bunkerhill94); hauteuer. 55.6%. |
| 5471 (bunkerhill262) | 17 | 1 | 16 | despasajas remains open. Burbidge restates “remaining interests” (erkundigem) in the same sentence that confirms the amount. vermifugel -> vermifugal read ($10,000 in the clear letter bunkerhill284). Short-text floor. |
| 5472 (bunkerhill280) | 8 | 0 | 8 | decolletea -> Decolleter read (typed so in the cover letter bunkerhill268). |
| 5472 sister wire (bunkerhill268) | 3 | 0 | 3 | |

The five catalogue items have 48 of 59 code words read (81.4%). Round 33 counted 46. The original key replay accepts three additional spelling corrections by similarity.

## Checked at the review

- `python tools/holdout/check.py bunkerhill1899`: 4 results valid; all four tests are **not validated** (scores 0.33,
  0.59, 0.77, 0.20 against bars they miss); they measure the contributor's OCR index of the codebook, not the readings,
  and do not support or weaken a printed code. `verify_replay.py`: 0 mismatches.
- Not checked: the telegram forms, the glosses on bunkerhill13, 92, 122, the clear letters 94, 255, 268, 284, and the
  codebook pages (hosts refused).

## Transcription doubts

- the eight garbled code words listed in `relabel_checks.md` - read: as typed on the forms; checked: decode,
  transcription (two blind readers); not seen on the images here.

## Remaining gaps

- Unglossed private addenda words (Annatestic; Hannibal, Judah, consolations, Edward, dumah) - blocker: no-key-material;
  the company's addenda list does not survive in the digitised collection as far as the contributor searched
- Code words one or two letters off the codebook (supiness, hauteuer, despasajas) - blocker:
  workable; holes by the read bar unless a period source confirms them; owner's ruling on telegraph garbles possible
- Image checks beyond the August wires, their cited correspondence and the five disputed printed forms are still open.

## Escalation

- [x] siblings: the contributor used the glossed and clear items of MG 367 (13, 14, 79, 92, 94, 122, 134, 200, 225, 255, 267, 268, 270, 282, 284)
- [x] clear-pages: the clear follow-up letters 94, 255, 268, 284 used
- [x] known-keys: McNeill's Code (1895) identified and applied
- [ ] print: other editions and supplements of McNeill's not compared
- [ ] key-rebuild: the addenda words could be narrowed from further glossed items of MG 367
- [ ] retry: after the image check
