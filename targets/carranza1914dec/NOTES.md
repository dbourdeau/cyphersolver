# Gen. Jesús Carranza, 29 December 1914, and Gen. Pascual Morales y Molina, 5 January 1915, to Venustiano Carranza (`carranza1914dec`)

Status: read. 197 of 222 cipher words (88.7%) in two telegrams in one key. Jesús Carranza: 100 of 102 come straight from the key (98.0%); *complet[a]r* and *vi[o]* have a slip. Morales y Molina, added on 2 January 2027: 97 of 120 (80.8%).

Earlier key: Daniel Bourdeau recovered this key from the ciphertext on 27 December 2026 and noted a short draft reading (catalogue #12997, `vetting.key_held`). The key and the full reading here were made independently; this is not the first break.

The next lines, down to "Transcription doubts", are about the telegram of Jesús Carranza.

- **Catalogue:** `#12997`
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/209, tomo I, PDF pp. 286–289 (Memórica México).
- **Correspondents:** Gen. Jesús Carranza (Salina Cruz, Oaxaca) → Venustiano Carranza (Veracruz).
- **Date:** 29 December 1914 (telegram no. 14, sent two days before Jesús Carranza's capture at San Jerónimo, Oaxaca).
- **Cipher system:** Homophonic two-digit numerical substitution (00–99) with digraph/trigraph codes (`41 = ll`, `42 = con`, `46 = por`, `10 = que`, `50 = que`), interleaved with clear Spanish over four typed sheets.

## Coverage and verification

- **Transcription:** 467 two-digit cipher numbers across 21 runs (50 distinct numbers), 467/467 mapped (100%).
- **Mechanical replay:** `replay.py` reproduces the entire 4-page telegram with 0.0% unmarked differences (only 2 single-letter clerk slips: `completer` → `complet[a]r` and `viy` → `vi[o]`).
- **Statistical control:** `control.py` runs 5,000 length-preserving random permutations of the 50 mapped codes in `key.tsv` against the `es-modern` character 4-gram LM.

## Transcription doubts

- none: the 447 numbers of pp. 286-288 were compared with the scan by an AI agent (review of PR #4705) and none differs; the 20 numbers of p. 289 were not compared, and both runs there make sense with the key.
- none, 129-p029: the contributor marked no sign as doubtful, apart from the figures given as ?. The sheet was not opened here, so no sign was checked against the image.

The slips are marked as holes in the reading:

| Telegram | Word | The key gives |
|---|---|---|
| 129-p029 | *con* | von |
| 129-p029 | *armar* | conrmar |
| 129-p029 | *violentamente* | violentamento |
| 129-p029 | *hecho* | hec?o |
| 129-p029 | *mis* | ois |
| 129-p029 | *[17]* | ? |
| 129-p029 | *obedece* | ouedece |
| 129-p029 | *a* | h |
| 129-p029 | *diariamente* | diari?mente |
| 129-p029 | *perderemos* | perdereoos |
| 129-p029 | *esfuerzo* | csfuerzo |
| 129-p029 | *quedado* | q?edado |
| 129-p029 | *habria* | habri? |
| 129-p029 | *a* | h |
| 129-p029 | *trabajo* | trabjo |
| 129-p029 | *uno* | ?no |
| 129-p029 | *determinado* | determ?nado |
| 129-p029 | *imposibilidad* | imposibil?dad |
| 129-p029 | *resistir* | resimtir |
| 129-p029 | *Mariscal* | ma?iscxlti |
| 129-p029 | *[]* | etos |
| 129-p029 | *Blanco* | blancn |
| 129-p029 | *refuerzo* | r?euerzo |

## Added on 2 January 2027 (issue #6129)

One week later another general of Carranza’s side used the same numbers.

| Telegram | Signs | Cipher words | Sure | Open | Texts |
|---|---|---|---|---|---|
| 5 January 1915, Gen. Pascual Morales y Molina, Bravos (Guerrero), to Venustiano Carranza, XI/481.5/129, PDF pp. 29-31 | 614 | 120 | 97 | 23 | [signs](transcription_129-p029.txt), [reading](reading_129-p029.md), [English](translation_129-p029.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_129.pdf#page=29) |

**129-p029.** 5 January 1915, Gen. Pascual Morales y Molina, Bravos (Guerrero), to Venustiano Carranza; XI/481.5/129, PDF pp. 29-31. He cannot disarm the men of Guerrero without losing the town, he is badly supplied, and the enemy is near; he asks for quick help and for orders. A typed clear copy, with faults, stands on PDF p. 32. A passage sent twice is counted once. Open: con, armar, violentamente, hecho, mis, 17, obedece, a, diariamente, perderemos, esfuerzo, quedado, habria, a, trabajo, uno, determinado, imposibilidad, resistir, Mariscal, one unread word, Blanco, refuerzo.

**Two more values.** 13 = *para* and 40 = *d* (*diariamente*, *adquiridas*) come from this text and its clear copy. They are in [key_added.tsv](key_added.tsv), so that the test in `control.py`, which uses key.tsv, stays as it was. The number 17 stands once and is open; by the sense it may be *fuerzas* or *gente*. So is a group that gives *tietos*, after *Mariscal* (in the word list its first two letters stand with *Mariscal*).

The numbers, the readings and the English are tox5tox5’s, made with an AI model ([issue #6129](https://github.com/dbourdeau/cyphersolver/issues/6129)). Here the key was applied again by program and every word was counted again (`verification/words_6129.tsv`). A word is *sure* only when every sign gives its letter with the key; a clear text of the time does not fill a hole here. No person has checked these texts. The sheets and the clear copy were not opened here.

## Remaining gaps
- completar, vio (Jesús Carranza) - blocker: no-key-material; one wrong letter each
- con, armar, violentamente, hecho, mis, 17, obedece, a, diariamente, perderemos, esfuerzo, quedado, habria, a, trabajo, uno, determinado, imposibilidad, resistir, Mariscal, one unread word, Blanco, refuerzo (129-p029) - blocker: no-key-material; the numbers as copied do not give the word, and 17 stands nowhere else

## Escalation
- [x] siblings - the two telegrams known in this key are here
- [x] clear-pages - the clear copy of the telegram of Morales y Molina is on PDF p. 32 (the contributor’s statement); none is known for that of Jesús Carranza
- [x] known-keys - the key is the one of this folder
- [ ] print - not searched for the telegram of 5 January 1915
- [x] key-rebuild - 52 numbers have a value; 17 is open
- [ ] retry - the open words were not looked at again on the scan

## Credit
The telegram of Jesús Carranza: the catalogue entry, the key and a short draft by Daniel Bourdeau; transcription, key and reading by Feng-Yi (Hamilton) Wang, with Gemini (PR #4705).

The telegram of Morales y Molina: tox5tox5, [issue #6129](https://github.com/dbourdeau/cyphersolver/issues/6129), with Claude (Anthropic): transcription, readings and translations. With it 13 = *para* and 40 = *d*.
