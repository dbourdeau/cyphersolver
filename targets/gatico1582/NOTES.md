# Camillo Gatico to Aurelio [Pomponazzi], Pressburg, 30 January and 13 February 1582: key recovered from the ciphertext, read in part

Status: **read in part**. Three persons are still numbers (30, 38, 100), and so are 53 and 77. No decipherment of the time was seen.

Contributed by Brice Dudout, with Claude agents (claude-opus-5-6). No person has checked the figures against the images.

## Documents

Archivio di Stato di Mantova, Archivio Gonzaga, b. 533, no. 26, photographed by the Vestigia project (free photographs, non-commercial use; the images are not in this repository).

| letter | Vestigia | cipher | numbers |
|---|---|---|---|
| 30 January 1582 | <https://www.vestigia.hu/documents/5786> | images 2-3, about nine lines | 157 |
| 13 February 1582 | <https://www.vestigia.hu/documents/5787> | image 2, about four lines | 72 |

The rest of both letters is in clear Italian and is not transcribed here. All images of both records were looked at (28 and 32; half of them are identical files, and the other half show each page twice): no gloss, no decipherment.

**Addressee.** The Vestigia records give Vincenzo I Gonzaga. The address leaf of both letters reads "All'Ill.re S.re mio S.or oss.mo Il S.or Aurelio …, Cons.re del Ser.mo S.or Duca di Mantova": a councillor of the Duke. The letter of 23 January 1582 beside them (record 5785) is catalogued as to Aurelio Pomponazzi, so we take him to be the addressee. The second line of the address, where the surname would stand, was not read.

## System (`key.tsv`)

Two-digit numbers without separators (1 written as a dotted i). Most letters have two numbers, *a* and *l* three; *s*, *m*, *n*, *u* only one was seen. A few numbers stand for short words: 78 *che*, 80 *per*, 87 *non*, 88 *di*, 91 *del*, 109 *la*, 96 *li*. Persons: 30, 38, 100. Doubles are not written. 44 different numbers in 229.

## How it was read

1. Transcription A made and hashed before any computation; a second agent transcribed the same lines blind. 461 digits: they differed in two places (letter of 13 February: 10/16 before *-reto*, 20/70 in *sopraintendere*). The enlarged image favours the second transcriber in both, and the file here follows him; the frozen files keep A.
2. Known Mantuan keys looked at first: the table Vestigia 5691 (b. 1179; letters are 2-19), the pasted decipherments of Malaspina, 1571 (Vestigia 6488), the gloss of Iberti, 1595 (Vestigia 6227), and Tomokiyo's page on Mantua. None fits by eye. The 26 records of b. 423 on DECODE (R7858-7873, R7878-7887) were looked at afterwards, first image each, by one reader: none is this key.
3. Homophonic solver (simulated annealing, 5-letter model of sixteenth-century Italian from the nuncios' letters), under a protocol hashed before use (`verification/frozen/`).

| step | result |
|---|---|
| first solver on made-up ciphers of the same size | useless (0-30 % of letters right); replaced before the real text was tried (`AVENANT-1.md`) |
| second solver on ten made-up ciphers | 85-99 % of letters right on six, 11-34 % on four |
| fit on the letter of 30 January only | -698.3, the same solution from all three seeds |
| 20 shuffles of the same numbers | best -747.8 |
| frozen key, once, on the letter of 13 February | -239.4; 200 keys with the letters permuted: best -322.0, mean -412.9 |

**After the test**, 18 of the 42 values of the frozen key were changed from context (four of them, 30, 38, 53 and 77, to "not known"), and 109 was read as *la*; `key.tsv` shows the frozen value beside each. The test covers the frozen key, not these changes. Another agent, given only the numbers, the clear words and the frozen key, arrived at the same values and the same text; that is a check on the reading, not on the figures. He had not seen ours.

The hashes are local and have no outside time stamp.

## Who is meant (not established by the cipher)

- **38**: a man whose son is a cardinal, held to go his own way and little loved in Germany. Archduke Ferdinand of Tyrol, father of Cardinal Andrew of Austria, would fit; a biographical dictionary of the cardinals (<https://cardinals.fiu.edu/bios1576.htm>) says Andrew was named protector of the Empire, which would be the *protetione*. No source was found for the date, or for a quarrel about it.
- **30**: written *l'30*; the Emperor would fit.
- **77 Trau[23]en**: Trautson is likely; 77 may be a title.
- **100**: the man Gatico questioned at court. Nothing in the text names him.

## Transcription doubts

- 6 (30 January, L07, in 68) - read: 6; checked: image, decode, transcription; written over another figure, *protetione* wants it.
- 16 (13 February, L03, *secreto*) - read: 16; checked: image, decode, transcription; the upper stroke is almost gone, 10 was the first reading.
- 70 (13 February, L04, *sopraintendere*) - read: 70; checked: image, decode, transcription; 20 was the first reading.
- 25 (13 February, L03, *consilio*) - read: 25; checked: image, decode, transcription; short-footed 2.
- 25 (13 February, L05, *iano*) - read: 25; checked: image, transcription; the sense wants 75.
- 43 (13 February, L03, *imperitla*) - read: 43; checked: image, transcription; the sense wants an *i*.
- 25 (13 February, L01, *il [100]*) - read: 25; checked: image, decode, transcription; blotted, 26 possible.

## How much is read

Counted by hand in words of the cipher passages, probable words counted as holes: 40 of 47 in the letter of 30 January (holes: 38 twice, 30 twice, 53, 77, Trau[23]en); 16 of 19 in that of 13 February (100, *imper{+i}tia*, *{+s}ano*).

## Earlier work

Searched on 23 December 2026: this repository, its issues and pull requests ("Gatico", "Gattico"); DECODE's public search ("Gatico", "Pomponazzi": no record; "Mantova": 32 records, of which the first 20 were seen, none of 1582); Tomokiyo's page on Mantua; two web searches. Nothing on these letters. The HCPortal AI register has no record for Gatico or Pomponazzi. **Not searched**: the printed editions (first of all E. Venturini, *Il carteggio tra la Corte Cesarea e Mantova (1559-1636)*, 2002) and the studies on Mantuan envoys at the imperial court, and the Hungarian literature on the Diet of 1582. So no claim is made that the text was unknown.

## Remaining gaps

- 30, 38, 53, 77, 100 - blocker: open-codes; more letters of Gatico in the same cipher, or the key sheet in Mantua (b. 423), would settle them.
- The clear text of the two letters - blocker: not-attempted.
