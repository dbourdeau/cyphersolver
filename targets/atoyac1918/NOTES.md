# Two Clave Atoyac telegrams to Guerrero, 22 January 1918

The general tells Major Leopoldo N. Gatica in Iguala that he has learned of Captain Eli[s]eo Pacheco’s defection. He urges Gatica to prevent similar incidents. To Colonel Enrique Rodríguez at C. Bravos he acknowledges a coded message and asks for vigilance and energetic action. The second telegram does not name Pacheco.

Both forms went from Mexico City to Guerrero during the Mexican Revolution. Both bear the stamp of the División del Sur and close with *Salúdolo El General*. The sender **[Silvestre G. Mariscal?]** is inferred in both cases. CEHM records incoming telegrams from both recipients to Mariscal in Mexico City on the preceding day; the Rodríguez one, DLXXIII.2.41.39-41 (below), is in the same key and is addressed to "Sr. Gral. S. G. Mariscal, Hotel Palacio", which supports the inference. The [Gatica wire](https://www.cehm.org.mx/Buscador/FichaBasica/138024?Tipo=A) concerns a different incident, so it cannot establish which message the general acknowledged. Neither form gives a personal signature. The telegrams attest a report, without establishing what happened to Pacheco.

## Documents

The [Centro de Estudios de Historia de México, Fundación Carlos Slim](https://www.cehm.org.mx/) in Mexico City holds the originals in Fondo DLXXIII, *Manuscritos del General Guillermo Rubio Navarrete*. The [Cyphersolver Mexico survey](../../research/latam_mexico/README.md) identified this group of papers for catalogue 1468. Only the two typed outgoing sheets below are edited here.

| CEHM record | Scan | Spanish | English | Firm cipher words |
|---|---|---|---|---|
| [DLXXIII.2.41.41-41](https://www.cehm.org.mx/Buscador/FichaBasica/138027?Tipo=A) | [Gatica](http://visor.cehm.org.mx/assets/docx/fondos/jzd/DLXXIII/2/41/41-41/DLXXIII.2.41.41-41.0001.jpg) | [Reading](gatica-reading.txt) | [Translation](gatica-translation.txt) | 26 of 27 |
| [DLXXIII.2.41.40-41](https://www.cehm.org.mx/Buscador/FichaBasica/138026?Tipo=A) | [Rodríguez](http://visor.cehm.org.mx/assets/docx/fondos/jzd/DLXXIII/2/41/40-41/DLXXIII.2.41.40-41.0001.jpg) | [Reading](rodriguez-reading.txt) | [Translation](rodriguez-translation.txt) | 19 of 19 |

The public viewer gives access to the images. CEHM reserves all rights. No reuse licence was apparent. No image is reproduced here.

The transcriptions run from the dateline through the closing, omitting the form title, stamps and foliation. Spacing around punctuation is normalized. The two decryption files pair each cipher line with the literal output, without word breaks. In the readings ⟦ ⟧ encloses what was in cipher. Accents, word division, capitalization and sentence punctuation are editorial. Square brackets mark supplies or a deletion. The translation expands the clear abbreviation *G.* as garrison (inferred) and leaves *C. Bravos* unexpanded.

## System and key

Each two-digit group stands for a letter. From 01 = j the alphabet advances by one place, wrapping to 18 = a and ending at 26 = i. Three higher signs give alternative spellings of vowels, 34 = a, 38 = e and 48 = o. The [table](key.tsv) gives only the 26 observed assignments, all grade I (inferred). The rotation predicts values for 02, 14 and 17, which these texts cannot test. The incoming telegram 2.41.39-41 uses 17 once, in the unidentified initials T. G. Z., so z is consistent there but still untested by a word.

**Key recovered from ciphertext-only.** Gemini used simulated annealing on the Gatica groups with a Spanish four-letter model, allowing separate values for the high signs. The resulting values suggested the rotation. An early transcription of the last group of line 3 gave 16 and hence *Eliyeo*. On reinspection the second digit was incomplete. The internal check in [recover.py](recover.py) omits the entire group and every four-letter window that crosses it. It tries every rotation and every assignment of the three high signs, including consonants. One of the 456,976 settings scores highest under Cyphersolver’s *es-modern* model. It agrees with the table throughout.

The table then gives all 109 groups of the Rodríguez reply with no new values or transcription changes. The two texts share official formulas, including *los enemigos del orden*. The words *cifrado*, *extreme* and *proceda con energía contra* distinguish the reply. Both texts were available during exploratory work. This is a reproducible check across messages without a prospectively registered blind test.

## Transcription doubts

- 38 (Gatica, line 1, group 9) - read: 38; checked: image, decode, transcription; a pale band cuts through the upper loop, and its width and rounded right edge match the 8 of the next line's 38 better than the 6 in 06. It gives the second e of *enterado*, and the second transcription agrees.
- 10? (Gatica, line 3, group 20) - read: 10? (first pass 16); checked: image, decode, transcription; only the top of the second digit survives clearly. The raw output keeps the question mark, the second transcription was consulted, and the group is left out of the fit. The proposed s in *Eli[s]eo* would require 10; the doubt stays unresolved and marked.
- 15 (Gatica, line 5, group 3) - read: 15; checked: image, decode; the 5 is visible. The telegram gives *extricta*, retained as written. No second transcription of this group is recorded in the sources.
- [tachadura] (Rodríguez, address line, after Rodríguez) - read: a deletion mark; checked: image, decode; the mark lies outside the cipher, and the full cipher body agrees with the earlier transcription.

## Remaining gaps

- Gatica, *Eli[s]eo* - blocker: illegible. The damaged group leaves one word uncertain. A clearer impression or a plain copy could settle the digit. The incoming telegram 2.41.39-41 spells the same name with 10 (s), *Eliseo*, which supports the supplied s; the Gatica group itself stays unread.
- Incoming 2.41.39-41, *T. G. Z.* and *des[a]rmada* - blocker: too-short (three initials, not identified; one vowel left out by the sender). Outside the count of the two outgoing telegrams. No cipher word is missing in the Rodríguez reply.

## Escalation

- [x] siblings: The incoming telegram of 21 Jan 1918 from Col. E. Rodríguez to Mariscal, DLXXIII.2.41.39-41, is in the same key: all 58 groups decode with key.tsv unchanged (issue #2633, Vincent Johansson; `incoming_39-41/`), 6 of its 8 cipher words sure. Checked the neighboring records in carpeta 41. A nearby telegram from Gatica concerns Ignacio Victoria, a different incident. The preceding day’s correspondence supports the proposed sender but supplies no duplicate of either text.
- [x] clear-pages: Neither sheet has an interlinear or marginal decipherment. The descriptions of the other papers in this folder and the CEHM survey of other folders yielded no clear copy. These are catalogue checks beyond the inspected sheets.
- [x] known-keys: The [grid in 1.28.8-23](https://www.cehm.org.mx/Buscador/FichaBasica/137798?Tipo=A) has no zero coordinate for 08. The [Zacatecas table](https://www.cehm.org.mx/Buscador/FichaBasica/137828?Tipo=A) has 38 = z. In Brice Dudout’s [transcription of Clave 109](../rubio1913/key.tsv) the first two Gatica groups give *inform*, *rebelde*. None supplies the Atoyac opening.
- [x] print: [Search record](PRIOR_ART.md). No matching clear text located. Full coverage of the printed sources remains open.
- [x] key-rebuild: The exhaustive fit excludes the damaged group. A second fit cannot recover lost ink.
- [x] retry: Replayed the observed table on each original line. The supplied s is the only difference between the readings and the key.

## The incoming telegram DLXXIII.2.41.39-41 (issue #2633, 17 Dec 2026)

Vincent Johansson (GitHub OrjanLax345, AI-assisted) identified the report that the two replies answer: Col. E. Rodríguez, C. Bravos, 21 January 1918, to "Sr. Gral. S. G. Mariscal, Hotel Palacio", headed *Urgente. Clave atoyac* ([scan 1](http://visor.cehm.org.mx/assets/docx/fondos/jzd/DLXXIII/2/41/39-41/DLXXIII.2.41.39-41.0001.jpg), [scan 3](http://visor.cehm.org.mx/assets/docx/fondos/jzd/DLXXIII/2/41/39-41/DLXXIII.2.41.39-41.0003.jpg)). With `key.tsv` unchanged the 58 groups give *defeccionó capitán Eliseo Pacheco*, *pasándose*, *enemigas*, *T. G. Z.* and *des[a]rmada* (`incoming_39-41/`). Reproduced at the round-14 review from the groups, which were compared with the scans; every group carries a tick of the receiving clerk. It is a held-out check of the key on a third message (no value added), it spells Eliseo with 10, and it confirms that Rodríguez reported to Mariscal. Counted on its own (6 of 8 cipher words), not in the 45 of 46 above.

## Reproduction and credit

From the repository root, run the following commands.

```sh
python targets/atoyac1918/recover.py
python targets/atoyac1918/replay.py
python docs/_replay.py atoyac1918 --check
python docs/_validate.py atoyac1918
```

The word audit counts each word inside the cipher marks once and excludes any word with a supplied letter from the numerator. Both documents meet the 95% bar without the short-text allowance. The word-list diagnostic flags *telegrama*, *defección*, *recomiéndole*, *extricta*, *repitan* and *delictuosos* in the Gatica text. Each is the literal output with accents restored where needed. The telegram omits connecting words. The translation supplies English syntax without adding it to the Spanish.

The statistical check covers both whole bodies under the same key. Its two skipped rows are the damaged group and an artificial BREAK between documents, which prevents scoring a four-letter sequence across them. There is only one damaged cipher group. The test measures how well the letters fit Spanish, without establishing a name or attribution.

**AI disclosure.** Craig Vander Galien directed the work. Google Gemini made the initial transcriptions and reconstructed the key. OpenAI Codex checked the scans, repeated the fit within the proposed family and prepared the texts and scripts. The model reviews were internal. The language model is Cyphersolver’s Spanish four-gram model trained on its Project Gutenberg corpus.

## Independent verification (1 January 2027)

(Maintainers' note, 1 Jan 2027: this section is the contributor's account. The blind copy itself was not submitted, so the comparison cannot be repeated from the folder. The transcription and the comparison were made by an AI model. In the review the replay gave the figures below and 15 of the 18 checksums agreed, as stated; those of NOTES.md, PRIOR_ART.md and profile.json were then renewed. The scan was not opened in the review.)

Jakub Frąckiewicz (`kubafracek`) with Gemini (Google Antigravity) ran an independent blind verification from the primary CEHM scans before inspecting the repository transcriptions, key, readings, or notes. This is an AI-assisted verification; no human sign-by-sign check is claimed.

- **Blind transcription vs. repository:** 271 of 271 cipher groups matched with 0 discrepancies across both outgoing telegrams: 162 of 162 in `gatica-transcription.txt` (`DLXXIII.2.41.41-41.0001.jpg`, 26 certain distinct groups plus `10?`) and 109 of 109 in `rodriguez-transcription.txt` (`DLXXIII.2.41.40-41.0001.jpg`, 23 distinct groups, 0 new groups). Clear datelines, addresses, closings, and the typed-over `[tachadura]` in Rodríguez match the scans with the documented spacing normalization.
- **4x zoom checks on faint digits (Gatica):** line 3 group 20 (`10?`) shows `1` followed by a faded curved upper arch consistent with a partially lost `0`, confirming that it remains uncertain and withheld from scoring; line 4 group 7 (`38`) and line 6 group 10 (`18`) are confirmed at 4x magnification.
- **Held-out incoming telegram:** `incoming_39-41/transcription.txt` (`DLXXIII.2.41.39-41`, CEHM scans `.0001.jpg` and `.0003.jpg`) was independently transcribed from contrast-enhanced crops; all 58 pencil cipher groups match (`58/58`), including `10` in *Eliseo*.
- **Key, checksums, replay, and statistical checks:** `key.tsv` (26 attested groups, grade I) and all 15 data, transcription, decryption, reading, translation, script, replay, and validation files listed in `SHA256SUMS.txt` match their recorded SHA-256 digests (only the subsequently updated documentation and metadata files `NOTES.md`, `PRIOR_ART.md`, and `profile.json` differ). Re-running `recover.py` (456,976 keys on Gatica alone, unique maximum `A = 18`, `34 = a`, `38 = e`, `48 = o`), `replay.py` (45 of 46 cipher words sure: 26 of 27 Gatica, 19 of 19 Rodríguez), `docs/_replay.py atoyac1918 --check` (270/270 units exact, 45/46 words exact, 1 marked, 0 unmarked, 0 polyphony), and `docs/_validate.py atoyac1918` (270 read tokens, 26 types, reading `-2.163`, random keys `-7.029`, z `7.0`, shuffled refit `-3.702`, z `15.5`, annealer power `-2.670`, verdict `pass`) all reproduced cleanly.
