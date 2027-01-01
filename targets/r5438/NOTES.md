# News from Girolamo Frescobaldi: talks by way of the Prince of Orange, no date (ASMi, cart. 1597 no. 138; DECODE R5438)

Status: read (1 Jan 2027). 42 of 52 cipher words (80.8%) in 1 sheet are exactly what the key gives; 221 cipher signs. Key state: recovered for 47 letter signs; the meaning of six Latin code words is open.

Contributed by Mikael Hammarlind: [issue #5877](https://github.com/dbourdeau/cyphersolver/issues/5877); packet on Zenodo, record 25852849.

## The sheet

Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1597 no. 138, pencil 129; [DECODE R5438](https://de-crypt.org/decrypt-web/RecordsView/5438) (images with a login). Six lines of cipher under the word "Cifre", with a hole between lines 4 and 5. No date, no writer, no reader.

| Text | Date | Cipher words | As the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|
| ASMi, cart. 1597 no. 138 (`r5438`) | no date; late 15th century | 52 | 42 | 10 | read | A |

The grade is that of the review (an AI agent, not a person).

## How the cipher works

One to five signs for each letter. Some signs are made of two parts, such as `41` *ss*, `42` *tt*, `12` *et*, `20` *che*. In between stand plain Latin words, *quando*, *malum*, *frendit*, *orum*, *dolus*, *qui*. They are code words for something else.

## The code words

Nobody has told us what they mean. From the context *malum* would suit a war and *orum* a peace; *frendit*, *dolus* and *qui* must be persons or states. That is a guess of the contributor and is not counted.

## The count

52 cipher words: 43 that are spelled, of which *quali* is written c-a-u-l-i, eight code words and one damaged word. 42 of 52. The contributor also gives 42 of 43 for the spelled words alone.

## Who and when

Girolamo Frescobaldi was a Florentine banker in Bruges, by the contributor 1444 to 1517. The Prince of Orange would be Jean de Chalon, prince from 1475 to 1502. Both are inferences and are not checked.

## Transcription doubts

- the damaged word in L04 - read: l, lost sign, d; checked: image (contributor), decode, transcription; by the image check one sign is lost, the first reading file says two or three.
- qu in L05 (precauenire) - read: a torn sign and u; checked: image (contributor), decode, transcription; only the tail of the q is left.
- BX in L01 and L04, and q2 in L01 - read: as crossed signs; checked: image (contributor), decode, transcription; the cross stroke may belong to the sign beside them.

## Verification

- The hashes of the contributor's packet agree, and his replay script gives his figures.
- Not checked: the image, the solver runs, the persons and the date.
- `python decode.py --check`: 42 of 52 words, no unmarked difference. `docs/_replay.py r5438 --check` reproduces.

## Remaining gaps

- eight Latin code words (quando, malum, frendit twice, orum twice, dolus, qui) - blocker: no-key-material; their meaning stands only on a key sheet, and none is known
- one damaged word after "gouernatori de" - blocker: illegible; a hole in the paper
- quali - blocker: illegible; the writer has c-a-u-l-i

## Escalation

- [x] siblings: no other letter in this key is known; it is not the key of `r5454` or `r5419`.
- [x] clear-pages: the sheet has no clear text but the code words.
- [x] known-keys: the contributor knows of no key sheet that fits.
- [x] print: no earlier reading found in this repository.
- [x] key-rebuild: every sign has a value.
- [x] retry: the hole and the torn sign were looked at again on the image (contributor).
