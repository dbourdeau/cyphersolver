# The passage on the ANOM original, read with code W v2 frozen (3 Dec 2026)

**Source.** ANOM COL F3 15 (microfilm 247 MIOM 13), image 645 of 653 in the ANOM viewer
(https://recherche-anom.culture.gouv.fr/ark:/61561/665694.3072240), left page, original p. 373: the 19 figure lines
from "888," to "283,". The images were taken in Chrome from ANOM's IIIF image service: region y 1536-3584 stitched from 512-pixel tiles at full resolution, region y 3584-4608 as screen captures of the same tiles shown at 1:1. They are ANOM's
images, kept locally, not included here.

**Freeze.** Before any full-resolution image was opened and before reader C started, we froze the decoding table
(`key/W_1757_attestations.tsv` plus `key/W_v2_levis1759.tsv`, byte-identical to the copies hashed in
`freeze/MANIFEST.sha256`) and `freeze/PROTOCOL_r3.md`, and stamped the manifest's hash with FreeTSA (RFC 3161) at
11:41:07 UTC on 3 Dec 2026. Verify with `openssl ts -verify -in MANIFEST.tsr -queryfile MANIFEST.tsq -CAfile
cacert.pem -untrusted tsa.crt` in `freeze/`. The stamp proves when the freeze existed; that the images came after it rests on local file times (stamp 06:41 EST;
first full-resolution capture saved 06:43 EST; reader C's files later). Before the freeze the original had been seen
only at screen resolution in the viewer. The protocol sets no pass mark: the table was partly built from other
pages of this letter, so this is a reading, not a test of the key.

**Transcription.** Reader C, a fresh AI agent that had seen neither the key, our readings nor the LAC transcription,
transcribed the 19 lines (222 groups) from the images (`figures_original_reader_C.tsv`). The agent that settled the groups knew the key and the copy's reading; it settled every group
on the image (`figures_original_settled.tsv`). Compared with the LAC copy over the same span, reader C differed in 14
groups. Settled on the original:

| original line.group | LAC copy | reader C | original (settled) |
|---|---|---|---|
| 3.7 | 777 | 774 | 77? (777 or 774; a dot between the second 7 and the last digit) |
| 5.2 | 465 | 463 | 465 |
| 5.6 | ?23 | 523 | 523 |
| 5.9 | 7?7 | 737 | 737 |
| 7.5 | 815 | 81? | 815 |
| 8.10 | 278 | 218 | 2?8 (218 or 278) |
| 9.2 | 520 | 523 | 523 |
| 11.5 | 505 | 50? | 505 |
| 12.6 | 486 | 586 | 586 |
| 13.4 | 880 | 8?2 | 88? (an ink blot; reader C puts it on the middle digit, we read the middle as 8 and leave the last open) |
| 13.9 | 294 | 295 | 295 |
| 16.8 | 486 | 586 | 586 |
| 17.2 | 280 | 283 | 283 |
| 19.2 (outside the passage) | 663 | 863 | 863 |

So the LAC copy differs from the original in 6 groups: the copyist read this clerk's 5 (a ʒ-like form) as 4 three
times (12.6, 13.9, 16.8), the open 3 as 0 twice (9.2, 17.2) and an 8 as 6 once (19.2). The original settles 309.3.3
and 309.3.6 of the copy (523, 737). Reader C's own departures from the settled original are 5.2, 7.5, 11.5 and the
three unsettled digits.

**Decode** (`decode_original.py ../../../key figures_original_settled.tsv decode_original.tsv`; output
`decode_original.txt`). The passage runs from line 1 group 6 to line 18 group 4: 200 groups, 178 with a value (162
from the 1757 index, 16 from the additions), 3 with an unsettled digit.

**Reading** (`reading_annotation.txt`, one status per group; see `../PASSAGE_308-310.md` for the text):
- 156 of 200 groups (0.78) are read with their table value unchanged, spelled as it stands (strict share).
- 8 more keep their value but are read as a spelling or sound variant: 1.2-3 and 4.6-7 "fer y" as "ferai", 4.5
  "e" as "et", 7.4 "fer" as "faire", 15.3-4 "es t" as "et" (with these, 164 of 200, 0.82).
- 12 groups have a value we read otherwise (departures): 3.3 "tous" as to-[mber], 4.8 "tous" as "tout", 8.1-2
  "gouvernement eurs" as "gouvern-eur", 8.7 "ces" as "ses", 11.8 "chemin" (not read), 11.11 "comme" as com-[bien],
  13.5 "deffendre" as "rien", 15.10 "vous" as "vou-[..]", 16.1 "s" (not read), 17.2 "meme" as "mes", 18.3 "sont"
  as "son".
- 20 groups have no value and are supplied (guesses); 2 have no value and are not read (2.2 668; 15.11 224, which is
  supplied as "droit" at 16.10, so it is left unread here rather than given two values); 2 have values whose word is
  not identified (2.3-4 "se nt"). Letters supplied with no group under them ({de la}, {dre}, {vice}) are not counted.
