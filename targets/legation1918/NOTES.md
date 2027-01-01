# Berlin → German Legation and Consulate-General Stockholm, five-figure telegrams, 22 and 26 July 1918 (catalogue 656)

Status: attempted, open. Not deciphered. Five telegrams of five-figure groups whose figures are flat in every column,
with no key anywhere we could reach.

Split on 7 Dec 2026 from `targets/ludendorff1918/` (one key, one entry). That folder held these five telegrams together
with Ludendorff's telegram w791 of 26 July 1918, because nothing then told them apart statistically. w791 has since been
deciphered in the military attaché code SBi by Craig Vander Galien and George Lasry (WWI Cipher Repository, 7 Dec 2026),
and it has its own folder and page. The SBi key of the same day does not read these five (below), and Lasry's repository
does not list any of them under SBi, so they stay here. The sibling numeric-code telegrams (catalogue 654) have their own
folder, `targets/stockholm1918/`, which also holds the shared test scripts in `work/`.

## The documents

NARA RG 59, M367, enclosures of Stockholm despatches 1426 and 1475. The US Legation obtained the copies and re-cabled most
from Christiania as telegrams 1233–1236 (763.72/11668). `transcription.txt` has every group.

| Telegram | Header | Groups | Frame | Cable copy |
|---|---|---|---|---|
| w769 | berlin 217 50, 26th 11:40, legation allemande sthlm | 45 | roll 141 f. 1257 | roll 108 ff. 0698–99 |
| w716 | berlin 215 28w, 26th 7:10, legation allemande sthlm | 23 | roll 141 f. 1258 | roll 108 ff. 0699–0700 |
| w592 | Berlin 73350 31, 26th 10:30, Deutsches Generalkonsulat Stockholm | 23 | roll 141 f. 1260 | roll 108 ff. 0722–23 |
| w628 | Berlin 178 52, 22nd 8:25, Legation Allmande Stockholm | 47 | roll 122 f. 0156 | none found |
| w611 | berlin 67352 33, 22nd 5:55, Kaiserl deutsche gesandtscha stockholm | 20 | roll 122 f. 0157 | none found |

