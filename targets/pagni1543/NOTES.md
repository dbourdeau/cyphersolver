# Lorenzo Pagni to Duke Cosimo I, 9 June 1543: Captain Fabiano leaves Bologna with 300 foot (ASF, Mediceo del Principato 361, c. 10r)

Status: read (1 Jan 2027). 12 of 13 cipher words (92.3%) in 1 letter are exactly what the key gives; 53 cipher signs. Key state: known: DECODE R6021.

Contributed by Yassin En Naimi (GitHub: yakinopilsindaco), with Claude: [issue #5834](https://github.com/dbourdeau/cyphersolver/issues/5834), CC BY 4.0 for his transcription, reading and translation.

## The letter

Archivio di Stato di Firenze, Mediceo del Principato 361, c. 10r ([image](https://archiviodistatofirenze.cultura.gov.it/iipsrv/iipsrv.fcgi?IIIF=/data/iip-data/asfi/mdp_carteggio_universale/361/0088_C_010_R.ptif/full/2000,/0/default.jpg)). Lorenzo Pagni writes to Duke Cosimo I. Three lines of numbers stand inside a clear sentence. The leaf was on a list of this project (`research/sweep_2026-11_asf_florence_2`), not assessed.

| Text | Date | Cipher words | As the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|
| MdP 361, c. 10r (`361-10r`) | 9 June 1543 | 13 | 12 | 1 | read | A |

The grade is that of the review (an AI agent, not a person).

## How the cipher works

Numbers for letters, one or two for each, and single numbers for words: 19 *et*, 72 *Cardinale*, 37 with a stroke *con*. `key.tsv` holds only the numbers of this letter. The full table is DECODE R6021.

## The code 95

It is not in the table, whose word list stops at 92 (contributor). On c. 1r of the same volume a clear report of 7 June 1543 from the vicar of Anghiari says that the men left Bologna with Cardinal di Monte's understanding "et ancora di certa tacita licentia di S. S.tà". So 95 is most likely *Sua Santità*. The report is not a copy of this letter, so 95 is counted as a hole.

## Other keys

The review compared the table by script with every key file here: no match. In particular it is not the key of `pagni1544` (Cristiano Pagni) or `pagni444`.

## Transcription doubts

- o in Monte (sign 0) - read: 0; checked: image (contributor only), decode, transcription; the figure is faded. If it is a hole too, 11 of 13 words are read, the same state.

## Verification

- The table applied by script to all 53 signs gives the contributor's text in all three lines.
- Not checked: the leaf, the DECODE record (login), c. 1r, MdP 354 c. 63r, the contributor's shuffle test.
- `python decode.py --check`: 12 of 13 words, no unmarked difference. `docs/_replay.py pagni1543 --check` reproduces.

## Remaining gaps

- code 95 - blocker: no-key-material; most likely "Sua Santita", by a clear report on the same event (c. 1r); no copy of this letter in clear is known

## Escalation

- [x] siblings: the contributor did not go through the rest of filza 361.
- [x] clear-pages: c. 1r of the same volume, a clear report on the same event, gives the sense of 95.
- [x] known-keys: DECODE R6021 fits; no key held here does.
- [x] print: no reading found in the repository; no edition searched.
- [n/a] key-rebuild: known key.
- [x] retry: code 95 tried with the clear report.
