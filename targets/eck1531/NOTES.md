# Leonhard von Eck to Philip of Hesse, 10 January and 11 April 1531

Status: read (1,389 of 1,434 cipher words exactly as written, 96.9%: January 555 of 583, 95.2%; April 834 of 851, 98.0%).

Contributed by Jacob Houtrouw (TheLightningCount), with Claude (issue #3836, CC BY 4.0). Hessisches Staatsarchiv Marburg, Best. 3 (Politisches Archiv Landgraf Philipps) Nr. 1449, scans 0002-0003 and 0033-0035.

## The key

The chancery's key sheet of 17 December 1530, Best. 3 Nr. 1448, f. 35 (scan 0042). `key.tsv` has the signs that occur, with their counts. It is not the key of `eck1532` (sheet of 11 February 1532), `eck1532mar` or `eck1533`: one key, one entry.

## Who wrote

Neither letter is signed by name. Both end with the key's sign for "ich", both speak for the dukes Wilhelm IV and Ludwig X, and Wille quotes a sentence of the April letter as Eck's.

## Earlier work

- The April letter was known to Jakob Wille (*Philipp der Grossmüthige von Hessen und die Restitution Ulrichs von Wirtemberg*, 1882, pp. 49-50), who gives most of its argument and quotes one sentence, probably from a clear copy that has not been found.
- The January letter was not found in print.
- The AI Relay (Google Gemini), working with William L. L. Williams V, is said to have reported in December 2026 on 1531 letters in Nr. 1448/1449 (`../eck1532/PRIOR_ART.md`). Those reports were not seen, so it is not known whether they read these letters first.

## Checks

- `python replay.py` gives the letters printed in the issue for all 226 lines. Sign counts agree: 7,258 read, 7 not read, 54 name signs.
- The contributor's sealed control: 86.1% of words in a period word list, best of 1,000 shuffled keys 17.2%. The blind second reading missed its bar (54.7% against 60%).
- The signs and the key sheet were not compared with the images by the review.
- Look-alike signs (h and o, s and u, a and t) are told apart by the sense in the transcription.

## Transcription doubts

"Contributor" = the contributor's AI model on the enlarged image; no person has compared the signs with the scans.

- ten words with a sign not read (1.01, 2.06, 2.28, 2.35 twice, A2.19, A2.20, A2.26, A4.03, A4.13) - read: listed in open_words.md; checked: image (contributor), decode; blots, the page edge or signs that do not give the word, holes
- 35 words with a slip of the writer (open_words.md) - read: as written, put right from the sense; checked: image (contributor), decode; holes in the count
- look-alike signs: h and o, s and u, a and e, & and p0, ch and e and k - read: as the word wants; checked: image (contributor), decode; the shapes alone do not separate them
- 31 (A3.13) - read: Saxony; checked: image (contributor), decode; first taken for the letters y g, the same shape stands in 1.10

## Remaining gaps

- Ten words with a sign not read (`open_words.md`) - blocker: illegible.
- 35 words with a slip of the writer put right from the sense - blocker: open-codes.

## Escalation

- [x] siblings: Nr. 1449 paged whole by the contributor; Nr. 1451 only glanced through (a clear copy of the April letter may exist).
- [x] clear-pages: none in Nr. 1449.
- [x] known-keys: sheet of 17 December 1530 fits.
- [x] print: Wille 1882, Heyd II, Stumpf 1816, Muffat 1857, Rommel 1830 searched by the contributor.
- [x] key-rebuild: not needed.
- [x] retry: two readings, differences settled on enlargements.
