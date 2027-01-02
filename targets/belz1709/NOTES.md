# Augustus II to the palatine of Belz, Dresden, 2 January 1709 (Czartoryski 2734 IV, no. 161)

Status: no write-up. Deciphered at the time: the clear text stands between the lines, so this is no new reading. The folder keeps the transcription, the rebuilt key and the translation (1 Jan 2027).

**State:** read, and **it was deciphered at the time**: a second hand wrote the clear text between the lines, over every cipher passage. This is not a first decipherment. New here: a transcription of the figures, the key rebuilt from that decipherment with counts, corrections to it, and an English translation. 158 figures (83 different); 67 of 69 cipher words are sure.

Where: Kraków, Czartoryski Library, Rkps 2734 IV, no. 161, pp. 663-664. Scans on [Polona](https://polona.pl/item-view/b36a0134-0a1f-4fa2-9fe9-5997d3c6c9c1), public domain, canvases 665 and 666 (counting from 0 in the IIIF manifest).

## What was known before

- The old handwritten contents list of the volume, no. 161: "do Wdy Bełz. z Drezna 2. Stycz 1709. cyframi", with a summary: the King will settle with the Tsar's envoys at Leipzig; the delay is not his doing.
- No target, issue or code match was found in this project under the shelfmark, the palatine of Belz, or the date.
- Two web searches, made after the transcription, key and reading were finished, found no printed text. Printed collections of Augustus II's letters were not gone through, so the text may be in print.
- The letter names only "Monsieur le Palatin de Belz". In 1709 that was Adam Mikołaj Sieniawski, Grand Hetman of the Crown; the identification is from the office, not from the page. The project's other keys of his letters (sieniawski1708, turculet1709, r7475, schenck1706, chomentowski1713) are different keys.

## System

A French syllabary in figures, in alphabetical order, with words left in clear between the cipher passages.

- **Letters, 16-65.** Two alphabets, 16-40 and 41-65, the second exactly 25 higher: a 16/41, d 19/44, e 20/45, i 24/49, n 28/53, r 32/57, s 33/58, t 34/59, u 35/60, x 38/63. l (26) is seen once only. i stands for i and j, u for u and v.
- **Syllables and short words, 76-417**, alphabetical from *aff* to *vous*. One real step out of order: que 346, qu 347, qui 348. (258 is discussed below; *ut* before *vous* is out of order only when v is counted as u.)
- **Names above that:** Czar 487, Republique 509, Envoyé 633, Leipsig 697.

Only the 83 groups of this letter are known. `key.tsv` gives uses and basis for each; most occur once or twice.

## Method

1. Figures and interlinear text were copied into two separate files. Both stand on the same image, so **this is not a blind transcription**.
2. The key was built by setting the decipherment against the figures.
3. `decode.py` applies the key without corrections and checks that `reading.md` has exactly the letters of the clear text and the decode, in order.

SHA-256 of `transcription.txt` before the web searches: `00b145007b648db7dee51cd34df0db5cf58e56543d69d120f03a3cf99139c9d8`. The order rests on our own record.

## Where the figures differ from the decipherment

| Line | Interlinear | Figures |
|---|---|---|
| 1.10 | ne tendent qu. | ne tend qu' (te-n-d-qu) |
| 1.11-12 | il ne diffe. rera | il ne differerai (di-ff-e-re-ra-i) |
| 1.13 | j'aÿ fini | j'aye fini (i-ay-e-fi-ni) |
| 1.17 | perderaÿ pas une seul moment | [?negligerai] pas un seul moment (ne-gl-ig-er-ai) |
| 1.19-2.01 | tout ce delays | tous ces [?delais] |
| 2.08 | remetra | metra; no *re* is written |

"il ne differerai" cannot stand as grammar. The sense asks for "je": probably a slip of 233 (il) for 223 (je). It is left as written and counted as read, since the figures are clear; the translation says "I". The decipherer also wrote over "actuellement", which is in clear.

## The two doubtful words

- **negligerai** (1.17): 204 and 228 occur only here and the decipherer has another word, "perderaÿ", which the figures do not allow (288 is *ne*, 4 uses). gl fits between *fi* 192 and *je* 223, and ig between *je* 223 and *il* 233. Proposed, not proved.
- **delais** (2.01): 258 occurs only here. The decipherer has "delays", but *is* is already 250 ("je suis"), and 258 stands between *iu* 255 and *la* 269. Perhaps a slip for 250.

## How much this proves

- The reading rests on the decipherment of the time. Many groups occur once, so for them the key only repeats what the decipherer wrote.
- `check_key.py` tests two things the decipherment could not build in. Order: 3 of 1,653 pairs of syllable values are out of alphabetical order; the best of 20,000 random deals has 553. Letters: all 10 pairs of figures 25 apart have the same letter; random deals reach 5 at most. The doubtful values of 204, 228 and 258 are included; the first two were chosen with the order in view.
- `docs/_validate.py`, model fr-1600-letters: verdict pass. Reading -1.950; best of 200 random keys -2.997; keys refitted to shuffled text -2.025 at best (6). With 1.9 figures per value this margin is small, and the test alone would not establish the key.
- `python docs/_replay.py belz1709 --check`: reproduces. All 69 cipher words are what the key gives; two of them rest on doubtful values, so 67 are counted (`replay.py` added by the maintainers, 2 Jan 2027).
- Review of PR #6034 (an AI agent, for the maintainers): the scripts run again with the same result; the six differences from the text between the lines confirmed; no other folder holds this key. The figures were not compared with the scan.
- No other letter in this key was found, so the key has not been tested on a second text.

## Transcription doubts

- 223 (1.15, "je") - read: 223; checked: image; second digit reworked.
- 53 (2.01 and 2.08) - read: 53; checked: image; written over another figure.
- 381 (2.01, "ti") - read: 381; checked: image; the last digit has a foot and could be taken for 2.
- 697 (1.14, "Leipsig") - read: 697; checked: image; the 6 is blotted.
- 33 (end of 1.19) - read: 33; checked: image; blotted.
- 294 35 33 (end of 2.07) - read: 294 35 33; checked: image; squeezed into the gutter.

## Other letters looked for

No other letter in three-figure groups was found in 2734 IV, apart from the pieces already known there: no. 170 (porta1712, another cipher) and no. 172, a cipher table of 1712 with two-figure groups, which is another key. Volumes 2764 IV, 2765 IV and 2776 IV of the same library were leafed through on small images, without finding cipher. Pages that seemed blank to a script were skipped, so a faint page can have been missed.

## Files

`transcription.txt`; `period_decipherment.txt` (the text between the lines, own spelling); `key.tsv`; `decode.py` (writes `decryption.txt` and `validation.tsv`; `--check` compares); `check_key.py`; `replay.py`; `reading.md`; `translation.md`. No image is kept here.

## Credit

Decipherment of the time: an unnamed hand on the letter. Jakub Frackiewicz (KubaFracek) directed the work; transcription, key, reading and translation were made by Claude (Anthropic) through Claude Code, 1 January 2027. No human palaeographer has checked them. Scans: Polona / Princes Czartoryski Library.
