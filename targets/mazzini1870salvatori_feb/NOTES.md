# Giuseppe Mazzini to Aristide Salvatori, 25 February 1870 (catalogue 11036)

Status: read in part. 19 of 25 cipher groups (76%); 109 of 111 numbers give the letter of the reading. The six open groups cannot be closed from this letter.
Key state: recovered; the key text is a printed page and was compared with its image.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Mazzini, *Scritti editi ed inediti*, Edizione Nazionale, vol. LXXXIX, letter VMMMMXCVIII, pp. 21-22 ([p. 21](https://archive.org/download/scrittieditiedin89mazz/page/n34_w1600.jpg), [p. 22](https://archive.org/download/scrittieditiedin89mazz/page/n35_w1600.jpg)). The edition gives no decipherment and places the autograph in the Ginori-Conti collection in Florence.

[Cipher](transcription.txt) · [key text](KEY_TEXT.md) · [key](key.tsv) · [script](decode.py) · [key output](decryption.txt) · [Italian](reading.md) · [English](translation.md)

## What it says

Salvatori has proposed a rising. Mazzini asks four things: is the proposal serious and made by common accord; is local success certain; how much time does it need; can it wait, without risk, until the second half of March. If the answers are good he will accept and propose it to Parma and Reggio. The reply is to come in cipher to Giacomo Damele, poste restante, Genoa.

Republicans attacked barracks at Pavia and Piacenza on 24 March 1870 (the edition, p. 105, note 1, as reported by the contributor). A link with this letter is a guess: the parts that are read name neither town.

## Key

A Roman numeral names a line, the Arabic numbers name letters in it, and a line holds until the next numeral. The key text is not a poem, as in Mazzini's other letters of 1870, but nine printed lines of prose: Mauro Macchi, *Almanacco istorico d'Italia*, 1870, p. 5, "Un deputato, che fa parte della maggioranza conservatrice ...".

This key is not the one of the letter of 14 March 1870 to the same man (`targets/mazzini1870salvatori`, Foscolo).

## How it was found

Davide Caniatti (AndreottiVIII), with Claude, issue #4165:

1. 123,459 Italian verses were tried as the key without success; the same search found two known Mazzini keys.
2. Words were worked out from the clear sentences, with one letter for each line and position. This gave 55 positions, 17 of the 21 spelled groups, and a key text that began "Un deputato" and had "maggioranza conservatrice".
3. The page was then found through a full-text search for "L'Agitatore", which the letter names. It agrees with 52 of the 55 positions.

The page changed four groups: *locale* (not read before), *moto* (a guess before), *segue* (one letter open before), and *ferma* for *fermo*.

## What was checked

The review of 26 December 2026 (an AI agent):

- compared the nine key lines with the image of p. 5, and all 111 numbers with the images of pp. 21-22: no difference;
- applied the key: 109 of 111 numbers give the letter of the reading;
- shuffled the letters inside each key line 5,000 times: at best 14 of the 55 positions agree, against 52.

No person has checked the numbers or the reading. The autograph was not seen.

## Two slips in the numbers

- *marzo* (g14): the print has I.19 (t); *o* is at 10. One figure is different.
- *Damele* (g16): the print has VII.31 (s); *l* is at 33. One figure is different.

Both are in the print; whether Mazzini, the copy or the printer made them is not known. They are marked {+x+} and the two words count as read under the rule for one-digit slips (README, Conventions).

## Transcription doubts

- none: clean printed type, read twice by the contributor's AI system and once by the review

## Remaining gaps

- the numbers 37, 38, 8 and 15 - blocker: no-key-material (a second code, for persons and places; no list is known)
- *segue[...]* (g01) and *seg[...]* (g09) - blocker: no-key-material (cut short by Mazzini with "etc."; every number gives its letter, but the word cannot be named)

## Escalation

- [x] siblings: the letter of 14 March 1870 to Salvatori has another key and none of the four code numbers explained
- [x] clear-pages: the address in clear in the letter of 13 February 1870, p. 15 of the volume, agrees with groups 15-21 (contributor)
- [x] known-keys: the poems used in the other letters of 1870 do not fit
- [x] print: the edition gives no decipherment; the literature on Salvatori and the risings of March 1870 was not searched in full
- [x] key-rebuild: complete, the key is a printed page
- [x] retry: all groups decoded again with the page

## Provenance and licence

Transcription, key, reading and translation: Davide Caniatti, with Claude, issue #4165, texts CC BY 4.0, scripts MIT. `decode.py` was written by the review.
