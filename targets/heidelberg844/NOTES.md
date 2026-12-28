# A question to the oracle in cipher, Heidelberg, Cod. Pal. germ. 844, f. 11r, 16th century

Status: read. 6 of 7 enciphered words are sure; the seventh, Mentzer, is a hole (short-text rule: under 40 words, at most two holes).
Key state: recovered.
Method: key recovered from ciphertext-only.
Not in the catalogue before; sent as a new cipher with its solution by Tarruck Wheeler with Claude Opus 5.6 (issue #3598, 24 Dec 2026, 19:00 UTC).

Heidelberg, Universitätsbibliothek, [Cod. Pal. germ. 844, f. 11r](https://digi.ub.uni-heidelberg.de/diglit/cpg844/0025): one line of 33 signs above three geomantic charts, on the first page of a German handbook of geomancy.

## What it says

*Ob der [Mentzer] aus der gefengknüs kom er*: whether the man from Mainz (or a man called Mentzer) will get out of prison. It is the question that the charts below were cast to answer. Who asked, when, and who the prisoner was is not known.

## The key

One sign for one letter, 15 signs, dots between the words. The contributor took the sixth word, ten signs in the pattern 1 2 3 2 4 1 5 4 6 7, and tested it on 43,778 old German word forms: only *gefengknus* fits. That gives seven letters, then *der* twice, *aus*, *ob* and *komer*.

## Count and checks

- `python decode.py --check`: 33 signs, 7 words, the text as given.
- Ten letters come two or more times and fit each time. a, b and f come once, in words that leave no other choice.
- Mentzer: the n is half lost at a seam, and t and z occur only here. Mentler or Menzler would also fit. Counted as a hole.
- The same question stands in plain German in the same volume (f. 87v, no. 24, *Ob der gefangenn leddig werdt*), found by the contributor after the reading. This supports the sense.
- Too short for `docs/_validate.py`.

## Checked again, 28 December 2026

By the Voynich by-products sweep (Claude Opus 5.6; `research/voynich_byproducts_2026-12-27/`). The line came up there without our knowing it was filed here.

- **A second reading, made apart.** The line was transcribed and read from the scan before this folder was opened: *ob der meister auss der gefencknuss kome*. Six of the
  seven words are the same; the third differed, and the last sign of the line was left open.
- **Against the scan.** All 33 signs were then compared at up to 16 times, in Chrome (the library's site does not serve scripts). They agree with `transcription.txt`. The last sign of
  *komer* is the r sign. In the third word the half that is left matches the right half of the *n* sign, so *Mentzer* stands against *meister*; *Meltzer* is excluded, *Mentler* and
  *Menzler* are not.
- **Word list, run again.** Of 20,926 ten-letter forms in prints of 1470-1610 only *gefengknus* (3 times) and *gefengknis* (once) fit the sixth word.
- **Search and control.** A program that fits whole lines to the pattern gives *ob der ... aus der gefengknus ...* unaided. On 100 real lines with the same word lengths it had 690 of 700
  words right. On 200 shuffles of the signs it found nothing at all.

## Who read it before

As reported by the contributor: the Heidelberg catalogue of 2016 (p. 665) mentions "eine Textzeile in Geheimschrift" and gives no reading; Bartsch 1887 (p. 180), Bolte 1903 and Jungbluth's description of 1938 do not mention the line. A web search in the review and the AI Decipherment Register (HCPortal) gave nothing.

## Transcription doubts

- third sign of the third word - read: n; checked: image (two readings, enlarged), decode (the key gives *mentzer* with n); only the right half is left, at a seam in the paper
- last word, komer - read: kom er, "may he come"; checked: image (two readings, enlarged), decode; clumsy, but similar questions of the volume end in *kumb*
- first sign of the sixth word - read: II (g); checked: image, decode; blotted, and a blind reader saw one upright only; on a second look two uprights run together with ink. The pattern of *gefengknus* uses this sign as the same as the sixth
- *gefengknüs* - read: ü in the reading; checked: image, decode (the key gives u); two small dots stand above this o sign and not above the same sign in *aus*. The transcription and the decryption do not show them
- the last word - read: komer, divided *kom er*; checked: image, decode; it is written as one, without a point, and the division is ours

## Second reading of the signs, 28 December 2026

(Brice Dudout, with a Claude agent, issue #4628): the whole line, copied from the scan before any file of this folder was opened. 32 of 33 signs are the same; the other is the first sign of the sixth word, above. No key value changes. No person has looked at the image, and both readings were made with Claude.

## Remaining gaps

- the name Mentzer - blocker: too-short

## Escalation

- [x] siblings: no other cipher known in this volume; the first page of Cod. Pal. germ. 584, its model, has no such line (contributor)
- [x] clear-pages: the list of questions on f. 87v
- [x] known-keys: not one of the alphabets of Cod. Pal. germ. 597 (contributor)
- [x] print: Bartsch, Bolte, Jungbluth, the catalogue of 2016
- [x] key-rebuild: 15 signs, all with a value
- [x] retry: replayed in the review; read again apart and compared with the scan on 28 Dec 2026

## Provenance and licence

Transcription, key, reading and translation: Tarruck Wheeler with Claude Opus 5.6, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), stated in issue #3598. This does not cover the library's images (Public Domain Mark 1.0); none are in this folder. No person has checked it.
