# Lt. Col. A. López Manzano to Gen. Cándido Aguilar, 16 February 1916 ("Clave 43") (`lopezmanzano1916`)

Status: read. 81 of 88 cipher words come straight from the key. Five more have a slip (Hernández, Lechuga, Carvallo, he, tenido) and are settled by Tejeda's own telegram, deciphered at the time. Two are not settled: *[l]os Lucero[s]*. So 86 of 88 words (97.7%).

Earlier key: Daniel Bourdeau recovered this key on 23 December 2026 and noted a draft reading (`research/hunt_2026-12-23/mexico/held.json`). The key here was found independently; this is not the first break.

Clear text of the time: Col. Adalberto Tejeda sent the same report to Gen. A. Millán from Chicontepec (stamped Veracruz, 14 February 1916). It is in another number key, and the letters are written over the numbers: same volume, PDF pp. 156-159. It has *varios gefes reaccionarios que últimamente se han rendido tales como los Hernández de Zacualpan actualmente con el Gral. Lechuga, Carvallo, Melo u otros de Tenango de Doria rendidos con el Gral. Azuara, así como los Márquez de Puebla*. Where this text has *[l]os Lucero[s]*, that sheet has a word we read, with doubt, as *por lusirua*; the name is open. Found by Tarruck Wheeler (issue #4746).

- **Catalogue:** `#13044`
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/317, vol. 1, PDF p. 171 (Memórica México).
- **Correspondents:** Lt. Col. A. López Manzano (Veracruz, relaying a 15 Feb telegram from Col. Adalberto Tejeda in Chicontepec) → Gen. Cándido Aguilar (Guadalajara, Jalisco).
- **Date:** 16 February 1916.
- **Cipher system:** Homophonic two-digit numerical substitution (01–99) with three-letter syllabic codes (`47 = que`, `84 = con`, `44 = con`, `87 = que`), interleaved with clear Spanish ("Clave 43").

## Coverage and verification

- **Transcription:** 436 two-digit cipher numbers across 5 runs, 54 distinct numbers; 54/54 mapped (two of them, `97` = *jefes* and `13` = *ll*, from the clear text of the time).
- **Historical geography:** All recovered proper names belong to the Huasteca Veracruzana / Sierra de Hidalgo theater around Chicontepec: Zacualpan, Tenango de Doria, Puebla, Col. Adalberto Tejeda, Gen. Lechuga, Gen. Azuara, and the Hernández, Carvallo, Melo, Márquez, and Lucero factions.
- **Mechanical replay:** `replay.py` reproduces the reading with 0.0% unmarked differences (`replay.json`, `replay.tsv`).
- **Statistical control:** `control.py` runs 5,000 length-preserving random permutations of the 53 mapped codes in `key.tsv` against the `es-modern` character 4-gram LM.
