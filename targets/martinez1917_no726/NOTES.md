# martinez1917_no726 (Catalogue #13009)

Status: read. 84 of 94 cipher words (89.4%) in four telegrams follow from the key and the transcription: 24 of 30 in no. 726, 18 of 18 in that of 21 February 1917, 16 of 18 in that of 22 May 1918 and 26 of 28 in that of 30 [December 1917?].

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Not a first break (`first_break: false`).** Daniel Bourdeau, 27 December 2026: recovered the key from the ciphertext and noted a draft reading. Source: `research/sweep_2026-12-27_ahsedena_4815/candidates.json`. The work in this folder was done without it.

**Compared with the scan** (review of PR #4664, an AI agent, 28 December 2026). All 192 numbers on PDF p. 19 were compared: no difference.

## Identification
- **Catalogue ID:** 13009
- **Archive & shelfmark:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/76, tomo VI, PDF p. 19.
- **Date:** 30 December 1917 (No. 726)
- **Correspondents:** General Eugenio Martínez (Chihuahua) → General José C. Murguía (Ojinaga, via United States).

## Cipher System
Four consecutive 26-letter shifted alphabets covering `01`–`99` plus `00`:
- Band 1 (`01`–`26`): `01 = m`, `15 = a`
- Band 2 (`27`–`52`): `27 = m`, `41 = a`
- Band 3 (`53`–`78`): `53 = w`, `57 = a`
- Band 4 (`79`–`99`, `00`): `79 = z`, `80 = a`, `00 = u`

## Verification
- `docs/_replay.py martinez1917_no726 --check`: 185/192 units exact (96.4%), 0.0% unmarked.
- `control.py`: 2,000 shuffled-key null trials; strong positive separation (`p <= 0.0005`).

## Added on 1 January 2027 (issue #5911)

Two more telegrams in this key, of 21 February 1917 and 22 May 1918, so the key was in use for at least fifteen months.

| Telegram | Signs | Cipher words | Sure | Open | Texts |
|---|---|---|---|---|---|
| 21 February 1917, Gen. José C. Murguía, Casas Grandes, to Gen. F. Murguía, XI/481.5/76, part 2, PDF p. 191 | 98 | 18 | 18 | 0 | [signs](transcription_76-2-p191.txt), [reading](reading_76-2-p191.md), [English](translation_76-2-p191.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_76_2.pdf#page=191) |
| 22 May 1918, no. 776, Gen. E. Martínez, Chihuahua, to Gen. José C. Murguía, Ciudad Juárez, XI/481.5/77, part 1, PDF p. 73 | 107 | 18 | 16 | 2 | [signs](transcription_77-1-p073.txt), [reading](reading_77-1-p073.md), [English](translation_77-1-p073.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_77_1.pdf#page=73) |

**21 February 1917.** Two columns set out to keep the bandit J. I. Salazar from turning back; the telephone line to Madera is being repaired. No open word.

**22 May 1918, no. 776.** Villa might have been surrounded at Chorreras, had the command known of the movement in time. First read by Bernardo Montalvo (Zenodo 10.5281/zenodo.25734115, no. 376). Open: agradeceré, movimiento.

Transcription, readings and English: tox5tox5, [issue #5911](https://github.com/dbourdeau/cyphersolver/issues/5911), with Claude (Anthropic), CC BY 4.0. The telegrams were on the sweep list of Daniel Bourdeau. Here the key was applied again by program, every word was counted again (`verification/words_5911.tsv`), and accents, capitals and punctuation were added to the Spanish. No person has checked these texts.

## Added on 2 January 2027 (issue #6128)

Murguía at Ojinaga to Martínez, in the same key, perhaps of the same day as no. 726.

| Telegram | Signs | Cipher words | Sure | Open | Texts |
|---|---|---|---|---|---|
| 30 [December 1917?], Gen. José C. Murguía, Ojinaga, to Gen. Eugenio Martínez, Chihuahua, XI/481.5/71, PDF pp. 14-15 | 141 | 28 | 26 | 2 | [signs](transcription_71-p014.txt), [reading](reading_71-p014.md), [English](translation_71-p014.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_71.pdf#page=14) |

**71-p014.** 30 [December 1917?], Gen. José C. Murguía, Ojinaga, to Gen. Eugenio Martínez, Chihuahua; XI/481.5/71, PDF pp. 14-15. The telegraph line lacks forty kilometres, and the American guard fired on ours yesterday at five. Letters are written over the numbers. Open: algunos, americanos. The sheet gives the day; the month and the year are an inference of the contributor.

The key, M, M, W, Z, is also in Bernardo Montalvo’s index (Zenodo), by the contributor’s statement; this was not checked here. The numbers, the readings and the English are tox5tox5’s, made with an AI model ([issue #6128](https://github.com/dbourdeau/cyphersolver/issues/6128)). Here the key was applied again by program and every word was counted again (`verification/words_6128.tsv`). A word is *sure* only when every sign gives its letter with the key; a clear text of the time does not fill a hole here. No person has checked these texts.

## Transcription doubts
- none: the contributor marked no sign as doubtful. The sheet was not opened here, so no sign was checked against the image.

The slips are marked as holes in the reading:

| Telegram | Word | The key gives |
|---|---|---|
| 71-p014 | *algunos* | almuios |
| 71-p014 | *americanos* | amerccanos |

## Remaining gaps
- San Sosten[es], d[i]cho, prov[i]siones, forra[j]es, e[m]barcar, fon[d]os - blocker: no-key-material; one letter or syllable each; the figures on the sheet are clear and do not give the word
- agradeceré, movimiento (22 May 1918, no. 776) - blocker: no-key-material; the signs as copied do not give the word
- algunos, americanos (30 [December 1917?]) - blocker: no-key-material; the numbers as copied do not give the word

## Escalation
- [x] siblings - the key was compared with the keys of the other Mexican telegram folders of the repository: none is the same
- [x] clear-pages - no decipherment stands on the sheets; the rest of the volume was not searched page by page for a clear copy
- [x] known-keys - see siblings
- [x] print - no printed copy is known; Roberto Narváez's book of 2019 and article of 2025 were not checked
- [x] key-rebuild - the key has a value for every sign of the open words, except where a gap says otherwise
- [x] retry - every open word was compared with the scan again in the review; the signs are as transcribed
