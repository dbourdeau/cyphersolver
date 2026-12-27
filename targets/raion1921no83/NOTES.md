# RAION radiogram no. 83, Boris Stomonyakov (Moscow) to Zarkh (Berlin), 6 July 1921

Status: in progress. Read in part: 28 of 54 words stand whole (51.9%); the others have one or more wrong letters, but the sense is clear.

Contributed by João Costa (joaocpst-code) with Antigravity (Gemini Neon), PR #4411, CC BY 4.0; https://doi.org/10.5281/zenodo.25677697. These notes and `profile.json` were written from the files by the review.

[Transcription](transcription_sheet.txt) · [key](key.json) · [output of the key](decryption.txt) · [Russian reading](reading.md) · [English translation](translation_en.txt) · [replay](replay.py) · [controls](control_results.json) · [contributor's transcriptions](transcription.txt) and [text](plaintext_ru.txt)

## The document

Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660, part 2, [PDF p. 21](https://web.archive.org/web/20200704063402id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_2.pdf#page=21) (lower half) and p. 22 (upper half), ff. 160-161: a Polish intercept in pencil. Heading "No 83 Moskau w 100 le 6/7 21-22 radio zarke wneschtorg Berlin", indicator 01322-43792, signed "stom amiakov", no. 2457 and 4074/S. Catalogue 12104. The first transcription in `transcription.txt` is the project's transcription A of 22 December 2026 (`research/hunt_2026-12-22/wbh_a/transcripts/r19.passA.txt`).

## Key

Russian in Latin letters under one columnar transposition of 19 columns, 379 letters (18 columns of 20 and one of 19). The order is in `key.json`. The contributor found it from the ciphertext alone.

## Tests

`python replay.py <targets/swet1921>` rebuilds the contributor's two texts and scores. `control_results.json`: none of 5,000 random orders, 5,000 shuffled texts and 20 searches on shuffled text reaches the score, also for the first, uncorrected transcription (378 letters). The review rebuilt the text with its own script.

## Transcription doubts

The review looked at some groups on the scan (pp. 21-22).

- `urud` (row 4, first group) - read: urud; checked: image. Four letters, both u with a bar and no dotted i before them. The key needs 379 letters and 378 are on the sheet, so one was lost near here. The contributor reads `iurud`; the i comes from the sense (*otpravitq i drugie*).
- `egveq` (p. 22) - read: egveq; checked: image. The second letter has the tail of a g, the last one the crossed tail of a q. The contributor reads `eqveq`, which *jelatelqno* needs.
- `eskos`, `neott`, `erlrv`, `zakum`, `olrad`, `qvri` - read: as here; checked: image. The hand allows them, but also eskas, nextt, erbrv, zaknm, obrad and qvvi. Each of these changes, taken alone, gives a count of 27 or 28; all together were not counted.
- `rlbst` (p. 22, first group) - read: rlbst; checked: image. A red pencil stroke covers the middle.

## Remaining gaps

- 26 of 54 words with a wrong or missing letter - blocker: workable; a letter-by-letter look at the scan may settle some, others are slips in reception.

## Escalation

- [x] siblings: the ship Transbalt and its cargo are also in SWET radiograms 194, 609 and 638 (`targets/swet1921`); no second copy of this message known.
- [x] known keys: no other RAION message with 19 columns is known here.
- [x] key rebuild: order found from the ciphertext.
- [ ] print: Soviet document editions not searched.
- [ ] retry: full comparison with the scan.
