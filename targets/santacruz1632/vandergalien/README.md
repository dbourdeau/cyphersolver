# Philip IV's Santa Cruz cipher correspondence, 1632–1634

Four substantial partial readings, none at Cyphersolver's 95% bar. The edition includes Key B of the 1632 correspondence, reconstructed from contemporary decipherments, and a separate sibling-based key for the 1634 letter.

| Catalogue | Letter and witness | Cipher words read | Status |
|---|---|---:|---|
| [4395](https://cyphersolver.com/solve/4395.html) | Philip IV to Santa Cruz, 24 June 1632, C.51 D.61 | 648/788 (82.2%) | read in part; vetted |
| [4396](https://cyphersolver.com/solve/4396.html) | Philip IV to Fray Diego de Quiroga, 16 July 1632, C.51 D.75 | 363/451 (80.5%) | read in part; candidate |
| [4398](https://cyphersolver.com/solve/4398.html) | Philip IV to Santa Cruz, 30 September 1632, C.51 D.80 | 78/98 (79.6%) | read in part; vetted |
| [4401](https://cyphersolver.com/solve/4401.html) | Philip IV to Santa Cruz, 8 September 1634, C.51 D.113 | 89/94 (94.68%) | read in part; vetted |

"Vetted" means independently checked by a different AI model with a documented prior-art search, not accepted by an outside specialist. Clear words are excluded. Conjectural values, emendations and unknown/doubtful signs are holes; an unidentified code counts as a minimum of one word when its extent is not established. The 451 denominator includes the six physical repeated words in D.75 (four sure): without repetition the count is 359/445. Counts use the conservative independent rulings.

**Zenodo DOI:** pending.

## Manuscripts and texts

Archivo Histórico de la Nobleza (AHNOB), Archivo de los Marqueses de Santa Cruz (Álvaro de Bazán, II marqués), C.51. PARES [12877458](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/12877458) (1632) and [12877594](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/12877594) (1634).

| Item | Images | Transcription and literal decode | Reading and translation | Evidence |
|---|---|---|---|---|
| 4395 | 12877458, frames 1–5 | [transcription](4395/transcription.txt), [decryption](4395/decryption.txt) | [Spanish](4395/reading_es.md), [English](4395/translation_en.md) | [words](4395/words.tsv), [doubts](4395/TRANSCRIPTION_DOUBTS.md), [key supplement](4395/key_overlay.json) |
| 4396 | 12877458, frames 36–38 | [transcription](4396/transcription.txt), [decryption](4396/decryption.txt) | [Spanish](4396/reading_es.md), [English](4396/translation_en.md) | [words](4396/words.tsv), [doubts](4396/TRANSCRIPTION_DOUBTS.md), [key supplement](4396/key_overlay.json) |
| 4398 | 12877458, frame 48 (docket 49) | [transcription](4398/transcription.txt), [decryption](4398/decryption.txt) | [Spanish](4398/reading_es.md), [English](4398/translation_en.md) | [words](4398/words.tsv), [doubts](4398/TRANSCRIPTION_DOUBTS.md), [key supplement](4398/key_overlay.json) |
| 4401 | 12877594, frame 29 | [transcription](4401/transcription.txt), [decryption](4401/decryption.txt) | [Spanish](4401/reading_es.md), [English](4401/translation_en.md) | [words](4401/words.tsv), [doubts](4401/TRANSCRIPTION_DOUBTS.md), [1634 key](4401/key.json) |

D.61 concerns military officers' competing claims in Flanders, ordinances and army financing; Philip urges paying ordinary soldiers first. Many administrative codes and marked sums remain unresolved. D.75 proposes imperial intervention against the Dutch after the siege of Maastricht began and directs Quiroga to coordinate with other Spanish representatives. Its contents are already calendared. D.80 responds to the loss of Maastricht and seeks returns and advice on army reform. D.113 concerns shortages of men in Milan and moving levies to relieve the state.

## Key reconstruction and review

Credit to Brice Dudout for the [fonds inventory and related K6A key (1629–1632)](https://cyphersolver.com/santacruz1630.html) and [the same-series inventory and decipherment leads](https://github.com/dbourdeau/cyphersolver/issues/183).

The [Key B table](keyB/KEY_B_v2.md), [machine-readable values](keyB/key_v2.json), [sign legend](keyB/SIGNS.md) and [aligned contemporary witnesses](keyB/pairs_v2/) contain 164 attested signs (including explicitly qualified parallels). Sources are D.66/67, D.68/69, D.70/71, D.76 and the D.73/D.77 parallels in C.51. C denotes support from an aligned contemporary decipherment; P denotes a parallel, with its basis recorded. Context-only P values 109, a and hu are downgraded where used in the D.75/D.80 overlays. The predicted grid is kept separately at grade I and does not establish words. Nine extra values are supported by the differently enciphered D.62 duplicate (frames 7–11); see [parallel values](4395/parallel_values.tsv). D.61 is counted on the independent blind transcription rather than reconciling it to the higher count (648/788 versus 651/788).

The third D.75 page and all D.80 were independently re-transcribed and checked against the images; the key evidence and marked readings were reviewed. D.75's first two pages lack a complete second transcription.

The 1634 witness uses a different key, derived from contemporary sibling readings from C.51 including D.96, D.101/102, D.103/104, D.111/112 and D.114/115. The blind transcription agrees on 216/217 signs; the one disagreement is in an already unresolved word. A contemporary decipherer's reading *encargar* in D.112 is contradicted by the spelled *encaminar* in its own cipher duplicate D.111 (frame 22). The D.110 decipherment omits the corresponding clause. DEL+ therefore remains unvalued; **89/94**, not 90/94. The conjectural word [?encaminar] remains marked.

## Prior work and remaining gaps

Lonchay, Cuvelier and Lefèvre, *Correspondance de la Cour d'Espagne sur les affaires des Pays-Bas au XVIIe siècle*, II (1927), p. 630 no. 1896 n. 1 and p. 635 no. 1909, supplies calendar summaries and other witnesses for D.61 and D.75. The D.75 day is blank in this copy; 16 July is supplied by the calendar. Searches in Cyphersolver, DECODE, Cryptiana, archive inventories and the historical literature located no earlier full Spanish reading of these witnesses; not all archives are digitized or available.

The shortest route to closing the 1632 holes is collation with Brussels AGR, Secrétairerie d'État et de Guerre, reg. 205 (current 510 – T 100 – 205), fol. 64 ff. for D.61 and fol. 107 ff. for D.75, and the D.61 witness cited at Simancas, Estado leg. 2339. These are references to seek, not clear texts already examined; an exact D.80 counterpart remains to be located. No clear copy of D.113 has been identified.

## Reproduce the edition

Python 3.10+ (standard library): run `python3 code/replay.py`. The script re-decodes each complete cipher stream and checks the word divisions, statuses, literal decryptions and word ledgers. It accounts for the repeated six words in D.75 and rejects DEL+ for D.113. No network or scans are required. The alignments and scored word divisions are editorial inputs, not independent ground truth. Transcriptions were fixed locally before the relevant blind comparisons; no pre-result Cyphersolver registry (#1023) timestamp is claimed, and replay is not a new held-out test.

See [sources and rights](SOURCES_AND_RIGHTS.md).

## AI disclosure

Anthropic Claude reconstructed the 1632 key, transcribed early witnesses and drafted readings and translations. OpenAI Codex independently reviewed key evidence, checked manuscript transcriptions, completed the June witness, reconstructed the 1634 sibling key, and prepared the replayable edition. Google Gemini independently transcribed and checked D.61 and D.113, confirmed the D.62 parallels and identified the DEL+ error. These are machine-assisted readings, not human expert word-by-word review. Craig Vander Galien directs the research and takes responsibility for the edition.
