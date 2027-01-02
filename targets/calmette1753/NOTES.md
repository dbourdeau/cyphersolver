# calmette1753: Bosc de la Calmette, Dutch minister in Lisbon, to Griffier Fagel, 28 August 1753, a paragraph in cipher

Status: already solved. The writer's own register has the same paragraph in clear beside the cipher, and his code book survives. 169 of 211 cipher words (80.1%) come out of the code book from the numbers as the register writes them. In the other 42 the mark over the number, or one figure, is not the one the code book asks for; most likely it was lost or changed in this register copy.

[reading](reading.md) · [English translation](translation.md) · [clear text of the register](clear_text.txt) · [transcription](transcription.txt) · [decryption](decryption.txt) · [key](key.tsv) · [slips](slips.tsv) · [comparison](comparison.txt)

> as long as we stay [with] such mere representations, we shall never reach [our] aim, [and] both those affairs ... might well stay hanging on the nail for [ever].

## What was happening

Charles François Bosc de la Calmette represented the Dutch Republic in Lisbon. His letter no. 71 tells Griffier Fagel of a conference with the Portuguese Secretary of State about two disputes: that between Portugal and the Dutch West India
Company, and the return of the ship *D. Carlos*. The minister had again put him off. So much is in clear. The last paragraph, in cipher, says what Calmette thinks of it: with this Court, and with Mr Carvalho's character, mere representations will lead
nowhere. He has proposed that the Portuguese envoy in The Hague be spoken to in earnest. If that fails, the States General might give him a resolution that he can show to the ministers, and then order him to go to the King himself, a prince who "loves and follows equity when he sees with
his own eyes".

Where the clear text says "the Secretary of State", the cipher has the code for *de Hr Carvalho*: Sebastião José de Carvalho e Melo, later Marquis of Pombal. The register notes below the letter that one of the same content went to the Grand Pensionary, Steyn.

## Source

