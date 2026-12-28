# Lt. Col. A. López Manzano to Gen. Cándido Aguilar, 16 February 1916 ("Clave 43") (`lopezmanzano1916`)

- **Catalogue:** `#13044`
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/317, vol. 1, PDF p. 171 (Memórica México).
- **Correspondents:** Lt. Col. A. López Manzano (Veracruz, relaying a 15 Feb telegram from Col. Adalberto Tejeda in Chicontepec) → Gen. Cándido Aguilar (Guadalajara, Jalisco).
- **Date:** 16 February 1916.
- **Cipher system:** Homophonic two-digit numerical substitution (01–99) with three-letter syllabic codes (`47 = que`, `84 = con`, `44 = con`, `87 = que`), interleaved with clear Spanish ("Clave 43").

## Coverage and verification

- **Transcription:** 436 two-digit cipher numbers across 5 runs, 54 distinct numbers; 53/54 distinct numbers mapped (435/436 tokens = 99.8%; only the single opening token `97` before *reaccionarios* is left open).
- **Historical geography:** All recovered proper names belong to the Huasteca Veracruzana / Sierra de Hidalgo theater around Chicontepec: Zacualpan, Tenango de Doria, Puebla, Col. Adalberto Tejeda, Gen. Lechuga, Gen. Azuara, and the Hernández, Carbajo, Melo, Márquez, and Lucero factions.
- **Mechanical replay:** `replay.py` reproduces the reading with 0.0% unmarked differences (`replay.json`, `replay.tsv`).
- **Statistical control:** `control.py` runs 5,000 length-preserving random permutations of the 53 mapped codes in `key.tsv` against the `es-modern` character 4-gram LM.
