# ferreiragil1916: General Ferreira Gil, Palma, telegram No. 4500, 25 October 1916

Status: read in part. The sense is complete, but the copy is garbled: 36 of 68 words (52.9%) are exactly what the key gives, the other 32 need one or more corrected letters. By letters it is 310 of 358 (86.6%).
Method: key recovered from ciphertext-only.
Catalogue: 11658.

Museu da Presidência da República, Lisbon, PT/MPR/AAJA/CX233/0094, [record 168790](https://www.arquivo.museu.presidencia.pt/details?id=168790), two sheets. The scans are linked, not copied.

[Transcription](transcription.txt) · [key](key.tsv) · [key output](decryption.txt) · [reading](reading.md) · [modern spelling](translation.md) · [check](verify.py)

## What it says
The telegram is in English. It presents Major Hayes Sadler, sent at the request of the British Government as Political Officer with General Ferreira Gil's headquarters, as an experienced native administrator who can advise on native administration. This is why it is the only letter cipher among some seventy telegrams of the file: the others use the Portuguese number code. The form is signed "General" and addressed to the Ministry of the Colonies; who wrote the English text is not stated.

## The cipher
Vigenère with a three-letter key, ZXR: add 1, 3 and 9 in turn to the cipher letters. The numbers 1-3-9 may be what the clerk used; the form does not say.

## The text of the form
- `aozsf` stands twice on sheet 1, line 2. The service telegram from Durban of the same day, [record 168789](https://www.arquivo.museu.presidencia.pt/details?id=168789) (CX233/0093), corrects telegram 248/25: "8ième read lwser aozsf jgdfu". So the group belongs there once.
- `xjsait` has six letters and stands for five. The last two places are open; the sense gives *Af* of *Africa*.
- 48 letters differ from what the reading needs, the two open places among them. v is copied as r 15 times and q as g 8 times, which is what a badly read handwriting gives. g and q are nearly the same shape in this copy.

## Test
`python verify.py` repeats the decipherment and the counts. In the review a program tried all shifts for periods 1 to 7 with English letter frequencies only: period 3 gives 1, 3, 9 and a score of -3.00 per letter; the best of 500 shufflings of the same letters gives -3.42. The text ends with `ffm` = *ion*, with nothing left over. `docs/_validate.py` (24 Dec 2026, model en-modern): **pass**, -3.080 per letter against -7.739 for random keys (z = 12.1) and -3.754 for the best key fitted to shuffled text.

## Transcription doubts
- 5th letter of `ydeza` - read: a; checked: image, decode; could be d
- 1st and 2nd letters of `broiz` - read: br; checked: image, decode; under the watermark, the sense wants pz
- 2nd letter of `rofch` and 3rd of `mdoft` - read: o; checked: image, decode; could be v
- `ezrmf` - read: ezrmf; checked: image, decode; gives *his Po*. The contributor's *r as Po* would need `orrmf`

## Limits
- All readers are AI models. No person has compared the groups with the scan.
- Issue #3470 quotes a British order (G.R.O. 99) that appoints Major R. Hayes-Sadler on 25 October 1916. No source is linked and a web search did not find it, so it is not used here.

## Remaining gaps
- 32 words with one or more corrected letters - blocker: no-key-material; the letters are wrong on the form, and no second copy or clear text is in the file as far as it was seen

## Escalation
- [x] siblings - records 0093, 0095 and 0096 next to it were opened by the contributor; 0093 corrects line 2
- [x] clear-pages - no clear copy found with it
- [x] known-keys - not needed
- [x] print - no edition or earlier reading found (web, DECODE dump, HCPortal register)
- [x] key-rebuild - complete, three shifts
- [x] retry - every misfit looked at again on the scan

## Credit
joaocpst-code, issue #3470 (24 December 2026, 00:41 UTC): transcription, key and reading, made with Antigravity (Gemini Neon), CC BY 4.0. tonyhdigital-hub, issue #3475 (01:29 UTC the same day): the same key and text, and the reading *his Political Officer*. Changes in the review: one letter of the transcription (`ydeza` for `ydexd`), *his* for *as*, and the counts. Lead: catalogue 11658.
