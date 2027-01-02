# Jacinto B. Treviño and Álvaro Obregón: five telegrams in the RBHD table, 10–11 May 1916

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Read in part.** 5 telegrams of the Treviño–Obregón line, all in one four-row table, RBHD. 82 of 96 cipher words are read (85.4%); the 14 holes are listed with their blockers under Remaining gaps.

| Telegram | Date | From → to | Cipher words | Holes | Read | English |
|---|---|---|---:|---:|---:|---|
| [5773](telegrams/5773/reading.md) | 1916-05-10 | Jacinto B. Treviño → Álvaro Obregón | 38 | 8 | 78.9% | [English](telegrams/5773/translation.md) |
| [5775](telegrams/5775/reading.md) | 1916-05-10 | Jacinto B. Treviño → Álvaro Obregón | 9 | 0 | 100.0% | [English](telegrams/5775/translation.md) |
| [5776](telegrams/5776/reading.md) | 1916-05-10 | Álvaro Obregón → Jacinto B. Treviño | 28 | 3 | 89.3% | [English](telegrams/5776/translation.md) |
| [5778](telegrams/5778/reading.md) | 1916-05-11 | Álvaro Obregón → Jacinto B. Treviño | 16 | 3 | 81.2% | [English](telegrams/5778/translation.md) |
| [5779](telegrams/5779/reading.md) | 1916-05-11 | Jacinto B. Treviño → Álvaro Obregón | 5 | 0 | 100.0% | [English](telegrams/5779/translation.md) |

## What the telegrams say

- **5773** (1916-05-10, Jacinto B. Treviño → Álvaro Obregón). Treviño reports readiness to concentrate troops at [Chihuahua] within ten days. The infantry figure crosses a damaged margin. The three categories can be reconstructed as [1,868] infantry, [8,413] cavalry and [301] artillery and machine-gun personnel. They sum to the clear written total of 10,582. Treviño says the movement would leave some states or the Laguna region weakly garrisoned, discusses an additional contingent and rebels, and says mobilization requires suspending train movements outside the military traffic of the northern rail division. The numerals in brackets include reconstructed words. This is his reported strength.
- **5775** (1916-05-10, Jacinto B. Treviño → Álvaro Obregón). Treviño asks whether the enemy to be fought is Villa or the Americans, so he will know what kind of arms he should take. Both names are encrypted and read directly.
- **5776** (1916-05-10, Álvaro Obregón → Jacinto B. Treviño). Obregón orders Treviño to leave the relevant states garrisoned and to secure the Laguna region when moving to Chihuahua. He directs him to use the available railway rolling stock, even if rail traffic must be suspended, with an explicit exemption in clear text for passenger trains. He asks what total force Treviño will concentrate in Chihuahua. The word for traffic contains a damaged sign. The final verb crosses the cipher–clear boundary.
- **5778** (1916-05-11, Álvaro Obregón → Jacinto B. Treviño). Obregón says the purpose is to intensify the campaign in Chihuahua against the groups he calls malefactors, guard the frontier, and be ready [damaged wording] for a possible international emergency. This is Obregón's explanation to Treviño of the object of the movement.
- **5779** (1916-05-11, Jacinto B. Treviño → Álvaro Obregón). Treviño says infantry will begin departing the next day toward Chihuahua and that he is seeing to the garrisoning of the main points of the region. The destination and the phrase “this region” are encrypted and read directly.

## The key

The four rows begin at signs 01, 27, 53 and 79 and count forward through A–Z, with wraparound, from the letters R B H D. Fitted to 5773 and held out on 5775, 5776, 5778 and 5779 (334 signs; margin 45.8 nats; 0 of 199 shuffles for three reserves and 1 of 199 for 5779, 30 signs). 00 has no value.

Method: key recovered from ciphertext-only. The [key](key.tsv) lists all 100 signs; [controls](CONTROLS.md) gives the held-out and planted tests.

## How to read the texts

Each telegram folder has the transcription (`transcription.txt`), the literal output of the table run by run with a word audit (`decryption.tsv`), the Spanish reading (`reading.md`) and an English translation (`translation.md`). In the reading, ⟦ ⟧ encloses what was sent in cipher; the words between the spans were sent in clear. Spaces, accents and punctuation are editorial. Square brackets mark every word that is not the table’s exact output: a slip, a damaged sign, lost letters. In the word audit a bracket gives the literal letters first and the reading after a vertical bar.

