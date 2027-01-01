# orangehesse1568: A page in the cipher of William of Orange and Landgrave Wilhelm of Hesse, 1560s, without writer or addressee

Status: **read**
Key state: recovered
Method: read after matching with key from external sources.

Not in the catalogue. Writer, addressee and date are not on the page; 1568 in the folder name is a guess from the news. Scans: [143](https://digitalisate-he.arcinsys.de/hhstaw/171/k_569/00143.jpg) (text), [150](https://digitalisate-he.arcinsys.de/hhstaw/171/k_569/00150.jpg) (key). By the contributor, Orange and the Landgrave used this cipher in March 1563 ([WVO 1069](https://resources.huygens.knaw.nl/wvo/app/brief?nr=1069)), September 1564 ([WVO 1109](https://resources.huygens.knaw.nl/wvo/app/brief?nr=1109)) and February 1567 ([WVO 1130](https://resources.huygens.knaw.nl/wvo/app/brief?nr=1130)).

- Undated page, Hessisches Hauptstaatsarchiv Wiesbaden, Abt. 171 Nr. K 569, scan 143 right: 59 of 59 cipher words, read

59 of 59 cipher words (100.0%), 319 signs. No word is supplied.

## The key

`key.tsv`, only the signs of this text. Kind *fold* = the value lies in the fold of the sheet. The sheet also has signs for kings, cardinals and religion, which do not occur here.

## Checked in the review (31 December 2026)

All 372 signs were put through the key: the 15 lines come out as printed, 59 words, none supplied. Scans 143 and 150 were opened: 15 lines of signs with "Datum ut in" in clear; the sheet has the alphabet from c on, the line of nulls and the endorsement naming Landgrave Wilhelm; a and b are hidden in the fold. `python decode.py` applies `key.tsv` to `transcription.txt`; `docs/_replay.py` compares the result with the reading.

Not checked: every sign on the scan, and the deciphered letters WVO 1069 and 1109 (the server could not be reached). Not checked in any item of this author: the time stamps and seals, the solver runs, and whether the second copies were blind. No person has checked the signs or the reading.

## Transcription doubts

- e with a tail (seven times a letter, three times a null) - read: by its first stroke; checked: image (contributor), decode; evidence: if the three were letters only *pfar* and *Pferd* would change

## Remaining gaps

- none

## Escalation

- [x] siblings: WVO 1069, 1109 and 1130 have the same cipher
- [n/a] clear-pages: none
- [x] known-keys: the sheet, scan 150
- [x] print: Groen, vols. 2 and 3, and Kluckhohn searched by the contributor
- [n/a] key-rebuild: the sheet is complete but for the fold
- [x] retry: every sign was put through the key again in the review

## Credit

Jacob Houtrouw (writing as Jake Tschakka), with an AI agent: transcription, the match with the key sheet, four values in the fold, reading and translation. Issue [#5746](https://github.com/dbourdeau/cyphersolver/issues/5746), CC BY 4.0.
