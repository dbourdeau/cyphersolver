# Arnulfo González and Álvaro Obregón: three telegrams in the QJSV table, May 1916 (for gonzalez1916)

**Read in part.** 3 telegrams of the Arnulfo González–Obregón line, all in one four-row table, QJSV. 91 of 108 cipher words are read (84.3%); the 17 holes are listed with their blockers under Remaining gaps. Staged here for the maintainers to merge into `gonzalez1916` (PR #1845).

| Telegram | Date | From → to | Cipher words | Holes | Read | English |
|---|---|---|---:|---:|---:|---|
| [5772](telegrams/5772/reading.md) | 1916-05-10 | Arnulfo González → Álvaro Obregón | 29 | 5 | 82.8% | [English](telegrams/5772/translation.md) |
| [5524](telegrams/5524/reading.md) | 1916-05-02 | Arnulfo González → Álvaro Obregón | 38 | 10 | 73.7% | [English](telegrams/5524/translation.md) |
| [5766](telegrams/5766/reading.md) | 1916-05-09 | Álvaro Obregón → Arnulfo González | 41 | 2 | 95.1% | [English](telegrams/5766/translation.md) |

## What the telegrams say

- **5772** (1916-05-10, Arnulfo González → Álvaro Obregón). Arnulfo González tells Obregón that in many towns something [possibly arms] is in residents' hands. He discusses people who joined the leaders already mentioned, some bringing their arms, and says others might follow them simply for banditry. He says that where they are concentrated they slaughter cattle, distribute meat to the people and treat the wheat harvest similarly. The word for harvests and part of the opening are damaged. This is the Durango governor's report of the conduct he attributes to the group.
- **5524** (1916-05-02, Arnulfo González → Álvaro Obregón). The Durango governor says the reserve surrounding dealings with the United States leaves him in ignorance. He does not ask Obregón to violate the secrecy. He wants Obregón's personal opinion. The original explicitly signs A. González as governor. Several nouns survive with defective letters.
- **5766** (1916-05-09, Álvaro Obregón → Arnulfo González). Obregón answers Arnulfo González about Canuto Reyes and the other surrendered chiefs: Treviño was authorised to negotiate their surrender and let them concentrate in one place; the reports of new recruiting are probably false, since they still lack arms for many of their men. He is passing the message to Treviño.

## The key

The four rows begin at signs 01, 27, 53 and 79 and count forward through A–Z, with wraparound, from the letters Q J S V. Published by impossiblebearclaw in PR #1845 (5760). Here it is applied unchanged as a known key. A training-only fit to 5772 f.9 also returned QJSV (17.1 nats ahead), and 5772 f.10 held out scored 0 of 199 shuffles. 00 has no value.

Method: read with known key. The [key](key.tsv) lists all 100 signs; [controls](CONTROLS.md) gives the held-out and planted tests.

## For the maintainers: merging into gonzalez1916

This folder only stages the QJSV telegrams of PRs #1861 (5772) and #1883 (5524, 5766) for gonzalez1916 (PR #1845, impossiblebearclaw), as the maintainers offered to move them in an integration branch once #1845 is merged. Each telegram folder is complete and credited to Craig Vander Galien; the key is impossiblebearclaw’s QJSV, unchanged.

## How to read the texts

Each telegram folder has the transcription (`transcription.txt`), the literal output of the table run by run with a word audit (`decryption.tsv`), the Spanish reading (`reading.md`) and an English translation (`translation.md`). In the reading, ⟦ ⟧ encloses what was sent in cipher; the words between the spans were sent in clear. Spaces, accents and punctuation are editorial. Square brackets mark every word that is not the table’s exact output: a slip, a damaged sign, lost letters. In the word audit a bracket gives the literal letters first and the reading after a vertical bar.

Counting: each cipher word counts once. A word split across a page break, a torn edge or the boundary with clear text is one word (in the audit its second part starts with +). Abbreviations whose letters are the table’s output count as read. Each bracketed word is a hole; a bracket covering several words counts that many. Losses whose extent cannot be measured are listed under Remaining gaps and are not counted. `python3 targets/gonzalez1916-fapecft/replay.py` recomputes every count.

Full cipher bodies: 5766 were transcribed in full on 2026-12-11. Two vision models (Gemini 4 Neon and GPT-6.2 Sol) transcribed each page independently; their agreement is given in each `transcription.txt` header; every disagreement was settled on the scan or with the table and the sense, and the sign that remains in doubt is marked `?`. The earlier collated excerpts are kept in each telegram’s `frozen/VERIFIED_PASSAGES.txt`.

## Related folders

The other telegrams of PRs #1861 and #1883 are in `castro1916` (UTLH), `millan1916` (ZFLH), `pablogonzalez1916` (JKGM), `pesqueira1916` (CEED), `trevino1916` (RBHD), `murguia1916` (OHQT), `estrada1916` (RDTU), `villarreal1920` (COEN), `zertuche1920` (DTOR), `carranza1916-fapecft` (BZBK). Each folder holds one table.

## Sources and rights

The originals are in the Fondo Álvaro Obregón of the Fideicomiso Archivos Plutarco Elías Calles y Fernando Torreblanca (FAPECFT). The University of New Mexico provides the facsimiles and names FAPECFT as the rights holder, with the digital surrogates under CC BY-NC-ND 4.0. Each reading links its folio; the images are linked, not copied. [UNM collection and rights record](https://econtent.unm.edu/digital/api/singleitem/collection/fapecft/id/504).

## Remaining gaps

- 5772: aooas (armas?), uecinos (vecinos), bandolehismo (bandolerismo), estag (están?), cosebhas (cosechas) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is
- 5524: resfrva (reserva), ectualidad (actualidad), situaciln (situación), nonicias (noticias), bova (boca), dfunden (difunden), criteerio (criterio), iuarda (guarda), kpinion (opinión) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is
- 5524: ?e (de) - blocker: illegible; a damaged, faint, overtyped or doubtful sign on the only scan; listed under Transcription doubts where the digit itself is in doubt
- 5766: rendiion (rendición) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is
- 5766: re (re…), +nd?cion (…ndición) - blocker: illegible; letters lost where the paper is torn, punched or cut on the only copy
- 5766: 1 loss of paper or text marked [gap] in the transcription (extent unknown, not counted) - blocker: illegible; the paper is torn or the line is cut on the only copy, so the number of lost words cannot be measured

## Escalation

- [x] siblings - compared the other telegrams of the same correspondence in the Obregón papers, documentary duplicates and retransmissions; no second copy of these telegrams was found among the scans.
- [x] clear-pages - read the clear passages around each cipher run and the archival abstracts for the decipherment of the time; none gives the cipher passages.
- [x] known-keys - tested the seven previously studied four-row tables and every table of this correspondence on each telegram.
- [x] print - searched the 1918 *Libro Rojo* (Cándido Aguilar), FRUS 1916, Cyphersolver and GitHub; the full Narváez (2019) and Fabela volumes are not available to us (see Prior-art search).
- [x] key-rebuild - an exhaustive search of all 456,976 row starts on the training signs; the reserved signs and planted passages tested the result.
- [x] retry - replayed every run under the table; the transcriptions were checked against the scans, with the doubtful signs listed under Transcription doubts; each remaining hole has the blocker given above.

## Transcription doubts

- ?7 (5524, run 6, sign 1) — read: ?; checked: image, decode; the sign remains unresolved.
- 53 (5766, p.28, line 2, group 13) - read: 53; checked: image, decode, transcription; overtyped 52/53, the witnesses differ; *Reyes* needs 53 (s)
- 65 and 74 (5766, p.28, last line, groups 6 and 8) - read: 65, 74; checked: image, decode, transcription; both overtyped (65/66, 72/74) and the witnesses differ; *que iniciaron* needs 65 (e) and 74 (n)
- ?2 (5766, p.29, line 1, group 3) - read: ?2; checked: image, decode; the first digit is under a punch hole; *rendición* stays a hole

## Prior-art search

Cyphersolver pull requests in all states were searched for every catalogue number, for the archive, the correspondents and the places; the 1918 *Libro Rojo* was compared passage by passage. No earlier reading of these telegrams was found. Narváez’s *Criptografía diplomática, política y militar en México, 1813–1926* (2019) and the relevant volumes of Fabela’s *Documentos históricos de la Revolución mexicana* have not been checked in full; a matching plaintext there would change the priority of the reading concerned. [Searches and results](PRIOR_ART.md).

## Reproduce

```sh
python3 targets/gonzalez1916-fapecft/replay.py
python3 docs/_replay.py gonzalez1916-fapecft --check
python3 targets/gonzalez1916-fapecft/verify_controls_1861.py /path/to/gutenberg-files
python3 targets/gonzalez1916-fapecft/verify_controls.py /path/to/gutenberg-files
```

The control scripts need NumPy and the three Project Gutenberg files listed in [sources.tsv](sources.tsv).

## Credit and AI disclosure

Readings, translations and transcriptions by Craig Vander Galien, made with AI tools under his direction: OpenAI Codex (sign transcription, key fitting, readings and translations), Anthropic Claude (checks against the images, the regrouping by key, the hole counts), and Gemini 4 Neon with GPT-6.2 Sol as two separate transcribers of the full cipher bodies. Responsibility for the readings rests with Craig Vander Galien. The key QJSV is impossiblebearclaw’s (PR #1845).
