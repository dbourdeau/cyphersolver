# `reyes1890` — Bernardo Reyes 1890–1891 Border Intelligence Key (CEHM-Carso DLI-1: `#10745`, `#10749`, `#10751`, `#10752`)

Status: **read** (21 of 24 cipher words, 87.5%; five letters. `#10749`, `#10751` and `#10752` are complete. `#10745` has 3 of 5 words and DLI-1.7.3788 has 1 of 2; both are read under the short-text floor of 19 Nov 2026, with 2 holes and 1 hole). Until 27 Dec 2026: 21 of 22 words in four letters. Until the write-up of 15 Dec 2026 the folder was labelled read in part.

## Summary

Four letters from General Bernardo Reyes in Monterrey to Generals Emiliano Lojero (Matamoros) and Lorenzo García (August 1890 – November 1891, CEHM-Carso Fondo DLI-1) share a two-digit homophonic substitution key. It was found from the four letters (`48` distinct groups across `134` tokens) and confirmed and corrected by five telegrams with a clear text of the time (see below). A fifth letter, DLI-1.7.3788, was added on 27 December 2026. The key is structurally distinct from `reyes1886`, `meza1901`, and `limantour1909`: tens digits divide into three homophonic row families (`A = {1, 5, 9}`, `B = {2, 6, 7}`, `C = {3, 4, 8}`) and units digits `0..9` fix the letter column across all three rows of a family.

