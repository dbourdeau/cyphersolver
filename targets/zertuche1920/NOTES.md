# Juan C. Zertuche to Álvaro Obregón: two telegrams in the DTOR table, June–July 1920

**Read in part.** 2 telegrams of Zertuche’s telegrams, all in one four-row table, DTOR. 97 of 120 cipher words are read (80.8%); the 23 holes are listed with their blockers under Remaining gaps.

| Telegram | Date | From → to | Cipher words | Holes | Read | English |
|---|---|---|---:|---:|---:|---|
| [5508](telegrams/5508/reading.md) | 1920-06 | Juan C. Zertuche → Álvaro Obregón | 28 | 9 | 67.9% | [English](telegrams/5508/translation.md) |
| [5509](telegrams/5509/reading.md) | 1920-07-19 | Juan C. Zertuche → Álvaro Obregón | 92 | 14 | 84.8% | [English](telegrams/5509/translation.md) |

## What the telegrams say

- **5508** (1920-06, Juan C. Zertuche → Álvaro Obregón). Zertuche discusses a circular and an order concerning federal troops entering Chiapas. Parts of the name, verbs and final date word are damaged. Marginal pencil letters are visible on the opening numbers. They were not used to choose the table; the two words under them are the table's exact output.
- **5509** (1920-07-19, Juan C. Zertuche → Álvaro Obregón). In telegram 783, marked Indescifrable in the margin, Zertuche warns of serious disturbances, reports Villista activity in [Chihuahua] and discontent in the capital, and blames the government's ineptitude. He criticizes Calles and the president, whose attitude he calls complacencia apostólica. His predictions and political accusations are attributed to him. The June and July fits agree on the first three bands; of the four July signs in the fourth band, three read with the June table, which is used here.

## Places, dates and context

From the vetting of catalogue items 5508 and 5509 (8 December 2026, dbourdeau with Codex), recorded here because the entries leave the catalogue; not re-checked against the images for the write-up. 5508 is telegram No. 34 from Tapachula, Chiapas, with a Culiacán office stamp of 30 June 1920 (the day on the form is 29 or 30); PDF pp. 6–7 are the retransmission of 2 July from Arriaga. Obregón's telegram of 6 July (p. 8) asks about the missing repeat of the urgent cipher of 30 June. 5509 is telegram No. 783, Mexico City, 19 July 1920, with "Indescifrable" written across the first page; a telegram of 20 July in UNM item 3317, p. 16, reports that Zertuche's message could not be deciphered.

## The key

The four rows begin at signs 01, 27, 53 and 79 and count forward through A–Z, with wraparound, from the letters D T O R. Fitted to the training signs of 5508 (143 signs); DTOR led the next row starts by 20 nats; its own 14-sign reserve is weak (1 of 199 shuffles as high). The same table reads the separate July telegram 5509 (0 of 199 shuffles). 00 has no value.

Method: key recovered from ciphertext-only. The [key](key.tsv) lists all 100 signs; [controls](CONTROLS.md) gives the held-out and planted tests.

## One table for June and July

PR #1883 read 5508 (June) with DTOR and 5509 (19 July) with DTOV. The two differ only in the fourth row (signs 79–99), where DTOV is DTOR shifted by four letters. 5509 uses the fourth row four times. Sign 88 occurs three times: under DTOR it gives *a* in *Chiapas*, *nota* and *hundirá*; under DTOV it gives *Chiapes*, *note* and *hundire*. Sign 97 occurs once, in *dominarlas*, where DTOV gives *n* and DTOR gives *j*. In 5508 the fourth row reads *combatir*, *tropa*, *circular*, *hoy* and *federal* only under DTOR. So both telegrams are in one table, DTOR, and 5509 is read with it here: three words that were holes under DTOV are now exact, and *dominarlas* stays a hole (a slip, 97 for n). The DTOV fit of 5509 led the next row starts by only 3.6 nats, which is what a fourth row seen four times allows. The per-telegram controls of 5509 (telegrams/5509/CONTROLS.md, control.json) are the original frozen DTOV fit and are kept unchanged as a record.

## 5508 and its retransmission

5508 survives twice: the telegram on PDF pp. 4–5 and a signed retransmission by Zertuche on pp. 6–7 ([retransmission.json](telegrams/5508/retransmission.json) gives both decodes). The edition transcribes the first copy. Where its signs give a wrong letter and the retransmission gives the word exactly (*conozco*, *circular*, *federal*, *decente*, *contará*, *con*, *mañana*), the word is read from the retransmission: it stays in brackets in the reading and the audit, marked "read from the retransmission", and counts as read. Where both copies have the same wrong signs (*qe*, *abheapas*), the slip is Zertuche's own and the word stays a hole. The two opening words *de* and *hoy*, which have pencilled letters above them, are the table's exact output and count as read.

## How to read the texts

