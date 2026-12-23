# Lorenzo de' Medici to Giovanni Lanfredini, 18 November 1488 (lead 2379)

Status: read in part.

## Document
Archivio di Stato di Firenze, Mediceo avanti il Principato CXXXVII, doc. 504 (formerly 509), cc. 509-509 bis; archive images 00100137/A0001057-1060, 1,272 px. Mostly clear, with 15 runs of sign cipher on 509r-v and the codes 12, 13, 17 and 19. No gloss. 509 bis r is clear ("Tenuta insino a questo dì 18"), 509 bis v has the address. The archive's licence was not checked: no image is included.

## Key
From another letter: BNCF, Autografi Palatini VI/62, Lorenzo to Pierfilippo Pandolfini in Milan, 22 January 1490 (lead 1553). Its slip is glossed word for word at the time and gives 40 signs without contradiction. The orators in Rome (1488) and Milan (1490) had the same cipher. A few more values come from the glosses of VI/78 and VI/83 (1490). `key.tsv` gives the source of each; only `R` = o rests on this letter alone.

## Test
`frozen/` is the set as run (its protocol is in French); `SHA256SUMS` merges the two lists made that day. Key of VI/62, unchanged, on runs R1-R9, R11, R12, R14, R15 (214 signs; R10 and R13 were recognised before the freeze and left out):
- coverage 0.939 (threshold 0.85);
- trigram score -2.284 against 200 permuted keys: mean -4.170, sd 0.253, best -3.500; z = 7.5, rank 1 of 201 (thresholds: above all, z >= 4).
- Consistency check: key rebuilt on lines 1-6 of VI/62 and applied to lines 7-9, 0.884 against 0.284 for the best control.

Limits: hashed locally, with no outside time stamp; the pages had been seen before. Not a held-out test under PR #1014. The Italian corpus (Machiavelli, Legazioni, vol. 8, OCR) is not included (SHA-256 fd98e3a6089de0f2b9f7b1400b47c179d4b758047d78a6b55c027a633aeaa242), so `mesure.py` does not run from this folder.

## Reading
`reading.md`, `translation.md`. 36 of 55 cipher words are sure for both readers, 17 probable, 2 not read. See `second_reading/`.

## Correction to lead 1553
The slip of VI/62 is scan "c. 1r", not c. 3, and is glossed throughout, not in "a few words". It is an existing decipherment.

## Prior work (searched 22 December 2026)
No decipherment or edition of this letter was found. An earlier one cannot be excluded.
- G. Degli Azzi, "Il tumulto del 1488 in Perugia e la politica di Lorenzo il Magnifico", Bollettino della R. Deputazione di storia patria per l'Umbria XI (1905), pp. 407 ff.: OCR text (archive.org, bollettinodeputa11depuuoft) searched and the pages on November 1488 read. It uses Lorenzo's letters of filza LIX (9 November, 1 December ...) and notes that some are partly in cipher; this letter and filza CXXXVII were not found in it. OCR errors could hide a mention.
- M. Del Piazzo, Protocolli del carteggio di Lorenzo il Magnifico (1956), no. 499: **not consulted**. No free copy found; HathiTrust refused the request (403) and the Google Books service was over quota.
- Lettere di Lorenzo: vol. XII ends in July 1488, vol. XV starts in March 1489; XIII-XIV not found as published. XVI and XVII (for the 1490 letters) not consulted.
- Fabroni 1784, II, note 191 (two other passages on Perugia); Picotti 1927 (full text searched: cites the neighbour CXXXVII 508, not this letter).
- DECODE public list (10,106 rows): no Lanfredini, Pandolfini or Mediceo avanti il Principato. It has Florentine keys dated 1488 (records 5888-5891 and others), not opened.
- Cryptiana: index, Italian page, unsolved page and blog search: nothing. HCPortal AI register (2,184 entries): nothing.
- `research/leads.json`: leads 2379 and 1553 only. Marco Vito (Vienna) works on the enciphered Medici papers of 1486-1491.

## People
"Cosenza": Niccolò Bucciardi Cibo, archbishop of Cosenza (Picotti). "The duchess": probably Isabella of Aragon. "Siena" may be the town or the Cardinal of Siena, legate at Perugia in November 1488 (Degli Azzi).

## Remaining gaps
- End of R4, worn right edge - blocker: illegible at 1,272 px.
- Code 13 - blocker: open-codes; not in the three glossed letters.
- 17 probable words - blocker: illegible in part; better images needed.
- No person has checked the signs or the reading.
