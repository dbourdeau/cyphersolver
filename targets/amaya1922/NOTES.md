# amaya1922: three letters of Arturo A. Amaya, Havana, 1922

Status: **already solved** (deciphered in 1922, on the page). The published table gives 14 of 20 cipher words cleanly. Nearly all of them were already written on the letters at the time, so the content was known in 1922. The letter of 11 January was compared with the scan in the review of PR #4795 (an AI agent, grade B); the other two have no grade. No person has checked them.

CEHM-Carso, Mexico City, Fondo DCXXI (Archivo de Félix Díaz). Typed letters in clear; names and key words are in two-figure numbers. From lead 12919.

[Transcription](transcription.txt) · [key](key.tsv) · [notes of the time](glosses.tsv) · [checks](verification/) · readings and English in [texts/](texts/)

| Letter | Date | To | Clean cipher words | State |
|---|---|---|---|---|
| [DCXXI.3.322.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/3/322/1/DCXXI.3.322.1.0001.jpg) | 11 January 1922 | Félix Díaz | 7 of 8 | read, by the floor for short texts (1 hole) |
| [DCXXI.5.529.2](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/5/529/2/DCXXI.5.529.2.0001.jpg) | 5 July 1922 | Guillermo Rosas jr. | 2 of 5 | decoded, not read |
| [DCXXI.6.559.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/6/559/1/DCXXI.6.559.1.0001.jpg) | 5 August 1922 | Guillermo Rosas jr. | 5 of 7 | decoded, not read |

## Prior work
- **The table is not ours.** It is "Amaya-Lozano 1921" in `research/hunt_2026-12-23/mexico5/felicista_keys.py`, from Daniel Bourdeau's hunt of 23 Dec 2026, made from the marginal names of DCXXI.5.474.2, 3.286.1 and 6.532.1. That folder also reads other letters of Amaya and Lozano (3.242.1, 3.307.2, 5.474.2, 6.532.1). They are not repeated here. The table had no target folder of its own, so we made one under the rule "one key, one entry".
- **The three letters are glossed** in ink or pencil over almost every run.
- Searched on 28 Dec 2026, by shelfmark and by name: this repository (targets, research, catalogue, `research/leads.json`) and its pull requests. No reading found; the shelfmark stands in lead 12919 only. **Not checked for this piece:** DECODE by query, Cryptiana, HCPortal, Narváez's book of 2019. No claim of priority.

## What had no gloss
Two signs only: 09 comes three times in 3.322.1 and is glossed once ("G. Aldape"). The two bare places, "the juntas that 09 has held" and "the same 09 has been named provisional President", take the name from the first place and from the table's own comment ("G. A. (Garza Aldape)"). Nothing in these three letters stays without a value.

On 6.559.1 the pencil over two runs is very faint. Our second copy could not read *Gral Eguia* and saw another name for *Mantua*. The numbers give both words letter for letter, and DCXXI.6.532.1, read in `mexico5`, has both names.

## Key
One to four numbers for most letters; `$` stands for a first figure. Five values are added from the notes on these letters, each seen **once**: 03 = E. U., 12 = *cañón*, $7 = ñ, $8 = Pedro del Villar, 60 = *al*. Without them the clean words are 10 of 20. They are marked in [key.tsv](key.tsv) and nothing tests them.

## Test
[PROTOCOL.md](verification/PROTOCOL.md) was hashed before the script ran. It covers all eight letters of lead 12919 that were left, not only these three. **It is not blind:** the tables had been tried on a partial copy that same morning. Each table is used as published, against the period gloss, with 1000 permuted copies as control. The bar is 0.85, and 0.30 above the best permuted copy.