Each telegram folder has the transcription (`transcription.txt`), the literal output of the table run by run with a word audit (`decryption.tsv`), the Spanish reading (`reading.md`) and an English translation (`translation.md`). In the reading, ⟦ ⟧ encloses what was sent in cipher; the words between the spans were sent in clear. Spaces, accents and punctuation are editorial. Square brackets mark every word that is not the table’s exact output: a slip, a damaged sign, lost letters. In the word audit a bracket gives the literal letters first and the reading after a vertical bar.

Counting: each cipher word counts once. A word split across a page break, a torn edge or the boundary with clear text is one word (in the audit its second part starts with +). Abbreviations whose letters are the table’s output count as read. Each bracketed word is a hole; a bracket covering several words counts that many. Losses whose extent cannot be measured are listed under Remaining gaps and are not counted. `python3 targets/zertuche1920/replay.py` recomputes every count.

## Related folders

The other telegrams of PRs #1861 and #1883 are in `castro1916` (UTLH), `millan1916` (ZFLH), `pablogonzalez1916` (JKGM), `pesqueira1916` (CEED), `trevino1916` (RBHD), `murguia1916` (OHQT), `estrada1916` (RDTU), `villarreal1920` (COEN), `carranza1916-fapecft` (BZBK), `gonzalez1916-fapecft` (QJSV). Each folder holds one table.

## Sources and rights

The originals are in the Fondo Álvaro Obregón of the Fideicomiso Archivos Plutarco Elías Calles y Fernando Torreblanca (FAPECFT). The University of New Mexico provides the facsimiles and names FAPECFT as the rights holder, with the digital surrogates under CC BY-NC-ND 4.0. Each reading links its folio; the images are linked, not copied. [UNM collection and rights record](https://econtent.unm.edu/digital/api/singleitem/collection/fapecft/id/504).

## Remaining gaps

- 5508: ordeoando (ordenando), tooa (toda), sejnterne (se interne), jovilizar (movilizar), chxapamewos (chiapaneños) - blocker: needs-physical-access; both surviving copies are wrong at this word, in different ways (the retransmission of pp. 6–7 has orrdenando, toba, seilterne, movili?al, chxahanecos); only Zertuche's draft could settle it
- 5508: qe (que), abheapas (a Chiapas) - blocker: illegible; the sender’s own slip: the signed retransmission (pp. 6–7) has the same signs, so no copy gives the word
- 5509: chihuahca (Chihuahua), incremente (incremento), intranquililidad (intranquilidad), pa (la), conmce (conoce), irevenir (prevenir), sublevcciones (sublevaciones), tuc (que), domijarlas (dominarlas), eobra (obra), pow (por), contrcrio (contrario), isenciaeimente (isenciaeimente?) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is
- 5509: darba?ie (barbarie?) - blocker: illegible; a damaged, faint, overtyped or doubtful sign on the only scan; listed under Transcription doubts where the digit itself is in doubt

## Escalation

- [x] siblings - compared the other telegrams of the same correspondence in the Obregón papers, documentary duplicates and retransmissions; the signed retransmission of 5508 (pp. 6–7) is used as described above; no other second copy was found among the scans.
- [x] clear-pages - read the clear passages around each cipher run and the archival abstracts for the decipherment of the time; none gives the cipher passages.
- [x] known-keys - tested the seven previously studied four-row tables and every table of this correspondence on each telegram.
- [x] print - searched the 1918 *Libro Rojo* (Cándido Aguilar), FRUS 1916, Cyphersolver and GitHub; the full Narváez (2019) and Fabela volumes are not available to us (see Prior-art search).
- [x] key-rebuild - an exhaustive search of all 456,976 row starts on the training signs; the reserved signs and planted passages tested the result.
- [x] retry - replayed every run under the table; the transcriptions were checked against the scans, with the doubtful signs listed under Transcription doubts; each remaining hole has the blocker given above.

## Transcription doubts

- 5? (5509, run 12, sign 41) — read: ?; checked: image, decode; the sign remains unresolved.

## Prior-art search

Cyphersolver pull requests in all states were searched for every catalogue number, for the archive, the correspondents and the places; the 1918 *Libro Rojo* was compared passage by passage. No earlier reading of these telegrams was found. Narváez’s *Criptografía diplomática, política y militar en México, 1813–1926* (2019) and the relevant volumes of Fabela’s *Documentos históricos de la Revolución mexicana* have not been checked in full; a matching plaintext there would change the priority of the reading concerned. [Searches and results](PRIOR_ART.md).

## Reproduce

```sh
python3 targets/zertuche1920/replay.py
python3 docs/_replay.py zertuche1920 --check
python3 targets/zertuche1920/verify_controls.py /path/to/gutenberg-files
```

The control scripts need NumPy and the three Project Gutenberg files listed in [corpora.tsv](corpora.tsv).

## Credit and AI disclosure

Readings, translations and transcriptions by Craig Vander Galien, made with AI tools under his direction: OpenAI Codex (sign transcription, key fitting, readings and translations), Anthropic Claude (checks against the images, the regrouping by key, the hole counts). Responsibility for the readings rests with Craig Vander Galien.
