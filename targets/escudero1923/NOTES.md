# escudero1923: two letters signed Escudero to the circle of Félix Díaz, March and May 1923

Status: **decoded, not read**. The key alone gives 194 of 215 cipher words letter for letter. With the words on the slips of the time (rule of issue #4889, recount of 30 December 2026) the count is 93 of 98 for the letter of March, one word under the bar, and 116 of 117 for the letter of May. Both letters were deciphered at the time, and the system was already known in this repository. An AI reviewer graded the texts at the merge, B and A (PR #4621); no person has checked them.

30 December 2026: the letter of May (DCXXI.9.858.1) set to read by the rule of issue #4889 (words given by a clear copy of the same message count). 116 of 117; the words come from the slips of the time. The letter of March (93 of 98) is one word under the bar and keeps its state.

CEHM-Carso, Mexico City, Fondo DCXXI (Archivo de Félix Díaz). Typed letters in clear; names and key words are in a letter cipher. Lead 12920. Years in square brackets are not on the letter.

[Transcription](transcription.txt) · [key](key.tsv) · [period slips](period_slips.tsv) · [checks](verification/) · readings and English in [texts/](texts/)

| Letter | Date | To | Key alone | Key, or word on the slip | State |
|---|---|---|---|---|---|
| [DCXXI.8.791.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/8/791/1/DCXXI.8.791.1.0001.jpg) | 18 March [1923] | "Señor D. W. R" | 86 of 98 | 93 of 98 | decoded, not read |
| [DCXXI.9.858.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/9/858/1/DCXXI.9.858.1.0001.jpg) | 22 May [1923] | "Señor P. H. Suarez" (Félix Díaz) | 108 of 117 | 116 of 117 | read (30 December 2026) |

## Prior work
- **The two letters were deciphered when they arrived.** Slips with the clear words are filed with both: 791 images .0003 to .0005, 858 images .0004 to .0006. They are copied in [period_slips.tsv](period_slips.tsv); they are not our reading. Lead 12920, which is ours, said "No reading seen" and links page 1 only.
- **The alphabet was already in this repository.** `research/hunt_2026-12-23/mexico5` (`held.json`, `attach.json`, `felicista_keys.py`) gives Escudero's reversed letter alphabet from other letters (DCXXI.4.385.2, 5.501.1, 6.565.2, 6.583.1, 7.656.1, 8.793.2, 10.972.2). We found the alphabet by eye on 791 and noticed this only afterwards. The two letters here are not in that list.
- The CEHM catalogue record of 858 already gives its sense: the bomb at the Embassy, Tantoyucan, the oil companies, Guadalupe Sánchez.

Searched on 28 Dec 2026:
- this repository (targets, research, catalogue, `research/leads.json`) and its pull requests, by shelfmark and by name;
- the web, five searches: no reading of these letters came up;
- Cryptiana: the index and the page of unsolved ciphers name no Mexican cipher of this kind;
- Narváez 2015 (*Documenta & Instrumenta* 13, pp. 107-132): pp. 122-128 opened. Its letters from the Félix Díaz papers are those of Argumedo and Wellington, not these.

**Not checked:** the content of DECODE by search (its public list opened, 10,106 records, but our search address was ignored and showed the unfiltered list; the check of 23 Dec 2026 in [perez1923](../perez1923/NOTES.md) went through the full list and found nothing Mexican), HCPortal, Narváez's book of 2019, the other pages of Cryptiana. No claim of priority.

## Key
The alphabet A to W, 24 letters with K and Ñ, turned round: W = a, V = b ... B = v, A = w. The figures 9, 8, 7 stand for x, y, z.

**One difference from the table in `mexico5`**, which has A = x. Here A = w (ASEDFIH *Westrop*, ASETFIH *Wesdrop*; the slips write "Westroup") and 9 = x (RSMO9 *Felix*, MC9 *lux*). Two occurrences each.

J = ñ is by rule only: it does not occur. For *compañías* the writer types N (*compakias*) or Ñ (*compajias*).

## Test
[PROTOCOL.md](verification/PROTOCOL.md) and the key were hashed after 791 had been read by eye and before 858 was opened. Then 858, pages 1 and 2, was copied, hashed and deciphered once.

| Text | Letters | Key | Best of 200 shuffled keys | Words as typed that are clean |
|---|---|---|---|---|
| 858, pp. 1-2 (held out) | 431 | -2.408 | -3.802 | 61 of 68 (0.90); bar 0.70 |
| 791 (the key was learned here) | 591 | -2.493 | -3.894 | not a test |

- If words typed together also count as faults, 858 has 52 of 68 (0.76).
- Page 3 of 858 was copied after a slip had been seen, so it is outside the test.
- A climb without the key finds 19 of the 26 signs and stops there. The rare signs rest on the order of the alphabet and on the slips, not on the statistics.

Rerun: `python3 verification/test.py`, `python3 decrypt.py`.

## Second copy
Another agent of the same model family copied both letters in full without the key and hashed the cipher before it opened the slips ([second_copy/](verification/second_copy/); its marks: `raturé` struck out, `ajout` added, `manuscrit` handwritten, `x?` doubtful).

- **Letters: 88 runs, 1217 signs, one disagreement** (`verification/compare.py`). 791 p. 2: we had LOFWKFW, the second copy LOFWKTW. We looked at the image again. **The second copy is right.** The letter lies under a brown strand, but its stem stands in the middle of the letter's width, as in a T; the stem of an F stands to the left. The word is then *Miranda*, as on the slip.
- The frozen copies keep our F. `transcription.txt` has the T, and the counts above include it (791: 86 clean words; with F, 85). The held-out figures do not change.
- **Slips: the same words in both copies.** They differ in accents (*levanté/levante*, *facilitár/facilitar*) and in letters marked doubtful (*Zacamix?tle*, *Bar?r?ón*). Neither copy can read the place after "Raul Matus en J...". The second copy notes that "se" before "levanta en armas" (858) is added in the margin.

## Where slips and cipher differ
| Place | Cipher | Period slip |
|---|---|---|
| 791 p1.08 | *controlados* | Contratados |
| 791 p2.13 | *Lindoro Perez* | Lindoro Hernández |
| 791 p2.03 | *Carsnas* | Carsnat |
| 791 p2.01 | *Westrop* | Westroup |

We keep the cipher. *Perez* is clear in the cipher but counted as a hole, because the slip has another name.

## Count with the period slips (30 December 2026)
A word that stands in a clear copy of the same message counts as read (Daniel Bourdeau, issue #4889). The slips are such a copy for the cipher words only. The 21 holes and the rule were hashed first; a hole counts only when the slip has the same word at the same place, with its neighbours. 15 of the 21 count; they carry ° in the readings. Of 20 clean words drawn at random, 20 are the same on the slips.

- **791: 93 of 98 (0.949), one word under the bar.** *Comunicaciones* (p2.02) is on the slip, but the slip leaves out the next cipher word, so we did not count it. With it the letter would have 94 (0.959).
- **858: 116 of 117 (0.991).** The hole left is *compañías* (p1.17), which the slip shortens to *Cias*.

Table, rule and limits: [dudout/count-3012/](dudout/count-3012/). No second reader and no person has checked these decisions.

## What the cipher words say
- **791.** A plan of Daniel Martínez Herrera and Ramón Díaz, with "Don Félix" as chief. Martínez Herrera is to rise in the oil region. In the capital the communications, light and power are to be cut, and Tampico is to be isolated.
- **858.** The writer says a bomb was thrown at the American Embassy in the night "of the fourth to the fifth", with poor results, and that another device was then placed in the consulate. The letter also speaks of cutting off the city before the delegates leave, of attacks on the companies in Tampico, and of two bombs in churches.

This is what the letters say. We did not check any of it against other sources, and the people named were not looked up.

## Transcription doubts
- `T` (791, p2.05, LOFWK**T**W) - read: T; checked: image, decode, transcription; stem in the middle of the letter; see "Second copy"
- `Ñ` (858, p1.06, p1.17, p1.20 and p3.11) - read: Ñ = j; checked: image, decode, transcription; an N or n with the tilde added in ink
- `8` (858, p1.16, WDWKDI**8**CUWK) - read: 8 = y; checked: image, decode, transcription; struck over another sign, *Tantoyucan*
- `K` (791, p1.08, UI**K**DFIMWTIE) - read: K = n; checked: image, decode, transcription; overstruck, *controlados*

## Remaining gaps
- *Carsnas* (791, p2.03) - blocker: no-key-material; perhaps *Cárdenas*, a railway division, which is our guess
- *Perez* or *Hernández* (791, p2.13) - blocker: no-key-material; cipher and slip differ
- *diviciones se* (791, p2.03) - blocker: no-key-material; perhaps *divisiones de*; the period slip leaves out the first word
- *comunidaciones* (791, p2.02) and *compajias* (858, p1.17) - blocker: workable; *Comunicaciones* and *Cias* on the slips, for the maintainer to judge
- the typist's other faults, marked in the readings - blocker: no-key-material; both copies have the same letters; the words are on the slips
- no check by a person - blocker: workable; a person or another model that reads Spanish, with the images

## Escalation
- [ ] siblings: the other letters in this alphabet, listed in `mexico5`, were not gone through here
- [x] clear-pages: all images opened (791: 5, 858: 6), slips included
- [x] known-keys: found after the fact, in `mexico5`
- [x] print: see "Prior work", with what was not checked
- [x] key-rebuild: every sign that occurs has a value
- [x] retry: both letters copied a second time, blind
- [n/a] physical: the public scans are legible

## Images
CEHM's public viewer, no login. The page says "Todos los derechos reservados". The scans are linked, not copied; no image is in the repository.
