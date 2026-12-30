# mariscal1922: José Mariscal (Rafael Laffitte) to Félix Díaz, four letters, 1922 to 1924

Status: read in part. 74 of 82 cipher words are clean in the two letters that passed a held-out test. **The two others are decoded, not read** (43 of 51).

CEHM-Carso, Fondo DCXXI (Archivo de Félix Díaz). Typed letters in clear; names, places and a few words are in numbers. Years in square brackets are the CEHM's.

[Transcription](transcription.txt) · [key](key.tsv) · [checks](verification/README.md) · readings and English in [texts/](texts/)

| Letter | Date | From, to | Clean cipher words | State |
|---|---|---|---|---|
| [DCXXI.10.1020.2](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/10/1020/2/DCXXI.10.1020.2.0001.jpg) | 27 April [1922] | José Mariscal (Rafael Laffitte) -> Félix Díaz | 37 of 45 | decoded, not read |
| [DCXXI.5.502.2](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/5/502/2/DCXXI.5.502.2.0001.jpg) | 3 June [1922] | José Mariscal (Rafael Laffitte) -> Félix Díaz | 14 of 17 | read in part |
| [DCXXI.10.962.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/10/962/1/DCXXI.10.962.1.0001.jpg) | 17 November 1923 | José Mariscal (Rafael Laffitte) -> Félix Díaz | 60 of 65 | read in part |
| [DCXXI.10.1026.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/10/1026/1/DCXXI.10.1026.1.0001.jpg) | 31 May 1924 | José Mariscal (Rafael Laffitte) -> Félix Díaz | 6 of 6 | decoded, not read |

## Keys
One number per letter, the alphabet in order from a starting number: 24 letters, without K, Ñ, W. A is 9 (DCXXI.10.1020.2), 3 (5.502.2), 17 (10.962.1), 4 (10.1026.1). The full tables are in [key.tsv](key.tsv).

## Test
The keys were frozen before the later pages were downloaded. DCXXI.10.962.1 and 5.502.2 pass. The other two keys are proposed, not validated. See [verification](verification/README.md).

## Limits
- "Manco", "turco" and "tenorino" in DCXXI.10.962.1 are nicknames. The CEHM record takes them for Obregón, Calles and De la Huerta.
- DCXXI.10.1020.2 has many typist's slips (*Oriyaba*, *gocernador*, *comnsjero*).
- Only the cipher runs are given, with a few clear words around them. The rest of each letter is in clear.
- No person has checked the transcription or the reading. All readers are the same model.
- Hashes were made on our own machine; there is no outside timestamp.

## Period decipherments found at the write-up (23 Dec 2026)
Two of the letters have a third image in the viewer, a sheet of the time with the cipher runs in clear. The first version of these notes had missed both.
- DCXXI.10.1020.2, [image 3](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/10/1020/2/DCXXI.10.1020.2.0003.jpg): a typed slip that gives the runs in order, from *Sanchez*, *Orizaba*, *Felipe*, *Willie*, *Del cambio de Gobierno en Oaxaca* to *amigos*, *nombramiento*. It agrees with the key A = 9 run by run, writes out what the cipher shortens (*sec*, *gral*, *don vic*), and confirms *Orizaba*, *Willy*, *Oaxaca*, *nombrado Vasconcelos Gobernador*, *consejero* and *Estado*, which are holes in our count.
- DCXXI.10.962.1, [image 3](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/10/962/1/DCXXI.10.962.1.0003.jpg): a handwritten list of the runs. It agrees with the key A = 17 and confirms *Gálvez*, *principios*, *mover* and *cabezas*.

So these two letters were deciphered at the time. The keys were found from the numbers, without the sheets. The counts and the states above are left as they were reviewed: a hole confirmed by a sheet still counts as a hole.

