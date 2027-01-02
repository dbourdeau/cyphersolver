# Michael from Genoa to the Duke of Milan, 29 August, no year: the fortresses of Torriglia and Montoggio (ASMi, cart. 1597 no. 119; DECODE R5419)

Status: read (1 Jan 2027). 204 of 223 cipher words (91.5%) in 1 letter are exactly what the key gives; 968 cipher signs. Key state: recovered: every letter; seven name codes are open.

Key by prabal-rje from the ciphertext alone ([pull request #825](https://github.com/dbourdeau/cyphersolver/pull/825)). New copy, corrections, word division, reading and translation by Mikael Hammarlind: [issue #5891](https://github.com/dbourdeau/cyphersolver/issues/5891).

## The letter

Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1597 no. 119, pencil 107; [DECODE R5419](https://de-crypt.org/decrypt-web/RecordsView/5419) (images with a login). One leaf: 22 lines of cipher with the signature on the front, a fragment of the address on the back. It was one of three records under catalogue no. 2402 (R5416, R5419, R5456). It now has its own folder, because its key is its own. The other two, R5416 and R5456, share the key of `targets/sarzana1477` and moved there on 2 January 2027.

| Text | Date | Cipher words | As the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|
| ASMi, cart. 1597 no. 119 (`r5419`) | 29 August, no year; 1478 suggested | 223 | 204 | 19 | read | A |

The grade is that of the review (an AI agent, not a person).

## How the cipher works

One sign for each letter. The names of the signs describe the shape: `a.` has a dot above, `a:` dots above and below, `-bar` a stroke above, `rho~` a tilde above. Some double letters have a sign of their own, and so have *et* and *che*. Persons are a capital letter with a small raised letter.

## What is new

prabal-rje had decoded the page before. New in this folder are the copy from the image, signs told apart that had been merged, signs for double letters, and the reading in sentences with place, day and signature.

## The count

224 words, one of them in clear (29): 223 cipher words. Nineteen are holes: 15 places with a name code, and *ellendo*, *melli*, *domenida*, *andhora*, where the sign gives a letter that the word does not want. Six more words rest on a sign that occurs once (*che* twice, *occora*, *lettere*, *sonno*, *affare*). Without them it is 198 of 223 (88.8%), the same state. The contributor counts 205 of 224, with the clear 29.

## The year

The letter gives none. Torriglia and Montoggio were castles of the Fieschi. The contributor suggests 1478: by the *Dizionario Biografico degli Italiani* (Fieschi, Gian Luigi) the army of Milan was beaten in August of that year and Montoggio retaken. 1477 is not excluded. Not checked.

## Transcription doubts

- a. and a: (s and t) - read: by the dots; checked: image (contributor), decode, transcription; the blind copy sees two dots on 18 signs taken as s, among them in *parse* (R04, R09), which would then be *parte*.
- 3rd-hand signs that occur once (n-bar cc, n^o tt, n: nn, n+ ff, a:1 and a.o1 che) - read: from the word; checked: image (contributor), decode, transcription.
- struck3 in R18 - read: struck out by the writer; checked: image (contributor), decode; left out of the count.

## Verification

- The key applied by script to every sign: the output is the reading of the contributor, word for word.
- Not checked: the image; the key sheets of cart. 1597 (115, seen on 6 November 2026, before these signs had been told apart) against this row of signs; the year.
- `python decode.py --check`: 204 of 223 words, no unmarked difference. `docs/_replay.py r5419 --check` reproduces.

## Remaining gaps

- seven name codes, 15 places - blocker: no-key-material; D^e, D^a, O, O^e, O^a, O^o, I^a: persons; no key sheet with them is known
- four words: ellendo, melli, domenida, andhora - blocker: illegible; slips of the writer, or signs that look alike; nothing outside the letter can settle them

## Escalation

- [x] siblings: R5416 and R5456, the other two records of catalogue 2402, are in another key, that of `targets/sarzana1477`.
- [x] clear-pages: only the heading, the number 29 and a fragment of the address are in clear.
- [x] known-keys: the contributor compared R5303, R5343-R5346 and R5386: no match. The other key sheets of the box have not been compared again.
- [x] print: the contributor found no reading on the web.
- [x] key-rebuild: every letter sign has a value.
- [x] retry: the four slips were looked at again on the image (contributor).
