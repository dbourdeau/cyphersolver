# José Agustín Castro and Álvaro Obregón: three telegrams in the UTLH table, May 1916

**Read in part.** 3 telegrams of the Castro–Obregón line, all in one four-row table, UTLH. 51 of 76 cipher words are read (67.1%); the 25 holes are listed with their blockers under Remaining gaps. 5783 was added on 17 Dec 2026 from akmathes's PR #1893 (head 93691b94c): his transcription, reading and translation, read with this folder's table (see 5783 below).

| Telegram | Date | From → to | Cipher words | Holes | Read | English |
|---|---|---|---:|---:|---:|---|
| [5651](telegrams/5651/reading.md) | 1916-05-04 | José Agustín Castro → Álvaro Obregón | 56 | 18 | 67.9% | [English](telegrams/5651/translation.md) |
| [5768](telegrams/5768/reading.md) | 1916-05-09 | Álvaro Obregón → José Agustín Castro | 11 | 2 | 81.8% | [English](telegrams/5768/translation.md) |
| [5783](telegrams/5783/reading.md) | 1916-05-08 | Ignacio L. Pesqueira, relaying J. Agustín Castro and José A. González → Álvaro Obregón | 9 | 5 | 44.4% | [English](telegrams/5783/translation.md) |

## What the telegrams say

