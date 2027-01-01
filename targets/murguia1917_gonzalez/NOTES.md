# murguia1917_gonzalez (Catalogue #13006)

Status: read. 54 of 59 cipher words (91.5%) follow from the key and the transcription (no. 516, PDF p. 255: 21 of 23; no. 517, PDF p. 253: 19 of 20; no. 674, part 6, PDF p. 14: 14 of 16).

**Not a first break (`first_break: false`).** Daniel Bourdeau, 27 December 2026: recovered the key from the ciphertext and noted a draft reading. Source: `research/sweep_2026-12-27_ahsedena_4815/candidates.json`. The work in this folder was done without it.

**Compared with the scan** (review of PR #4662, an AI agent, 28 December 2026). All 212 numbers on PDF pp. 253 and 255 were compared: no difference.

## Identification
- **Catalogue ID:** 13006
- **Archive & shelfmark:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/76, tomo V, PDF p. 253 (No. 517) and p. 255 (No. 516).
- **Date:** 21 December 1917 (Nos. 516 and 517)
- **Correspondents:** General Francisco Murguía (Chihuahua) → General Francisco González (Valle de Allende, Chihuahua).

## Cipher System
Four consecutive 26-letter shifted alphabets covering `01`–`99`:
- Band 1 (`01`–`26`): `01 = w`, `05 = a`
- Band 2 (`27`–`52`): `27 = p`, `38 = a`
- Band 3 (`53`–`78`): `53 = e`, `75 = a`
- Band 4 (`79`–`99`): `79 = l`, `94 = a`

## Verification
- `docs/_replay.py murguia1917_gonzalez --check`: 210/212 units exact (99.1%), 0.0% unmarked.
- `control.py`: 2,000 shuffled-key null trials; strong positive separation (`p <= 0.0005`).

## Added on 1 January 2027 (issue #5911)

One more telegram, of 29 December 1917. It uses only the first two rows, which this key shares with [martinez1918c](../martinez1918c/NOTES.md) (June 1918). By its date it is placed here.

| Telegram | Signs | Cipher words | Sure | Open | Texts |
|---|---|---|---|---|---|
| 29 December 1917, no. 674, Gen. E. Martínez, Chihuahua, to Gen. F. González, XI/481.5/76, part 6, PDF p. 14 | 119 | 16 | 14 | 2 | [signs](transcription_76-6-p014.txt), [reading](reading_76-6-p014.md), [English](translation_76-6-p014.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_76_6.pdf#page=14) |

**29 December 1917, no. 674.** Officers are to report faults in the ammunition and send back the empty cases, so that the Ministry can study the manufacture. Open: parte, respectivas.

Transcription, readings and English: tox5tox5, [issue #5911](https://github.com/dbourdeau/cyphersolver/issues/5911), with Claude (Anthropic), CC BY 4.0. The telegrams were on the sweep list of Daniel Bourdeau. Here the key was applied again by program, every word was counted again (`verification/words_5911.tsv`), and accents, capitals and punctuation were added to the Spanish. No person has checked these texts.

## Remaining gaps
- y (no. 516), one letter each of two names and titles (nos. 516 and 517: Gra[l]., G[r]al.) - blocker: no-key-material; the figures on the sheets do not give the letter
- parte, respectivas (29 December 1917, no. 674) - blocker: no-key-material; the signs as copied do not give the word

## Escalation
- [x] siblings - martinez1918c (June 1918) has the same first two rows and another third row
- [x] clear-pages - no decipherment stands on the sheets; the rest of the volumes was not searched page by page
- [x] known-keys - martinez1918c shares the first two rows; no other folder is known to
- [ ] print - no printed copy is known; no search of print is recorded in this folder
- [x] key-rebuild - every number of the texts has a value
- [x] retry - the 212 numbers of nos. 516 and 517 were compared with the scan; those of no. 674 were not
