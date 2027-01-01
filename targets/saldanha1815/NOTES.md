# António de Saldanha da Gama, Congress of Vienna, to António de Araújo de Azevedo, 16 January and 20 May 1815: the slave trade, the English money and Guiana

Status: read in part, with the decipherments of the time. January: 58 of 58 cipher words (100%). May: 63 of 67 (94.0%): the whole message is read, and four numbers after the date are not. Both letters: 121 of 125 (96.8%). Four of the words read are numbers in clear; without them it is 117 of 121 (96.7%), and May 61 of 65 (93.8%).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**This is not an independent solution.** Both letters were deciphered when they came, and the decipherments are filed with them. New here are the transcription of the numbers, values for 119 numbers of the code, a few words the decipherers left out, and the translation.

**The letters.** António de Saldanha da Gama was one of the three Portuguese plenipotentiaries at the Congress of Vienna. He wrote to António de Araújo de Azevedo, later Conde da Barca, a minister in Rio de Janeiro. Arquivo Distrital de Braga (University of Minho), papers of the Araújo de Azevedo family:

- PT/UM-ADB/FAM/FAA-AAA/002060, item 1410588: <http://pesquisa.adb.uminho.pt/descriptions/1410588>. 16 January 1815, 132 numbers. The decipherment is written beside the numbers, according to the catalogue by Francisco José Maria de Brito.
- PT/UM-ADB/FAM/FAA-AAA/002064, item 1410592: <http://pesquisa.adb.uminho.pt/descriptions/1410592>. 20 May 1815, 136 numbers. The decipherment is on a sheet of its own (image 4), in a hand we do not know.

Both are marked "2.ª" at the foot. They are probably second copies, sent by another ship, so a first copy of each may exist elsewhere.

## What the letters say

**January.** From Castlereagh Portugal gets £300,000 for all the prizes made until last May; the remission of the debt as indemnity for Guiana; and the end of the treaty of alliance of 1810, in exchange for the immediate abolition of the slave trade north of the line. The convention is not yet signed. They hope to get the Oyapock as the boundary.

**May.** Portugal keeps Guiana for now and will hand it over later by a convention with France. In the general treaty the slave trade south of the line stays without a term, and the threat about the ports is left out. Spain has not yet joined the treaty of alliance. Cayenne should be reinforced and Victor Hugues removed.

## How the cipher works

A code: each number stands for a syllable, a short word, a single letter or a stop. The numbers run from 1 to 1205 and are not in alphabetical order. Common syllables have more than one (*ção* is 1030 and 1125, *ao* 94 and 238, *mi* 133 and 302). 1 is a full stop, 30 a semicolon, 10 a comma. 1205 says that the next number is meant as a number.

The first line of January, worked:

    1098  721  933  1027  411  37  24  33 | 1163  136
    de    Cas  tle  re    a    gh  o   b  | te    mos      "de Castlereagh obtemos"

268 groups, 127 different; 76 of them occur once. Four of the 127 are numbers in clear (300000, 1810, 20, 1815), four are not read and 119 have a place in the key. No number needs two values. Where a number occurs once, its share of the word was taken from its neighbours, whose values are fixed elsewhere; `key.tsv` marks each value *repeat*, *single* or *run*. The code book was not found.

## What was happening

