# Pablo González’s reports relayed by Ignacio L. Pesqueira: two telegrams in the JKGM table, 7 May 1916

**Read in part.** 2 telegrams of Pablo González’s reports relayed through Pesqueira, all in one four-row table, JKGM. 16 of 24 cipher words are read (66.7%); the 8 holes are listed with their blockers under Remaining gaps.

The repository's reading verdict for this folder is "not established": the statistical test is underdetermined (152 signs, 24 cipher words), as the contributor also states. The maintainers keep the label "read in part" (decision of 11 Dec 2026): the holes are marked and the Spanish reads as sense, but the key is not independently confirmed by the statistics.

| Telegram | Date | From → to | Cipher words | Holes | Read | English |
|---|---|---|---:|---:|---:|---|
| [5755](telegrams/5755/reading.md) | 1916-05-07 | Pablo González, relayed by Ignacio L. Pesqueira → Álvaro Obregón | 12 | 4 | 66.7% | [English](telegrams/5755/translation.md) |
| [5757](telegrams/5757/reading.md) | 1916-05-07 | Pablo González, relayed by Ignacio L. Pesqueira → Álvaro Obregón | 12 | 4 | 66.7% | [English](telegrams/5757/translation.md) |

## What the telegrams say

- **5755** (1916-05-07, Pablo González, relayed by Ignacio L. Pesqueira → Álvaro Obregón). Pablo González tells Obregón through Pesqueira that [Topilejo] has yet to be garrisoned despite Obregón's earlier order. He asks that the order be repeated so the place can be garrisoned with four hundred men, to prevent the enemy from attacking their rear. The number reads directly. The place spelling and two verbs need repairs. The last two letters of “hombres” appear in clear at the start of the next line.
- **5757** (1916-05-07, Pablo González, relayed by Ignacio L. Pesqueira → Álvaro Obregón). In a second message through Pesqueira, Pablo González asks for urgent delivery to General Carlos Tejada at Ocuilan via Toluca. The item appears to be [fifty thousand .30-30 cartridges]. The destination, route, recipient's name and two occurrences of “treinta” read directly. Three words that give the quantity and article require repairs.

## The key

The four rows begin at signs 01, 27, 53 and 79 and count forward through A–Z, with wraparound, from the letters J K G M. Fitted to 5755 and held out on 5757 (69 signs, 0 of 199 shuffles). The margin over the next row starts on the reserve is small (0.6 nats), so nearby settings are not excluded by the reserve alone; the reading of both telegrams in the table is the evidence. A blind second transcription of 5755 f.33 matched all 83 signs. 00 has no value.

Method: key recovered from ciphertext-only. The [key](key.tsv) lists all 100 signs; [controls](CONTROLS.md) gives the held-out and planted tests.

## How to read the texts

Each telegram folder has the transcription (`transcription.txt`), the literal output of the table run by run with a word audit (`decryption.tsv`), the Spanish reading (`reading.md`) and an English translation (`translation.md`). In the reading, ⟦ ⟧ encloses what was sent in cipher; the words between the spans were sent in clear. Spaces, accents and punctuation are editorial. Square brackets mark every word that is not the table’s exact output: a slip, a damaged sign, lost letters. In the word audit a bracket gives the literal letters first and the reading after a vertical bar.

Counting: each cipher word counts once. A word split across a page break, a torn edge or the boundary with clear text is one word (in the audit its second part starts with +). Abbreviations whose letters are the table’s output count as read. Each bracketed word is a hole; a bracket covering several words counts that many. Losses whose extent cannot be measured are listed under Remaining gaps and are not counted. `python3 targets/pablogonzalez1916/replay.py` recomputes every count.

## Related folders

The other telegrams of PRs #1861 and #1883 are in `castro1916` (UTLH), `millan1916` (ZFLH), `pesqueira1916` (CEED), `trevino1916` (RBHD), `murguia1916` (OHQT), `estrada1916` (RDTU), `villarreal1920` (COEN), `zertuche1920` (DTOR), `carranza1916-fapecft` (BZBK), `gonzalez1916-fapecft` (QJSV). Each folder holds one table.

