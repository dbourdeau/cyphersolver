# Piero Dovizi da Bibbiena to Niccolò Michelozzi, Venice, 23 May 1513: one line in cipher, "huomo di soldo" (BNCF, Ginori Conti 29.105.b, c. 27r)

Status: read (1 Jan 2027). 3 of 4 cipher words (75.0%) in 1 letter are exactly what the key gives; 13 cipher signs. Key state: recovered as a rule.

Contributed by Yassin En Naimi (GitHub: yakinopilsindaco), with Claude: [issue #5837](https://github.com/dbourdeau/cyphersolver/issues/5837), CC BY 4.0 for his transcription, reading and translation.

## The letter

Florence, Biblioteca Nazionale Centrale, Ginori Conti 29.105.b, c. 27r ([image 54](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003826447&azione=showImg&sequence=54&reduce=2&mode=3) in the library's Teca; rights not cleared, so no image here). Catalogue no. 11299, a lead of the sweep of 18 December 2026.

| Text | Date | Cipher words | As the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|
| Ginori Conti 29.105.b, c. 27r (`27r`) | 23 May 1513 | 4 | 3 | 1 | read | A |

The grade is that of the review (an AI agent, not a person).

## How the cipher works

The number is the place of the letter in the alphabet a b c d e f g h i l m n o p q r s t u x z, plus one: a = 2, b = 3, and so on. Only eight of the values occur.

## A correction in the clear text

The contributor read "essere di quelli ala intra". On the image the word ends in "ntica" and its first letter is lost in the stained fold: "ala antica", *all'antica*, in the old way. The review made this correction.

## Transcription doubts

- 18/o before "vuol essere" - read: a raised 18 over a sign like an o; checked: image, decode, transcription; kept as a word that is not read.

## Verification

- The review looked at image 54 (one request) and applied the rule to the twelve numbers.
- Not checked: c. 27v, where the contributor saw a small block of figures that looks like a sum of money; the 178 other rules; the edition of the letters of the writer's brother (Moncallero).
- `python decode.py --check`: 3 of 4 words, no unmarked difference. `docs/_replay.py dovizi1513 --check` reproduces.

## Remaining gaps

- the sign 18 over o before "vuol essere" - blocker: too-short; it stands alone and is not underlined; by the rule 18 is s, nothing confirms that

## Escalation

- [x] siblings: c. 27v has figures in columns, most likely a sum (contributor).
- [n/a] clear-pages: the rest of the letter is in clear.
- [x] known-keys: the catalogue entry suggests the key strips of ASF, MdP 189 bis; not compared, and not needed for a rule.
- [x] print: one web search by the review and the vetting of the catalogue entry: nothing.
- [n/a] key-rebuild: a rule, complete.
- [x] retry: the sign 18/o was looked at again on the image.
