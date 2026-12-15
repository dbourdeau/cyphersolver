# Testing the reconstructed table on other telegrams

Seven eligible telegrams gave **197 exact placements in 214 exact or wrong groups**. With eight unscorable groups charged against the key the figure is **197/222**. These are group occurrences, including repeated syllables. The test supports applying part of the table to related traffic. Only 134 of the 673 entries occur among the mapped groups of the seven. No special-table entry occurs in the test.

This is an **internal comparison**. There was no public pre-measurement freeze, no registry comment and no Cyphersolver holdout certification. The commit order rests on the contributor's local record. The November timestamps in the parent folder cover Jacob Houtrouw's work alone.

## What was fixed when

The following identifiers refer to the contributor's Discovery repository. Dates are 14 December 2026 in Chicago. The separate [page receipts](work/pages.txt) use UTC.

| Commit | Record |
|---|---|
| `b1bcfc8f1ee8a5c8704a31498c464224876ff598` | Eight shelfmarks selected before training expansion. [Selection](selection.tsv) extracts the IDs, records, dates, correspondents, first images and hashes. |
| `ed43cde5dad7c7d793eb214fed3deeba92b2428f` | [Key](../KEY_FROZEN.tsv), [training observations](evidence_pairs.tsv), [first sides](heldout_transcripts.json) and [predictions](PREDICTIONS.tsv) sealed together. |
| `00f11d0d11f03f2695a35d30d8fa5f6e59f5cb64` | Mechanical application to the nine open telegrams. These were already known. |
| `c217678cbe48057a317ac064de8e0471c91c0e86` | Initial exposure audit and [scoring plan](SCORING_RULES.md), before retrieving the second sides for comparison. |
| `227fda617e60b92b4eaea27bda15d74812fcd36a` | [Literal clerk transcriptions](TRANSLATIONS_LITERAL.md) and interval boundaries fixed before scoring. |
| `0e67d3a26f20937e78438126379f832d2ef9d2b4` | [Individual decisions](groups.tsv), [scores](scores.tsv), exclusion of 1202 and [control distributions](null.json). |
| `a52e6ede5d8c746ad97b814f5bf2ede9ee0cc157` | [Word audit](../open_words.tsv) of the nine open telegrams. |

An earlier test was discarded. The translation of DLI.4.785.1 was already on disk before that key was sealed, and the scoring list used retrospective alignments. None of its scores count here.

## Why 1202 is diagnostic only

The selection used catalogue flags, image counts and the cipher sides. The survey processed descriptions in memory and retained flags and lengths. A separate internal reviewer checked the first images and available files before retrieving and transcribing the clerk copies. No pre-seal copy of a second side was found. The search cannot exclude deleted files or prior viewing. There is no complete request log.

The original description of all eight first sides as free of glosses was wrong. On [DLI.7.1202.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/7/1202/1/DLI.7.1202.1.0001.jpg), a pencil *lo* stands above 296 on line 8. Prediction 43 records it. The first-side transcription note overstates the evidence for 296, which cites only 654 and 849. The original files retain their wording for comparison.

The key builder also reported fetching, then removing, [DLI.6.1200.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/6/1200/1/DLI.6.1200.1.0001.jpg) before the key was sealed. Its translation concerns a different message, but this crossed the two-number exclusion boundary between folders 6 and 7. The final training evidence has no sheet within two legajo numbers of a test item. The exception came to light during scoring. Under the prewritten leakage rule, 1202 stays visible in the full sample and is excluded from the blind score. No substitution or refit followed.

## Scoring

Each row of the frozen predictions is checked once. Clear text fixes boundaries and earns no credit. Within a boundary the alignment maximizes disjoint literal matches in order, then letters matched, then takes the earliest path. Stress accents, case and punctuation are ignored. Spelling and ñ matter. Dictionary entries must match whole words. Syllables may cross word boundaries. In the group file, positions start at one and character offsets start at zero, omit spaces and exclude the end position.

**E** means literal, **I** verified inflection, **P** unscorable, **W** wrong and **?** unmapped. I and ? are outside both ratios. The first ratio uses E and W, the second also charges P as a miss. The seven yield 57 whole words and 140 syllable placements, including 28 single letters. The 40 I rows refer to 25 forms.

| DLI | Mapped | E | I | P | W | ? | E/(E+W) | E/(E+W+P) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| DLI.4.745.1 | 34/41 | 25 | 3 | 2 | 4 | 7 | 25/29 (86.21%) | 25/31 (80.65%) |
| DLI.4.751.1 | 36/40 | 33 | 1 | 1 | 1 | 4 | 33/34 (97.06%) | 33/35 (94.29%) |
| DLI.6.1023.1 | 12/13 | 10 | 2 | 0 | 0 | 1 | 10/10 (100.00%) | 10/10 (100.00%) |
| DLI.7.1202.1 | 49/61 | 30 | 10 | 2 | 7 | 12 | 30/37 (81.08%) | 30/39 (76.92%) |
| DLI.7.1204.1 | 76/82 | 55 | 14 | 3 | 4 | 6 | 55/59 (93.22%) | 55/62 (88.71%) |
| DLI.7.1286.1 | 46/57 | 31 | 11 | 0 | 4 | 11 | 31/35 (88.57%) | 31/35 (88.57%) |
| DLI.7.1318.1 | 31/36 | 27 | 3 | 1 | 0 | 5 | 27/27 (100.00%) | 27/28 (96.43%) |
| DLI.7.1329.1 | 27/34 | 16 | 6 | 1 | 4 | 7 | 16/20 (80.00%) | 16/21 (76.19%) |
| all8 | 311/364 | 227 | 50 | 10 | 24 | 53 | 227/251 (90.44%) | 227/261 (86.97%) |
| blind7 | 262/303 | 197 | 40 | 8 | 17 | 41 | 197/214 (92.06%) | 197/222 (88.74%) |

A placement can be accidental. On 1204, position 28 matches *el* inside *ellos*, which the preceding unknown and plural could already explain. Conversely *salir* inside *salirle* fails the whole-word rule. Neither the inflection judgments nor the division of misses between W and P can increase E.

## Controls and replay

Both controls keep the first-side sequence, repetitions, unknowns, classes and clerk intervals fixed. Each trial permutes one table across all eight documents and optimizes the alignment again. One control permutes within class, the other within consecutive blocks of ten entries in each class. Each starts with Python Random(1460). Neither reached 197 on the seven in 10,000 trials. The respective maxima were 47 and 74. The add-one tail estimate for each is 1/10,001.

From the repository root run `python3 targets/diaz1886/test/score.py --null`. The portable scorer checks the evidence citations and exclusions, recomputes each frozen lookup, replays the literal alignment and recorded editorial judgments, and checks both histograms. It reads the included files without fetching images, accessing the contributor's repository or writing results. Omit `--null` to skip the shuffles. The hashes in [SHA256SUMS.txt](../SHA256SUMS.txt) check the distributed bytes, not the time of measurement.
