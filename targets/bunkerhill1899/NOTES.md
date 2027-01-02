# Bunker Hill and Sullivan Mining Co., coded telegrams of May-August 1899 in McNeill's Code (University of Idaho, MG 367; catalogue 5468, 5469, 5470, 5471, 5472)

Status: in progress. The 11 December source check confirms all eight code words of #5469 and “interests” in #5471, bringing the total to **48/59 (81.4%)**. A sixth telegram, bunkerhill246 of 2 May 1899, was added on 2 January 2027: **49/60 (81.7%)** for the folder. See [the August witnesses](august_witnesses.md) for the manuscript decoding, the Carlin correspondence and the two proceedings in #5470.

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
| no catalogue number (bunkerhill246, 2 May 1899) | 1 | 0 | 1 | Auranus = Detective Pinkerton, pencil gloss on bunkerhill200. Issue #6083. |

The five catalogue items have 48 of 59 code words read (81.4%). With bunkerhill246 the folder has 49 of 60 (81.7%); the sister wire bunkerhill268 is in neither total. Round 33 counted 46. The original key replay accepts three additional spelling corrections by similarity.

## Checked at the review

- `python tools/holdout/check.py bunkerhill1899`: 4 results valid; all four tests are **not validated** (scores 0.33,
  0.59, 0.77, 0.20 against bars they miss); they measure the contributor's OCR index of the codebook, not the readings,
  and do not support or weaken a printed code. `verify_replay.py`: 0 mismatches.
- Not checked: the telegram forms, the glosses on bunkerhill13, 92, 122, the clear letters 94, 255, 268, 284, and the
  codebook pages (hosts refused).

## Transcription doubts

- the eight garbled code words listed in `relabel_checks.md` - read: as typed on the forms; checked: decode,
  transcription (two blind readers); not seen on the images here.
- the protest filing date in bunkerhill94 - read: "Nov. 21/98" (21 November 1898); checked: on the image, p. 1 last line, at review of PR #1841 (11 Dec 2026). Kvant's earlier "Nov. 3/98" came from the PDF's OCR layer ("Our protest files Nov. 3/98"), as he says in `relabel_checks.md`; minimumnz's reading stands.

## Remaining gaps

