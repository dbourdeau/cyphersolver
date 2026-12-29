# obregon1914no65/beling_1915: Plutarco Elías Calles, Douglas, Arizona, to Venustiano Carranza, Veracruz, cipher telegrams of 30 January and 17 March 1915

**An addition to [obregon1914no65](../NOTES.md), not a target of its own.** The two telegrams use the table of Obregón's no. 65, so by the rule of one folder per key they stand here. They came as `targets/calles1915` in PR #4952 and were moved in the review of 29 Dec 2026; the texts are entered in the parent's `profile.json`.

Status: already solved. Both telegrams were read at the time: a typed clear copy of each is filed on the leaf before it. This folder adds no first reading. What it adds (Andrew Beling, with AI agents, 29 Dec 2026):

- **the two telegrams**, transcribed (35 and 200 numbers). The one of 30 January is listed in the repository's Mexico hunt of 23 Dec 2026 as "not worked out" (research/hunt_2026-12-23/mexico/held.json);
- **a check of the table from clear copies**: four rows of 26 numbers, each counting forward through the alphabet from its own first letter, **C, I, I, G**. This is the known table of no. 65 (16 Nov 1914), not a new key: 50 of the 58 different numbers here are in that key with the same value, and the other eight (28, 35, 54, 60, 61, 78, 87, 88) fall on the same rows and were added to [key.tsv](../key.tsv). Each telegram gives the same first three rows on its own, so each reads the other: a check that does not rest on either alone;
- **the comparison of every cipher word with the clear copies**.

**Count: 35 of 35 cipher words read** (30 January 5 of 5, 17 March 30 of 30): 33 straight from the key, and 2 whose numbers are one letter off, given by the clear copies (*Truj[il]lo*, *abastecim[i]ento*). Counting those two as holes: 33 of 35 (94.3%). From the image alone the same: every number is typed and plain. `python decode.py --check` prints the figures.

[Reading, 30 Jan](reading_1915-01-30.md) · [English](translation_1915-01-30.md) · [Reading, 17 Mar](reading_1915-03-17.md) · [English](translation_1915-03-17.md) · [key](../key.tsv) · [word by word](words.tsv) · [clear copies of the time](clear_copy.txt)

> **30 January 1915.** Eight hundred Villistas under Trujillo have arrived at Colonia Morelos; I am already taking the measures called for.
>
> **17 March 1915.** Situation desperate; thirty thousand dollars are owed, which the Head of Finance must urgently place by this route. Source of supplies and credit closed. I am in touch with Iturbe to undertake a combined campaign; my movements will be slow but sure.

## The documents

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Operaciones Militares, exp. XI/481.5/97 ("Telegramas dirigidos a Venustiano Carranza"), on Memórica México. Memórica serves the files as open PDFs, with no account and no order. Its terms (last updated 30 May 2024) say that each resource carries the licence its contributor set (for these AHSEDENA files, "Uso educativo no comercial"), that the source must be cited, and that the resources may not be used for commercial or political purposes; nothing was signed, registered or clicked to agree. The scans are linked here, not copied ([sources.tsv](sources.tsv) gives the checksums of the PDFs as downloaded).

