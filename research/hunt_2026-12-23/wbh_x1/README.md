# Lane wbh_x1, 23 December 2026

Claude Opus 5.6 swarm. Files I.301.8.640/4, 648/3, 649/3, 653/3, 653/4, 654/4, 655/3, 655/4, from the local PDFs. No network was used.
Catalogue entries that cite each file and page were indexed first. Every page was viewed on contact sheets, and the cipher pages not yet
entered were zoomed. Groups were looked up in an index built from the catalogue entries, research files and target transcriptions that
cite I.301.8.

## Units seen

| File | Pages | Result |
|---|---|---|
| 640/4 | 1-130 | Polish General Staff telegrams, June-July 1920. All already catalogued (7005-7062, 7160-7173) or withdrawn (audit_2026-12-13_kodst/holds.tsv). Nothing new. |
| 648/3 | 1-131 | NATISK, glossed. The unglossed continuation rows (pp. 27-32, 75-78, 116-117) were not key-tested here (key held in targets/natisk1920). |
| 649/3 | 1-130 | Polish translations, no ciphertext. |
| 653/3 | 1-130 | Copenhagen ROSSIA letters, Feb-Mar 1920, and Angora 1922-23. New: dispatches 367 (p. 10), 344 (pp. 24-25), series 254 (pp. 26-27), radio 376 (p. 106), and the 11 March repetition (pp. 99-101): five ready records. Held: pp. 1-2 = 325/41750 (6245), p. 49 = 326 (6217). Angora pp. 108-130 match 6232, 6286, 6287, 6521, 6523-6525, 6596, 6597, 6615, 10630, 11167, 12160. p. 116 is the tail of 9512. p. 118 = 6354. p. 124 = 6526. p. 120 is attached. Pp. 9, 13-15, 21, 36 and 61 are second receptions of entered dispatches (248 = 6220, 250 = 6280, 361/366, 405 = 6281, 294) or too short. |
| 653/4 | 1-130 | Angora and REBUS copies matched to entries (6235, 6236, 6349, 6352, 6355, 6590, 6593, 9510, 9567, 9568). New: no. 5527 Grishin (pp. 51, 53), ready. Attached: pp. 26, 61, 73 (lower part), 86, 97. p. 4 (no. 185 to Litvinov, December 1920) carries 36420 and is cited by 10619. |
| 654/4 | 1-140 | Rowno delegation 1922, Series G and glossed four-digit codes. New: ATH digit-pair messages (pp. 36, 63) and Yakovlev no. 558 (p. 10), ready. |
| 655/3 | 1-120 | Translations, Zawiet (glossed) and Zemczug (entered). Nothing new. p. 102 too short. |
| 655/4 | 1-120 | Already paged whole by wbh_c (page_ledger.json). Not repeated. |

## Tests

- Letter transpositions: tests/order_scan.py, order_deep.py, gap_scan.py, gap_deep.py. These use the wbh_b second_reader scorer with all 172
  held orders, shuffled controls and the controls 6608 and 9497. Results are in tests/order_scan.log and in each record. Transcriptions are
  in transcriptions.py (one reader).
- ATH: tests/ath.py (index of coincidence) and tests/pair_tables.py (280 harvested pair tables, 100 additives).
- known.py was run for every record before its search line was written.
- The DECODE digests were grepped on the fonds and correspondent names, with no hit.
- The 1914-1919 comparison with vetting_2026-12-12_dbourdeau/ww1.json does not apply: all items are 1920-1923. The site's deciphered lists
  were not consulted.

## What is left

- No. 344: try the 6244 order once the missing opening is found. A gap of about 95 letters scores well above the controls but does not read.
- 648/3: the unglossed NATISK continuation rows.
- Find parts I-II of Grishin 5527 and the second half of radio 376.
- ATH: search 654/1-3 for more ATH messages.
- Tomokiyo, Lasry, the web and print were not searched, because this lane had no network.

## Process notes

- Records from one transcription by one reader each.
- Rule check: nothing was written outside this folder and the scratchpad, apart from what the brief allows. No git was used. At most two of
  my own processes ran at once.

## Second reader, 23 December 2026

All 8 ready records and the 6 attachments checked on the PDF pages (verified.json). No. 344 moved to attach.json under 6244: the 6244
column order fits it far above every other held order and shuffled controls, but no sentence reads (tests/second_reader/, dp3.py and
dp4.py). Radio 376 may be the first half of 9486 (dispatch 550). The ATH message without opening is no. 59. No 10-letter string of the five
Copenhagen texts occurs elsewhere in the repository.
