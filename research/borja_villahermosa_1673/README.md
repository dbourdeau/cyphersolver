# Francisco de Borja’s letters to the Duke of Villahermosa, Madrid, 1673 and 1678

The 1678 office decipherment supplies number values that recover parts of Borja’s letter of 20 December 1673. On f. 1v the older letter reads **cuydado de usar de la ci[f]ra**, “care to use the cipher”. The sender wrote *usar* openly. On f. 3r five successive groups give **todos los**, “all the”. The same two groups for *los* recur at the end of the next line. Seven selected spans are recorded below. Much of the letter still needs transcription and decipherment.

## The witnesses and earlier readers

BNE Mss/2408, ff. 374r–376v, is the signed Borja cipher, catalogued as Madrid, 14 December 1678 in the BNE *Inventario general de manuscritos*, VII, p. 272, item 157. Ff. 378r–379v carry the contemporary clear in another hand. A different letter addressed to the pope starts on f. 380r. The office reader had already recovered the contents in the seventeenth century. Brice Dudout identified the larger correspondence in lead 2253. Daniel Bourdeau’s team split it into separate systems including 3983. Andrew Beling’s December 2026 readers already identified this cipher and clear from the report of a journey through Bayonne. The present work uses their identification. The upstream review still listed the other cipher near f. 374 among its open leads. [Dudout’s issue](https://github.com/dbourdeau/cyphersolver/issues/254), [lead split](https://github.com/dbourdeau/cyphersolver/tree/main/research/issue_leads_2026-12-03_lead2253_split), [1678 witness identification](https://github.com/dbourdeau/cyphersolver/blob/0cc79ebb035b26eb208d38351ba05494e37886c4/targets/monterrey1674/NOTES.md#L117), [maintainer review of #1334](https://github.com/dbourdeau/cyphersolver/pull/1334#issuecomment-7460793573).

BNE Mss/2409, ff. 1r–3r, is a second, physically separate letter. The third recto closes with a Madrid dateline of 20 December 1673 and Borja’s signature. F. 3v is blank and a new salutation begins on f. 4r. The four consulted openings contain no corresponding office clear for this letter. The earlier catalogue sweep had identified its cipher groups. I found no prior sign-by-sign reading of this 1673 passage in the local project, the target notes, the published vetting batch, or the public issues and PRs returned by the Borja search. [Signed and dated 1673 original](https://bnedigital.bne.es/bd/es/viewer?id=b24aab54-49de-4e16-b3f0-ee2107c099f9&page=7), [lead 3983 in the vetting batch](https://github.com/dbourdeau/cyphersolver/tree/main/research/vetting_2026-12-05_spanish).

## How the key was recovered

The 1678 writer switches between cipher and ordinary words. The clear retains enough of those words to locate short runs. The ordinary *sino de* on f. 374v precedes a passage where the clear has *la cura del entendimiento, o de la voluntad*. The figures after the opening 300 include `65 39 90` for *la cu-ra* and `42 72 22 15 103` for *di-mi-e-n-to*. On f. 376r the ordinary word *especial* is preceded by `22 15 68` for *e-n lo*. Shortly afterward `41 68 91 46 92 43` gives *de lo re-fe-ri-do*. The ending `37 22 11 103` gives *ci-e-r-to*. On f. 375v `80 11 102 43` gives *pa-r-ti-do*. Each of those syllables contributes to the readings of the older letter. [Cipher f. 374v](https://bnedigital.bne.es/bd/es/viewer?id=c8c4fef0-4231-43f0-9270-c8a6f84a4215&page=378), [cipher ff. 375v–376r](https://bnedigital.bne.es/bd/es/viewer?id=c8c4fef0-4231-43f0-9270-c8a6f84a4215&page=379), [clear f. 378r](https://bnedigital.bne.es/bd/es/viewer?id=c8c4fef0-4231-43f0-9270-c8a6f84a4215&page=381), [clear ff. 378v–379r](https://bnedigital.bne.es/bd/es/viewer?id=c8c4fef0-4231-43f0-9270-c8a6f84a4215&page=382).

The sequence of these checks is recorded locally. Twelve provisional values were recorded before any image of the 1673 manuscript was opened. The prediction that `41 65 10`, at the bottom of f. 375r, reads *de las* holds across the turn into *que pedía el caso, no dudo que*. The next face begins `86 81 42 26 22 17 35 98`, followed by the openly written *no dudo que*. The wider clear had been seen. The new face of the cipher had been withheld. The [initial record](frozen_values.txt) gives the sequence of those checks.

The [expanded key](expanded_1678_key.tsv) records 30 assignments and the 1678 source for each. Eighteen assignments were added after the researcher saw the first and last 1673 cipher leaves. They were checked retrospectively against the 1678 text. The f. 2v line in the older letter was first read in detail after all 30 values were fixed. A separate AI reader working with Andrew Beling received the 1673 f. 1v and f. 3r crops and the expanded key without the proposed words. That reader independently returned *cuydado de usar de la ci[21]ra*, *mi afe[24]to* and *todos los*. The bracketed groups remain outside the 30-value key.

## Readings in the 1673 letter

| Leaf | Groups as written | Literal under the 1678 key | Context and interpretation |
|---|---|---|---|
| 1v | `72 26 46 24 103` | mi·a·fe·[24]·to | Follows open *professa*. Candidate *mi afe[c]to*. |
| 1v | `39 6 40 43 41` | cu·y·da·do·de | *cuydado de*. The single word *usar* follows in ordinary writing. |
| 1v | `41 65 37 21 90` | de·la·ci·[21]·ra | *de la ci[f]ra*. The proposed `21 = f` comes from the 1673 context. |
| 1v | `80 11 102 37 80` | pa·r·ti·ci·pa | The letters read *participa…*. Further cipher follows. The ending and tense remain open. |
| 2v | `91 15 42 72 2 15 103` | re·n·di·mi·[2]·n·to | Between open *con* and *con que se*. Candidate *rendimi[e]nto*. This 1673 occurrence suggests `2 = e`. The 1678 clear separately proves `22 = e`. |
| 3r | `103 43 10 68 10` | to·do·s·lo·s | *todos los*. |
| 3r | `68 10` | lo·s | A second *los* at the right end of the next line. |

The independent reader also observed several sequences of consecutive numbers for consonant–vowel syllables in the 1678 key. The separate proposed readings of f. 2r built from that pattern are exploratory and have been left out of the seven-span test.

The 1673 manuscript supplies contextual support for `21 = f`, `24 = c` and `2 = e`. The comparison key keeps those three numbers unresolved. Readings for the intervening large numbers and crossed or circular signs are open. Group values and spelling are kept distinct in the [data](test_spans.tsv). [1673 f. 1v](https://bnedigital.bne.es/bd/es/viewer?id=b24aab54-49de-4e16-b3f0-ee2107c099f9&page=6), [1673 ff. 2v–3r](https://bnedigital.bne.es/bd/es/viewer?id=b24aab54-49de-4e16-b3f0-ee2107c099f9&page=7).

## Reproduction and image credit

Run `python3 verify.py` in this directory. It requires Python 3.8 or later and its standard library. It checks both key files against their recorded digests and reproduces all seven literal spans from the number groups. It leaves unknown groups in brackets. The expanded key has SHA-256 `b3e1e5d603bddec0747188ce07206c3a52a11e13a41048bb2d20baf55098daaf`. The 12-value working record has SHA-256 `fa5c7cb0a9d631d9159ebe64f40db1fda8f647d0da7e0645038c7acbe6d7d55c`.

Images and foliation courtesy of the Biblioteca Nacional de España. The manuscript links above point to the originals.

## Maintainer note (round 18, 7 Dec 2026)

`python3 verify.py` was run on the merged files: both digests hold, the key has 30 values, and all seven spans reproduce their literal readings. The class of this result is a key recovered from adjacent plaintext (the 1678 clear) and applied to a second letter; it reads seven short spans, not the letter, and the three bracketed groups (`21`, `24`, `2`) are not in the 30-value key. The page images and the 1678 evidence column were not re-opened here. Lead 3983 in `research/leads.json` still gives the second letter as 1679 and has no vetting block; this note gives 14 December 1678, and the lead is not changed by hand (a vetting pass or the next sweep merge corrects it). No `catalogue.json` entry, target folder or DECODE queue entry is made: the only new material is these seven spans.