Another letter from the same volume (`#10753`, `DLI-1.7.4072`, 4 Dec 1891, 13 groups) was tested separately and could not be assigned confidently. It is in another key, that of Major Hernández, and reads *Silvestre Ruiz* (Tarruck Wheeler, issue #4295, [hernandez1891](../hernandez1891/NOTES.md)).

## Five telegrams with a clear text (27 December 2026)

Tarruck Wheeler, with Claude, found five telegrams of 1890 and 1891 in the same key with their clear text in the archive ([issue #4442](https://github.com/dbourdeau/cyphersolver/issues/4442)). None is in the catalogue.

| Telegram | Clear text | Numbers |
|---|---|---|
| [DLI.13.2461.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/13/2461/1/DLI.13.2461.1.0001.jpg), Lojero to Reyes, 11 August 1890 | pencil, image 8 | 130 |
| [DLI.13.2511.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/13/2511/1/DLI.13.2511.1.0001.jpg), Lojero to Reyes, 11 September 1890 | pencil, image 5 | 87 (first page) |
| [DLI.15.2865.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/15/2865/1/DLI.15.2865.1.0001.jpg), Lojero to Reyes, 23 November 1891 | below the numbers | 25 |
| [DLI.15.2870.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/15/2870/1/DLI.15.2870.1.0001.jpg), García to Reyes, 24 November 1891 | pencil above the numbers | 21 |
| [DLI.15.2871.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/15/2871/1/DLI.15.2871.1.0001.jpg), García to Reyes, 24 November 1891 | image 3 | 476 |

By the contributor's count 733 of 739 numbers fit this table, which is an alphabet when the last figures are put in the order below:

| Tens | 5 | 6 | 4 | 9 | 8 | 7 | 2 | 3 | 1 | 0 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1, 5, 9 | a | b | e | g | i | (k) | m | o | q | s |
| 2, 6, 7 | c | d | f | h | j | l | n | p | r | t |
| 3, 4, 8 | u | v | x | y | z | ll | ñ | | *fuerza* | |

The review of 27 December read the two short ones, 2865 (*arrestado Tente Corl Sánchez*) and 2870 (*Tente Corl Alejo Sánchez*), on the scan: all 46 numbers give the letters of the clear text, with 48 = z in *Sánchez* and 78 = j in *Alejo*. The other three were not opened.

Three values of the first key were wrong, each used once in these letters:

- 48 is z, not i. The number in *tiene* (`10751_R1` pos 9) is 98, with a worn second figure.
- 42 is ñ, not m. The number in *mandar* (`10752p2_R1` pos 1) is 92.
- 68 is j, not v. The scan of `10745_R4` has 68 in *revoltosos*; v is 86, so the figures were probably exchanged when the message was written.

DLI.13.2461.1 is the message "en clave fecha de ayer" that #10749 answers. A struck draft of the answer on its image 6 has *Montemayor* in clear (by the contributor; not opened in the review).

**DLI-1.7.3788**, Reyes to Lojero, 12 November 1891: "Los finados Severo Castillo y su hermano, no eran comisi[o]nados de mis exploradores." The project's sweep of 21 December 2026 had found it and noted that it reads with this key. The 25 numbers were compared with the scan: no difference. Tarruck Wheeler then found the clear text of the same day in the same copybook ([DLI-1.7.3806](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI-1/7/3806/DLI-1.7.3806.0001.jpg), issue #4442, 28 December 2026; the scan was opened in the review). It has the same words, which confirms the reading and 44 = x in *exploradores*. It writes *comisionados* with one o, so the second o of the cipher is a slip. The two words that went in cipher are underlined in the clear text.

## Internal check

This section describes the first key of 14 December 2026, before the corrections above.


The split and key were saved locally before the recorded decode. This was an internal comparison without a public pre-measurement timestamp. Agreement is with the proposed reading. No independent reference plaintext was used.

The surrounding Spanish, including *dos hombres que … de … entre los* and *del … del …*, helped recover the key from #10745 and #10752 page 1. The initial 32 assignments cover 56 of 76 reserved groups. The three row predictions bring coverage to 60. The full 48 assignments include fills from the reserved text. All covered positions agree with the later transcription of the reading. The same-column matches are descriptive because that pattern also guided the fills.

The initial output was `?onte?a?or`, `gavi?l?t?ene??r?a`, `seten?a?o?bres`, `??ndaral??nas?entes`, `unirse??`, `ca?arino`. The September letter gives Santiago Montemayor in clear. The November copy uses *gavilla* in clear. The key by itself did not supply every letter of either name. The last name Garza is editorial.

Only seven complete five-letter windows survive the gaps on the reserved text. In 10,000 random permutations of the 32 assignments, seven scored at least as well. The whole-text validation includes later inferences.

## Transcription doubts

- `10752p1_R1` pos 2 (`13` vs `73`) — read: `13` (`o` in `con`); checked: image, decode; enlarged CEHM scan shows straight vertical `1` without horizontal crossbar, and `13 = o` fits `con` identically with other `13 = o` tokens.
- `10751_R1` pos 9 (`98`, before 27 Dec 2026 `48`) — read: `98` (`i` in `tiene`); checked: image, decode. The second figure is worn. Five AI readers who did not know the text saw a 9 first; for the second figure they had 8 twice, 5 twice and 3 once (issue #4442). `48` is z by the clear texts.
- `10751_R2` pos 8 (`69` vs `67`) — read: `69` (`h` in `hombres`); checked: image, decode; enlarged scan shows closed top loop `9`, and `67 = l` is already fixed in `gavilla` and `unírsele`.
- `10751_R2` pos 9 (`13`, faint `1`) — read: `13` (`o` in `hombres`); checked: image, decode; vertical `1` stroke is faint under letterpress ink bleed, confirmed by `13 = o` across all four letters.
- `10752p2_R1` pos 19 (`10`, under CEHM watermark) — read: `10` (`s` in `gentes`); checked: image, decode; digits `10` remain visible beneath the translucent watermark and match `10 = s` elsewhere in the corpus.

- `10752p2_R1` pos 1 (`92`, before 27 Dec 2026 `42`) — read: `92` (`m` in `mandar`); checked: image, decode. The curved first stroke also resembles the next 9. `42` is ñ by the clear texts, so only 92 gives a word.
- `10745_R4` pos 3 — read: `68`, as on the scan; `86` (v) is expected. Checked: image, decode. The v is counted as supplied.
- `10752p2_R2` pos 3–4 — read: 18 and 71, tentatively. Checked: image, decode. A separate first look gave 15 and 11. The local forms and Spanish favour 18 and 71.

- `10745_R2` pos 4 (`58` vs `55`) — read: `58` (`i` in `espía`); checked: image, decode, transcription; enlarged, the faint second figure has the thin lower-left loop and cross-stroke of the hand's `8` (as in `18` of R1) and lacks the heavy starting blob of its `5`. `55` would give `espaa`.
- `10745_R3` pos 5 (`50` vs `53`) — read: `50` (`s`); checked: image, decode, transcription; the last figure is a closed `0`, not a `3`.

## Remaining gaps

- `10745_R4`, the v of *revoltosos* (68 for 86) — blocker: too-short. A slip of the writer; the word is certain by the sense but counted as a hole.
- DLI-1.7.3788, *comisioonados* (one o too many) — blocker: too-short. A slip of the writer, as the clear text (DLI-1.7.3806) shows; still counted as a hole.
- `10745_R3` — blocker: too-short. The scan gives 67.55.60.71.50, hence *latrs*, joined by a dash to *revoltosos*. *latr[o]s* (an o left out, "thieves") would fit the sense; it occurs once and no parallel tests it, so it is a proposal and counts as a hole.

## Escalation

- [x] siblings: five telegrams with a clear text and DLI-1.7.3788 (27 Dec 2026, issue #4442). Earlier: checked neighboring Fondo DLI-1 items in CEHM-Carso (`#10745, #10749, #10751, #10752, #10753`); `#10753` (4 Dec 1891, Reyes to Hernández) did not give a convincing match and was excluded.
- [x] clear-pages: checked full letterbook pages for all four items; none carries an interlinear or separate contemporary decipherment.
- [x] known-keys: tested `reyes1886`, `meza1901`, `limantour1909`, and `diaz1886` keys; none matches the 1890–1891 table.
- [x] print: checked CEHM catalogue records (50610, 51373, 59137, 60935), DECODE, Lasry, Cryptiana/Tomokiyo, Zenodo, and Google Books full-text searches; no printed edition or reading found.
- [x] key-rebuild: the first 48 assignments; three of them corrected from the clear texts on 27 Dec 2026.
- [x] retry: the enlarged scan confirms the five figures in #10745 R3 (checked again at the write-up, 15 Dec 2026, with the 58 of R2). On #10752 page 2 compare 18 with the 8 of 58 and 71 with the preceding line.

## Credits

Key, transcription and reading of the four letters: Craig Vander Galien (PR #2437). The five clear texts, the three corrections, the order of the alphabet and the reading of DLI-1.7.3788: Tarruck Wheeler with Claude (issue #4442, CC BY 4.0). The scans belong to CEHM-Carso and are linked, not copied.

## AI Disclosure

Gemini and Claude assisted with the transcription, decipherment and draft. Codex checked samples and ran separate controls. These are internal reviews. No maintainer reading grade is supplied.
