# Charles I to Jerónimo de Vich, ambassador in Rome, Lleida, 30 January 1519 (AHN Estado 8715 N.74)

Status: already solved, no write-up. A clear text of the time stands in the same record (images 5 to 7), so the text is not new. New here are the key, a test on a held-out page, and the places where the cipher says more than that clear text.
Found and worked out by Carlos Ortega (coforfe), with Claude (issue #6113, 2 January 2027). Texts CC BY 4.0, programs MIT: https://github.com/coforfe/carta-vich-1519. Method: key recovered based on adjacent plaintext.

[Signs](transcription.txt) · [key](key.tsv) · [key output](decryption.txt) · [clear text of the time](period_text.txt) · [Spanish](reading.md) · [English](translation.md) · [held-out test](heldout_test.txt)

Where: Archivo Histórico Nacional, Estado, 8715, N.74, PARES 12751419, eight images: letter (1 to 3), address (4), clear text (5 to 7), blank (8). Our folders vich1511 and vich1515 name it as "another system".

## What it says

Charles has heard from Germany that the Emperor Maximilian is very ill. If news of the Emperor's death comes, Vich is to ask the Pope at once to write to the legate and the nuncio in Germany, so that they help Charles's election with the electors. Carbonel must be sent off. An ambassador, Don Luis, will send a courier to Germany, where all that was agreed with the electors has been done. If the Emperor recovers, Vich is to press for the coronation. Maximilian had died on 12 January; the letter does not know it.

## The cipher

Most of the letter is in clear, with 19 passages in cipher: 832 cipher signs. Signs stand for letters, with several signs for the common ones (a, e, i, o, s, d, r). A stroke over a sign adds n. Groups of three letters stand for words: *mox* que, *sin* de, *sex* el, *xaz* Alemaña, *sic* emperador, *mod* papa. Some groups also serve as syllables. The first letter of a group follows the alphabet of the words.

`key.tsv` has 106 signs and groups; 93 have a value that the clear text of the time supports. 30 of the 832 cipher signs have no value.

The groups have the same design as those of `cardona1517`, but the contributor found no shared value: another key.

## Counts

- Images 1 and 2 (the key comes from them): 639 cipher signs, 18 without a value.
- Image 3, held out: 193 signs, 12 without a value; 223 of the 229 letters that come out are the same as in the clear text (97.4%). The key was fixed before image 3 and image 7 were copied. Of 1,000 shuffles the best gives 123. We counted this again with our own script and got the same figure.
- Words: 265 of 302 cipher words or open places are whole (87.7%). A word with one supplied letter or one sign without a value is a hole, and each sign without a value that stands alone is counted as an open place. `replay.py` counts them.
- `python docs/_replay.py vich1519 --check`: every difference between key and reading is marked.
- `docs/_validate.py`, model es-golden-age-nospace (2 January 2027): reading -1.969 per letter; best of 200 random keys -3.226; keys fitted to shuffled text -2.389 at best. Verdict: pass.

## Where the cipher and the clear text differ

| Line | The cipher | Clear text of the time |
|---|---|---|
| 1.06-1.09 | so[n] llega, a dispensation, the investiture, "lo del capelo de Lie·a", "i·dulto de Toledo"; all granted | all granted |
| 1.23 | Carbonel "con los despachos sobredichos" | Carbonel |
| 2.08 | de parte del su santidad | de parte de su santidad |
| 2.13 | as we see that from the king we shall have | as we believe that the King of England will give |
| 2.21 | con lo principes | con los principes |
| 3.07 | la nueva que tiene de Alemaña | la nueva que tenemos de alemaña |

So images 5 to 7 are not a copy of the cipher letter by letter. They may be the clear draft of the letter, or a shortened decipherment. This is not settled. "Lie·a" is taken as Liège, and the hat as the cardinal's hat for Érard de la Marck, bishop of Liège: both are inferences.

## Transcription doubts

- R#? (1.14 and 2.16) - read: R#, g; checked: image (by the contributor), decode: left without a value
- x#? (3.04) - read: x#, u; checked: image (by the contributor), decode: *atraye* or *atrahe* is asked for, so the word is a hole
- hoc? sp.? (1.22) - read: as written, no value; checked: image (by the contributor), decode
- sic? (2.22) - read: sic, emperador; checked: image (by the contributor), decode: does not fit there, left without a value
- D~ and x (1.14) - read: a number; checked: image (by the contributor), decode: the clear text has xiij

One copy was made, by an AI model in the PARES viewer, and no person has checked it. Our review did not open the images.

## Remaining gaps

- 30 cipher signs without a value (*P#*, *EQ*, *pal*, *seo*, *hor*, *nox*, *xi*, *po* and others) - blocker: open-codes; most occur once, in places that the clear text drops or words differently.
- 10 words with a letter that the writer left out or that is not clear - blocker: illegible; the scan can settle whether the sign is there.

## Escalation

- siblings: no other letter in this key is known; vich1511 and vich1515 have other keys.
- clear pages: images 5 to 7 are used in full.
- known keys: cardona1517 compared by the contributor, another key.
- print: a short web search by the contributor; the letters of Vich edited by the Barón de Terrateig (1963) are said to end in 1516 (not opened by us).
- DECODE: not searched.
