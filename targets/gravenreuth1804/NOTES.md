# Montgelas to Gravenreuth, Munich to Vienna, 1804 (BayHStA, Bayerische Gesandtschaft Wien 777): key rebuilt, nos 5 and 6 read in part

Status: **read in part**; no write-up. The code is rebuilt from the clear text written between the lines of nos 9, 10 and 12, and tested once on no 11, held out. It opens nos 5 and 6, which carry no clear text on the despatch. **This is not a first reading of their openings**: the volume holds minutes in clear which the key shows to be the text of nos 5 and 6. Only the ends of the two despatches (561 groups) are read here from the key alone, with about a quarter of the words still open.

Contributed by Brice Dudout, with Claude agents. No person has checked the transcriptions or the reading against the images.

## Documents

Bayerisches Hauptstaatsarchiv, Bayerische Gesandtschaft Wien 777, 258 images, METS `https://www.gda.bayern.de/mets/00f8eac8-7773-4bf9-a9b6-2b8336555070`. The images are CC0; none is copied here. 14 images were at hand (166, 167, 244-246, 248-250, 252-255, 257, 258), at 1500 pixels.

| No | Date | Images | Groups | Clear text of the time |
|---|---|---|---|---|
| 5 | 15 May 1804 | 244, 245, 246 left | 730 | minute, first page on image 246 right |
| 6 | 1 June 1804 | 248, 249 | 511 | minute, first page on image 250 right |
| 9 (to Mieg) | 20 Nov 1804 | 166, 167 | 512 | between the lines |
| 10 | 4 Dec 1804 | 252 (= 253), 254 | 449 | between the lines |
| 11 | 14 Dec 1804 | 255, continued on 256 (not seen) | 211 | between the lines |
| 12 | 21 Dec 1804 | 257, 258 | 577 legible | between the lines |

Group counts leave out the long filler runs. The despatches are signed "Max. Jos. Electeur" and by Montgelas.

## Prior art (22 Dec 2026)

- Repository at 12d4753232e: nothing on Wien 777 in catalogue.json, research/leads.json or targets/. Neighbours, other files: catalogue 584 (NL Montgelas 74) and 2007 (Gravenreuth 1805). No pull request found for "Gravenreuth" or "Montgelas".
- DECODE, public search: 0 results for "Gravenreuth", "Montgelas", "Hauptstaatsarchiv".
- A photograph of a Bavarian cipher table used by Gravenreuth in 1805 is on the web (Cryptiana, "Some German Ciphers"; france-bayern.info, exhibit 57 B), described as four-figure numbers with French syllables and words. **It was not opened for this work and has not been compared with the key.** It may be the same code.
- Not consulted: M. Junkelmann's life of Gravenreuth (2022), E. Weis, *Montgelas* II (2005), Bitterauf (1905). They may quote these despatches.

## The system

Four-figure groups, 1002 to 3800, in no alphabetical order, for French words, syllables, inflections and a few whole phrases (3564 = l'empereur, 2877 = la cour de Vienne). Common words have several groups (2509 que; 3034 and 1807 à; 1339, 1286 and 3646 de). A separate group often carries the ending (3174 = s, 1179 = t, 1770 = -ra). Despatches and paragraphs begin and end with filler, some of it long unbarred runs that count up and down (4789 4012 3456 7890). One or more strokes are often drawn under or over a figure; they are not transcribed and their meaning is not established.

`key.tsv`: grade A = the same value at least twice and in 60 % or more of the occurrences (253 groups), B = seen once or without a majority (569, many cut at the wrong letter), C = set by hand after the test (60), N = filler (36).

## Test

1. Rules written and hashed before any transcription (`verification/PREREG.md`, in French).
2. Nos 9, 10, 12 transcribed; values drawn by a monotone alignment of groups and clear text (expectation-maximisation, some obvious values given as seeds).
3. Grade A rule written (`ADDENDUM-1.md`) and key frozen (`data/key.tsv`, 149 A groups), then no 11 transcribed and frozen, then measured once.

| Text | A groups found | Score | Best of 200 permuted keys |
|---|---|---|---|
| No 11, held out (bar: 0.85 and control + 0.30) | 79 of 211 | **0.944** | 0.268 |
| No 5 against the minute on image 246 | 152 of 380 | **0.892** | 0.284 |
| No 6 against the minute on image 250 | 123 of 299 | **0.899** | 0.244 |

Score = letters of the predicted values found in order in the clear text, within 60 letters of the expected place, over letters predicted. With the B groups added, the scores are 0.692, 0.566 and 0.590 (controls 0.148, 0.161, 0.137): B values are only partly right.

Departures and limits:
- The freeze stayed on the machine; no outside time stamp. The test is indicative by this repository's convention.
- All pages, image 255 included, had been looked at while sorting. One sequence seen on image 255 (the groups of "M. Rumbold") helped to read a blurred line of no 10, so the addendum is wrong where it says that nothing from that page served. Without those six groups the score is 0.943 against 0.266 (`verification/SENSIBILITE-H1.txt`); this check came after the result.
- The pairing of nos 5 and 6 with the minutes was a hypothesis of the protocol, but the minutes had been read before the test. They were not used for the frozen key.
- `key.tsv` is wider than the tested key: it was refitted afterwards with nos 5, 6 and 11. It has not been measured.

## Reading

`reading/n05.md` and `reading/n06.md` (English: `n05_en.md`, `n06_en.md`), each in two parts: A, the text of the contemporary minute; B, the end of the despatch, read from the key. Counts of part B: no 5, 210 plain and 43 probable words, 7 restored, 78 open groups (0.749 read); no 6, 124 plain, 34 probable, 3 restored, 48 open (0.756). An open group is counted as one word.

What part B adds, as far as it reads. No 5: Vienna is now expected to be the seat of the negotiation, the Imperial Court having declared against any other place; all claims and counter-claims are to be discussed in one place by the same persons; Gravenreuth is to take no official step, apparently before sounding Razumovsky. No 6: despatches from Petersburg show hatred at its height in Russia; there was a conversation with a prince whose name reads Czartoryski; the Elector repeats that he will accept neither exchanges nor arrangements against the agreed principles. The name Czartoryski is spelled by four groups met only once and is probable, not sure.

`decryption/` holds the unedited output of `key.tsv`. For nos 9-12 it is a fit to the clear text the key came from, not a reading.

## Transcription doubts

- groups marked `?` (nos 9, 10, 12) - read: illegible, covered by ink showing through; checked: image; 143 groups, most of them on images 257 and 258, left open.
- 3624, 2694 after a two-figure remainder (no 5, image 245 right, lines 1-2) - read: `2974 ? 3624 2694`; checked: image; the line ends in "29" with no matching half on the next line, probably a slip of the clerk; left open.
- 2678 (no 5, image 245) - read: 2678; checked: image, decode; no 9 gives "faire", which does not fit here; left open.
- 1073 3498 (no 6, image 249) - read: as written; checked: image; no value that fits; left open.

## Remaining gaps

- Ends of nos 5 and 6: 126 open groups. The minutes continue on images 247 and 251, not at hand. They should give the clear text of both ends and settle these groups and the probable words. **Next step.**
- End of no 11 (image 256) and the rest of the volume: not seen. Other despatches may be in this code.
- Comparison with the 1805 table: not done.
- 569 grade B values: to be confirmed on further text.