## Transcription doubts
- `5` (DCXXI.10.1020.2, p1.01, last sign) - read: 5 = z, *Sánchez*; checked: image, decode, transcription; inked over by hand, the typed slip of the time has *Sanchez*
- `22` (DCXXI.10.1020.2, p1.15, fourth sign) - read: 22 = o, *nombramiento*; checked: image, decode, transcription; second figure almost gone, the typed slip has *el nombramiento*
- `16` (DCXXI.10.962.1, p2.04, seventh sign) - read: 16 = z, *infeliz*; checked: image, decode; the torn edge cuts the last figure, the sheet of the time has *infeliz*
- `23` (DCXXI.5.502.2, p2.05, first sign) - read: 23 = v, *VV* for W; checked: image, decode; second figure overtyped, the pencil note beside it has *W y L*

## Added on 29 December 2026

- [beling_date_rule/](beling_date_rule/NOTES.md): DCXXI.5.452.2, 5.466.2, 5.488.2 and 6.539.2 (April to July 1922): 99 of 116 cipher words, read in part, not in the counts above. The number of A is the day of the month, or the sum of its two figures after the 24th. The rule fits all eight letters, so it also supports the keys of DCXXI.10.1020.2 and 10.1026.1, which had no test here. The rule was first noted, from seven letters, in the project's survey of 23 December 2026 (`research/hunt_2026-12-23/mexico5/held.json`). By Andrew Beling, with AI agents (PR #5151).

## Remaining gaps
- DCXXI.10.1020.2 and 10.1026.1 - blocker: too-short; 18 signs, or none, left to test the key. DCXXI.10.1020.2 now has the typed slip of the time, which agrees; its state is for the reviewers
- principior, galve, ton, move, cbezas (DCXXI.10.962.1), coronl piniro (5.502.2) - blocker: no-key-material; the typist's slips, a sign missing or wrong in the cipher itself
- DVF (DCXXI.5.502.2, p1.05) - blocker: no-key-material; initials, not resolved

## Escalation
- [x] siblings: DCXXI.4.430.1, Mariscal, 29 March 1922, opened at the write-up: three pages, about 35 short runs of the same design. By eye they give words with A = 11 (*Juchitán*, *Guatemala*, *Aquileo Juárez*). Not transcribed and not tested, so not counted here: a lead for a fifth letter
- [x] clear-pages: all images of the four letters opened. DCXXI.10.1020.2 and 10.962.1 each have a period decipherment as third image (see above); DCXXI.5.502.2 has pencil notes, 10.1026.1 faint pencil letters over the first run
- [x] known-keys: every starting number of the 24-, 25- and 27-letter alphabets, and every other key of this pull request, was tried on each letter: the key given scores best each time (made after the fact).
- [x] print: this repository, its pull requests and issues, the DECODE list, two pages of Cryptiana and two web searches: nothing. HCPortal and Narváez's book of 2019 were not checked
- [n/a] key-rebuild: every number that occurs has a value
- [x] retry: the holes of DCXXI.10.962.1 and 5.502.2 looked at again on the scans at the write-up: the numbers are as transcribed, the slips are the typist's. DVF stays open; a pencil note beside it has the same three letters
- [n/a] physical: the public scans are legible throughout

## Prior work
Checked on 23 Dec 2026: this repository (targets, catalogue, research), its open pull requests and issues, and two web searches. No reading of these letters found. Their shelfmarks stand in `research/latam_mexico/cehm_hits.json`, the raw list of CEHM records of Daniel Bourdeau's sweep of 28 Oct 2026, so the find is credited to him. Catalogue entry 1445 covers the fonds but lists other letters; `research/leads.json` has none. The CEHM records summarise the letters and name some of the people in square brackets. DECODE: its full public list, 10,106 records, fetched once on 23 Dec 2026, has none with DCXXI, CEHM, Carso, Mexico or the writers' names. Cryptiana: the index and the page of unsolved ciphers name no Mexican cipher; its other pages were not opened. **Not checked:** HCPortal and Narváez's book of 2019. No claim of priority.

## Images
CEHM's public viewer, no login. The footer says "Todos los derechos reservados"; no robots.txt and no terms of use were found (23 Dec 2026). The scans are linked, not copied.
