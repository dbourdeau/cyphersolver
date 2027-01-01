# tassis1568: Johan Baptista de Tassis to the Duke of Alba, Bensberg, 25 June 1568: the letter that William of Orange intercepted

Status: **read**
Key state: recovered
Method: key recovered from ciphertext-only.

Not in the catalogue. A copy of the letter, enclosed by William of Orange in his letter of 28 June 1568 to Landgrave Wilhelm of Hesse. Mostly in clear; nine rows of signs and one group further down. Record: [WVO 1217](https://resources.huygens.knaw.nl/wvo/app/brief?nr=1217); [scans](https://resources.huygens.knaw.nl/media/wvo/images/01000-01999/01217.pdf).

- Bensberg, 25 June 1568, Hessisches Staatsarchiv Marburg, Best. 3 II, Nassau-Niederlande, Korr. 1568, ff. 182r-183r (WVO 1217): 27 of 29 cipher words, read (rule for short texts)

27 of 29 cipher words (93.1%), 109 signs. *que*, *et* and *Prince* are one sign each, with values from the sense; each stands in two places and fits both. Without these six words it is 21 of 29 (72.4%).

## The key

`key.tsv`. Kind *word* = one sign for a whole word, from the sense.

## How it was found

By a program, from the signs alone, after a first program had found nothing. The five signs of *dict Prince* were in no run.

## Next step

Alba's correspondence with Tassis of May to September 1568 is in Brussels, Archives générales du Royaume, Audience, no. 246 (not seen). It may have the letter with a decipherment, and the number 49.

## Checked in the review (31 December 2026)

All 109 signs were put through the key: the contributor's text comes out, and the group held back gives "dict Prince". The article of Monique Weis on Alba and the Duke of Cleves in 1568 (Bulletin de la Commission royale d'histoire, 2005) was searched: it names Tassis but not this letter. `python decode.py` applies `key.tsv` to `transcription.txt`; `docs/_replay.py` compares the result with the reading.

Not checked: the scan and the database record (the server could not be reached), Groen, vol. 3, no. CCCIX, Gachard 1850 and Brussels, Audience 246. Not checked in any item of this author: the time stamps and seals, the solver runs, and whether the second copies were blind. No person has checked the signs or the reading.

## Transcription doubts

- 49 or 40 - read: 49; checked: image (contributor), decode; evidence: open either way
- Jemmeny (clear part) - read: as given; checked: image (contributor), decode; evidence: a doubtful name

## Remaining gaps

- 49 - blocker: no-key-material; a place or a person; Brussels, Audience 246, was not seen
- the b of *Dilenburch* - blocker: illegible; a wiped spot in the copy

## Escalation

- [x] siblings: no other letter in this cipher known
- [x] clear-pages: the rest of the letter
- [x] known-keys: none held here
- [x] print: Groen, Gachard (contributor), Weis 2005
- [x] key-rebuild: done
- [x] retry: every sign was put through the key again in the review

## Credit

Jacob Houtrouw (writing as Jake Tschakka), with an AI agent: transcription, key, reading and translation. Issue [#5741](https://github.com/dbourdeau/cyphersolver/issues/5741), CC BY 4.0.
