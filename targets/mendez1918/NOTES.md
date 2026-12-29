# mendez1918: General J. J. Méndez, Guadalajara, to the Ministry of War, three telegrams of August and September 1918 with the cartridge counts in cipher

Status: already solved (prior tentative reading of 10 August by Bernardo Montalvo; 21 and 30 September read at the time). Three telegrams of the Jefe de Operaciones of Jalisco and Colima give, in a four-row number table, only the number of cartridges spent or lost; the rest is in clear. Two of them (`vol. 2, p. 12` and `vol. 1, p. 113`) were read at the time (the ministry's decipherment of 21 September and a pencil note on 30 September survive in the same file) and are absent from Montalvo's Zenodo v5 index. For 10 August (`vol. 1, p. 54`), Bernardo Montalvo published a prior tentative reading with rows `H, I, ?, ?` (Zenodo `10.5281/zenodo.25734115`, `INDICE-GENERAL.csv` no. 418), found during our pre-PR prior-art check on 29 Dec 2026. What this folder adds (Andrew Beling, with AI agents, 29 Dec 2026): the two companion telegrams and their contemporary clear texts, the full four-row table `(H, I, L, L)` with rows 3 and 4 (`L, L`), which Montalvo's no. 418 leaves open as `?, ?`, taken from clear texts of the time, and an independent confirmation of Montalvo's tentative reading of 10 August. The same four rows `H, I, L, L` already stand in Montalvo's v5 for another telegram, N1847 (exp. XI/481.5/224, p. 42, G. Barrios to the Ministry of War, 24 January 1918, 13 numbers, tentative: *parque máusser*), so the rows themselves are not new here; what is new is the evidence for them. (Added in review, 29 Dec 2026.)

**Count: 12 of 12 cipher words read**: 11 straight from the key, and *cuatrocientos*, whose numbers lack the r, given by the decipherment of the time. **From the image alone: 10 of 12**, leaving out the two words that each stand on a number typed over another (below). These are short texts (4, 5 and 3 cipher words). `python decode.py --check` prints the figures.

[Reading, 10 Aug](reading_1918-08-10.md) · [English](translation_1918-08-10.md) · [Reading, 21 Sep](reading_1918-09-21.md) · [English](translation_1918-09-21.md) · [Reading, 30 Sep](reading_1918-09-30.md) · [English](translation_1918-09-30.md) · [key](key.tsv) · [word by word](words.tsv) · [clear texts of the time](clear_copies.txt)

> **10 August 1918.** Captain Duarte with troops of the 70th Battalion caught a band of fifty bandits at the rancho Las Peñitas and fought them for two hours ... *ciento setenta y cinco* (175) cartridges spent in that action.
>
> **21 September 1918.** Lieutenant Colonel Sánchez defeated González's bandits at Paso Mineral La Playa ... *seiscientos tres* (603) cartridges spent; in the attack on an escort of the 72nd Battalion, loss of *cuatrocientos* (400) cartridges and *seis maussers* (six Mausers).
>
> **30 September 1918.** Major Canizales fought the bandit Carrillo at El Fraile and San José ... *mil ochocientos cartuchos* (1,800 cartridges) spent.

## The documents

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Operaciones Militares, exp. XI/481.5/154 (two volumes), on Memórica México. Memórica serves the files as open PDFs, with no account and no order. Its terms (last updated 30 May 2024) say that each resource carries the licence its contributor set (for these AHSEDENA files, "Uso educativo no comercial"), that the source must be cited, and that the resources may not be used for commercial or political purposes; nothing was signed, registered or clicked to agree. The scans are linked here, not copied ([sources.tsv](sources.tsv) gives the checksums of the PDFs as downloaded).

| telegram | cipher | clear text of the time | numbers | cipher words | read |
|---|---|---|---|---|---|
| no. 7141, Guadalajara, 10 Aug 1918, to Gen. J. J. Ríos, Oficial Mayor | [vol. 1, p. 54](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_154_1.pdf#page=54) | none known | 19 | 4 | 4 |
| no. 9125, Guadalajara, 21 Sep 1918, to Gen. J. J. Ríos | [vol. 2, p. 12](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_154_2.pdf#page=12) | the ministry's decipherment, [vol. 1, p. 176](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_154_1.pdf#page=176) | 39 | 5 | 5 |
| Guadalajara, 30 Sep 1918, to the general in charge of the Ministry | [vol. 1, p. 113](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_154_1.pdf#page=113) | pencil note on the same sheet | 23 | 3 | 3 |

All three are typed sheets on the letterhead "Jefatura de Operaciones del Estado (de los Estados) de Jalisco y Colima. Telegrama", signed "Gral. J. O. [Jefe de Operaciones] J. J. Méndez", with the numbers joined by hyphens in the middle of the clear text. The decipherment of 21 September is a typed sheet headed "Guadalajara, Jal. 21 de Septiembre de 1918.- Gral. J. J. Ríos. 9125.-" and signed "Descifró Tte. del Razo"; it gives the whole telegram in clear, the counts written out ("seis cientos tres cartuchos", "cuatrocientos cartuchos 7mm., y seis mausser"). On the sheet of 30 September another hand wrote in pencil "Mil ochocientos cartuchos."

## What was happening

In 1918, under President Venustiano Carranza's Constitutionalist government, the Mexican army operated regional military commands (*Jefaturas de Operaciones Militares*) tasked with pacifying remaining Villista factions and local armed bands (*gavillas* / *bandoleros*) [1]. **General José Juan (J. J.) Méndez** served as *Jefe de Operaciones Militares* for Jalisco and Colima from headquarters in Guadalajara [1][2], reporting to the Ministry of War in Mexico City — headed by **General Juan José Ríos** as *Oficial Mayor encargado del Despacho de la Secretaría de Guerra y Marina* (April 1918 – September 1919) [3] — and copying senior regional commander **General Manuel M. Diéguez** ("La Piedad, Mich. o donde se halle" on 30 September) [4].

The three telegrams (10 August, 21 September, and 30 September 1918) are routine operational reports (*partes de novedades*) covering field engagements across Jalisco and Colima against armed bands led by González, Juan Rosas, Sánchez Gómez, and Carrillo [4]. To keep ammunition expenditure and weapon losses off open telegraph wires, Méndez's office sent the narrative in clear and enciphered only the counts of 7 mm cartridges spent or lost (175, 603, 400, and 1,800) and six captured Mauser rifles.

Sources: [1] Constitutionalist *Jefaturas de Operaciones Militares* in Jalisco and Colima (1918), Mexican Revolutionary military history (Senado de la República / UNAM historical records); [2] service record of General José Juan Méndez (Jefe de Operaciones in Jalisco and Colima, 1918); [3] Juan José Ríos as *Oficial Mayor encargado del Despacho de la Secretaría de Guerra y Marina*, April 1918 – September 1919 (UNAM / Archivo Histórico records); [4] AHSEDENA `exp. XI/481.5/154`, vol. 1 pp. 54, 113, 176 and vol. 2 p. 12.

**Who read them before us.** The Ministry of War read 21 and 30 September in 1918 (above); neither telegram appears in Montalvo's Zenodo v5 index. For 10 August (`vol. 1, p. 54`), no contemporary decipherment was found in the file, but our pre-PR prior-art check on 29 Dec 2026 found that **Bernardo Montalvo** published a prior tentative reading of it in Zenodo v5 (`10.5281/zenodo.25734115`, `INDICE-GENERAL.csv` no. 418, `RESTO-18-154_1-p054`: 19 groups, `cuatro alfabetos corridos, filas H,I,?,?`, `tentativo`, `p = 0.0005`). Our two companion telegrams give rows 3 and 4 (`L, L`) and independently confirm Montalvo's tentative reading of 10 August. Montalvo's N1847 (13 numbers, tentative) already has the rows `H, I, L, L`; it was not used here. Nothing on these telegrams in this repository, its catalogue or its open pull requests (searched 29 Dec 2026 by file, page and name). Montalvo also read a 1919 telegram to Méndez in a table of the same family, the "Clave Méndez" (rows Y, E, F; [ahsedena1914](../ahsedena1914/NOTES.md), 155 p. 90); its rows do not fit these.

## How the cipher works

The cipher is a four-row shifted numeric alphabet (`01–26`, `27–52`, `53–78`, `79–100`, with `00 = 100`), of the same Mexican military family as [carranza1915](../carranza1915/NOTES.md) and [obregon1914no65](../obregon1914no65/NOTES.md). Each row runs forward through `a–z` (26 letters, no `ñ`) from its own starting letter: row 1 from **H**, row 2 from **I**, row 3 from **L**, and row 4 from **L**. Every letter has up to four two-digit codes (for instance `o` = `08` in row 1, `33` in row 2, `56` in row 3, or `82` in row 4), joined by hyphens with no spaces between words.

One worked word, 10 August 1918 (`vol. 1, p. 54`, first cipher word):

| number | 22 | 02 | 24 | 07 | 13 | 33 |
|---|---|---|---|---|---|---|
| row (start) | 1 (H) | 1 (H) | 1 (H) | 1 (H) | 1 (H) | 2 (I) |
| letter | c | i | e | n | t | o |

Together: *ciento* ("one hundred"), opening the phrase *ciento setenta y cinco* (175 cartridges spent).

## How the reading was made

1. The telegram of 10 August was copied on 26 Dec 2026 before any decoding, and checked again on an enlargement; the two others were copied on 29 Dec 2026 ([transcription.txt](transcription.txt)).
2. Montalvo's Clave Méndez (rows Y, E, F, with each of the 26 letters for row 4) gives no Spanish on 10 August.
3. The whole file (vol. 1, 273 pages; vol. 2, 15 pages) was read by machine (the macOS text recogniser) and searched for runs of numbers and for "descifr", "clave", "cifra" and Méndez's name. That found the telegrams of 21 and 30 September and the decipherment of 21 September. Other pages checked; nothing further.
4. [derive_key.py](derive_key.py) sets the cipher words of 21 and 30 September against the clear texts of the time ([clear_copies.txt](clear_copies.txt)): 48 numbers, 27 distinct, all fall on four rows of 26 counting forward from H, I, L and L. The two doubtful numbers, *cuatrocientos* (12 numbers for 13 letters) and the final s of *maussers* (the decipherment has *mausser*) are left out of the derivation.
5. [decode.py](decode.py) applies the table to all three, writes the unedited output (decryption_*.txt) and sets the cipher words of [words.tsv](words.tsv) into the clear text (reading_*.md). `--check` makes everything again, checks that words.tsv covers every number, that each word marked read is the key's output and the mended word departs from it with a mark, and prints the counts.

**The test reading of 10 August.** Its 19 numbers are not used to build the table. With it they give *ciento setenta y cinco*, "consumiéndose dicha acción ciento setenta y cinco cartuchos 7 m." Before the other telegrams were found, a search over every Spanish number written out in words from 1 to 19,999 had found that phrase the only one whose letters fit the 19 numbers under any table of this kind (its numbers use only rows 1 and 2, which it puts at H and I); the table from the other two telegrams has the same two rows. That order rests on our working notes; it was not frozen.

Method: key recovered based on adjacent plaintext (the clear texts of two telegrams in the same file), applied to the third. The table family is that of the Mexican military traffic of 1915-1919, first shown by Prabal Gupta ([carranza1915](../carranza1915/NOTES.md)).

## The table

| row | numbers | first letter | a = |
|---|---|---|---|
| 1 | 01-26 | H | 20 |
| 2 | 27-52 | I | 45 |
| 3 | 53-78 | L | 68 |
| 4 | 79-100 (00 = 100) | L | 94 |

## Transcription doubts

- **21 September, first run, 11th number** (in *seiscientos*): typed over, a 3 and a 5 one on the other: 37 or 57. 37 = s gives *seiscientos*; 57 = p gives *seiscientop*. Entered as 37, a doubtful sign settled by context; the decipherment of the time has *seis cientos*. Left out of the count from the image alone.
- **21 September, second run, 2nd number** (in *cuatrocientos*): the first figure is typed over: 64 or 14 (and less likely 04). 14 = u gives *cuat-*; 64 = w. Entered as 64, the figure on top; the word is mended in any case (no r in the numbers) and given by the decipherment. Left out of the count from the image alone.
- **21 September, first run, between the 5th and 6th numbers**: a stray mark like a 1 over the hyphen ("22-27"); read as a hyphen. 22 27 = c i, as *seiscientos* needs.

## Remaining gaps

- **cuatrocientos (21 September): no r in the numbers, and its 2nd number typed over** - blocker: needs-physical-access; not open in sense, the ministry's decipherment has the word. Only the Guadalajara office's own draft could show what was meant to be sent.

## Escalation

- [x] siblings: the whole file read by machine and searched (above); the two other telegrams in this table are read here. Other pages checked; nothing further.
- [x] clear-pages: the decipherment of 21 September and the pencil note of 30 September, used to build the table. None for 10 August.
- [x] known-keys: Montalvo's Clave Méndez of 1919 (Y, E, F) does not fit; the tables of [carranza1915](../carranza1915/NOTES.md) were not needed once the clear texts gave the rows.
- [x] print: not searched.
- [x] key-rebuild: from the clear texts (derive_key.py).
- [x] retry: the two typed-over numbers looked at again on enlargements.

## Credit

Andrew Beling, with AI agents: found and transcribed the two companion telegrams not in Montalvo v5 (21 and 30 September) and their contemporary clear texts, rebuilt the full four-row table `(H, I, L, L)` completing rows 3 and 4 (`L, L`), and independently confirmed 10 August ("new cipher", "key corrected", and "transcription"; final role assignment left to the maintainers). **Bernardo Montalvo** published a prior tentative reading of 10 August 1918 with rows `H, I, ?, ?` (Zenodo `10.5281/zenodo.25734115`, `INDICE-GENERAL.csv` no. 418), and his reading of the 1919 Clave Méndez led us to test this table family. The clear texts of 21 and 30 September are the Ministry of War's, of 1918 (decipherment by Lieutenant del Razo). Prabal Gupta first showed the four-row table family.

No person has checked the images or the reading.

## Verification

An independent cold-check agent (Gemini, Antigravity; did not build the package) checked all **81 of 81** cipher numbers directly against the page scans and enlargements (`154 vol. 1 p. 54`, 19/19; `154 vol. 2 p. 12`, 39/39; `154 vol. 1 p. 113`, 23/23) as well as the ministry decipherment (`vol. 1 p. 176`) and the pencil note (`p. 113`), finding zero numeric transcription errors. Both overtyped numbers on 21 September (`37`/`57` in *seiscientos*, `64`/`14` and missing `r` in *c[u]at[r]ocientos*) and the handwritten telegram number `No. 9467` on 30 September were confirmed on the images. The cold check also ran an exhaustive search (`numsearch.py`) over all Spanish number words from 1 to 19,999, independently confirming that *ciento setenta y cinco* (175) is the unique Spanish number matching the 19 tokens of 10 August under any four-row Caesar table. The scripts (`derive_key.py`, `decode.py --check`, `replay.py`) were reproduced twice from scratch with identical output: **12/12 (100.0%)** main count (11/12 = 91.7% straight from the key, 1 mended from the ministry decipherment, 0 holes) and **10/12 (83.3%)** from the image alone (excluding the two words on overtyped signs on 21 September). Original package built by `claude-opus-5-5`; cold check and fixes by `gemini (Antigravity)`. No person has checked the images or the reading.
