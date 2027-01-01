# Philip II to the Count of Fuentes, San Lorenzo, 17 September 1595 (BNE Mss/775 ff. 565r-v and 570r)

Status: read. 162 of 194 cipher words (83.5%).
Key state: recovered; the key of [sessa1593](../NOTES.md), of which the sheet of the time survives (BnF fr. 3995 f. 97). Seven signs have no value here.

Madrid, Biblioteca Nacional de España, Mss/775, papers of the Count of Fuentes
([viewer, images 569, 570 and 574](https://bnedigital.bne.es/bd/es/viewer?id=7724863e-fb85-4429-b04b-6184d1052a87&page=569)). Original letter signed "Yo el Rey", with three passages in cipher. Four leaves of other letters are bound between the second page and the end.
Contributed by Carlos Ortega (coforfe), with Claude, in issue #5975.

[Signs](transcription.txt) · [words](words.tsv) · [key](key.tsv) · [script and count](decode.py) · [key output](decryption.txt) · [Spanish](reading.md) · [English](translation.md)

## What it says

In clear the king congratulates Fuentes and regrets the loss of Ham. In cipher:

- Fuentes must go on with the Swiss, so that the County and the Duchy of Burgundy become neutral. He needs a large army for it. He must also help the affair of Besançon.
- "Umena" will end his constancy badly if he lets "the man of Béarn", Henry IV, carry him off. Fuentes must hold him, and make him see the danger of trusting a man whom he has offended.

"Umena" is the Duke of Mayenne, by the sense. By the contributor's source the treaty of neutrality was signed at Lyon on 22 September 1595, five days later (not checked here).

## The key

The same key is in two folders: `sessa1593` has the office sheet of 1592-1593, and [`binasco1592`](../../binasco1592/NOTES.md) has the table that Brice Dudout rebuilt from letters of the Count of Binasco without the sheet. The syllables are equal; only 98 differs (*xi* on the sheet as copied, *xo* in the table; not used here). Ortega used the table of Binasco. Satoshi Tomokiyo published the syllables.

New values, all in `key.tsv` with their evidence:

- seen in two or more places: `ner` *necessario*, `tur` *oficio*, `xur` *para que*, `Se` *como*. `ner` fits the letter of Miranda of 1593 too: "si fuesse necessario al passar" (`../NOTES.md` lists it as open).
- seen in this letter only, so counted as holes: `nh` *el*, `tu` *conde*, `tul` *esguizaro*, `mum` *hasta aqui*, `tir` *ofendido*, `48` with a bar *si no*.
- The codes stand in alphabetical order when they are sorted by the last letter and then by the first (Dudout's idea): *vor* orden, *vur* otro, *xor* para, *xur* para que, *Zer* parte.

Two open points:

- **The sign 6.** In `procurareis`, `teneis`, `aveis` it is *i*. That is the value on the sheet as copied in `../NOTES.md`, section 5 (i = y/6). In "Umena" it must be *u*, which is the value in Tomokiyo's table (u = a/6). Two different signs may be written "6" in the copy. Only the image can settle it. "Umena" is a hole in the count.
- **`hor`.** The sheet has *dicho*; the contributor reads *mismo*. It is a hole.

## Counting

`decode.py` compares signs, key and words: no difference. A word is a hole when a sign is hidden or doubtful, when the clerk slipped, when its code is known from this letter alone, or when it is not read. The contributor counts 165 words, because he counts "nh = el" (three places). With the values of the sheet and of Dudout alone it is 155 of 194 (79.9%).

## What was checked

- The key output gives the reading in every word (`docs/_replay.py`).
- The contributor's checker was run in the review: 194 words, 322 signs, no mismatch.
- The signs were not compared with the scans: the library's site refused the request of the review. No person has checked signs or reading.
- "el muy notorio a que se pone": a noun such as *peligro* is missing in the cipher.
- "Orbiles" is not identified.

## Transcription doubts

- the sign 6 in "Umena" and in `aveis`, `teneis` - read: *i* in the verbs, *u* in the name; checked: image (by the contributor, not in the review), decode; one sign or two, open
- six slips of the clerk - read: put right from the sense, in brackets; checked: image (by the contributor, not in the review), decode; a closer look could show that some are slips of the copy, open
- signs in the binding of f. 565v - read: from the rest of the word; checked: image (by the contributor, not in the review), decode; covered, open

## Remaining gaps

- codes `xi`, `des`, `cu`, `xil`, `xul`, `94` and `95` with a T below - blocker: open-codes
- signs in the binding and slips of the clerk - blocker: illegible
- `hor`, *dicho* or *mismo* - blocker: open-codes

## Escalation

- [x] siblings: sessa1593 and binasco1592 have the same key; their letters were used for the new values
- [x] clear-pages: no decipherment found by the contributor; the printed inventory says only that the cipher goes on at f. 570
- [x] known-keys: the key is known
- [x] print: no edition found by the contributor; the printed correspondence of Fuentes not checked
- [x] key-rebuild: new values added
- [ ] retry: a second look at the sign 6 and at the slips; the new values on the open codes of sessa1593 and binasco1592

## Credits and licence

Signs, reading, translation, new values: Carlos Ortega (coforfe), with Claude; texts CC BY 4.0, code MIT; https://github.com/coforfe/carta-fuentes-1595.
Key: the sheet of the time; Brice Dudout (dudout), table and alphabetical order; Satoshi Tomokiyo, syllables. Count and `decode.py`: AI agent for the maintainers.
