# Agustín Millán and Obregón’s headquarters: three telegrams in the ZFLH table, May 1916

**Read.** 3 telegrams of the Millán line, all in one four-row table, ZFLH. 67 of 85 cipher words are read (78.8%); the 18 remaining holes are listed with their blockers under Remaining gaps.

30 December 2026: telegram 5763 set to read by the short-text floor of README Conventions (at most two holes in a text of under 40 cipher words). 7 of 8 words.

1 January 2027: six handwritten digit misreads on 5758 fols. 19–22 corrected from native-resolution scans, raising 5758 from 36 of 56 (64.3%) to 43 of 56 (76.8%; 42 of 56 = 75.0% even without `Sta.`) and the folder from 60 of 85 (70.6%) to 67 of 85 (78.8%). Four of the six corrected figures (`r6.16=15`, `r7.5=29`, `r8.2=41`, `r9.6=34`) agree with George Lasry's December 2026 revision in [ww1ciphers_lasry.md](ww1ciphers_lasry.md) and are credited to Lasry; the other two (`r4.6=00` in *Carpio*, `r10.12=69` in *hombres*) are new scan corrections. All three telegrams pass the 75% threshold.

| Telegram | Date | From → to | Cipher words | Holes | Read | English |
|---|---|---|---:|---:|---:|---|
| [5758](telegrams/5758/reading.md) | 1916-05-08 | Agustín Millán → Álvaro Obregón | 56 | 13 | 76.8% | [English](telegrams/5758/translation.md) |
| [5762](telegrams/5762/reading.md) | 1916-05-08 | Álvaro Obregón → Agustín Millán | 21 | 4 | 81.0% | [English](telegrams/5762/translation.md) |
| [5763](telegrams/5763/reading.md) | 1916-05-08 | Francisco R. Serrano → Jesús M. Garza | 8 | 1 | 87.5% | [English](telegrams/5763/translation.md) |

## What the telegrams say

- **5758** (1916-05-08, Agustín Millán → Álvaro Obregón). Millán disputes assertions by General Pablo [González] about the garrisons. He cites his own six-day inspection, names General Fermín Carpio as responsible for the zone, and gives detachments including Topilejo with 150 men and Milpa Alta with 150. A further list includes [San] Gregorio, [San] Mateo Xalpa, Xochimilco, and Santa Cruz; several labels and numbers have damaged letters. He says he recently reinforced a detachment with a hundred men [of Supremos Poderes]. He reports a demand for further men at Topilejo and says he lacks them. The held-out sheets continue the same handwritten dispatch.
- **5762** (1916-05-08, Álvaro Obregón → Agustín Millán). Obregón recalls orders for a garrison at Topilejo and other places in the Federal District. He says González reports the positions are still ungarrisoned and wants them occupied urgently. The cipher gives the danger of an enemy attack, apparently on the columns' rear. The left margin damages the final part. The closing clear instruction explicitly names the Serrano–Sáenz key and directs Millán to Colonel Garza at Hotel Isabel.
- **5763** (1916-05-08, Francisco R. Serrano → Jesús M. Garza). Serrano tells Garza they are leaving at night. He adds that things look bad, using the idiom color de hormiga. The two letters between the clear Es and noche are defective, so the exact time expression is uncertain. The heading names the Serrano–Sáenz key.

## The key

The four rows begin at signs 01, 27, 53 and 79 and count forward through A–Z, with wraparound, from the letters Z F L H. Fitted to 5758 ff.17–20 and held out on ff.21–23 (155 signs, where none of 199 shuffled texts scored as high). Exhaustive training-only fits on the separate telegrams 5762 and 5763 also selected ZFLH first, and none of 199 shuffles matched the key on either reserve. 00 is the 100th sign.

Method: key recovered from ciphertext-only. The [key](key.tsv) lists all 100 signs; [controls](CONTROLS.md) gives the held-out and planted tests.

## How to read the texts

Each telegram folder has the transcription (`transcription.txt`), the literal output of the table run by run with a word audit (`decryption.tsv`), the Spanish reading (`reading.md`) and an English translation (`translation.md`). In the reading, ⟦ ⟧ encloses what was sent in cipher; the words between the spans were sent in clear. Spaces, accents and punctuation are editorial. Square brackets mark every word that is not the table’s exact output: a slip, a damaged sign, lost letters. In the word audit a bracket gives the literal letters first and the reading after a vertical bar.