- **5651** (1916-05-04, José Agustín Castro → Álvaro Obregón). Castro relays Colonel José A. González's report that [Guatemalan] forces posted along the frontier had been firing on Mexicans approaching the dividing line. The encrypted name Suchiate identifies where bodies were reportedly dragged across to the [Guatemalan] side. González reports that [Felicistas] across the border were organizing to enter Mexican territory, circulating proclamations and announcing an invasion. He feared help from [Guatemalan troops]. The second sheet says they lack sufficient strength along the border to repel an invasion and renews a request to send troops to [Chiapas]. The clipped left margin interrupts several words, including the nationality, political label and final place name. These are claims by informants, relayed by Castro.
- **5768** (1916-05-09, Álvaro Obregón → José Agustín Castro). While negotiating the American withdrawal, Obregón tells Castro to renew orders for the closest possible watch on the frontier. The country name reads huatemala, consistent with Guatemala. The clear text acknowledges Colonel González's Chiapas report and asks for continuing updates. This outgoing wire independently tests the table of Castro's 4 May report.
- **5783** (1916-05-08, Ignacio L. Pesqueira relaying Castro and Colonel José A. González → Álvaro Obregón; FAPECFT inv. 79 f. 95, [UNM item 505, PDF p. 95](https://econtent.unm.edu/digital/api/collection/fapecft/id/505/download#page=95)). In clear, Pesqueira forwards Castro's message of the day before, which transcribes González's telegram of the fourth; the cipher says that Félix Díaz arrived the day before at Ayutla, Guatemala, and that the military commander of Tapachula has left for Suchiate. Pesqueira forwards it, he says, because the key is the one Castro communicates to Obregón directly. Alvarado sent the same report to Obregón in the Marte key (5652, `targets/alvarado1916/`); that parallel confirms each of the five repaired words. Transcription, reading and translation by akmathes (Allen Matheson), PR #1893; his first table for this telegram, fitted on the parallel, agrees with UTLH at 19 of 24 values ([controls](telegrams/5783/CONTROLS.md)).

## The key

The four rows begin at signs 01, 27, 53 and 79 and count forward through A–Z, with wraparound, from the letters U T L H. Fitted to the signs of 5651 f.1 alone and held out on 5651 f.2 (64 signs, 0 of 199 shuffles as high; margin over the runner-up 2.6 nats). The separate outgoing telegram 5768 tests it again: an exhaustive training-only fit on 5768 returned UTLH, 12.7 nats ahead of the next row starts, and its reserve scored 0 of 199 shuffles. 00 is the 100th sign (C).

Method: key recovered from ciphertext-only. The [key](key.tsv) lists all 100 signs; [controls](CONTROLS.md) gives the held-out and planted tests. 5783 is read with that key unchanged (read with known key); it played no part in recovering it.

## How to read the texts

Each telegram folder has the transcription (`transcription.txt`), the literal output of the table run by run with a word audit (`decryption.tsv`), the Spanish reading (`reading.md`) and an English translation (`translation.md`). In the reading, ⟦ ⟧ encloses what was sent in cipher; the words between the spans were sent in clear. Spaces, accents and punctuation are editorial. Square brackets mark every word that is not the table’s exact output: a slip, a damaged sign, lost letters. In the word audit a bracket gives the literal letters first and the reading after a vertical bar.

Counting: each cipher word counts once. A word split across a page break, a torn edge or the boundary with clear text is one word (in the audit its second part starts with +). Abbreviations whose letters are the table’s output count as read. Each bracketed word is a hole; a bracket covering several words counts that many. Losses whose extent cannot be measured are listed under Remaining gaps and are not counted. `python3 targets/castro1916/replay.py` recomputes every count.

## Related folders

The Marte telegrams of PR #1893 are in `alvarado1916` (5652, 5661, 5761), its Palermo telegram in `alvarado1920` (5507), the Washington-agency telegram in `washington1916` (5663), the El Paso consular telegram in `garcia1916` (5756), the Cabrera–Amador telegrams in `cabrera1916` and its BZBK telegram 5785 in `carranza1916`. The other telegrams of PRs #1861 and #1883 are in `millan1916` (ZFLH), `pablogonzalez1916` (JKGM), `pesqueira1916` (CEED), `trevino1916` (RBHD), `murguia1916` (OHQT), `estrada1916` (RDTU), `villarreal1920` (COEN), `zertuche1920` (DTOR), `carranza1916-fapecft` (BZBK), `gonzalez1916-fapecft` (QJSV). Each folder holds one table.

## Sources and rights

The originals are in the Fondo Álvaro Obregón of the Fideicomiso Archivos Plutarco Elías Calles y Fernando Torreblanca (FAPECFT). The University of New Mexico provides the facsimiles and names FAPECFT as the rights holder, with the digital surrogates under CC BY-NC-ND 4.0. Each reading links its folio; the images are linked, not copied. [UNM collection and rights record](https://econtent.unm.edu/digital/api/singleitem/collection/fapecft/id/504).

## Remaining gaps

- 5651: oisparan (disparan), pexiccno (mexicano), prsxima (próxima), invaaion (invasión) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is
- 5651: ?guatemeltecas (guatemaltecas) - blocker: illegible; a damaged, faint, overtyped or doubtful sign on the only scan; listed under Transcription doubts where the digit itself is in doubt
- 5651: guat (guat…), +?malcecas (…maltecas?), front (front…), +?ra (…era), mexi (mexi…), +?vnos (…canos), g (g…), +?atemala (…atemala), felicis (felicis…), +?as (…tas), p, +?tar (entrar?), reaccionar (reaccionar…), +?as (…ias), ?o, reac (reac…), +?ionarias (…cionarias), tropa (tropas?), singu (¿ningu…?), +as (…nas?), s, +?licitud (solicitud), c (C…), +?i?pas (…hiapas) - blocker: illegible; letters lost where the paper is torn, punched or cut on the only copy
- 5651: 15 losses of paper or text marked [gap] in the transcription and 15 unread stretches marked […] in the reading (extent unknown, not counted) - blocker: illegible; the paper is torn or the line is cut on the only copy, so the number of lost words cannot be measured
- 5768: huatemala (Guatemala) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is
- 5768: estric?a (estricta) - blocker: illegible; a damaged, faint, overtyped or doubtful sign on the only scan; listed under Transcription doubts where the digit itself is in doubt
- 5783: lsego (llegó), eelix (Félix), diaj (Díaz), huatemala (Guatemala), buchiate (Suchiate) - blocker: needs-physical-access; slip with no parallel in this copy: the figures are legible as transcribed and the table gives another letter; 5652 confirms the words but not the figures, and only a sending copy or another UTLH witness of the same words could separate transmission slips from alternate values (huatemala also occurs in 5768)

## Escalation

- [x] siblings - compared the other telegrams of the same correspondence in the Obregón papers, documentary duplicates and retransmissions; no second copy of these telegrams was found among the scans. 5783 has a parallel in another key, 5652 (Marte), which gives the same words.
- [x] clear-pages - read the clear passages around each cipher run and the archival abstracts for the decipherment of the time; none gives the cipher passages.
- [x] known-keys - tested the seven previously studied four-row tables and every table of this correspondence on each telegram.
- [x] print - searched the 1918 *Libro Rojo* (Cándido Aguilar), FRUS 1916, Cyphersolver and GitHub; the full Narváez (2019) and Fabela volumes are not available to us (see Prior-art search).
- [x] key-rebuild - an exhaustive search of all 456,976 row starts on the training signs; the reserved signs and planted passages tested the result.
- [x] retry - replayed every run under the table; the transcriptions were checked against the scans, with the doubtful signs listed under Transcription doubts; each remaining hole has the blocker given above.

## Transcription doubts

- ?1 (5651, f.1, interval 2, sign 1) — read: ?; checked: image, decode; original digits unresolved.
- ?1 (5651, f.1, interval 4, sign 1) — read: ?; checked: image, decode; original digits unresolved.
- ?0 (5651, f.1, interval 6, sign 1) — read: ?; checked: image, decode; original digits unresolved.
- ?8 (5651, f.1, interval 9, sign 1) — read: ?; checked: image, decode; original digits unresolved.
- ?? (5651, f.1, interval 11, sign 1) — read: ?; checked: image, decode; original digits unresolved.
- ?? (5651, f.1, interval 13, sign 1) — read: ?; checked: image, decode; original digits unresolved.
- ?? (5651, f.1, interval 15, sign 1) — read: ?; checked: image, decode; original digits unresolved.
- ?? (5651, f.1, interval 17, sign 1) — read: ?; checked: image, decode; original digits unresolved.
- ?? (5651, f.1, interval 19, sign 1) — read: ?; checked: image, decode; original digits unresolved.
- ?? (5651, f.1, interval 20, sign 1) — read: ?; checked: image, decode; original digits unresolved.
- ?? (5651, f.2, interval 26, sign 1) — read: ?; checked: image, decode; original digits unresolved.
- ?? (5651, f.2, interval 28, sign 1) — read: ?; checked: image, decode; original digits unresolved.
- 3? (5651, f.2, interval 28, sign 3) — read: ?; checked: image, decode; original digits unresolved.
- 9? (5768, run 1, sign 20) — read: ?; checked: image, decode; the sign remains unresolved.
- 53, 68, 28 (5783, cipher groups 8, 15 and 39) — read: 53, 68 and 28 in place of 35, 63 and 23 of akmathes's first pass; checked: image, decode, parallel, additional transcription (akmathes, 12 Dec 2026); the strokes under the watermark favour 53. The earlier passes are in [witnesses.md](telegrams/5783/witnesses.md).
- 25, 11, 43, 14, 69 (5783, cipher groups 2, 6, 14, 22 and 38) — read: as transcribed, giving s, e, j, h and b where the sense needs l, f, z, g and s; checked: image, decode, parallel (akmathes; 25 provisional); marked as slips in the reading.

## Prior-art search

Cyphersolver pull requests in all states were searched for every catalogue number, for the archive, the correspondents and the places; the 1918 *Libro Rojo* was compared passage by passage. No earlier reading of these telegrams was found. Narváez’s *Criptografía diplomática, política y militar en México, 1813–1926* (2019) and the relevant volumes of Fabela’s *Documentos históricos de la Revolución mexicana* have not been checked in full; a matching plaintext there would change the priority of the reading concerned. [Searches and results](PRIOR_ART.md).

## Reproduce

```sh
python3 targets/castro1916/replay.py
python3 docs/_replay.py castro1916 --check
python3 targets/castro1916/verify_controls_1861.py /path/to/gutenberg-files
python3 targets/castro1916/verify_controls.py /path/to/gutenberg-files
```

The control scripts need NumPy and the three Project Gutenberg files listed in [sources.tsv](sources.tsv).

## Credit and AI disclosure

5783: transcription, reading and translation by akmathes (Allen Matheson), PR #1893 and issue #1885, made with Anthropic Claude and OpenAI ChatGPT/Codex under his direction; integrated and reviewed here by an AI agent for the maintainers, 17 Dec 2026 (scan not reopened). 5651 and 5768: readings, translations and transcriptions by Craig Vander Galien, made with AI tools under his direction: OpenAI Codex (sign transcription, key fitting, readings and translations), Anthropic Claude (checks against the images, the regrouping by key, the hole counts). Responsibility for the readings rests with Craig Vander Galien.

## Write-up notes (11 Dec 2026)

- Images: the University of New Mexico rights record (item 504) gives the scans as CC BY-NC-ND 4.0, rights held by FAPECFT. That licence does not allow adapted copies, so the page publishes no crop and links the scans (decision of the write-up, 11 Dec 2026; the coordinator may decide otherwise).
- Places for the atlas come from the catalogue entries (5651: Oaxaca → Ciudad Juárez; 5768: Ciudad Juárez → Oaxaca), not from the telegram texts.
- Name: the notes and catalogue say José Agustín Castro. The signature is J. A. Castro and the sender is at Oaxaca; Spanish Wikipedia has the Oaxaca governor of 1916 as Jesús Agustín Castro Rivera. Not checked further; the page uses the initials. Fix the forename in the notes, profile and catalogue once it is settled.
- The decipher-reveal shows the whole cipher run of 5768 (62 signs).
