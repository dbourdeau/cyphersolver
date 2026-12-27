# Juan de Zúñiga to Don John of Austria, Rome, 9 March 1573 (BNE Mss/783, f. 324)

Status: read. 199 of 209 words (95.2%).
Key state: recovered; eight values, used once each, rest on the sense and the order of the key.

Catalogue 11982, one letter of eight. Madrid, Biblioteca Nacional de España, Mss/783, f. 324r ([scan](https://bnedigital.bne.es/bd/es/card?id=96dbbaf0-f5b9-43f1-aaf8-6f1d35c6fdc2), image 276): 20 lines of cipher; the heading, the first words and the farewell are in clear.

[Signs](transcription.txt) · [key](key.tsv) · [script](decode.py) · [key output](decryption.txt) · [Spanish](reading.md) · [English](translation.md)

## What it says

Don John wants to know if the promises of Fray Juan Vareli can be believed. Zúñiga has watched him: he knows how to say what he wants, and he tricked some Turks into paying the ransom they had offered, so he could use the same art on others. One Francisco Acida, who calls himself Don John's agent, has given Zúñiga some suspicions. Until he sees more, he will believe that Fray Juan is acting as he should.

Fray Juan is very probably Giovanni Barelli, knight of St John and spy in the Levant (contributor's identification, from the *Dizionario Biografico degli Italiani*).

## Key

- A number gives the consonant, in alphabetical order (12 l, 13 m, 14 n ...), and a mark gives the vowel. Letters with a mark are groups with r or l.
- Words have other numbers or pairs of letters, also in alphabetical order (43 *mas*, 53 *mucho*, 65 *negocio*, 72 *occasion*).
- The same key serves Padilla's letter (f. 560) and Guzmán de Silva's three of 1573 (ff. 497, 504, 566).

## How it was found

Sancho de Padilla's letter of 7 November 1573 (ff. 560r-561r, [signs](letter_padilla_transcription.txt)) has its text of the time on f. 562 ([text](letter_padilla_period_text.txt)). Carlos Ortega (coforfe), with Claude Code, built the table from the two, with the last part set aside: the frozen table gave 0.80 similarity there, the best of 200 shuffled tables 0.33 (his record). It gave a value to 377 of the 460 signs of Zúñiga's letter. The [margins](guzman_margin_passages.txt) of Guzmán de Silva's letters, with their decipherment of the time, then confirmed ten more signs.

## The same key in 1572 (f. 259)

Added 27 December 2026 (Carlos Ortega, issue #4196). Guzmán de Silva to Don John, Venice, 12 September 1572 ([signs](guzman_1572_f259_signs.txt)), has a decipherment of the time between the lines ([text](guzman_1572_f259_period_text.txt)), so it is not counted as a reading here. With a threshold saved first (0.70), the contributor's frozen table gave 0.70 of its letters, the later table 0.886, the best of 200 shuffled tables 0.116. The copyist knew the key and saw the old text.

- Only the last two lines, f. 259v.6-7, have no decipherment. The contributor's later table gives *es menester llevar todas este[xs] porque son naturales en las republicas*. The sign *xs* stands once and is open. *90* porque and *109* republica come from that table, made with the margins; they are not in `key.tsv`, which holds the signs of f. 324 and of Padilla's letter.
- In this letter *vu* is *Corfu* by the text of the time; in f. 566v (1573) it was taken as *dinero*. Carlos Ortega then compared the three places on the images (27 December 2026, second comment): a clear *vu* on f. 259r.6, small and raised; a clear *vu* on f. 324r.14, of normal size, in another hand; on f. 566v.3 the sign is struck out and retouched, and may be a *zu* (*embaxador*) changed into *vu*. No small mark separates two signs. So *Corfu* is held by a text of the time and *dinero* rests on the sense and the order of the key: it is now counted as a hole.
- Proposals, not in `key.tsv`: *vo* diligencia, *106* razon, *14:* nu, *4:* de.

## What was checked

- The review applied the key to all 20 lines: 460 signs, 101 different, the same output as the contributor's, with his later corrections (*Zo*, *Ta*).
- It tried his frozen table on the whole of Padilla's letter: 0.92 similarity to the text of the time, best of 100 shuffled tables 0.24.
- Holes, ten words: *effecto, christianos, Levante, amigo, hasta, quanto, dinero* (word signs from the sense), *cumplir* (one syllable from the sense), *ynfor(mar)* and *{e}sta* (not as the signs give them). The contributor counts seven.
- The signs were not compared with the scan. No person has checked the signs or the reading.

## Prior work

No reading found by the contributor. Rosell (1853) printed other letters by Zúñiga from this volume. *Colección de documentos inéditos* 97 and 102 and Floristán's articles on Barelli (1994, 1998) were not checked.

## Transcription doubts

- *effecto* (f. 324r.8) - read: Zo, first Po; checked: image, decode (by the contributor)
- *christianos* (f. 324r.14) - read: Ta, first Ia; checked: image, decode (by the contributor)
- *heziessen* (f. 324r.9) - read: 9+; checked: image, decode (by the contributor)
- *negocio* (f. 324r.14) - read: 65; checked: image, decode (by the contributor); given by the margin of f. 566v

## Remaining gaps

- *effecto, christianos, Levante, amigo, hasta, quanto, dinero*, and *pli* in *cumplir* - blocker: open-codes (each sign stands once in this letter)
- *ynfor(mar)*, *{e}sta* - blocker: illegible (slips of the writer)

## Escalation

- [x] siblings: Padilla's letter and three letters by Guzmán de Silva, with their texts of the time
- [x] clear-pages: f. 562 and the margins of ff. 497, 504, 566 used
- [x] known-keys: not the key of f. 597 or f. 612
- [x] print: Rosell seen by the contributor; others not checked
- [x] key-rebuild: every sign has a value
- [x] retry: six word signs tried again after the margins were read

## Provenance and licence

Transcriptions, key, reading and translation: Carlos Ortega (coforfe) with Claude Code, issue #4196, CC BY 4.0 (https://github.com/coforfe/carta-roma-1573).
