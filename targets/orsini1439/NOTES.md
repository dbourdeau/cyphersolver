# Pietro Giampaolo Orsini to Cosimo de' Medici, Meldola, 8 July 1439: cipher postscript (catalogue 2948)

Status: read in part. 23 of 30 cipher words (76.7%) are forced by the signs. `decode.py --check` prints 27, because four more words come from the key but are probable only (*per* twice, *voglete* and *grossi*) and are counted here as holes. The signs taken as nulls are not proved. If the three groups at the edges of the cipher (OO V, 9 8t and 9) were words, the count would be 23 of 33 (69.7%). The text is held one state under its count, because nine values of the key were set by hand from the sentence and the statistical test of the repository gives "weak".

Orsini, count of Manoppello, is negotiating to take on men-at-arms from great condottieri, and asks Cosimo whether he should go ahead, and for whom.

> *Insuper* io ho in pratica haver molti de questi homini d'arme del [...] [...] de conducteri grossi. *Advisetem(e)* se volete ce actenda a h[ave]rli, o voglete, per voi o per me *300 deli fanti de Micheletto, uno deli mey che noviter vien dal Reame dice non esserse anchora messo.*

The last clause is left open. *Messo* is singular: it may be Micheletto himself who has not set out. The 300 infantry may belong to it, or may be what *o voglete* asks about ("or do you want, for you or for me, 300 of Micheletto's infantry").

Italics here are words the writer left in clear. Files: [reading](reading.txt), [translation](translation.md) of the postscript and the letter, [literal key output](decryption.txt), [the letter in clear](clear.md), [key](key.tsv), [word by word](words.tsv).

## The document

Archivio di Stato di Firenze, Mediceo avanti il Principato, filza XI, doc. 298 (pencil numbers 300 and, struck out, 305). One sheet: a clear letter, two lines in clear beside the signature, and three lines of cipher at the foot, 107 signs of 39 kinds. The images (1272 by 850 pixels) were saved by hand from the archive's public viewer and are not included.

The letter itself is about *miss(er) Jacomo Candola*, who is threatening Orsini's brothers; this is probably Jacopo Caldora. *Micheletto* is probably Micheletto degli Attendoli. Both are our suggestions from the names.

## The cipher

A letter cipher with two or three signs for several letters (e, o, a, i, u, g), a few signs for more than one letter (*con, per, ss*) and signs that seem to stand for nothing. These last stand mostly where cipher meets clear writing, so they may be stop marks, or even words. Words are not divided.

## How it was read

1. The signs were copied twice, the second time by a reader without key or language. The copies agree in 105 of 107 places.
2. A search with a letter model alone found nothing better than it found in shuffled signs. Adding a model of Italian words and word pairs to the same search ([search.cpp](search.cpp)) gave *ho in pratic- hauer molti de questi homini d arme ... de conducter- ... se volete ce ...* in 2 of 128 starts, far above every other result. The input was [work/search_input.txt](work/search_input.txt), with the three forms of the division sign and the last mark of line 2 taken as one.
   The same search failed on five other lists of the signs, 416 starts in all: one tried before (96 starts) and four after, which kept the plain division sign apart and treated the last mark of line 2 in different ways (320). On the corrected list, in which that mark is a sign of its own, our key scores -317.0. That is better than anything the search found there (-319.9), but twelve shuffled copies of that list come as near as -321.2.
3. Nine signs were then set by hand from the sentence: II = o (the search had a), C = a, k = per, 8 = ss, 6 and D = g, and three signs (V, 9, 8t) taken to stand for nothing. They are marked `hand` in `key.tsv`. DR was taken as a blotted D3. In the first hit 6 and g were both null, which gives *volete*; g was left so, and 6 = g is our choice.
   The first hit also had h = la and 6b = ui. Both were dropped: each sign occurs once, so the search can give it whatever suits its neighbours, *ui* makes no word there, and the next best start left 6b without a value. *De la* remains possible.
4. The key and reading were written down and hashed. One earlier key had been tried before that, the Gonzaga key of the same year ([gonzaga1439](../gonzaga1439/NOTES.md)). It gives no sense here and supplied nothing. The key of [pucci1438](../pucci1438/NOTES.md), compared afterwards, is also different.

Search settings: 6-letter model and word model weighted 0.7 to 0.3, 8% allowance for wrong signs, 16 processes with 8 starts each. The models were built from printed 15th- and 16th-century Italian (Albizzi, *Commissioni*; Osio, *Documenti diplomatici*; Macinghi Strozzi, *Lettere*; Cobelli, *Cronache forlivesi*; the Modena chronicle of Lancellotti) and Manzoni's novel, with five clear letters of Orsini to Cosimo from July 1439 added in one of two versions. The texts are not included, so the search cannot be repeated from this folder alone.

