# Two copies compared, late 1731

A second agent (Claude Opus) copied the numbers of 17 texts from the images, without key, reading or our copy (`blind-copy/`, with its legend, in French). `compare/compare.py` sets both side by side; its output is `compare/compare.out`. **The second copy covers only these 17 texts:** Wien 197 images 63, 115, 119, 127, 143, 147, 151, 171, 207, 211 and Wien 196/2 images 7, 11, 19 left, 19 right, 23 left, 59, 63. All other images stand in one copy only.

Raw result: 950 numbers in our copy, 941 in the second, 896 the same and aligned; one difference in a stroke mark.

Each place was looked at again on the image. The agent who did this had made our copy and knew the key, so it is not an independent judgement. The copies as hashed are unchanged; the corrections are in `transcription/`.

## Different figures: 10 places

| Image | Our copy | Second copy | Decision | Effect on the reading |
|---|---|---|---|---|
| 196/2, 19 right | 930 | 430 | 430 | *au dit {baron}*; one open word becomes sure |
| 196/2, 23 left | 378 | 328 | 328 | *gebrauchen* becomes sure; the value *uc* for 378 falls away |
| 196/2, 23 left | not copied ("?") | 388, added above the line | 388 | *solcher brief* (sure) in place of {aber}, a wrong guess of ours |
| 197, 115 left | 280 | 200 | 200 | none; *garantie* was already read so |
| 197, 119 left | 482 | 582 | 582 | *nach gestorben JKM*; one open word becomes sure |
| 197, 143 left | missing | 91 at the start | 91 | none; it is the end of e.91, begun at the foot of image 142 |
| 197, 151 right | 1520 | 1720 | 1720 | *en {fort} grand {secret}*; one open word becomes probable. The two shapes are close. The second copyist, without the key, saw 1720; for us the sense weighed too, so we keep the word probable |
| 197, 151 right | not copied | 77, doubtful | not text | none; it stands at the edge of the leaf, beside a cancelled number, and seems to belong to the leaf below |
| 197, 63 left | 1083, one stroke | 183, one stroke | 183 | none; the word stays probable |
| 197, 63 left | sign Q, then 19 | 419 | a cancelled sign, then 19 | none; neither copy was right |

The second copy was right at eight places, neither at one, and at one it has a number that is not text.

Stroke mark, one place: 196/2, 23 left, 356. The second copy has a stroke under the last figure and the image shows it. The word {aller} stays probable.

## Different notation only

| Image | Our copy | Second copy | What it is |
|---|---|---|---|
| 197, 63, 143, 151 (twice), 211 (twice) | Q | 9 | the looped sign, a null |
| 197, 151 (three times), 207 | o.127, o.115, e.98, e.92 | letter at the end of a line, number on the next | the same number |
| 197, 211 | 2066 | o.2066 | a large O before the number, read as a null |
| 196/2, 63; 197, 171 (670) | margin after the page | margin where it is inserted | order of the blocks |
| 196/2, 7 (477, 73), 11 (477), 19 left (281), 63 (821 805); 197, 115 (106, 376 627), 119 (23, 7, 3, 25 252, 400) | noted as cancelled, but counted by the program | not counted | cancelled on the page |
| 197, 127 (371 1794, e.98 1794) | in clear brackets, marked "b" | counted, with "b." above | four numbers of the large French code in a German draft |

## Errors found by us after the freeze, not by the comparison

| Image | Copy | Corrected | Reason |
|---|---|---|---|
| 196/2, 21 left and 25 right, three places | 883 | 83 | the first sign is an 8 lying over the 3, not a figure of its own: *m'y {fie}*, *y {ecrite}*, *i'y ay {ecrit}*. The key was known, one copy only |
| 197, 142 to 146, reading | "de ‹e.24›" after *{détacher} ‹e.91›* | removed | it stood in no copy; it had slipped in from Wien 196/2, image 19 right |

Effect on the counts: two open words and two probable words become sure, one open word becomes probable, and one open word that stood in no copy is gone. German sure words go from 725 to 728. The French stay at 624: *dit* comes in, and *détacher*, which we had counted as sure because of the struck-out clear word, goes back to probable under the strict rule.
