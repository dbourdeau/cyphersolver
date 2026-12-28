# reims1269: Reims 1269, f. 12v, a couplet of school verse in two vowel ciphers

Status: finished (two usual medieval vowel ciphers found to fit; the couplet also stands in plain Latin in the same column; write-up `docs/reims1269.html`)

Reims, Bibliothèque Carnegie (municipale), ms. 1269 (J. 748): *Cartula nostra tibi mandat*, a poem on contempt of the world, then a collection of school verses of the 13th century on ff. 12 ff. At the foot of the right-hand column of f. 12v stand four short lines of dots and letters.
H. Loriquet's catalogue of 1904 (Catalogue général XXXIX, p. 367) prints them as an "assemblage de lettres, qui pourrait bien être de la cryptographie" (a group of letters that might well be cryptography) and gives no reading.
Found on 27 Dec 2026 in two sweeps separately: `research/sweep_2026-12-27_print_scan/` from the printed catalogue and `research/sweep_2026-12-27_french_towns/` from the image (ARCA 38414, canvas 23). Read again from the image in this folder the same day.

## Result

> Quot surgunt terra vernali tempore flores, / tradere tot vobis Christus dignetur honores.

**"As many flowers as rise from the earth in springtime, so many honours may Christ deign to give you."** Two hexameters with rhyme; 12 words.

- First line: each vowel is a group of dots, one to five in the order a e i o u (`t•2rr•1` = terra).
- Second line: each vowel is the next letter of the alphabet, b f k p x for a e i o u (`dkgnftxr` = dignetur).
- Some vowels stay plain: the i of *vernali*, the last e of *tempore* and of *flores*, the first o of *honores*.

## The clear copy in the same column

Lines 3 and 4 of the same column have the same couplet in ordinary Latin with the usual abbreviations (`cleartext.txt`): *q°t surgūt t'ra v'nali tp̄e flores / t'de tot vobis xp̄c dignet' honores*. Neither sweep had noticed it; it was seen here after the cipher had been read. So the writer seems to have copied two lines
of the page again at its foot, this time in cipher. It confirms every word, also the three where the signs are not regular (*vernali* and *tempore* are abbreviated there, so their doubtful e comes from the usual expansion):

- *vernali*: one dot where e needs two. *tempore*: one dot is seen, and the long top stroke of the t could cover a second.
- *tot*: the catalogue prints `tpi`; the last letter lies in the inner margin of the image and could not be checked. `tpt` is needed.

The catalogue's `gnstxr` is `gnftxr` on the leaf.

## Corrections to the sweep notes

`sweep_2026-12-27_print_scan/README.md` gave three dots for u and said the leaf had not been seen. On the leaf u has five dots, and the other sweep saw the leaf the same day. Both notes were corrected.

**Blind check.** A separate reader (an AI agent that was given only the crop) counted the dots on 27 Dec 2026: 4, 5, 5, 2, 1, 1, 1 in the first line and 1, 4, 4 in the second, as in `transcription.txt`. The last letter of line 2 is cut in the image it had.

## Earlier work

No earlier reading was found. Web searches on the verse and the shelfmark: nothing. **Not opened:** Walther's *Initia* and *Proverbia*, where the couplet may be listed, and studies of the verses of this manuscript. The clear copy on the page shows that the text was never hidden from a reader of the leaf.

The image belongs to the IRHT (ARCA), whose robots file refuses this project's user agent, so it is not shown or fetched again; the page shows the printed catalogue instead.

## Remaining gaps

- none in the couplet.

## Transcription doubts

- •1 (line A, vernali) - read: one dot; checked: image, decode, transcription; e needs two; [e] in the reading, from the clear copy.
- •1 (line A, tempore) - read: one dot; checked: image, decode, transcription; a second may be lost in the top stroke of the t; [e] in the reading.
- i (line B, tpi) - read: i, after the printed catalogue; checked: image (the letter is cut off there), decode, transcription (the catalogue of 1904); [t] in the reading.
- xp (line B) - read: chr; checked: image, decode; the usual x and p of the short form of Christus, not cipher letters for u and o.

## Escalation

- [x] siblings: the rest of f. 12v looked over for more cipher, none; the other leaves of the verse collection were not searched here.
- [x] clear-pages: the clear copy, lines 3 and 4 of the same column.
- [x] known-keys: both systems fit unchanged.
- [x] print: see Earlier work.
- [n/a] key-rebuild: both keys complete for the vowels that occur.
- [x] retry: read again on the enlarged image on 27 Dec 2026, and copied blind.
