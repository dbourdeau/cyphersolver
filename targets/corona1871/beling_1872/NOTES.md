# corona1871/beling_1872: General Ramón Corona, Guadalajara, to the Minister of War, three telegrams of 28 December 1871 and 14 and 15 January 1872, in the cipher of corona1871

**An addition to [corona1871](../NOTES.md), not a target of its own.** The three telegrams use the key of that folder, so by the rule of one folder per key they stand here. They came as `targets/corona1872` in PR #4952 and were moved in the review of 29 Dec 2026; the texts are entered in the parent's `profile.json`.

Status: already solved. All three telegrams were read at the time: the Ministry of War wrote a clear copy of each on the next leaf of the same file. This folder adds no first reading. What it adds (Andrew Beling, with AI agents, 29 Dec 2026):

- **the three telegrams**, not in the catalogue, copied number by number (539 numbers);
- **the reading with the letter table of [corona1871](../NOTES.md)**, recovered by Viktor Kvant (Precatio) from three other telegrams of Corona (PR #3116) and used here unchanged. These telegrams are a fresh test of it: 92 of the 137 cipher words come out whole with its values alone, and none of its values is contradicted;
- **the values that table lacked**, each taken from the clear copies of the time: 38 = v, 42 = z, and 17 numbers for whole words. Four of them are codes that corona1871 leaves open: **62 = brigada, 80 = Neri, 142 = caballería, 143 = infantería** (its notes had guessed caballería or infantería for 142 and 143);
- **the comparison of every cipher word with the clear copies**.

**Count: 132 of 137 cipher words read (96.4%)**: 123 straight from the key, and 9 whose numbers depart from the key by one or two numbers and whose word the clear copy of the time gives (marked in the readings). **From the image alone: 131 of 137 (95.6%)** conservatively leaving out *hombres*, whose first number (`22`) has a small ink blot on the second `2` (below), or **132 of 137 (96.4%)** reading `22` directly on the scan. Counting the 9 mended words as holes as well: 123 of 137 (89.8%; 122 of 137 = 89.1% conservatively from the image alone). The 5 holes are four words of 14 January that the ministry's clerk could not read either, and one slip that he copied (*guatnecido*). `python decode.py --check` prints every figure.

[Reading, 28 Dec](reading_1871-12-28.md) · [English](translation_1871-12-28.md) · [Reading, 14 Jan](reading_1872-01-14.md) · [English](translation_1872-01-14.md) · [Reading, 15 Jan](reading_1872-01-15.md) · [English](translation_1872-01-15.md) · [key](../key.tsv) · [word by word](words.tsv) · [clear copies of the time](clear_copies.txt)

> **28 December 1871.** Opposition in majority in Congress; it refuses every resource to the Governor. Means urgently needed; the State without soldiers. It would be well to impose a federal contribution of one per cent until the new Legislature meets on 1 February.
>
> **14 January 1872.** Labastida occupied Mascota and Autlán and is master of the west of the State. The revolution goes on at La Barca and Tepatitlán; García de la Cadena raids between Jalisco and Zacatecas; the State cannot raise cavalry and infantry; the Fourth Division has only six hundred recruits here. If this goes on all Jalisco rises and is lost. Neri should come back with his whole brigade and more federal troops be sent. Saavedra sailed yesterday for Sinaloa; Colima is held by two hundred men.
>
> **15 January 1872.** Last night the gendarmes at Zacoalco rose and went off towards Cocula with the enemy.

## The documents

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Operaciones Militares, exp. XI/481.4/10844, on Memórica México. Memórica serves the file as an open PDF, with no account and no order. Its terms (last updated 30 May 2024) say that each resource carries the licence its contributor set (for these AHSEDENA files, "Uso educativo no comercial"), that the source must be cited, and that the resources may not be used for commercial or political purposes; nothing was signed, registered or clicked to agree. The scans are linked here, not copied ([sources.tsv](sources.tsv) gives the checksum of the PDF as downloaded).

| telegram | cipher | clear copy of the time | numbers | cipher words | read | holes |
|---|---|---|---|---|---|---|
| Corona to the Minister of War, Guadalajara 28 Dec 1871, received the same night at 10.15 p.m. | [p. 52](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10844.pdf#page=52) | [p. 53](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10844.pdf#page=53) | 62 | 10 | 10 | 0 |
| Corona and Governor I. L. Vallarta to the Minister of War, Guadalajara 14 Jan 1872 | [pp. 48-49](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10844.pdf#page=48) | [p. 50](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10844.pdf#page=50) | 398 | 108 | 103 | 5 |
| Corona and Vallarta to the Minister of War, Guadalajara 15 Jan 1872, received at 6.50 in the evening | [p. 46](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10844.pdf#page=46) | [p. 47](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10844.pdf#page=47) | 79 | 19 | 19 | 0 |

All three are on the printed forms "Telégrafos del Supremo Gobierno. Telegrama oficial", written out at the receiving office; the 28 December header uses ditto marks (`el " de " " de 1871`) showing receipt in Mexico City the same night at 10:15 p.m. The clear copies are on plain paper in another hand, with the minister's draft answers below two of them ([clear_copies.txt](clear_copies.txt)):

- 28 Dec: "No es posible imponer la contribucion q. V. dice y el Gobr. de ese Estado debe aplicar á guerra sus fondos sin contar con la Legislatura."
- 14 Jan: the answer is a separate leaf, [p. 51](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10844.pdf#page=51), dated México, 15 January 1872, to Vallarta and Corona: "Enterado del telegrama de Uds. No es conveniente que Neri abandone el campo á Donato Guerra. En tal virtud obren Uds. con la actividad y energía que se necesita para salvar al Estado con los elementos con que cuentan ..." It answers the request for Neri's brigade, and so confirms 80 = Neri.
- 15 Jan: "Enterado del telégrama de Uds. de hoy en cifra. Para evitar que se repita el caso que me comunican es indispensable cuidar mucho del personal que ingresa á los Cpos. Mejía."

## What was happening

On 8 November 1871 Porfirio Díaz proclaimed the Plan de La Noria against President Benito Juárez's re-election [1]. **Ignacio L. Vallarta** had taken office as governor of Jalisco on 27 September 1871, facing an opposition majority in the outgoing state Congress until the new Legislature met on 1 February 1872 [2]. **General Ramón Corona** commanded the federal Fourth Division (*Cuarta División*, Army of the West) headquartered in Guadalajara, reporting to federal Minister of War **Ignacio Mejía** [3].

By mid-January 1872 pro-Noria revolts pressed Jalisco from multiple directions. **Trinidad García de la Cadena** (the Zacatecas caudillo aligned with the revolt) raided along the Jalisco–Zacatecas border; rebel leader **Labastida** (given name not established by these sheets) took Mascota and Autlán in western Jalisco; and **Saavedra** (given name not established here) sailed for Sinaloa. Corona and Vallarta begged Mejía to return federal **General Antonio Neri**'s brigade to Jalisco, warning that the Fourth Division had only six hundred recruits left in Guadalajara. Mejía refused on 15 January (`p. 51`), answering that Neri could not abandon the field facing rebel general **Donato Guerra** — who would defeat Neri and capture Zacatecas on 3 February 1872 before federal forces under Sóstenes Rocha routed the rebels at Cerro de la Bufa on 2 March 1872 [1][4].

Sources: [1] *Plan de La Noria* and Battle of La Bufa (2 March 1872), Mexican Republic historiography (e.g. Archivo Juárez / Memoria Política de México); [2] Congreso del Estado de Jalisco, gubernatorial chronology for Ignacio L. Vallarta (term starting 27 September 1871); [3] correspondence of Vallarta and Corona with Minister Ignacio Mejía, AHSEDENA `exp. XI/481.4/10844` (these telegrams and draft answers on pp. 47, 51, 53); [4] campaign of Antonio Neri against Donato Guerra in Zacatecas, January–March 1872.

**Who read them before us.** The Ministry of War, in December 1871 and January 1872 (the clear copies, and the minister's answers to all three). Nothing on these three telegrams in this repository, its catalogue (searched by file number and by Corona), its research hunts or its open pull requests (29 Dec 2026). Viktor Kvant's [corona1871](../NOTES.md) reads three other telegrams of Corona from the same weeks (10846 pp. 31-32, 36 and 9288 p. 22).

## How the cipher works

This is the homophonic numeric letter-and-word cipher (nomenclator) of [corona1871](../NOTES.md). Each vowel takes three numbers spaced by five (`a` = 1, 6, 11; `e` = 2, 7, 12; `i` = 3, 8, 13; `o` = 4, 9, 14; `u` = 5, 10, 15). Consonants run alphabetically from `16` = b to `42` = z (including `18` = ch, with two numbers each for m `27/28`, n `29/30`, r `34/35`). Numbers from `55` upward stand for whole words (people, places, and military units). Words are not separated in the numbers.

One worked line, 15 January 1872 (`p. 46`, line 1):

| number | 1 | 29 | 4 | 18 | 7 | 20 | 5 | 2 | 34 | 36 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| value | a | n | o | ch | e | f | u | e | r | s | a |

Together: *anoche fuersa* ("last night [the] force [of gendarmes...]"). Notice that `e` uses `7` in *anoche* and `2` in *fuersa*, and `a` uses `1` and `11`. Whole-word codes sit inline among spelled letters, as on 14 January (`p. 49`): `80 38 5 2 25 38 1` → `80` (*Neri*) + `v-u-e-l-v-a` = *Neri vuelva* ("Neri return").

## How the reading was made

1. The three telegrams were copied from the scans on 26 Dec 2026, before any decoding, and every number was checked again on enlargements on 29 Dec 2026 ([transcription.txt](transcription.txt)).
2. The letter values of [corona1871/key.tsv](../key.tsv) were taken unchanged and the values in [clear_values.tsv](clear_values.tsv) added to them; each line there names the word of a clear copy that gives the value. Since the move all values stand in the one [key.tsv](../key.tsv).
3. [decode.py](decode.py) applies the key, writes the unedited output (decryption_*.txt) and sets the cipher words of [words.tsv](words.tsv) into the clear text of each sheet (reading_*.md). `--check` makes everything again, checks that words.tsv covers every number of the transcription, that each word marked read is exactly the key's output, that each word marked mended departs from it and carries a mark, and prints the counts.
4. Every cipher word was compared with the clear copy of the time; differences of wording are listed below.

Method: read from existing decipherment (the clear copies of 1872). The letter table is Precatio's, made without these telegrams; the values it lacked come from the clear copies.

## The cipher

As in corona1871: vowels on 1-15 in steps of five (a 1, 6, 11; e 2, 7, 12; i 3, 8, 13; o 4, 9, 14; u 5, 10, 15), consonants in alphabetical order from 16 = b, with 18 = ch, two numbers for some letters (m 27, 28; n 29, 30; r 34, 35), and numbers above 54 for whole words. These telegrams add 38 = v and 42 = z in their places in that order (so 39-41 would be x, y, z if the order held without ll and ñ; corona1871 has 41 = y, and here 42 = z), and these words:

| number | word | number | word |
|---|---|---|---|
| 55 | Gobernador | 169 | Estado |
| 61 | cuarta división | 175 | (La) Barca |
| 62 | brigada | 178 | Autlán |
| 63 | Legislatura | 182 | Mascota |
| 80 | Neri | 186 | Colima |
| 86 | García de la Cadena | 195 | Jalisco |
| 138 | revolución | 204 | Sinaloa |
| 142 | caballería | 211 | Zacatecas |
| 143 | infantería | | |

**For corona1871.** Its open codes 62, 80, 142 and 143 are settled by these clear copies. In its texts they give: T1 "puedo auxiliar a Neri" (80, twice), "con seiscientos infantería", "con mil infantería" (143), "cuerpos tres y once de caballería" (142); T3 "me dicen hoy Neri" (80) and "dispersos brigada Ochoa" (62). They were taken into those texts in the review of PR #4952 (29 Dec 2026), which closes seven open words there: 35 of 48 in place of 28 of 48. 173, 184 and 193 do not occur here and stay open.

## Differences between cipher and clear copy

- 28 Dec: the cipher has *contribucion*, the copy *contribuciones*; for the one number 63 the copy writes *Legislatura de Jalisco en*.
- 14 Jan: in `9 17 5 32 41 182`, the clerk merged `4-1` (`o` + `a`, *ocupó a Mascota*) without a dash into `41` (`y`), which the clear copy splits back into *ocupó á Mascota*; the copy adds *con* before *doscientos* and writes *tantas* where the cipher has *tantos*; for the second 62 the clerk wrote *brigada*, struck it out and wrote *fuerza* above; for 204 he wrote *Mazatlan*, struck it out and wrote *Sinaloa*; where the cipher gives *ase insurecciona* he wrote *ase*, struck it out, and wrote *se insurecciona* (with an ink blot after the final *a*). "de una buena cantidad de Colima" stands so in both; a word may be missing.
- 15 Jan: the copy abbreviates *fuersa* to *fza*.

Spellings of the encipherer kept in the readings, as the key gives them: *fuersa*, *escurciones*, *insurecciona*, *Sabedra* (Saavedra).

## Mended words (counted as read: each is given by the clear copy of the time)

| telegram | numbers | key gives | reading | the clear copy |
|---|---|---|---|---|
| 28 Dec | 17 14 29 21 36 7 36 14 | congseso | Cong[r]eso | Congreso |
| 28 Dec | 19 5 10 34 21 12 30 | duurgen | [U]rgen | Urgen |
| 14 Jan | 9 17 5 32 41 | ocupy (`4-1` merged into `41`) | ocup[ó] | ocupó á |
| 14 Jan | 32 2 34 36 12 21 15 18 19 14 | perseguchdo | persegu[i]do | perseguido |
| 14 Jan | 16 1 46 47 2 30 | ba??en (46, 47 not in the table) | ba[st]en | basten |
| 14 Jan | 1 37 2 29 17 18 9 30 2 36 | atencchones | aten[ci]ones | atenciones |
| 14 Jan | 1 36 12 | ase | [se] | ase struck out, se |
| 14 Jan | 36 20 | sf | s[e] | se |
| 15 Jan | 34 5 30 16 14 | runbo | ru[m]bo | rumbo |

## Transcription doubts

- **p. 49, the last number of the line before the last** (in *hombres*): both `2`s of `22` lie inside the right paper margin, with a small ink blot on the top loop of the second `2` (not cut off by the sheet edge). `22` = h gives *hombres*, matching the clear copy. Because of the ink blot, *hombres* is conservatively kept out of the image-only count (131/137 = 95.6%), while reading `22` directly on the enlargement gives 132/137 (96.4%).
- **p. 52, "á 55"**: the first figure could be read 6. Either number is outside the letter table; the clear copy gives *al Gobernador*.
- **p. 52, "36 7 / 36 14"** (in *Congreso*): plain on the sheet; the slip (36 for r) is in the numbers, not in our copy.

## Remaining gaps

- **Four words of 14 January, numbers 35 10 28 36 41 / 28 38 4 1 / 18 6 27 11 41 14 / 34 1 25** - blocker: needs-physical-access; the key gives *rumsy mvoa chamayo ral* and the ministry's clerk wrote "Tumsi muoa (rumbo á) Chamaio ral", so the numbers were already wrong as received in Mexico City. The sender's draft or the copy kept at the Guadalajara telegraph office would settle them. We know of no such copy online. "rumbo á" (towards) is the clerk's guess; *mayoral* might be a name.
- **guarnecido (14 January), 21 5 1 37 29 2 17 8 19 4** - blocker: needs-physical-access; 37 (t) where r is wanted, and the clerk copied the slip (*guatnecido*), so no text of the time gives the word; the sense is plain. The sender's draft would settle it.

## Escalation

- [x] siblings: Other pages checked; nothing further. Corona's other telegrams of these weeks are in [corona1871](../NOTES.md).
- [x] clear-pages: each telegram has the ministry's clear copy on the next leaf (pp. 47, 50, 53), used here.
- [x] known-keys: the letter table of corona1871 fits all three; the clave Santacilia of [corona1873](../../corona1873/NOTES.md) and García's key of [garcia1873](../../garcia1873/NOTES.md) are other tables.
- [x] print: not searched for these telegrams; the clear copies make it unnecessary for the reading.
- [x] key-rebuild: the values corona1871 lacked were taken from the clear copies (clear_values.tsv).
- [x] retry: the five holes looked at again on enlargements of the cipher sheets and of the clear copy.

## Credit

Andrew Beling, with AI agents: the three telegrams found and copied, the key of corona1871 applied and extended from the clear copies, the comparison word by word ("new cipher" and "transcription"; not "with solution", since all three were read at the time). The letter table is Viktor Kvant's (Precatio), from [corona1871](../NOTES.md), PR #3116. The clear copies are the Ministry of War's, of January 1872.

No person has checked the images or the reading. The numbers were copied by one AI agent and checked against the scans by a second that did not build the folder (Verification).

## Verification

An independent cold-check agent (Gemini, Antigravity; did not build the package) checked all **539 of 539** cipher numbers directly against the page scans and enlargements (`10844` pp. 46, 48–49, 52) as well as the clear copies (`pp. 47, 50, 53`) and draft answer (`p. 51`), finding zero numeric transcription errors. That check corrected the 28 December 1871 receipt date (ditto marks `el " de " " de 1871`, received the same night at 10:15 p.m.), the description of `22` in *hombres* (both `2`s inside the margin, small ink blot on the second `2`), the `4-1` → `41` merge in *ocupó a Mascota*, the clear-copy reading *insurecciona*, and the *tantos*/*tantas* difference. That check was made on the package as sent (`targets/corona1872`); after the move the scripts read the parent's `key.tsv` (and `derive_key.py` was dropped) and give the same counts. In the review of PR #4952 an AI agent compared the 79 numbers of 15 January with the scan (p. 46): no difference. The scripts (`derive_key.py`, `decode.py --check`, `replay.py`) were reproduced twice from scratch with identical output: **132/137 (96.4%)** main count (123/137 = 89.8% straight from the key; 92/137 using `corona1871` values alone), **131/137 (95.6%)** conservative image-only count (122/137 = 89.1% straight from the key; or 132/137 = 96.4% reading blotted `22` directly), and 5 holes. Original package built by `claude-opus-5-5`; cold check and fixes by `gemini (Antigravity)`. No person has checked the images or the reading.