Counting: each cipher word counts once. A word split across a page break, a torn edge or the boundary with clear text is one word (in the audit its second part starts with +). Abbreviations whose letters are the table’s output count as read. Each bracketed word is a hole; a bracket covering several words counts that many. Losses whose extent cannot be measured are listed under Remaining gaps and are not counted. `python3 targets/trevino1916/replay.py` recomputes every count.

## Related folders

The other telegrams of PRs #1861 and #1883 are in `castro1916` (UTLH), `millan1916` (ZFLH), `pablogonzalez1916` (JKGM), `pesqueira1916` (CEED), `murguia1916` (OHQT), `estrada1916` (RDTU), `villarreal1920` (COEN), `zertuche1920` (DTOR), `carranza1916-fapecft` (BZBK), `gonzalez1916-fapecft` (QJSV). Each folder holds one table.

## Sources and rights

The originals are in the Fondo Álvaro Obregón of the Fideicomiso Archivos Plutarco Elías Calles y Fernando Torreblanca (FAPECFT). The University of New Mexico provides the facsimiles and names FAPECFT as the rights holder, with the digital surrogates under CC BY-NC-ND 4.0. Each reading links its folio; the images are linked, not copied. [UNM collection and rights record](https://econtent.unm.edu/digital/api/singleitem/collection/fapecft/id/504).

## Remaining gaps

- 5773: chihuahu (Chihuahua), trecientos (trescientos), ce (de) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is
- 5773: ocho, ?tos (…tos), cuatro?ientos (cuatrocientos), ?os (los?), q?inientos (quinientos) - blocker: illegible; a damaged, faint, overtyped or doubtful sign on the only scan; listed under Transcription doubts where the digit itself is in doubt
- 5773: 1 loss of paper or text marked [gap] in the transcription and 1 unread stretch marked […] in the reading (extent unknown, not counted) - blocker: illegible; the paper is torn or the line is cut on the only copy, so the number of lost words cannot be measured
- 5776: movimcento (movimiento) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is
- 5776: trafi?o (tráfico) - blocker: illegible; a damaged, faint, overtyped or doubtful sign on the only scan; listed under Transcription doubts where the digit itself is in doubt
- 5776: re (re…), +a (á?) - blocker: illegible; letters lost where the paper is torn, punched or cut on the only copy
- 5778: estarados (estar listos?), emewgencia (emergencia) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is

## Escalation

- [x] siblings - compared the other telegrams of the same correspondence in the Obregón papers, documentary duplicates and retransmissions; no second copy of these telegrams was found among the scans.
- [x] clear-pages - read the clear passages around each cipher run and the archival abstracts for the decipherment of the time; none gives the cipher passages.
- [x] known-keys - tested the seven previously studied four-row tables and every table of this correspondence on each telegram.
- [x] print - searched the 1918 *Libro Rojo* (Cándido Aguilar), FRUS 1916, Cyphersolver and GitHub; the full Narváez (2019) and Fabela volumes are not available to us (see Prior-art search).
- [x] key-rebuild - an exhaustive search of all 456,976 row starts on the training signs; the reserved signs and planted passages tested the result.
- [x] retry - replayed every run under the table; the transcriptions were checked against the scans, with the doubtful signs listed under Transcription doubts; each remaining hole has the blocker given above.

## Transcription doubts

- ?3 (5773, f.19, interval 5, sign 1) — read: ?; checked: image, decode; original digits unresolved.
- 7? (5773, f.19, interval 6, sign 14) — read: ?; checked: image, decode; original digits unresolved.
- ?7 (5773, f.20, interval 13, sign 1) — read: ?; checked: image, decode; original digits unresolved.
- ?4 (5773, f.20, interval 14, sign 5) — read: ?; checked: image, decode; original digits unresolved.
- 2? (5776, f.66, interval 6, sign 17) — read: ?; checked: image, decode; original digits unresolved. A human reader (Brice Dudout, shape plate, 15 Dec 2026, issue 2455) chose the shape of 28 = c, which would make "tráfico" read; not adopted yet (a maintainers' decision on plate answers for overtyped digits), so it stays a hole and the count is unchanged.
- 7? (5773, f.19, interval 6, sign 14) — read: ?; checked: image, decode; the same plate set (issue 2455) read 74 = c (a 4 typed over the second digit) for "cuatrocientos"; not adopted, for the same reason.
- 46 (5776, f.66, run 2, sign 1, "guarnecidos") — read: 16 (g); checked: image, decode, transcription (one human shape plate with control questions, 15 Dec 2026, issue 2455: a 1 with a foot and a reddened left edge, chosen over the 4); the file had 46 (u, "uuarnecidos"). Corrected in `telegrams/5776/transcription.txt` and its derived files; `frozen/transcriptions/5776.txt` keeps the first reading. 16 = g and 46 = u are both in the key, which now gives "guarnecidos".

## Independent check (issue 2455, 14-15 Dec 2026)

Brice Dudout, a maintainer, with Claude drafting, compared all five telegrams with the images (UNM 507 pp. 19, 20, 52, 66 and UNM 508 pp. 4, 35) and examined the 15 holes of 5773, 5776 and 5778 one by one; doubtful digits went to a human reader on shape plates with control questions (all controls right). **Not strictly blind:** the reader had read `replay.tsv` and the decryption before looking at the images of 5773, 5776 and 5778; the doubtful digits were re-read on the images, not before our transcription. The questions were chosen where a count could move, so agreements are informative and "change" answers are no error rate.

- **Applied:** 5776, group 1 of "guarnecidos", 46 to 16 (see "Transcription doubts"); `uuarnecidos` leaves the gaps. 5776 is now 25 of 28 (89.3%), the target 82 of 96 (85.4%, was 81 of 96, 84.4%); the 95% line (92 words) is out of reach. `replay.py` and `docs/_replay.py --check` pass; `validation.tsv` has the one sign changed (RBHD/16 g for RBHD/46 u); the recorded statistical validation (-2.429 on 11 Dec) was not re-recorded, and `docs/_validate.py trevino1916` still gives verdict pass (reading -2.392 per letter, z 9.9).
- **Not applied (held for the maintainers):** cuatrocientos (5773, 74 = c) and tráfico (5776, 28 = c), two more plate answers on overtyped digits; with them the count would be 84 of 96 (87.5%).
- **Probable, not counted:** "mil ocho" + "?tos" and "?os" (5773), "q?inientos" (the visible half of the 0; only 04 gives u), and "reconcentrará" in 5776 (the pieces "re" + clear "concentrar" + "a" as one word, both cipher pieces the exact table output; a counting question for the maintainers, left as the profile's word-split rule has it).
- **Holes confirmed as they are:** "ce" for "de" (5773, the sign is 12), "emewgencia" (5778, the group is 68), chihuahu, trecientos, movimcento (the c group is 28 as written, confirmed on a plate), estarados.

The scans were not opened here; this is recorded from the issue and checked against the files (the key, `replay.py`, the decryption).

## Prior-art search

Cyphersolver pull requests in all states were searched for every catalogue number, for the archive, the correspondents and the places; the 1918 *Libro Rojo* was compared passage by passage. No earlier reading of these telegrams was found. Narváez’s *Criptografía diplomática, política y militar en México, 1813–1926* (2019) and the relevant volumes of Fabela’s *Documentos históricos de la Revolución mexicana* have not been checked in full; a matching plaintext there would change the priority of the reading concerned. [Searches and results](PRIOR_ART.md).

## Reproduce

```sh
python3 targets/trevino1916/replay.py
python3 docs/_replay.py trevino1916 --check
python3 targets/trevino1916/verify_controls_1861.py /path/to/gutenberg-files
```

The control scripts need NumPy and the three Project Gutenberg files listed in [sources.tsv](sources.tsv).

## Credit and AI disclosure

Readings, translations and transcriptions by Craig Vander Galien, made with AI tools under his direction: OpenAI Codex (sign transcription, key fitting, readings and translations), Anthropic Claude (checks against the images, the regrouping by key, the hole counts). Responsibility for the readings rests with Craig Vander Galien.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Jacinto B. Treviño, Torreón, to Álvaro Obregón, Ciudad Juárez, 10 May 1916](https://www.ww1ciphers.com/m/4533). 84% of the words of his text stand without brackets. Our own key on our own transcription gives 82% letter for letter. State kept: no higher state by our count.