The convention was signed on 21 January 1815, five days after the first letter, and the treaty on 22 January. They carry the terms of the cipher: £300,000 for ships detained before 1 June 1814; the slave trade forbidden to the Portuguese north of the Equator; the alliance treaty of 19 February 1810 void; the rest of the £600,000 loan of 1809 remitted
([London Gazette no. 17108](https://www.thegazette.co.uk/London/issue/17108/page/257), pp. 257-258; signed by Castlereagh, Palmella, Saldanha da Gama and Lobo da Silveira). The Final Act of June 1815 (article 107) gave Guiana back to France as far as the Oyapock.

Saldanha explained the January terms himself in a long letter in clear a few days later (FAA-AAA/002061, <http://pesquisa.adb.uminho.pt/descriptions/1410589>, dated 26 January in the catalogue; read in part on the images). Giving up Guiana "era inevitavel depois do Tratado de Paris", and the £600,000 of the debt was the compensation, which is what "a remissão da divida por indemnisação da Guyana" means in the cipher.
The same letter reports that Talleyrand proposed making Brazil a kingdom, under the title "Reyno Unido de Portugal e Brasil", and that Castlereagh found the idea "bôa e justa". The United Kingdom was proclaimed in December 1815.

The January note was sent off with a letter in clear of 17 January (FAA-AAA/002059, <http://pesquisa.adb.uminho.pt/descriptions/1410587>), which calls it "essa noticia cifrada".

Victor Hugues had been the French governor of Cayenne until the Portuguese took it in 1809. The letter does not say why he should be removed; Napoleon's return in March 1815 is the likely reason, and that is our guess.

## How the key was made and tested

1. Two AI agents transcribed the numbers, the second without sight of the first copy: 98.1% the same. The differences were settled on the image.
2. The words of the decipherments were divided over the numbers so that every number keeps one value in both letters.
3. **Held-out test** (`heldout.py`). The values of the January letter alone were laid along the decipherment of May: 66 of the 68 May numbers that have a January value fit in place (97.1%). With the values shuffled, 17.7% fit on average and 30.9% at best. Pass mark, written before the first version of the test: at least 90% fit, shuffled mean below 25%.
   The first version used our own division of the May words (75 of 75, shuffled mean 1.6%); it was replaced because that division had been made with both letters on the table. 24 of the 67 May words can be read in full with the January values alone.
4. The count of 121 words says that the key is complete and consistent; it is not separate proof. 45 of the words contain a number that occurs only once, whose value comes from that one place.

## Where the key corrects or completes the decipherers

| letter | code | decipherer |
|---|---|---|
| January | a abolição *do tratado* da alliança *de 1810* | a abolição da alliança |
| January | esperamos obter *o limite do* Oyapock | esperamos obter o Oyapock |
| January | *por* indemnisação da Guyana; trafico *de* negros | pela; dos |
| May | a ameaça da *clausura* dos portos | a ameaça da *clausula* dos Portos |

The last is not certain. The word is 817 73 622 289, and 289 is *ra* in three other places (*Esperamos*, *será*, *para*), so the word ends in *-ra*: *clausura*, the closing of the ports. That gives better sense than "the threat of the clause of the ports". How *su* falls on 73 and 622 is not known (it is a *run* in the key).

## The numbers not read

1317, 1415, 1433 and 2394 stand at the end of the May letter, after the date. They are higher than every other number in the two letters (the highest is 1205), and the decipherer, who drew a line over every group up to the date, left them bare and put nothing for them on the sheet. They may be filler, or a mark of the code used; both are guesses. They count as holes, which puts the May letter just under the 95% bar.

## Transcription doubts

- none: no doubt touches a word. All numbers of both letters are clear on the images.

## Who read it before

The decipherers of 1815. For January the catalogue names Brito, the writer of [`brito1807`](../brito1807/). The catalogue also describes the contents of both notes. No print or modern reading was found in a search of the web. Not seen: the Portuguese literature on the Congress of Vienna that uses the Barca papers. Nothing on the letters was in this repository on 25 December 2026.

## Other letters in this code

None found. Saldanha's other letters of September 1814 to February 1817 in the collection (002056 to 002059, 002061 to 002063, 002065 to 002076) were looked at on the images: all in clear, the later ones torn.

Two entries in this repository's `CATALOGUE.md` may be in it and have not been tried, because no images are online: the Marquês de Aguiar to Saldanha in St Petersburg, 27 October 1816, wholly in cipher (Torre do Tombo, PT/TT/ASG/B/002/000010), and Palmela to Saldanha, July 1824, partly in cipher (PT/TT/ASG/C/010/000013).
If the first is in this code, the values here would give a good part of its syllables.

## Checks

An AI agent that had not worked on the letters was given the transcription and the key, wrote its own decoder and counted before it saw ours: 121 of 125, the same. It compared all 268 numbers with the images and found no difference, and checked the decipherments, the table above and the translation. No person has checked the signs yet.

## Remaining gaps

- **1317, 1415, 1433, 2394** at the end of the May letter. Only the code book, or another letter in this code with numbers above 1205, would settle them. Neither was found - blocker: no-key-material
- **The division of *su* between 73 and 622**, and with it the certainty of *clausura* - blocker: no-key-material: only the code book would show it

## Escalation

- [x] siblings: Saldanha's other letters of 1814-1817 in the collection looked at by the contributor: all in clear.
- [x] clear-pages: the decipherments of 1815 and the letters in clear of 17 and 26 January 1815.
- [x] known-keys: the keys of `brito1807` and `ega1805` are letter ciphers and do not apply; no other key of this code is known.
- [x] print: a web search by the contributor, nothing found; the Portuguese literature on the Congress not seen.
- [x] key-rebuild: 119 values, from both letters.
- [x] retry: the four numbers after the date occur once each and have no context to test a value.

## Files

`transcription.txt`; `key.tsv`; `words.tsv`; `decode.py` (writes `decryption.txt` and counts); `reading.md`; `translation.md`; `contemporary.txt` (the decipherments of 1815); `heldout.py`; `replay.py` (for `docs/_replay.py`). No images are included; they are open on the archive's site.
