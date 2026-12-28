# Lt. Col. A. López Manzano to Gen. Cándido Aguilar, 16 February 1916 ("Clave 43") (`lopezmanzano1916`)

Status: **in progress** (`read in part`: 82 of 89 cipher words exact = **92.1%**, 7 holes under README Conventions — below the 95% word-level read bar because of 7 marked clerk-slip words in mechanical replay; 436 of 436 cipher tokens = **100%** mapped across all 54 distinct codes; 5,000-trial length-preserving permutation control on `es-modern` 4-gram LM: `Z = +8.76`, `0/5000`).

- **Catalogue:** `#13044`
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/317, vol. 1, PDF p. 171 (Memórica México).
- **Parallel contemporary decipherment in the same volume:** Col. Adalberto Tejeda's original telegram from Chicontepec to Gen. A. Millán (stamped Veracruz, 14 February 1916; López Manzano's 16 Feb relay calls it "telegrama de ayer") is filed in the same volume on **PDF pp. 156–159** (stamped 148–151), enciphered in a different number key with contemporary handwritten plaintext letters written above the numbers. Located by Tarruck Wheeler (`@Tarrucks`, issue `#4746`, CC BY 4.0) and visually inspected on pp. 156–159 to confirm `97 = jefes` (p. 156: *varios gefes reaccionarios*), `13 = ll` (p. 157: *carvallo*), and `de que po[r] Lucero [y] por conducto de los citados individuos` (p. 159: *de que por [lusirua] y por conducto de los citados individuos*).
- **Correspondents:** Lt. Col. A. López Manzano (Veracruz, relaying Col. Adalberto Tejeda's 14 Feb telegram from Chicontepec) → Gen. Cándido Aguilar (Guadalajara, Jalisco).
- **Date:** 16 February 1916.
- **Cipher system:** Homophonic two-digit numerical substitution (01–99, "Clave 43") with three-letter syllabic codes (`47 = que`, `84 = con`, `44 = con`, `87 = que`), one digraph (`13 = ll`), and one whole-word nomenclator code (`97 = jefes`), interleaved with clear Spanish.

## Prior Work & Credits

- **Project key & draft (`#13044`, 23 Dec 2026):** `catalogue.json` `#13044` (`vetting.key_held`) records that Daniel Bourdeau / the project had already recovered a key on 23 December 2026 and held a draft reading. This folder is an independent re-solution and full write-up (`first_break: false`).
- **Tarruck Wheeler (`@Tarrucks`, issue `#4746`, CC BY 4.0):** Located Tejeda's contemporarily deciphered telegram on PDF pp. 156–159 of the same volume, settling `97 = jefes`, `13 = ll` (*Carvallo*), the 14 Feb 1916 date on Tejeda's sheet, and `por … [y] por conducto`.
- **Brice Dudout (`@bdudout`, PR `#4703` review):** Noted the `de que po[r] Lucero [y] por conducto` reading, catalogue `#13044` prior work, and the README Conventions 95% word-level read bar.

## Coverage and verification

- **Transcription & key:** 436 two-digit cipher numbers across 5 runs, 54 distinct numbers; all 54/54 distinct numbers mapped (`436/436` tokens = 100%).
- **Historical geography:** All recovered proper names belong to the Huasteca Veracruzana / Sierra de Hidalgo theater around Chicontepec: Zacualpan, Tenango de Doria, Puebla, Col. Adalberto Tejeda, Gen. Lechuga, Gen. Azuara, and the Hernández, Carvallo, Melo, Márquez, and Lucero factions.
- **Mechanical replay:** `docs/_replay.py --check` reproduces the reading with `0.0%` unmarked differences (`82/89` cipher words exact = `92.1%`, `7` marked words, `428/436` units exact = `98.2%`, `8` marked units; `replay.json`, `replay.tsv`).
- **Statistical control:** `control.py` runs 5,000 length-preserving random permutations of the 54 mapped codes in `key.tsv` against the `es-modern` character 4-gram LM: real = `-2.127036`, null mean = `-5.396815 ± 0.373329` (max `-4.213646`), **`Z = +8.76`**, **`0/5,000`** exceedances (`p = 0.0002`).

## Remaining gaps

- Under README Conventions (19 Nov 2026), every word containing a corrected or supplied letter counts as a hole unless a period key survives. Seven of the 89 cipher words (`7.9%`) carry marked clerk slips relative to the mechanical key output (`Hern[á]ndez`, `Le[c]huga`, `Car[v]allo`, `h[e]`, `[t]enido`, `po[r]`, `[y]`), leaving the exact word share at `82/89` (`92.1%`), below the `95%` read bar (blocker: `no-key-material` — no period copy of Clave 43 survives to invoke the one-digit slip exception).

## Escalation

- [x] Checked `dbourdeau/cyphersolver` `catalogue.json` (`#13044`, `vetting.key_held`, 23 Dec 2026) and issue `#4746` (`@Tarrucks`).
- [x] Visually inspected Col. Adalberto Tejeda's original telegram with contemporary handwritten decipherment on AHSEDENA `XI/481.5/317` vol. 1, PDF pp. 156–159 (stamped 148–151), confirming `97 = jefes`, `13 = ll` (*Carvallo*), and `de que po[r] Lucero [y] por conducto`.
- [x] Verified mechanical replay (`0.0%` unmarked diff, `82/89` exact = `92.1%`) and 5,000-trial `es-modern` 4-gram permutation control (`Z = +8.76`, `0/5000`).
