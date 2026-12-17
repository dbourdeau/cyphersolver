# Catalogue 5463: cipher postcard to Pauline Dieterich, Backnang, 22 October 1914

Status: read (23 of 25 words with nothing supplied).

A picture postcard of Backnang, written in pencil on 22 October 1914 to Fräulein Pauline Dieterich at Hausen (post office Fornsbach), now in the Museumsstiftung Post und Telekommunikation (inv. 4.2019.869). Below the clear heading "Backnang den 22. Okt. 14" and "Liebe Pauline!" the writer filled the message panel with digits and letters, each followed by a dot. The digits 1–5 stand for a e i o u and 6 7 8 9 0 for l n m r s; every other letter is written in clear in German Kurrent. [Reading](reading.md) · [English](translation.md) · [key](key.json) · [transcription](transcription.txt) · [decryption](decryption.txt) · [museum record](https://onlinesammlung.museumsstiftung.de/detail/collection/bd45a681-5d47-4a13-982a-6bbd6509ba5f).

> Gehe heute nach Ludwigsburg, komme heute abend mit dem neun Uhr Zug. Komme du her {ob} aber bestimmt. Alles andre mündlich. Nebst Grus un[d] Ku[ß] Adolf.

"I am going to Ludwigsburg today and am coming this evening on the nine o'clock train. You come here, and be sure to. Everything else by word of mouth. With greetings and a kiss, Adolf."

## How the key was found

The reading lane (Claude Fable 5.2) read the card as signs before decoding, keeping the Kurrent letters g, ch, t and k apart; earlier automatic attempts had merged them and fitted the clear letters as cipher signs. The group k 4 8 8 2 occurs twice and has the pattern of *komme* with k in clear; w 3 g s b 5 9 g after 6 5 d is *wigsburg* after *Lud-*, which fixes 3, 5, 6 and 9; the vowels then fall in order 1–5. The key was complete after two lines and reads the other seven without change. Method: key recovered from ciphertext-only.

## Verification

`python3 targets/backnang1914/replay.py` applies the key to the transcription, writes `decryption.txt`, checks that the German reading has exactly the card's legible letters outside its brackets and braces, and measures the words. `python docs/_replay.py backnang1914 --check` reproduces all 25 words and 72 digits with every difference marked.

The lane's control, rerun by the review: with the key, 87 of the 114 decoded letters stand inside words of a German word list (Fontane and Nietzsche texts, words of three letters or more); with the ten digit values permuted among the same ten letters 2,000 times, the mean is 26.1 and the best 59. The words outside the list are the names (Ludwigsburg, Adolf), *andre* and *Grus*. `docs/_validate.py` does not apply: the cipher leaves 41 letters in clear, which its refitting test cannot hold fixed (as for briggs1905).

An OpenAI GPT-6.2 Sol review re-read the disputed signs on the full IIIF image: `k 4 8 8 2`, `d 2 8 7 2 5 7 5 h 9 z 5 g` and the last line `G 9 5 0 u n [d?] / K 5 [overwritten] 1 d 4 6 f`. The 8s of *komme* and the 7s of *neun* settle the order of m and n.

Second reader, 14 Dec 2026 (issue 2341): Brice Dudout, a maintainer, with Claude Opus 5.5 drafting, made a blind transcription of lines 1-4 from the public image, decoded it with the published key and compared: the plaintext and all nine key values agree. Lines 5-9 were not checked. Its three remarks are in "Transcription doubts" (none changes the plaintext). It counts 51 signs in lines 1-4 where `transcription.txt` has 54 tokens (15 + 13 + 13 + 13, counted here); which three were left out was asked, with no effect on the result. Credited as a verification; not counted as independent verification, as the reader is a maintainer.

## Transcription doubts

- 7(?) in line 8 - read: 7 (n of nebst); checked: image, decode; the stroke is faint; nebst is certain from the other signs.
- f(?) in line 9 - read: f (Adolf); checked: image, decode; the last stroke runs into the edge.
- [d?] at the end of line 8 - read: not legible; checked: image (review), decode; the sign is cut off at the edge of the museum's image; the word is und.
- {[..]} after Ku in line 9 - read: not legible; checked: image, decode; written over; the word is Kuß.
- d at the end of line 1 - read: d (Lud|wigsburg); checked: image, decode (a second reader, an AI drafting for Brice Dudout, 14 Dec 2026, issue 2341; not re-checked against the image here); cut by the card's wavy edge, an upright stroke with a small mark; 1 (a) by shape, but "luda" is not a word.
- s, 4th sign of line 2 - read: s; checked: image, decode (the same second reader); an open looped glyph, digit 0 (s) or a Kurrent s; s either way, as key 0 = s.
- ch (line 1) and g (line 2) - read: as transcribed; checked: image, decode (the same second reader); nearly the same descender, told apart by the word only.

## Remaining gaps

- Ku[ß], the sign or signs after Ku - blocker: illegible; they are written over on the card.
- un[d], the last sign - blocker: needs-physical-access; it is cut off at the edge of the museum's image; the card itself may show it.

## Escalation

- [x] siblings — The museum holds other cipher postcards; its solved card inv. 4.2019.873 uses the same kind of key with the values of 7 and 8 the other way round, so it is a different key. The 1918 card of catalogue 5457 (HCPortal 926) has m and n the other way as well.
- [x] clear-pages — The clear heading, salutation and address side give place, date and recipient; the clear letters inside the message are part of the reading.
- [x] known-keys — The key of 4.2019.873 was not used; the key here was found on this card.
- [x] print — The museum record, HCPortal, its AI Decipherment Register, Cyphersolver, Zenodo, GitHub and the Google Books feed (PRIOR_ART.md).
- [x] key-rebuild — The key replays on every digit of the card.
- [x] retry — The disputed signs were re-read on the full IIIF image by the review; a higher-resolution image or the card itself would settle the two overwritten or cut-off signs.

## Sources and credit

Museumsstiftung Post und Telekommunikation, inv. 4.2019.869 ([record](https://onlinesammlung.museumsstiftung.de/detail/collection/bd45a681-5d47-4a13-982a-6bbd6509ba5f)). Daniel Bourdeau catalogued the card (catalogue 5463). The museum's record gives the image credit "© CC BY SA 4.0 Museumsstiftung Post und Telekommunikation" (checked 12 Dec 2026), so the site shows a crop of the message panel with that credit (`docs/backnang1914_card.jpg`). No earlier reading of this card was found; the museum solved a sibling card (inv. 4.2019.873), so this folder does not claim a first break.

AI tools were used under Craig Vander Galien's direction: Claude Fable 5.2 transcribed the card, found the key and read it; an OpenAI GPT-6.2 Sol review reran the decode and the control and re-read the disputed signs (our own toolchain, not independent verification); Claude Opus 5.5 packaged the folder. Responsibility rests with Craig Vander Galien.