- Cipher: Nationaal Archief, The Hague, 1.01.02 (States General), [inv. 8781](https://www.nationaalarchief.nl/onderzoeken/archief/1.01.02/invnr/8781) (annexes to Calmette's report on his mission to Portugal, part 1), scan 147 right, 25 lines.
- Clear text: the same register, scans 146 right, 147 left and 148 right. Date, number and addressee stand in the margin and heading of scan 146 and under the letter on scan 148.
- Code book: 1.10.29 (Fagel family), [inv. 1251](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/1251), 33 scans, "Cijffer voor den Heer Bosc de la Calmette ... Maert 1752".
- All scans are open on nationaalarchief.nl. No image is included.

## How the cipher works

A code book in alphabetical order. The same numbers run again and again, and the mark over the number says which run is meant.

| mark | written here | words | scans of inv. 1251 |
|---|---|---|---|
| bar | `368-` | A to E | 3 to 6 |
| none, 241 to 999 | `886` | E to I | 6 to 8 |
| accent | `423'` | I to O | 8 to 11, 19 |
| curve | `425~` | O and P, T to W | 19, 20, 22 to 24 |
| double bar | `651=` | P to T, W to Z | 20 to 22, 24 |
| caret | `551^` | days, numbers, countries and persons, small words | 26 to 30 |
| none, 1 to 240 | `90,13,69` | four tables of letters and syllables | 11 to 15 |

A stroke after the number makes a plural or a past participle (rule on scan 3): `628=_` is *representatien*. A number that is left out of the word list calls a letter table: 353 or 570' the table of scan 13, 146' that of scan 11. Line 10 has 146'. In line 1, where the first table begins, the register has 383 (*fideliteit*), which
makes no sense there; 353 is meant.

    cipher:     708  713  132-     146'     93   781~       665_            989  566-           42,22  555
    code book:  ik   heb  alreeds  (table)  de   vrijheit   [haer Ho: Mo:]  in   consideratie   t,e    geven

`665_` is an example of a missing mark: 665' with the stroke is *genomen*, and the clear text has *genomen*.

## Count

`python count.py --check`

| | words |
|---|---:|
| cipher words | 211 |
| given by the code book for the number as written | **169 (80.1%)** |
| the same, without nine words that have a doubtful sign | 160 (75.8%) |
| holes: mark missing (17 numbers) | 21 |
| holes: another mark (8 numbers) | 15 |
| holes: stroke missing (1 number) | 1 |
| holes: one figure wrong (4 numbers; the fifth, 383, carries no word) | 5 |

With the 31 numbers of `slips.tsv` put right from the code book and the clear text every word comes out, and the text runs through as sentences. We do not count those words, although the clear text supports nearly all of them. Four of the eight changed marks may be no slips at all: the register draws the curve and the caret alike.

## Cipher and clear text compared

`python compare.py --check`. The clear text of the paragraph has 219 words. 133 of them stand in the same order in the cipher as written, 159 with the slips put right; 500 shuffled word lists give 62 on average and 73 at most. The rest are differences of wording, all in `comparison.txt`:
*komt het mij voor* for *ben Ik gepersuadeert*, *de Hr Carvalho* for *d' Hr. Sécrétaris van Staet*, *'s Konings Envoyé in 's Hage* for *de Portugiesche Ministre in den Haag*, *verders* for *weder*, and turns that the code book has only in its own form. So the clear text is not a decipherment of these numbers; it is the wording from which, or beside which, the cipher was made.

## Who read it before

- Calmette's own office, in 1753: the clear text in the register.
- No later reading was found. This repository, its pull requests and issues, and the Zenodo and DataCite records were searched on 2 January 2027. DECODE lists the code book (record 2836, in `research/nationaal_archief/decode_dutch.json`), not this letter.

## What was checked

- Three copies of the numbers were made from the image, two of them without the code book or the clear text. The first two agree in 279 of 281 signs; the third agrees with the settled text in all.
- The clear text was copied twice, the second time by a reader who had only the images.
- Every value in `key.tsv` was read on the code book scan named there.
- The code book was opened after the clear text had been seen; this is not a solution from the cipher alone.

## Transcription doubts

- `383` (line 1) - read: 383; checked: image, decode, transcription. The middle figure has a heavy foot like the 5 of this hand; 353 may be what was first written.
- `708` (line 3) - read: 708, ik; checked: image, decode, transcription. A faint point over it could be an accent (*nog*, no sense).
- `53` (line 4) - read: 53, e of *genie*; checked: image, decode, transcription. A faint stroke before it could make 153 (*uit*, no sense).
- `916-` (line 7), `368-` (line 9), `566-` (line 10) - read: bar; checked: image, decode, transcription. The bars are slightly bent; with a curve the values make no sense.
- `916-` (line 22) - read: bar, een; checked: image, decode, transcription. One copyist took the mark for a curve (*wel*), another allowed 956; neither gives sense.
- `169~` (line 17), `256=` (line 19) - read: 169~ *ordonneeren*, 256= *zoude zijn*; checked: image, decode, transcription. One copyist saw a second small mark there; the other two did not.
- `998~` (line 15) - read: 998; checked: image, decode, transcription. The last figure could be 4; the word is a hole either way.

## Remaining gaps

- 30 numbers (42 words) with a wrong or missing mark or figure, listed in `slips.tsv` - blocker: needs-physical-access. The image shows the marks as they are. We take the fault to be in this register copy, but it may have stood in the letter as sent; that letter to Fagel, or its twin to Steyn, would show it. It is not in Fagel's folder of letters from Calmette of 1753 (1.10.29 inv. 4203, all 15 scans seen), and we have not located it elsewhere.

## Escalation

- [x] siblings: 1.10.29 inv. 4203 seen; it has a signed letter of 6 March 1753 to the Grand Pensionary, partly in numbers of the same kind (scans 6 and 7), with its decipherment. It is not worked here.
- [x] clear-pages: scans 146 to 148.
- [x] known-keys: the writer's code book of March 1752.
- [x] print: no edition of Calmette's letters was found.
- [n/a] key-rebuild: the code book survives.
- [x] retry: all slips and doubtful signs looked at again on the enlarged image.

## Credits

- Andrew Beling (ajbeling), with AI agents: letter found, matched with the code book, transcribed and compared, December 2026 and January 2027.
