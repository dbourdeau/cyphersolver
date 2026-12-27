# Charles V to the Constable of Castile, 21 April and 8 July 1530 (BNE Mss/991)

Status: read in part, open avenues. 1,230 of 1,315 words (93.5%): April 701 of 752 (93.2%), July 529 of 563 (94.0%). Most holes are one letter lost at a line end.
Key state: recovered.

Catalogue 11983. Madrid, Biblioteca Nacional de España, Mss/991 ([scan](https://bnedigital.bne.es/bd/es/card?id=12f2e5ee-9cc8-4d07-9702-3653c649a3ce)). The April letter, also to Louis de Praet, is on ff. 457r-461r (images 435-439), the July letter on ff. 548r-549v (images 527-529). Clear Spanish and cipher change places, often in one line.

[Signs](transcription.txt) · [key](key.tsv) · [script](decode.py) · [key output](decryption.txt) · [Spanish](reading.md) · [English](translation.md)

## What they say

**21 April.** How the ransom for the sons of Francis I is to be received at Bayonne, kept in chests and taken over the water to Fuenterrabía, and who answers for it. If France asks for more time, the Constable may grant it, so that nobody can say that the Emperor failed. The princes should be moved nearer the border.

**8 July.** The exchange should be made on the sands on the side of Fuenterrabía, and not in the middle of the channel. But the business must not fail over this: the Constable and Praet may decide. The Emperor also thanks him for news of soldiers on the French border.

## Key

- One sign is one letter; the common letters have two or three signs. *ll* and *rr* have a sign of their own.
- Four common nulls, mostly at the start or end of a passage, and two rare ones.
- In July two signs stand for a whole name: the King of France and the Empress (from the sense).

## How it was found

Carlos Ortega (coforfe), with Claude Code, set the July letter aside and searched the April cipher by computer (simulated annealing, scored on Spanish). The key was frozen and applied to July: 0.61 of the output could be cut into Spanish words, against 0.16 with the signs shuffled (his record; not repeated here). Then three values were corrected (`D` y, `E` z, `mp` ll) and the rare signs added.

## What was checked

- The review applied one key to all 267 lines: 5,628 signs (3,312 and 2,316), the same output as the contributor's.
- The reading was compared with it letter by letter. Apart from the brackets it leaves out a few stray signs, named by the contributor (after *libertad*, in *sospecha de*, in *cosa de tanta*, before *me lo escrevistes*, before *concluido*), and makes the spelling more even (*prorrogar* for *porogar*).
- Words were counted from the reading: 85 of 1,315 are holes (the contributor has 86 of 1,316).
- The signs were not compared with the scan. No person has checked the signs or the reading.

## Prior work

No reading found by the contributor. Not checked: *Corpus documental de Carlos V*; W. Luo's book on the ciphers of Charles V and Isabella of Portugal (1530-1539), which prints 38 keys; the clear letters of the same day in BNE Mss/982.

## Transcription doubts

- *de [date]* (f. 548v.14) - read: GT; checked: image, decode (by the contributor); no value
- *[?desa villa]* (f. 549v.13-14) - read: des, uilla; checked: image, decode (by the contributor); the line end is lost
- the last signs of many lines - read: not read; checked: image, decode; lost in the inner margin, open

## Remaining gaps

- letters at line ends, and slips, about 78 words - blocker: needs-physical-access (a photograph with the volume opened wider)
- *rey de Francia* and *emperatriz* (signs `ben`, `en`) - blocker: no-key-material
- the date in f. 548v.14 and *desa villa* - blocker: illegible

## Open avenues

- W. Luo's 38 keys may have this one; it would settle the two name signs and the date.
- The clear letters of 21 April 1530 in BNE Mss/982, f. 6, have not been compared.

## Escalation

- [x] siblings: the two letters share one key
- [x] clear-pages: the clear parts of the letters used for the sense
- [x] known-keys: not needed for the letters, which all have values; Luo's printed keys not compared (Open avenues)
- [x] print: nothing found; *Corpus documental* not seen
- [x] key-rebuild: all letters have values
- [x] retry: rare signs tried in all their places

## Provenance and licence

Transcription, key, reading and translation: Carlos Ortega (coforfe) with Claude Code, issue #4158, CC BY 4.0 (https://github.com/coforfe/cartas-carlosv-1530).