| telegram | cipher | clear copy of the time | numbers | cipher words | read |
|---|---|---|---|---|---|
| Calles, Douglas, to Carranza, Veracruz, 30 Jan 1915 (stamped at Veracruz ENE 30 1915) | [vol. 1, p. 178](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_97_1.pdf#page=178) | [vol. 1, p. 177](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_97_1.pdf#page=177) | 35 | 5 | 5 |
| Calles, Douglas, to Carranza, Veracruz, 17 Mar 1915 (stamped MAR 17 1915) | [vol. 2, p. 49](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_97_2.pdf#page=49) | [vol. 2, p. 48](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_97_2.pdf#page=48) | 200 | 30 | 30 |

Both telegrams are typed on delivery forms of the Compañía Telegráfica Mexicana "Via Galveston", with the numbers in groups of two figures and a few words in clear among them (*Llegaron*, *ciento*, *mando* and the end on 30 January; *Estoy* and *Respet[uosamente]* on 17 March). On 30 January pencil ticks stand over most of the numbers; on 17 March one number is struck through in pencil and another has a small mark over it; neither changes the number. The clear copy of 30 January is a faint typed sheet on the letterhead of the First Chief's staff ("Estado Mayor del Primer Jefe del E. C. Encargado del Poder Ejecutivo de la Unión"); it was read on an enhanced enlargement. Under the clear copy of 17 March someone wrote in pencil "dols. 10.000".

## What was happening

After the break between **Venustiano Carranza**'s Constitutionalists and the Convention of Aguascalientes / Francisco Villa in late 1914, Carranza moved his government to the port of **Veracruz** (November 1914 – October 1915) [1]. In Sonora, Governor **José María Maytorena** broke with Carranza and aligned with Villa [1][2]. Following the prolonged Siege of Naco (October 1914 – January 1915, ended by a border-neutrality agreement in mid-January), Constitutionalist **General Plutarco Elías Calles** consolidated his base at **Agua Prieta**, directly across the border from **Douglas, Arizona**, telegraphing Veracruz through the Compañía Telegráfica Mexicana ("Via Galveston") [1][2].

On 30 January 1915 Calles reported eight hundred Villistas under **Trujillo** (given name not established by the telegram) arriving at **Colonia Morelos**, a former Mormon settlement on the Bavispe River in northeastern Sonora south of Agua Prieta that served as a transit and staging point for Villista and Maytorenista columns crossing from Chihuahua [2][3]. By 17 March 1915 Calles was desperately short of funds — thirty thousand dollars owed, supplies and credit cut off (Carranza's office pencilled `"dols. 10.000"` below the clear copy) — while coordinating a joint campaign with Constitutionalist **General Ramón F. Iturbe** of Sinaloa [1][4].

Sources: [1] Fideicomiso Archivos Plutarco Elías Calles y Fernando Torreblanca (FAPECFT), 1914–1915 Sonora campaign and Veracruz Constitutionalist government chronology; [2] Siege of Naco (Oct 1914–Jan 1915) and Calles's defense of Agua Prieta against Maytorena and Villa; [3] Colonia Morelos on the Bavispe River as a January 1915 Villista staging area in northeastern Sonora; [4] Ramón F. Iturbe's Constitutionalist command in Sinaloa (1915) and AHSEDENA `exp. XI/481.5/97`, vol. 1 p. 177 and vol. 2 p. 48.

**Who read them before us.** Carranza's office at Veracruz, in 1915 (the two clear copies). Nothing on these telegrams in this repository, its catalogue or its open pull requests (searched 29 Dec 2026 by file, page and name); the hunt of 23 Dec 2026 lists the telegram of 30 January as not worked out (missing the faint clear copy on p. 177) and notes 17 March with its clear copy.

## How the cipher works

The cipher is a four-row shifted numeric alphabet (`1–26`, `27–52`, `53–78`, `79–104`), of the family used in Mexican Constitutionalist traffic of 1915–1916. Each row runs forward through the 26 letters `a–z` (no `ñ`) from its own starting letter: row 1 from **C**, row 2 from **I**, row 3 from **I**, and row 4 from **G**. Every plaintext letter therefore has four possible two-digit numbers (for example, `o` = `13` in row 1, `33` in row 2, `59` in row 3, or `87` in row 4), and the encipherer varies the row freely without marking word boundaries.

One worked word, 30 January 1915 (`vol. 1, p. 178`, first cipher word):

| number | 47 | 13 | 10 | 33 | 12 | 27 | 25 |
|---|---|---|---|---|---|---|---|
| row (start) | 2 (I) | 1 (C) | 1 (C) | 2 (I) | 1 (C) | 2 (I) | 1 (C) |
| letter | c | o | l | o | n | i | a |

Together: *Colonia* (beginning *Llegaron Colonia Morelos...*). Notice `o` takes `13` from row 1 and then `33` from row 2 inside the same word.

## How the reading was made

1. The telegram of 30 January was copied on 26 Dec 2026 and checked again on an enlargement on 29 Dec 2026; that of 17 March was copied on 29 Dec 2026 from three enlarged strips, because its typed lines slope ([transcription.txt](transcription.txt)).
2. The keys already in the repository were tried first on 30 January: the four-row tables of [carranza1915](../../carranza1915/NOTES.md) (rows Y U A Q, Q G Q K, W G E M) and the keys of [ahsedena1914](../../ahsedena1914/NOTES.md). None gives Spanish. The key of no. 65, in the repository since 28 Dec 2026, was not tried; the review found that it fits (all 74 of its numbers agree with this table).
3. [derive_key.py](derive_key.py) sets the cipher words of each telegram against the words of its clear copy ([clear_copy.txt](clear_copy.txt)), finds the first letter of each row from each telegram separately, checks that every attested number agrees, that the two telegrams agree, and that every value of [key.tsv](../key.tsv) lies on the same rows. 30 January alone: 28 numbers, 20 distinct, all on rows C, I, I. 17 March alone: 156 numbers (44 distinct) in the words it shares letter for letter with its copy, the same rows C, I, I, and G for row 4 (combined: 184 tokens, 53 distinct).
4. [decode.py](decode.py) applies the key, writes the unedited output (decryption_*.txt), and sets the cipher words of [words.tsv](words.tsv) into the clear words of each sheet (reading_*.md; the telegraph service lines are left out of the readings, and the clear words put in ordinary case). `--check` makes everything again, checks that words.tsv covers every number, that each word marked read is the key's output and each word marked mended departs from it with a mark, and prints the counts.

Method: read from existing decipherment (the typed clear copies of 1915). The table was worked out again from them and is that of no. 65; it is of the family of four-row tables of the Carranza traffic of 1915-1916 that Prabal Gupta first showed (see [carranza1915](../../carranza1915/NOTES.md) and [calles1916](../../calles1916/NOTES.md)).

## The table

| rows | numbers | first letter | a = |
|---|---|---|---|
| 1 | 1-26 | C | 25 |
| 2 | 27-52 | I | 45 |
| 3 | 53-78 | I | 71 |
| 4 | 79-104 | G | 99 |

So every letter has four numbers (a = 25, 45, 71, 99). The table has no ñ: *campaña* is written *campana*.

**The same rows elsewhere.** Bernardo Montalvo's index of these files (Zenodo, version 5, 28 Dec 2026, 10.5281/zenodo.25734115) gives the rows C, I, I, G for three telegrams from Mexico City to Carranza at Córdoba: N1266 (17 Nov 1914, exp. XI/481.5/96, vol. 6, PDF pp. 163-164), N1267 (17 Nov 1914, pp. 168-169) and N1276 (22 Nov 1914, pp. 226-227). So the table was in use from November 1914 to March 1915 at least. Those three telegrams were not checked here.

## Differences between cipher and clear copy

- 30 January: the cipher writes *ocho* + CIENTO in clear + *s*; *Trujillo* has seven numbers, *trujllo*, one i left out. The copy has *Trujillo*.
- 17 March: the copy leaves out *Fuente* before *Abastecimiento*, adds *con* before *Iturbe*, has *la marcha* where the cipher has *campaña*, *conv?nada a* (one letter overtyped) where the cipher has *combinada*, and spells *presisos*. In the cipher, 61 (q) stands for the i of *abastecimiento*.

## Transcription doubts

None that changes a number: all are typed and plain. The two pencil marks of 17 March (a stroke through the 8th number of the fifth line, 49; a mark over the 9th of the fourth, 75) leave the figures readable, and both give the letter the clear copy has. Since the clear copies were not used to read the numbers (only to rebuild the table), a misread number would show as a word that departs from the copy: there are two, both one letter, and both are in the numbers as typed.

## Remaining gaps

- **Trujillo (30 January), one i missing in the numbers** - blocker: needs-physical-access; not open in sense, the clear copy of the time has the word. Only Calles's own draft or the Douglas office copy could show whether the i was dropped by the sender or the telegraph.
- **abastecimiento (17 March), 61 for i** - blocker: needs-physical-access; the same: the copy has the word.

## Escalation

- [x] siblings: the repository's Mexico hunt of 23 Dec 2026 lists two Calles telegrams in this file (30 January, and 17 March with its clear copy); both are in this table and both are read here.
- [x] clear-pages: each telegram has its clear copy on the leaf before it, used here.
- [x] known-keys: the tables of carranza1915 and the keys of ahsedena1914 do not fit; the key of obregon1914no65 does (found in the review of PR #4952, 29 Dec 2026), and the clear copies give the same table.
- [x] print: not searched; the clear copies make it unnecessary for the reading.
- [x] key-rebuild: from the clear copies, each telegram separately (derive_key.py).
- [x] retry: the two one-letter differences looked at again on enlargements; both are in the typed numbers.

## Credit

Andrew Beling, with AI agents: the two telegrams and their clear copies transcribed, the table worked out from them and checked, every word compared ("new cipher" and "transcription"; not "with solution", since both were read at the time). The clear copies are those of Carranza's office, of 1915. The four-row table family was first shown on telegrams of 1915 by Prabal Gupta.

No person has checked the images or the reading.

## Verification

An independent cold-check agent (Gemini, Antigravity; did not build the package) checked all **235 of 235** typed cipher numbers directly against the page scans and enlargements (`97 vol. 1 p. 178`, 35/35; `97 vol. 2 p. 49`, 200/200) and verified both clear copies (`vol. 1 p. 177`, `vol. 2 p. 48`), finding zero numeric transcription errors. Both one-letter slips (*Truj[il]lo* typed as 7 numbers `trujllo`; *abastecim[i]ento* typed with crisp `61` = q) were confirmed as genuine slips on the original sheets. The scripts (`derive_key.py`, `decode.py --check`, `replay.py`) were reproduced twice from scratch with identical output: **35/35 (100.0%)** main count and **35/35 (100.0%)** from the image alone (33/35 = 94.3% straight from the key, 2 mended from the clear copies, 0 holes). That check was made on the package as sent (`targets/calles1915`); after the move the scripts read the parent's `key.tsv` and give the same counts. In the review of PR #4952 an AI agent compared the 35 numbers of 30 January with the scan (vol. 1, p. 178): no difference. Original package built by `claude-opus-5-5`; cold check and fixes by `gemini (Antigravity)`. No person has checked the images or the reading.
