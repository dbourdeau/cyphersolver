# navarro1911: General Juan J. Navarro and the command at Chihuahua, three telegrams, December 1910 to February 1911

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/60, 61 and 62. Not catalogue entries. The scans are linked, not copied.

**Read.** 57 of 60 cipher words are sure (95.0 %), in three telegrams with one key. Each telegram passes the bar by itself.

| | Telegram | Groups | Cipher words | Sure | Restored or not read | Texts |
|---|---|---|---|---|---|---|
| t1 | 7 December 1910, Brig. Gen. Juan J. Navarro, Carretas, to the commander of the Zone, Chihuahua, urgent, XI/481.5/60, part 1, PDF pp. 162 and 163 | 43 | 9 | 8 | 1 | [reading](texts/t1_reading.md), [English](texts/t1_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_60_1.pdf#page=162) |
| t2 | 12 January 1911, Gen. Juan J. Navarro, C. Guerrero, to Gen. Juan A. Hernández, Chihuahua, no. 13, XI/481.5/61, part 2, PDF pp. 357 and 358 | 90 | 24 | 24 | 0 | [reading](texts/t2_reading.md), [English](texts/t2_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_61_2.pdf#page=357) |
| t3 | 14 February 1911, Gen. Juan J. Navarro, Samalayuca, to the commander of the 2nd Military Zone, Chihuahua, XI/481.5/62, part 3, PDF pp. 222 and 223 | 130 | 27 | 25 | 2 | [reading](texts/t3_reading.md), [English](texts/t3_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_62_3.pdf#page=222) |

A word is *sure* when every group in it gives the word with the letter in key.tsv. Words are counted as sent, with the spelling of the sender. *Hónrame comunicar a Ud.* (t3), one number (78), is counted as four words; the next word, *que*, has its own number (89). t1 and t3 have fewer than 40 cipher words, with one or two holes, so the short-text floor of the README is used for them.

## The sheets
**t1.** Telephone message of the State Government lines, in pencil, 92 words, with no name of a key. A small "s" in ink stands over the first group (42), which is its value; no other letters over or under the numbers. The third run is on p. 163.

**t2.** "Mensaje oficial" form of the federal telegraphs, by hand, two sheets; all the cipher is on the second. No name of a key. Dots in pencil under the groups, but no letters over or under the numbers.

**t3.** By hand on two "Mensaje oficial" forms, signed; all the cipher is on the first. No name of a key. No letters over or under the numbers.

## Key
Letters are on the numbers 1 to 44, in short groups without a visible order; from 45 on the numbers stand mostly for words. Full list, with the support of each value, in [key.tsv](key.tsv).

| Letters | Words |
|---|---|
| e 1-3, b 5-6, l 8-9, g 10, u 11-13, c 14-15, n 16, z 18, y 19-20, i 21-23, ch 24, m 25, d 27, f 28, a 29-31, h 32, ll 26, p 33, j 34, ñ 35, q 36, o 37-39, r 40, rr 17, t 41, s 42, v 43, x 44 | 50 *tropa*, 52 *coronel*, 68 *fuerza*, 73 *-ción*, 77 *pueblo*, 78 *Hónrame comunicar a Ud.*, 84 *revoltosos*, 89 *que*, 90 *Ud.*, 92 *por* |

The number 63 in t1 is taken as *Guerrero* from the sense of this telegram and of two others (60, part 1, PDF p. 141; 61, part 1, pp. 318-319). It has no period decipherment, so the word is counted as restored.

One telegram in this key with a period decipherment is headed "Clave General Navarro" (65, part 1, PDF p. 291). The maintainers had recovered the letters on 1 to 44 from the cipher alone on 23 December 2026 (see Prior work). Their list and this one give the same values wherever theirs has one. This table corrects the one in version 4 of the Zenodo record, which gave single letters to most numbers from 45 on.

## How it was found
Bernardo Montalvo rebuilt the table from other telegrams in this key that have a period decipherment: ten were aligned number by number on 25 December 2026. The three telegrams here have none, and only the value of 63 rests on sense alone.

## Test
- **Period decipherments.** Seven of those ten telegrams give their decipherment run by run. The key gives 1312 of their 1424 letters (92.1 %), over 1129 groups. The table was rebuilt from these same telegrams, so this shows how well it fits, and is not an independent test. Run by run in [verification/WITNESS.tsv](verification/WITNESS.tsv).
- **Shuffled keys.** Score of the three with the key: -2.234. Best of 2000 copies with the letters shuffled among the numbers in use, whole words left in place: -4.428. Details in [verification/MEASURE.txt](verification/MEASURE.txt).
- To repeat it: `python verification/key_test.py quijote.txt` (Python with numpy, a few seconds).

## Transcription doubts
- t1: 39 (first run, group 2) - read: 39, could be 37; checked: image, blind second reading, decode; both give the o of *sobre*
- t1: 63 (first run, group 6) - read: 63, clear; checked: image, blind second reading, decode; a code word with no pair of the time; the sense of this and two other telegrams asks for *Guerrero* (60_1 p. 162; 60_1 p. 141, "level road as far as 63"; 61_1 pp. 318-319), and the other places of the zone are spelled out in letters or written in clear
- t1: 17 (second run, group 3) - read: 17, could be 14; checked: image, blind second reading, decode; the note on PDF p. 164 writes the name *Barraganes*
- t3: 36 (second run, group 3) - read: 36, clear, could stand for 33; checked: image, blind second reading, decode; 33 gives the p of *reparación*
- t3: 15 (eleventh run, group 4) - read: 15, clear; checked: image, blind second reading, decode; it gives c, and *deber* needs e and b there, so one group is missing

## Limits
- The groups were read from the scans by an AI model. Another agent then read the sheets from the scans alone, without the transcription, the key or the reading; it was not given PDF p. 163 (28 groups of t1), and it found no difference in the rest. A third agent compared all 263 groups with the images, with the transcription at hand, and found none. All are models of the same family, so they can share an error. No person has checked the transcriptions or the readings.
- The persons and places are as the texts give them, and were not looked up.

## Remaining gaps
- Guerrero (t1) - blocker: no-key-material; a code word without a period decipherment
- reparación, deber (t3) - blocker: no-key-material; one or two letters each; the figures on the sheets do not give the word

## Escalation
- [x] siblings - two more telegrams in this key were edited and stay out: 60 part 1, PDF p. 312, which has three open words of 28, and 61 part 1, pp. 318-319, which has letters of the archive under the numbers. Others of the Zenodo record were not edited here: 60 part 1, p. 141; 65 part 1, p. 117; 83 part 1, p. 95; and the ten with a period decipherment
- [x] clear-pages - about eight pages on each side of every sheet were looked through for a clear copy; no full copy found. On the back of the second sheet of t1 (PDF p. 164) a note in red ink of 7 December says in clear that *Barraganes* is the least suitable point to spend the night, which confirms the place name in t1
- [x] known-keys - compared with diaz1911 and guerra1911; it is neither. It is the column key that the maintainers recovered (see Prior work)
- [ ] print - searched online in part, nothing found; several works were not available (see Prior work)
- [ ] key-rebuild - the letters are known but for 4 and 7; many code words are not
- [n/a] retry - the open places need the code list or are slips of the sender

## Prior work
The maintainers list "Gen. Juan J. Navarro and Gen. Hernández, column key, 7 to 15 December 1910" (60 vol. 1, PDF pp. 141, 162-163 and 312, among others) and "Navarro to Gen. Hernández, 1911" (62 vol. 3, PDF p. 222) as held (research/hunt_2026-12-23/mexico3 and mexico4); t1 and t3 are on those pages. Their note says that the letters on 1 to 44 were read from the cipher alone, with rr on 17 and 84 for the enemy, and gives running text of pp. 141 and 312; for p. 222 it says that the key was recovered. What this folder adds is the values of the words from 45 on, t2, and the full texts of the three. Searched on 25 Dec 2026 in this repository for t2: the shelfmark and the name; nothing found. Printed works and newspapers were searched online on 25 Dec 2026. The Spanish text of these telegrams was compared by program with the full text of, among others, M. A. Sánchez Lamego, *Historia militar de la Revolución mexicana en la época maderista*, vol. I, J. Barragán, *Historia del Ejército y de la Revolución Constitucionalista*, vols. I to III, R. Puente, *Pascual Orozco y la revuelta de Chihuahua* (1912), and *Papers Relating to the Foreign Relations of the United States, 1911*, and with 273 newspaper pages of the Hemeroteca Nacional Digital de México, 174 of them of 1910 and 1911. None of these telegrams was found. Most of these texts are OCR of poor quality, so this does not show that they are unpublished. Vols. II and III of Sánchez Lamego, the *Diario Oficial* of 1910 and 1911 and R. Narváez's book *Criptografía diplomática, política y militar en México (1813-1926)* (2019) were not available. Isidro Fabela's collection was searched only through its index (vol. XXVIII) in Google Books snippets. Not checked: DECODE and Cryptiana live, HCPortal. No claim of a first reading.

## Credit
Bernardo Montalvo (0xmontalvo), issue #3298: found the telegrams, transcription, key and readings, made with Claude (Anthropic). Zenodo, https://doi.org/10.5281/zenodo.25595075, CC BY 4.0.