## Sources and rights

The originals are in the Fondo Álvaro Obregón of the Fideicomiso Archivos Plutarco Elías Calles y Fernando Torreblanca (FAPECFT). The University of New Mexico provides the facsimiles and names FAPECFT as the rights holder, with the digital surrogates under CC BY-NC-ND 4.0. Each reading links its folio; the images are linked, not copied. [UNM collection and rights record](https://econtent.unm.edu/digital/api/singleitem/collection/fapecft/id/504).

## Remaining gaps

- 5755: tokilejo (Topilejo), guarnecidy (guarnecido?), hombr (hombres), atacdrnos (atacarnos) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is
- 5757: dral (Gral.), cinnuenta (cincuenta), jil (mil), cartucros (cartuchos) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is

## Escalation

- [x] siblings - compared the other telegrams of the same correspondence in the Obregón papers, documentary duplicates and retransmissions; no second copy of these telegrams was found among the scans.
- [x] clear-pages - read the clear passages around each cipher run and the archival abstracts for the decipherment of the time; none gives the cipher passages.
- [x] known-keys - tested the seven previously studied four-row tables and every table of this correspondence on each telegram.
- [x] print - searched the 1918 *Libro Rojo* (Cándido Aguilar), FRUS 1916, Cyphersolver and GitHub; the full Narváez (2019) and Fabela volumes are not available to us (see Prior-art search).
- [x] key-rebuild - an exhaustive search of all 456,976 row starts on the training signs; the reserved signs and planted passages tested the result.
- [x] retry - replayed every run under the table; the transcriptions were checked against the scans, with the doubtful signs listed under Transcription doubts; each remaining hole has the blocker given above.

## Transcription doubts

- none: no sign of these transcriptions was left unresolved; uncertain letters of words are marked in the readings and counted as holes

## Prior-art search

Cyphersolver pull requests in all states were searched for every catalogue number, for the archive, the correspondents and the places; the 1918 *Libro Rojo* was compared passage by passage. No earlier reading of these telegrams was found. Narváez’s *Criptografía diplomática, política y militar en México, 1813–1926* (2019) and the relevant volumes of Fabela’s *Documentos históricos de la Revolución mexicana* have not been checked in full; a matching plaintext there would change the priority of the reading concerned. [Searches and results](PRIOR_ART.md).

## Reproduce

```sh
python3 targets/pablogonzalez1916/replay.py
python3 docs/_replay.py pablogonzalez1916 --check
python3 targets/pablogonzalez1916/verify_controls_1861.py /path/to/gutenberg-files
```

The control scripts need NumPy and the three Project Gutenberg files listed in [sources.tsv](sources.tsv).

## Credit and AI disclosure

Readings, translations and transcriptions by Craig Vander Galien, made with AI tools under his direction: OpenAI Codex (sign transcription, key fitting, readings and translations), Anthropic Claude (checks against the images, the regrouping by key, the hole counts). Responsibility for the readings rests with Craig Vander Galien.

## Write-up notes (11 Dec 2026)

- Images: the University of New Mexico rights record (item 504) gives the scans as CC BY-NC-ND 4.0, rights held by FAPECFT. That licence does not allow adapted copies, so the page publishes no crop and links the scans (decision of the write-up, 11 Dec 2026; the coordinator may decide otherwise).
- Cross-check with a second table: Obregón's wire to Millán of 8 May (5762, in millan1916, table ZFLH) reports González's complaint that Topilejo and other places are still ungarrisoned and asks for them to be garrisoned against an enemy attack on the rear. 5755 (table JKGM) says the same: Topilejo, enemigo, retaguardia. This is agreement of content only, not a statistical test, and both readings are by the same team. It does not change the reading verdict (not established) or the label (read in part).
- The decipher-reveal shows the whole cipher run of 5757 (69 signs).