| Letter | Table | Letters | Agreement | Best permuted | |
|---|---|---|---|---|---|
| 3.322.1 | Amaya | 18 | 0.944 | 0.389 | pass |
| 5.529.2 | Amaya | 39 | 0.692 | 0.282 | **not passed** |
| 6.559.1 | Amaya | 24 | 0.833 | 0.292 | **not passed** |
| 4.406.1 | "Charles March 1922" (`mexico5`) | 15 | 0.933 | 0.267 | pass |
| 4.424.2 | Clave E ([servin1923](../servin1923/NOTES.md)) | 56 | 1.000 | 0.500 | pass |
| 6.537.2 | [seavell1923](../seavell1923/NOTES.md) | 103 | 1.000 | 0.359 | pass |
| 6.563.2 | seavell1923 | 18 | 0.944 | 0.500 | pass |

The two misses come from signs the table lacks (12, $7) and from the typist's slips. The three Amaya letters together score 0.790 against 0.222. No other of the eight tables comes near on them (best 0.128). So the table is the right one, but two letters fail the bar we had set, and we leave it so.

Letters of one writer against each other: a table made only from the glosses of the two other letters gives a value to 3 of 8 signs in 3.322.1 and 3 of 7 in 6.559.1. All six agree, which is too little to prove anything. 5.529.2 has no run of equal length.

Rerun: `python3 verification/test.py`, `python3 decrypt.py`.

## Second copy
Copied twice. The second copy was made by another agent of the same model family, from images on which the notes of the time were painted over, without key or first copy ([numbers](verification/second_copy/numbers.txt), [notes](verification/second_copy/glosses.txt)). All 283 signs of the eight letters agree (`verification/compare.py`). Of the notes, two of 49 could not be confirmed, both on 6.559.1.

## What the cipher words say
- **11 January 1922.** Garza Aldape works on his own account, wants to use carrancistas, and claims the backing of the government of the United States. After his juntas he has been named provisional President. A union of Pedro del Villar with Murguía would give great results.
- **5 July 1922.** A mountain gun costs 5000 dollars, machine guns 2000. There is no price yet for the projectiles.
- **5 August 1922.** General Eguía has left for Mantua, from where he means to set out. By his own account he is paying some men by the day.

This is what the letters say; it was not checked against other sources.

## Transcription doubts
- `39-69-15-13-50-52` (3.322.1, p1.08) - read: as typed, *murgia*; checked: image, decode, second copy. In ink, a 6 and a blotted figure stand above, with a stroke that puts them between 13 and 50. If this is 69 (= u), the word is *Murguía* with no slip. We count a hole
- `50-30-18` (6.559.1, p2.03) - read: 30; checked: image, second copy; a rust stain crosses the 0. 36 has no value
- `1540` (6.559.1, p2.01) - read: 15-40, typed without the hyphen; checked: image, second copy
- `$3` (5.529.2, p1.01) - read: $3 = p, where the word asks for n ($0); checked: image, second copy; the figure is clear, a slip of the typist

## Remaining gaps
- six slips of the typist (*murgia, moptaña, ammrlalladora, proyecties, delguns, indviduos*) - blocker: no-key-material; the gloss has the right word
- the five added values, one place each - blocker: too-short
- no check by a person - blocker: workable

## Escalation
- [ ] siblings: the other Amaya and Lozano letters of `mexico5` could be moved here; not done
- [x] clear-pages: all pages of the three letters opened
- [x] known-keys: eight tables of the Félix Díaz papers tried on each letter
- [ ] print: see "Prior work" for what was not checked
- [n/a] key-rebuild: every sign has a value
- [x] retry: numbers and notes copied a second time
- [n/a] physical: the public scans are legible

## Images
CEHM's public viewer, no login. The page says "Todos los derechos reservados". The scans are linked, not copied; no image is in the repository.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Arturo A. Amaya, Havana to Guillermo Rosas jr., New Orleans, 5 July 1922](https://www.ww1ciphers.com/m/15769) (his count: deciphered). 100% of his words stand without brackets; our key on our transcription gives 28% letter for letter. The rest depends on corrections or values we do not have from our own copy. State kept (decoded, not read).
