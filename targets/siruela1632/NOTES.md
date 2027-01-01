# The Count of Siruela to Cardinal Borja, Laxenburg, June 1632 (BNE Mss/2364, ff. 68r-69r)

Status: read in part, open avenues. 253 of 280 cipher words (90.4%); most holes are letters lost in the fold of the book.
Key state: recovered (22 signs; three values from the sense).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Catalogue 11986. Madrid, Biblioteca Nacional de España, Mss/2364, ff. 68r-69r ([scan](https://bnedigital.bne.es/bd/es/viewer?id=4997f916-b1c7-4ba6-b28b-c87d7215a884&page=79), images 79-80): 52 lines of cipher, 1,165 signs. The opening, the ending and a few words inside the cipher are in clear.

[Signs](transcription.txt) · [key](key.tsv) · [script](decode.py) · [key output](decryption.txt) · [Spanish](reading.md) · [English](translation.md)

## What it says

A Ragusan living in Ancona writes to his brother in Vienna, a man of Siruela's trust. A Frenchman, "mosiur Seches", has come from Constantinople in 36 days. He wants two boats to carry letters to Ragusa every 15 days and twelve couriers from there to Constantinople, and he has sent many letters of his king to the pope and to the ambassador in Rome. Siruela thinks one of these dispatches could be seized, at sea or on land, and asks the cardinal what to tell the man in Vienna.

## Place and date

The printed inventory has "Luxemburgo". The paper has "Laxemburg", taken by the contributor as Laxenburg near Vienna: the letter speaks of being in the field with the emperor, and the next letter with the same signature is dated Vienna, 23 July 1632. The day looks like 4, retouched; it could be 9.

## Key

- One sign for each letter; words nearly always kept apart; no nulls and no code words seen.
- A high mark after a sign changes it: *q* to *que*, *l* to *ll*, *n* to *ñ*, *r* to *rr*. In two places (*republica*, *busquen*) it changes nothing.
- *z* and *x* (once each) and *rr* are from the sense. *j* is checked by the name Juan on f. 72r.

## How it was found

Carlos Ortega (coforfe), with Claude Code, set aside the last 24 lines of f. 68v, made the table from the other 28 through short repeated words, and tried it once on the 24. Three signs had no value. Of three predictions written before the test, one failed: 67% of the words were recognised, 75% was expected (contributor's record).

## What was checked

- The review applied the key to all 52 lines: 1,165 signs, 22 shapes, the same output as the contributor's.
- The reading has the letters of the key output and nothing else outside the brackets.
- On the 24 lines set aside, the repository's Spanish model gives -2.40 per letter; the best of 500 shuffled tables gives -4.91.
- Two names in later letters of the volume ([signs](names_transcription.txt)): *Juan sturani* (f. 72r; the note of the time in the margin has "[...]n esturani") and *torquato* with a struck-out surname (f. 67r). The margin notes are the contributor's report.
- `docs/_validate.py` on all lines ([pairs](validation.tsv)): -2.10 per letter, verdict pass. The solver, started from random tables, reached the same score to two decimals; on shuffled signs its best was -3.33.
- The signs were not compared with the scan. No person has checked the signs or the reading.

## Prior work

None found by the contributor or in one web search by the review. Archives and printed editions were not checked. The contributor suggests that the brother in Vienna may be Matteo Sturani, a Ragusan recruited in 1624 for the Habsburg secret correspondence (J. Szabados, *The Hungarian Historical Review* 12/2, 2023); this is a guess, not a finding.

## Transcription doubts

- the last sign of line 68v.11 - read: `d`; checked: image, decode (by the contributor); cut by the fold, first read as `r`
- *llago* (68r.13), *particularidedes* (68v.16), *quen* (68r.08) - read: as written; checked: image, decode (by the contributor); left as they are

## Remaining gaps

- letters hidden in the fold of f. 68v, about 22 words - blocker: needs-physical-access (a photograph with the volume opened wider)
- *llebe[n]*, *tu[r]quesca*, *emb[a]xador*, *[las]*, *combendr[a]* - blocker: no-key-material (not on the paper, or not to be told from the fold; no clear copy known)

## Open avenues

The cardinal's copy in clear, if it exists, would give the letters in the fold.

## Escalation

- [x] siblings: two names in ff. 67r and 72r read with the key
- [x] clear-pages: no clear copy seen on the images around the letter
- [x] known-keys: none needed; the key was made from the text
- [x] print: one web search; archives and editions not checked
- [x] key-rebuild: every sign has a value
- [x] retry: doubtful signs looked at again on enlarged images (by the contributor)

## Provenance and licence

Transcription, key, reading and translation: Carlos Ortega (coforfe) with Claude Code, issue #4251, CC BY 4.0 (https://github.com/coforfe/carta-laxenburg-1632).