Counting: each cipher word counts once. A word split across a page break, a torn edge or the boundary with clear text is one word (in the audit its second part starts with +). Abbreviations whose letters are the table’s output count as read. Each bracketed word is a hole; a bracket covering several words counts that many. Losses whose extent cannot be measured are listed under Remaining gaps and are not counted. `python3 targets/millan1916/replay.py` recomputes every count.

## Related folders

The other telegrams of PRs #1861 and #1883 are in `castro1916` (UTLH), `pablogonzalez1916` (JKGM), `pesqueira1916` (CEED), `trevino1916` (RBHD), `murguia1916` (OHQT), `estrada1916` (RDTU), `villarreal1920` (COEN), `zertuche1920` (DTOR), `carranza1916-fapecft` (BZBK), `gonzalez1916-fapecft` (QJSV). Each folder holds one table.

## Sources and rights

The originals are in the Fondo Álvaro Obregón of the Fideicomiso Archivos Plutarco Elías Calles y Fernando Torreblanca (FAPECFT). The University of New Mexico provides the facsimiles and names FAPECFT as the rights holder, with the digital surrogates under CC BY-NC-ND 4.0. Each reading links its folio; the images are linked, not copied. [UNM collection and rights record](https://econtent.unm.edu/digital/api/singleitem/collection/fapecft/id/504).

## Remaining gaps

- 5758: co, gonzalef (González), sn (San), sn (San), cimcuent (cincuent…), +a (…a), nativhtas (Nativitas), veinjicinco (veinticinco), dc (de), pnderes (Poderes), gonialez (González), cualks (cuales) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is
- 5758: p - blocker: illegible; letters lost where the paper is torn, punched or cut on the only copy
- 5758: cienteutle - blocker: no-key-material; the letters are the table’s output but the name is not identified
- 5762: pi?e (pide), ?e (de), ?etaguardia (retaguardia) - blocker: illegible; a damaged, faint, overtyped or doubtful sign on the only scan; listed under Transcription doubts where the digit itself is in doubt
- 5762: ata - blocker: illegible; letters lost where the paper is torn, punched or cut on the only copy
- 5763: za - blocker: illegible; a damaged, faint, overtyped or doubtful sign on the only scan; listed under Transcription doubts where the digit itself is in doubt

## Escalation

- [x] siblings - compared the other telegrams of the same correspondence in the Obregón papers, documentary duplicates and retransmissions; no second copy of these telegrams was found among the scans.
- [x] clear-pages - read the clear passages around each cipher run and the archival abstracts for the decipherment of the time; none gives the cipher passages.
- [x] known-keys - tested the seven previously studied four-row tables and every table of this correspondence on each telegram.
- [x] print - searched the 1918 *Libro Rojo* (Cándido Aguilar), FRUS 1916, Cyphersolver and GitHub; the full Narváez (2019) and Fabela volumes are not available to us (see Prior-art search).
- [x] key-rebuild - an exhaustive search of all 456,976 row starts on the training signs; the reserved signs and planted passages tested the result.
- [x] retry - replayed every run under the table; the transcriptions were checked against the scans, with the doubtful signs listed under Transcription doubts; each remaining hole has the blocker given above.

## Transcription doubts

- r4.6 (5758, f.19, line 1) — read: 00 (c, Fermín Carpio) in place of 09; checked: image, decode; two closed ovals with no descending tail, matching 00 on line 6 of the same page. Obregón's 9 May summary (UNM 506 p. 47) names General Fermín Carpio in clear. `frozen/transcriptions/5758.txt` keeps the original signs.
- r6.16 (5758, f.20, line 2) (agrees with George Lasry, [ww1ciphers_lasry.md](ww1ciphers_lasry.md)) — read: 15 (n, ciento) in place of 45; checked: image, decode; single diagonal stroke of 1 (matching 15 on line 3), no crossbar of 4 (contrast 41 at start of line 2).
- r7.5 (5758, f.21, line 1) (agrees with George Lasry, [ww1ciphers_lasry.md](ww1ciphers_lasry.md)) — read: 29 (h, Xochimilco) in place of 39; checked: image, decode; curved top loop and flat horizontal base of 2 (matching 25 on the same line), not 3.
- r8.2 (5758, f.21, line 2) (agrees with George Lasry, [ww1ciphers_lasry.md](ww1ciphers_lasry.md)) — read: 41 (t, Sta.) in place of 11; checked: image, decode; sharp angular 4 with horizontal bar and vertical stem (matching 45 on line 8 and 48 on line 4). Abbreviation kept literal (`Sta.`, like `Sr.` and `Gral.`).
- r9.6 (5758, f.21, line 8) (agrees with George Lasry, [ww1ciphers_lasry.md](ww1ciphers_lasry.md)) — read: 34 (m, Xochimilco) in place of 37; checked: image, decode; angular L-corner and vertical stem of 4 (matching 45 at start of the same line; contrast barred 7 in adjacent 76 and 70).
- r10.12 (5758, f.22, line 2) — read: 69 (b, hombres) in place of 67; checked: image, decode; closed oval loop at top of 9 (matching 09 at start of the same line).
- ?? (5762, run 2, sign 4) — read: ?; checked: image, decode; the sign remains unresolved.
- ?1 (5762, run 3, sign 20) — read: ?; checked: image, decode; the sign remains unresolved.
- ?? (5762, run 4, sign 16) — read: ?; checked: image, decode; the sign remains unresolved.

## Prior-art search

Cyphersolver pull requests in all states were searched for every catalogue number, for the archive, the correspondents and the places; the 1918 *Libro Rojo* was compared passage by passage. No earlier reading of these telegrams was found. Narváez’s *Criptografía diplomática, política y militar en México, 1813–1926* (2019) and the relevant volumes of Fabela’s *Documentos históricos de la Revolución mexicana* have not been checked in full; a matching plaintext there would change the priority of the reading concerned. [Searches and results](PRIOR_ART.md).

## Reproduce

```sh
python3 targets/millan1916/replay.py
python3 docs/_replay.py millan1916 --check
python3 targets/millan1916/verify_controls_1861.py /path/to/gutenberg-files
python3 targets/millan1916/verify_controls.py /path/to/gutenberg-files
```

The control scripts need NumPy and the three Project Gutenberg files listed in [sources.tsv](sources.tsv).

## Credit and AI disclosure

Four figure readings on 5758 fols. 20–21 (`r6.16=15`, `r7.5=29`, `r8.2=41`, `r9.6=34`) agree with George Lasry's December 2026 revision recorded in [ww1ciphers_lasry.md](ww1ciphers_lasry.md) and are credited to Lasry. Readings, translations and transcriptions by Craig Vander Galien, made with AI tools under his direction: OpenAI Codex (sign transcription, key fitting, readings and translations), Anthropic Claude (checks against the images, the regrouping by key, the hole counts). Responsibility for the readings rests with Craig Vander Galien.

## Write-up notes (11 Dec 2026)

- Images: the University of New Mexico rights record (item 504) gives the scans as CC BY-NC-ND 4.0, rights held by FAPECFT. That licence does not allow adapted copies, so the page publishes no crop and links the scans (decision of the write-up, 11 Dec 2026; the coordinator may decide otherwise).
- The wires 5762 and 5763 say in clear that they are in the Serrano–Sáenz key; both decode with ZFLH, as does 5758. That names the table; it does not give values.
- The catalogue lists a related wire not read here: Obregón's acknowledgement of 5758 at UNM item 506 fol. 45 and its forwarding to Pablo González in a separately ciphered wire (fols. 47–48).
- The decipher-reveal shows the held-out runs of 5758 (ff.21–23, 155 signs).

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Agustín Millán, Mexico City, to Álvaro Obregón, Ciudad Juárez, 8 May 1916](https://www.ww1ciphers.com/m/4525) (his count: 68 of 68 (deciphered)). 82% of his words stand without brackets; our key on our transcription gives 71% letter for letter. The folder has a stricter count of its own (a word on a rare, probable or corrected cell is a hole), which its replay holds the profile to. State kept (read in part) on 31 December 2026.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Agustín Millán, Mexico City, to Álvaro Obregón, Ciudad Juárez, 8 May 1916](https://www.ww1ciphers.com/m/4525). 82% of the words of his text stand without brackets. Our own key on our own transcription gives 79% letter for letter. State kept: no higher state by our count.