2 Dec 2026 (decision by Daniel Bourdeau, issue #1161 follow-up): w769, w716 and w592 are also catalogue 3410-3412, imported
from Lasry's WWI Cipher Repository (frames 1257, 1258, 1260, "unidentified"); set counted: false with a "same telegram as
catalogue 656" note and links both ways.

## The clear words

These are facts on the frames. What they stand for is open.

- w628, w769, w716 open with a spelled number and a ten-letter pronounceable word: "Fuefsecho Ifesuijuni" (22nd), "funfacht
  vanadopote" (26th), "funfneun cavesaltri" (26th). Read as German numerals these are fünf-sechs, fünf-acht, fünf-neun: 56,
  58, 59, which climb with the date, so probably a running number of this channel [?].
- w611 opens "hansa 22 juli" and has clear names between its groups: vera, lilly, vera, vera hanna, LOLO. They are possibly
  cover names or a telegraphic disguise [?].
- w592 opens "2507 18" and ends "bidenus 177/2", and one group is garbled to letters (5710v oh110).

## What was measured

`../stockholm1918/work/kappa.py`, `addsearch.py`, `slider.py`, `family.py`. The measurements of 2 Nov 2026 were made on
all six telegrams of the old folder, w791 included; the figures for w791 are kept in `../ludendorff1918/NOTES.md`.

- **Flat figures.** Index of coincidence per column of the five-figure groups: 1.04, 1.03, 0.99, 0.97, 1.04 for these five
  (1.00 = uniform). The catalogue's sibling systems are not flat: their first column reaches 2.5 to 9.8. There is no sign of
  an ordinary code with a limited page range. A flat profile does not rule out a transposed code: w791 was just as flat and
  turned out to be SBi, a code under a columnar transposition of the digits.
- **Almost no repeats.** 03515 occurs twice in w628 (with 28 groups between). If the text were an additive over a code, a repeat means the
  same word under the same additive, so it is the only foothold, and it is thin.
- **No reused additive.** Digit kappa at every offset, within and across all six telegrams of the old folder: 1,575 tests,
  one at |z| ≥ 3.5 (w791 with w769 at −142, z = 3.7, on 120 digits) against 0.7 expected by chance. No depth.
- **Known keys.** The groups against the German codes Mendelsohn 1937 prints (the page-table conversions of the 18470 family only in part) (13040, 5950, 26040, 18470, 12444, 1777, 2310, the
  Verkehrsbuch): plain, additive −999 to +999, slider no. 1 at all 1,000 settings. No setting beats chance or yields sense.
- **The SBi key of 26 July (7 Dec 2026).** Craig Vander Galien's 22-column transposition key for w791 applied to each
  telegram as one block: 3 of 45 (w769), 2 of 23 (w716), 0 of 21 (w592, clear "2507 18" left out), 1 of 45 (w628) and 2 of
  20 (w611) untransposed groups begin with one of 73 SBi page numbers seen in the w791 decode, about 7% by chance;
  a w791 part gives 30 of 30. The key does not read them. Other SBi keys (16, 20 or 21 columns, other days) are untested,
  and so is a split into parts.

The system stays undetermined. The measured evidence allows a superenciphered code, a transposed code or a purely numeric
cipher; it does not separate them.

## Transcription doubts

- 34652?, 36990?, 18302?, 82442?, 48133? (w769), 24330? (w611) - read: as transcribed; checked: transcription (NARA OCR of
  the frame and the Christiania cable copy, 2 Nov 2026), not looked at again on the image on 7 Dec 2026; unresolved, and
  nothing decodes, so no decode can settle them; marks kept.

## Remaining gaps

- All five telegrams, 158 groups - blocker: no-key-material; no key for this traffic in print or online, and no depth to attack
- Any MI-8 or Room 40 decode - blocker: needs-physical-access; RG 165 MID files and RG 457 at NARA, TNA HW 7 for 1918 are not online

## Escalation

- [x] siblings: catalogue 654 from the same batches checked, no shared groups; w791 (now ludendorff1918) is SBi, and its key of the same day was tried on all five on 7 Dec 2026 and does not fit
- [x] clear-pages: despatches 1426 and 1475 and the Christiania cables viewed; no decode or paraphrase; the cables were routed "To MID"
- [x] known-keys: everything in Mendelsohn 1937 tested, and the SBi key of 26 July 1918; none fits
- [x] print: Mendelsohn 1937, Friedman's field-code studies, Zeman 1958, web searches; no text of the telegrams found
- [n/a] key-rebuild: nothing reads and no depth exists to start from
- [n/a] retry: no key to retry with

## What would finish it

The key, or the clear text: the Politisches Archiv of the Foreign Office (PA AA, RZ 201) holds the Berlin side of the
Stockholm traffic of these weeks, which is where Lasry's repository found the five SBi telegrams of July to October 1918.

## Sources

- NARA RG 59, M367: [roll 141](https://catalog.archives.gov/id/27158076) ff. 1257–1260, [roll 122](https://catalog.archives.gov/id/27140577)
  ff. 0156–0157, [roll 108](https://catalog.archives.gov/id/27128808) (cable copies).
- C. J. Mendelsohn, *Studies in German Diplomatic Codes Employed during the World War* (War Department, 1937),
  [Internet Archive](https://archive.org/details/41784749082377).
- G. Lasry, The WWI Cipher Repository, [SBi](https://www.ww1ciphers.com/code/sbi) and the
  [Ludendorff telegram, frame 1264](https://www.ww1ciphers.com/message/nara-rg59-m367-r141-1264-sbi) (read 7 Dec 2026).

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Berlin to Deutsches Generalkonsulat, Stockholm, 26 July 1918](https://www.ww1ciphers.com/m/10306) (his count: 19 of 26 (partially deciphered)). His 19 of 27 groups rest on the Stockholm Satzbuch variant of July 1918, which this folder does not hold; not replayed. State kept.