- Unglossed private addenda words (Annatestic; Hannibal, Judah, consolations, Edward, dumah) - blocker: no-key-material; the company's addenda list does not survive in the digitised collection as far as the contributors searched; the letters of 2, 7 and 11 August suggest referents (Carlin, McBride, Heyburn, the Shoshone/Summit and Miles claims) but do not gloss the words; the order of the list gives each a probable value (`KEY.md`, section 4)
- Code words one or two letters off the codebook (supiness, hauteuer, despasajas) - blocker: workable; holes by the read bar unless a period source gives the word at that position (as bunkerhill93 does for Naimonetes and bunkerhill284 for erkundigem)
- 5470 at 10 of 18 (55.6%), under the 60% floor of the open-avenues tier - blocker: no-key-material for its seven addenda words; workable for hauteuer
- Forms, glosses, clear letters and codebook pages against the images, from this repository - blocker: workable; minimumnz compared the August wires, bunkerhill93, the cited letters and the five disputed printed forms (11 Dec 2026), but objects.lib.uidaho.edu and the Internet Archive's data servers are still refused by this session's network proxy, so no image was seen at integration (bunkerhill94 p. 1 was opened at objects.lib.uidaho.edu by plain curl on 11 Dec 2026, review of PR #1841: the host answers now)

## Escalation

- [x] siblings: the contributor used the glossed and clear items of MG 367 (13, 14, 79, 92, 94, 122, 134, 200, 225, 255, 267, 268, 270, 282, 284)
- [x] clear-pages: the clear follow-up letters 94, 255, 268, 284 used; the decoding sheet bunkerhill93 and the letters 80, 81, 106 added by minimumnz (11 Dec 2026)
- [x] known-keys: McNeill's Code (1895) identified and applied
- [ ] print: other editions and supplements of McNeill's not compared (the five disputed printed forms were checked in the 1895 New York issue by minimumnz, 11 Dec 2026)
- [x] key-rebuild: the addenda words placed by the alphabetical order of the glossed ones (29 Dec 2026, issue #4915): probable values, not glosses
- [ ] retry: after the image check

## Round 36 (10 Dec 2026): August witnesses (PR #1777, issue #1775, minimumnz with OpenAI Codex)

- New: `august_witnesses.md`. bunkerhill93, an undated handwritten decoding signed Frederick Burbidge, follows the wire
  bunkerhill92 in the collection and gives "Beale filed Protest last November ..." in the same order as the wire, so
  Naimonetes (printed Maimonetes, 28327) is read from a period source. The July 9 letter bunkerhill284 opens by
  restating the July 3 wire ("I wired you on 3rd inst. that Jacquot demanded $10,000 ... remaining interests"), the
  same sentence that already made vermifugel read in round 33, so erkundigem (Erkundigen, 18175) is read on the same
  footing. MG 367 item numbers of bunkerhill72, 92 and 268 corrected in `SOURCES.md`. The August 2 letter and
  enclosure (bunkerhill80, 81) point to Mike Carlin as the man in 5468; the August 7 and 11 letters fit dumah to
  McBride and consolations to Heyburn. None of these glosses a private word, so they stay holes.
- Count, recounted at integration from the alignment files: 6/8, 8/8, 10/18, 16/17, 8/8, **48 of 59 code words read
  (81.4%)**, up from 46. The contributors' replay (`verify_replay.py`, 0 mismatches) still counts the codebook-only
  corrections as read (51/59); the review count does not.
- Checked here: `_check_profile.py` valid; `tools/holdout/check.py` 4 results valid (unchanged, all not validated);
  the count. Not checked here: every image claim (bunkerhill92, 93, 94, 97, 106, 262, 284, 80, 81 and the McNeill
  pages) - objects.lib.uidaho.edu and the archive.org data servers are refused by this session's network proxy.
- Outcome unchanged: in progress. The total passes 80%, but the open-avenues tier needs every counted document at 60%
  or more, and 5470 stands at 55.6%; the four other telegrams are read by the bar (three under the short-text floor).

## Order of the private list (29 Dec 2026, issue #4915, Vincent Johansson with Google Gemini)

- New: the 13 names glossed after 18 May 1899 follow the alphabet in step with their code words, so the list had two alphabetical columns. This gives a
  probable value for all six private words without a gloss, among them Judah = Summit, apart from Hannibal = Shoshone (`KEY.md`, section 4).
- Checked on the images at review: bunkerhill14 (Hodius, Hubert), 79 (Lindley), 97, 122 (Justin, Debir), 134, 255 ("to replace the list you now have"), 270 (Frank, Edna, Borith).
  Taken from the folder or the issue: bunkerhill13, 92, 267, 282.
- The count stays 48 of 59 (81.4%) and 5470 stays at 10 of 18: the six values are inferred, not glossed. If they counted, the total would be 56 of 59 and 5470 17 of 18.
- The contributor also reports the 43 McNeill entries read on the page images of the 1895 New York issue, all as in `key.tsv`. Not repeated here.

## Telegram of 2 May 1899, bunkerhill246 (2 Jan 2027, issue #6083, Mikael Hammarlind)

> Yes, still want ⟦Detective Pinkerton⟧ as per letter (of the) 27th, but want Grangeville man recalled. Suit postponed. Frederick Burbidge.

- University of Idaho MG367_84_031, Spokane, 2 May 1899, no. 280, Frederick Burbidge to Alex Granger. One code word, Auranus. 1 of 1.
- The value is the pencil gloss "Detective Pinkerton" over Auranus on bunkerhill200 (20 April 1899), already in `KEY.md` (Viktor Kvant). Both forms were opened at the review.
- New: `alignment_246.tsv`, `transcription_246.txt`, `decryption_246.txt`, `reading_246.md`, one row in `key.tsv`.
- Auranus belongs to the list before 18 May 1899, so the order in `KEY.md`, section 4 does not change.
- Not checked: the letter of 27 April that the telegram mentions; other copies of the telegram.
