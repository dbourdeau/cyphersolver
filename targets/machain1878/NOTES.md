# Raymundo Machain to Juan Silvano Godoi, Montevideo, 8 August 1878 (catalogue 1423, part b)

Status: read. 67 of 69 enciphered words (97.1%) stand exactly in the output of the key.
Key state: recovered (five shifts; the count starts again at every word).

University of California, Riverside, Special Collections, Juan Silvano Godoi papers (MS 003); [Calisphere](https://calisphere.org/item/a49b049d-f02c-43d2-a23e-e587084e63fd), file curivsc_003_005_046.pdf. The letter is in clear Spanish with 14 enciphered runs. The scan is linked, not copied.

[Transcription](transcription.txt) · [key](key.json) · [script](decode.py) · [output](decryption.txt) · [Spanish](reading.md) · [English](translation.md)

## What it says

The hidden words name the people (Bravo, Brown, the house of Folle, Sosa) and the business: a true list of the goods, an invoice, a steamer and its crew. Brown fears a trick by Bravo and wants the goods in his own name, so that he can claim them if they are taken. An English house should take charge of the deposit for the same reason.

The steamer has no name in the letter. The contributor first connected it with the *Galileo*, the ship of Godoi's failed expedition against President Bareiro, and has withdrawn this as a fact (27 December 2026): neither *Galileo* nor Bareiro stands in the clear text or in the cipher. The source named is H. G. Warren, *Rebirth of the Paraguayan Republic* (1985), which dates the expedition to June 1879, ten months after the letter; Bareiro took office only on 25 November 1878. The book was not seen in the review. The link stays a possibility.

## Key

A Vigenère of period 5 on a Spanish alphabet of 29 signs (a b c d e f g h i j k l ll m n ñ o p q r rr s t u v x w y z; x stands before w). The shifts are 7, 11, 16, 21, 25, and the count starts again with every word. ll and rr are one sign.

Our own test of 2026 had tried a Vigenère that starts again at every word and failed. It did not use this alphabet.

## What was checked

- The review decoded the transcription again with its own script: the output is the contributor's, 69 words, 323 signs.
- 67 words are exact. The other two have one slip each: *vapvr* (vapor) and *tripulacioñ* (tripulación).
- Five numbers give 323 signs of connected Spanish, so the text supports the key. The contributor's control: 10,000 random keys of five shifts reach at most 24 dictionary words of 69; this key reaches 66.
- The review compared the first page (runs R01 to R07b, 21 words) with the scan: every sign agrees. In R04a the page has o, as copied; so *vapvr* is a slip of the writer. The other two pages (R08 to R12) were not compared.

## Prior work

None found: catalogue search of 28 October and 3 November 2026. The other two letters of catalogue 1423 (Decoud 1883, Perousha 1884) use a number alphabet solved by Harris G. Warren in 1980; it is a different cipher.

## Transcription doubts

- R04a *c l e o ñ* - read: o, where the key wants i; checked: image, decode; o is clear on the page: a slip of the writer.
- R04b *a b v j r q l q a ll t* - read: t, where the key wants s; checked: image, decode; t is clear on the page: a slip of the writer.

## Remaining gaps

- *vapor* and *tripulación*, one letter each - blocker: illegible (slips of the writer; the sense is certain)

## Escalation

- [x] siblings: Decoud 1883 and Perousha 1884 have another cipher
- [x] clear-pages: the clear text of the same letter agrees with the sense
- [x] known-keys: the 1980 key sheet of Warren does not apply
- [x] print: no edition found
- [x] key-rebuild: complete
- [x] retry: not needed

## Provenance and licence

Transcription, key and reading: Vincent Johansson (OrjanLax345) with Google Gemini, issue #4386, MIT licence. Earlier work on the signs and the split of the catalogue entry: Brice Dudout, 5 November 2026. Edition, count and translation: review with Claude. No person has checked the reading.
