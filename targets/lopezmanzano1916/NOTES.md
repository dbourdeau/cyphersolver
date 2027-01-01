# Lt. Col. A. López Manzano to Gen. Cándido Aguilar, 16 February 1916 ("Clave 43") (`lopezmanzano1916`)

Status: read in part (every gap is blocked from outside). Two telegrams: 16 February 1916, 80 of 89 cipher words, read; 13 March 1916, 19 of 26, read in part (see "Added on 1 January 2027"). In the first 80 of 89 cipher words come straight from the key. Nine have a slip (últimamente (first time), Hernández, Lechuga, Carvallo, he, tenido, por, y, individuos); all but the first are confirmed by Tejeda's own telegram, deciphered at the time (PDF pp. 156-159). All 436 numbers have a value. Permutation control: `Z = +8.76`, `0/5000`.

Class since 1 Jan 2027: **read in part**. By the thresholds of README Conventions the telegram of 16 February is read (at least 75% of the cipher words), and the one of 13 March, added the same day, is read in part; a folder takes the state of its lowest text. Lines that cite the 95% bar are older.

- **Catalogue:** `#13044`
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/317, vol. 1, PDF p. 171 (Memórica México).
- **Parallel contemporary decipherment in the same volume:** Col. Adalberto Tejeda's original telegram from Chicontepec to Gen. A. Millán (stamped Veracruz, 14 February 1916; López Manzano's 16 Feb relay calls it "telegrama de ayer") is filed in the same volume on **PDF pp. 156–159** (stamped 148–151), enciphered in a different number key with contemporary handwritten plaintext letters written above the numbers. Located by Tarruck Wheeler (`@Tarrucks`, issue `#4746`, CC BY 4.0) and visually inspected on pp. 156–159 to confirm `97 = jefes` (p. 156: *varios gefes reaccionarios*), `13 = ll` (p. 157: *carvallo*), and `de que po[r] Lucero [y] por conducto de los citados individuos` (p. 159: *de que por [lusirua] y por conducto de los citados individuos*).
- **The key of Tejeda's telegram is Bernardo Montalvo's**, not a new one: four alphabets, rows J, Y, K, D (01 = j, 27 = y, 53 = k, 79 = d), published in `CONTROL.csv` of Zenodo 10.5281/zenodo.25595075 (v4, December 2026, CC BY 4.0), where 426 letters were compared and 0.915 agree. Brice Dudout, with Claude, tested it on 29 December 2026 (issue #4897). A key made only from the pencil letters of pp. 156-157 (38 numbers) gives 206 of the 228 letters of pp. 158-159 (0.904; best of 200 shuffled keys 0.228). With the four rows it is 222 of 228; the fourth row rests on two numbers there. One model reader, not blind; the figures are his and were not run again here.
- **Correspondents:** Lt. Col. A. López Manzano (Veracruz, relaying Col. Adalberto Tejeda's 14 Feb telegram from Chicontepec) → Gen. Cándido Aguilar (Guadalajara, Jalisco).
- **Date:** 16 February 1916.
- **Cipher system:** Homophonic two-digit numerical substitution (01–99, "Clave 43") with three-letter syllabic codes (`47 = que`, `84 = con`, `44 = con`, `87 = que`), one digraph (`13 = ll`), and one whole-word nomenclator code (`97 = jefes`), interleaved with clear Spanish.

## Prior Work & Credits

- **Project key & draft (`#13044`, 23 Dec 2026):** `catalogue.json` `#13044` (`vetting.key_held`) records that Daniel Bourdeau / the project had already recovered a key on 23 December 2026 and held a draft reading. This folder is an independent re-solution and full write-up (`first_break: false`).
- **Tarruck Wheeler (`@Tarrucks`, issue `#4746`, CC BY 4.0):** Located Tejeda's contemporarily deciphered telegram on PDF pp. 156–159 of the same volume, settling `97 = jefes`, `13 = ll` (*Carvallo*), the 14 Feb 1916 date on Tejeda's sheet, and `por … [y] por conducto`.
- **Brice Dudout (`@bdudout`, PR `#4703` review):** Noted the `de que po[r] Lucero [y] por conducto` reading, and the prior work in catalogue `#13044`.

## Two more telegrams in Clave 43

`jara1916/` holds two telegrams of General Heriberto Jara to General Cándido Aguilar, 4 and 6 May 1916, in the same key (Brice Dudout, pull request #5776). They were deciphered at the time.
`key_clave43.tsv` is the one table for all texts of the folder; `key.tsv` stays the table of the telegram on p. 171. The new telegrams change 43 and 83 to *para* and add 41 and 81 (x), 25 (ñ), 21 (j), 23 (ll) and 52 (q).
Here 83 = *para* would give *pertrechos para volverse a levantar*, which is better Spanish than *pertrechos y volverse*. In *parque [83] pertrechos* and *individu[43]s* the new values do not help. The reading was not changed, because nobody has looked at the image again.

## Coverage and verification

- **Transcription & key:** 436 two-digit cipher numbers across 5 runs, 54 distinct numbers; all 54/54 distinct numbers mapped (`436/436` tokens = 100%).
- **Historical geography:** All recovered proper names belong to the Huasteca Veracruzana / Sierra de Hidalgo theater around Chicontepec: Zacualpan, Tenango de Doria, Puebla, Col. Adalberto Tejeda, Gen. Lechuga, Gen. Azuara, and the Hernández, Carvallo, Melo, Márquez, and Lucero factions.
- **Mechanical replay:** `docs/_replay.py --check` reproduces the reading with `0.0%` unmarked differences (the tool counts `82/89` cipher words exact and `7` marked; it passes over the extra letters in *últimam[e]nte* and *indiv[i]duos*, so the count is `80/89` = `89.9%` with `9` holes; `428/436` units exact = `98.2%`, `8` marked units; `replay.json`, `replay.tsv`).
- **Statistical control:** `control.py` runs 5,000 length-preserving random permutations of the 54 mapped codes in `key.tsv` against the `es-modern` character 4-gram LM: real = `-2.127036`, null mean = `-5.396815 ± 0.373329` (max `-4.213646`), **`Z = +8.76`**, **`0/5,000`** exceedances (`p = 0.0002`).

## Slips settled by the clear copy

Nine words carry a slip against the key. In two of them the sheet repeats letters: *últimam[e]nte* (first time) and *indiv[i]duos*. The second stands in Tejeda's telegram (p. 159); the first was not noted there. The other seven also stand in Tejeda's telegram, with the letters written over the numbers: *Hernández*, *Lechuga*, *Carvallo*, *he tenido* (written in clear at the foot of p. 158), *por* (written in clear on p. 159) and *y* (16 on p. 159, between the name and *por conducto*). They keep their brackets in `reading.md` and count as holes, because Tejeda's telegram is a parallel text and not a copy (see Remaining gaps). The name is *Lucero* by the key; the letters on p. 159 look like *lusirua*, or close to it.

**Compared with the scan** (review of PR #4703, an AI agent, 28 December 2026): 404 of the 436 numbers on p. 171, no difference.

## Transcription doubts

- none: 404 of the 436 numbers on p. 171 were compared with the scan by an AI agent (review of PR #4703) and none differs. The doubt about the name *Lucero* is on the other sheet: the pencil letters on Tejeda's p. 159 look like *lusirua*.

## Added on 1 January 2027 (issue #5913)

A second telegram of López Manzano in Clave 43, of 13 March 1916, on exp. XI/481.5/75. It is **read in part**, 19 of 26 cipher words (73.1 %), so the folder as a whole is now "read in part". With key_clave43.tsv alone it is 14 of 26. On this sheet 39 is also *e* (three words), 11 is also *s* (four words) and 98 is *z*; Bernardo Montalvo had these values in his table of the sheet. They are in [key_clave43_p116.tsv](key_clave43_p116.tsv) and are used for this telegram only. Three of 111 numbers differ from his copy (02 and 08, 32 and 33, 05 and 85).

| Telegram | Signs | Cipher words | Sure | Open | Texts |
|---|---|---|---|---|---|
| 13 March 1916, Lt. Col. A. López Manzano, Veracruz, to Venustiano Carranza, Querétaro, Irapuato or wherever he may be, XI/481.5/75, PDF p. 116 | 111 | 26 | 19 | 7 | [signs](transcription_75-p116.txt), [reading](reading_75-p116.md), [English](translation_75-p116.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_75.pdf#page=116) |

**13 March 1916.** With Generals Jara and Urquizo he is preparing the defence of Veracruz; they protest that they will do their duty. First read by Bernardo Montalvo (Zenodo 10.5281/zenodo.25734115, N0787). 39 = e, 11 = s and 98 = z are second values on this sheet, already in Bernardo Montalvo’s table of it. Open: acuerdo, Grales, defensa, en, cumplir, nuestro, deber.

Transcription, readings and English: tox5tox5, [issue #5913](https://github.com/dbourdeau/cyphersolver/issues/5913), with Claude (Anthropic), CC BY 4.0. The lead stood in a sweep of Daniel Bourdeau. Here the key was applied again by program, every word was counted again (`verification/words_5913.tsv`), and accents, capitals and punctuation were added to the Spanish. The sheet was not opened here. No person has checked these texts.

## Remaining gaps

- The nine words above - blocker: no-key-material: the slips stand on the sheet. Tejeda's telegram confirms all but *últimamente*, but it is a parallel text and not a copy, so they count as holes.
- acuerdo, Grales, defensa, en, cumplir, nuestro, deber (13 March 1916) - blocker: no-key-material; the signs as copied do not give the word

## Escalation

- [x] siblings: Tejeda's own telegram on the same matter, PDF pp. 156-159 of the volume, was found and opened.
- [x] clear-pages: the letters of the time over the numbers on pp. 156-159 give almost the same text.
- [x] known-keys: the table was compared by script with the number keys of the repository (28 December 2026); none agrees in more than a fifth of the numbers they share.
- [x] print: searched when the catalogue entry was made (27 December 2026); nothing found. Narváez's article of 2015 does not have it; his book of 2019 was not checked.
- [x] key-rebuild: all 54 numbers have a value.
- [x] retry: the seven words with a wrong or missing letter were checked against Tejeda's sheets and p. 171.
- [x] Checked `dbourdeau/cyphersolver` `catalogue.json` (`#13044`, `vetting.key_held`, 23 Dec 2026) and issue `#4746` (`@Tarrucks`).
- [x] Visually inspected Col. Adalberto Tejeda's original telegram with contemporary handwritten decipherment on AHSEDENA `XI/481.5/317` vol. 1, PDF pp. 156–159 (stamped 148–151), confirming `97 = jefes`, `13 = ll` (*Carvallo*), and `de que po[r] Lucero [y] por conducto`.
- [x] Verified mechanical replay (`0.0%` unmarked diff, `80/89` exact = `89.9%`) and 5,000-trial `es-modern` 4-gram permutation control (`Z = +8.76`, `0/5000`).