## Checks

- **Against chance.** The same search on eight shuffled copies reached at most -324.3. On the signs it reached -307.4 with the reading, and -323.2 with anything else ([work/search_runs.tsv](work/search_runs.tsv)). Without Orsini's own letters in the model it finds the same text (-310.3, next best -317.6).
- **The repository's own test gives "weak".** `docs/_validate.py` uses four-letter groups only, and with fewer than three signs for each kind it cannot separate this key from a fitted one. The case rests on the word search and on the sense.
- **Sense.** The words in clear before, between and after the cipher were not given to the search, and the sentences fit them. In a clear letter of two days earlier Orsini uses the same expression: *se ... pare che questo signore ze actenda*.
- **Second reader.** A reader who had image and key but not our text decoded it again and arrived at the same words. It called 20 firm (those that use only signs seen more than once), 7 probable and 3 unread. The later check below puts five of the seven (*pratica, molti, questi, arme, conducteri*) among the forced words. This reader measured the crossbars and corrected one sign of our copy (line 2, last but one) from Dn to Dw. The list of shapes is in [work/signs_check.tsv](work/signs_check.tsv).
- **Second search.** A second agent had the signs copied blind (two places at the edges differ) and ran its own solver without a crib. It got the same text in 6 of 1,200 starts (best -302.7; 12 shuffled copies at best -311.9), with the same values for II, C, k, D and 8. A letter model alone did not find it. Of 30 made-up messages of the same size, 25 came out right in at least 70% of their signs, and once a wrong but fluent text won. Its word model was built largely from our texts, so it is not fully independent.
- Independent AI check; no person has compared the reading with the scan.

`python3 decode.py --check` repeats the count.

## Transcription doubts

- Dw (line 2, last but one) - read: h; checked: image, decode, transcription; the bars are as far apart as in the other three Dw, and the blind copy has the same
- X3 (line 2, last) - read: not valued; checked: image, decode, transcription; a 3 or brace squeezed at the page edge under the last sign of line 1. As D3 it would give *herli*. The sentence wants *haverli*; *torli* (to take them) would need t for the sign before it, which the image does not favour
- DR (line 3, 12th) - read: e; checked: image, decode, transcription; division sign with a blotted or crossed letter below, taken as D3
- D (line 2, 16th) - read: g; checked: image, decode, transcription; a clean plain division sign, seen once; *grossi* is the only word found that fits
- 8 (line 2, 19th) - read: ss; checked: image, decode, transcription; seen once, same word
- 6 and g (line 3, 7th and 8th) - read: g and nothing; checked: image, decode, transcription; g may also be a second l. The word is *voglete* either way
- k (line 3, twice) - read: per; checked: image, decode, transcription; both in *per voi o per me*. Another preposition would fit too, though a has three other signs
- h (line 2, 4th) - read: not valued; checked: image, decode, transcription; a bar with a hook, or a bar and a turned c, which would be *a* (*de la*)
- 6b (line 2, 5th) - read: not valued; checked: image, decode, transcription; an open 8, a closed 6 or an ampersand
- II (line 1, 4th) - read: o; checked: image, decode, transcription; shares a bar with the sign before it

## Who read it before

No earlier reading found on 2 January 2027: this repository (catalogue entry, issues and pull requests), our lists of Zenodo records, DataCite (two searches, for the sender and for sender and recipient: no records, while a control search worked), and three general web searches. DECODE was checked by the project in November 2026 and has no record from this series.

## Remaining gaps

- The two signs after *homini d'arme del*, each seen once - blocker: no-key-material; they may name a person or a place. Another letter in this cipher or the key sheet would settle them. Orsini's four other letters of July 1439 in this volume are in clear.
- The last sign of line 2, in *h[ave]rli* - blocker: no-key-material; the same would settle it, or the original sheet.

## Escalation

- [x] siblings: 52 images around the letter looked through; no other piece in this cipher
- [x] clear-pages: no gloss, clear copy or key sheet there
- [x] known-keys: gonzaga1439 and pucci1438, the two Medici keys of 1438-1439 here; neither fits
- [x] print: no printed text found
- [x] key-rebuild: nine signs set from the sentence after the search
- [x] retry: every doubtful sign looked at again on the enlarged image by a second reader
