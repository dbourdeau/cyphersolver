# `reyes1890` — Bernardo Reyes 1890–1891 Border Intelligence Key (CEHM-Carso DLI-1: `#10745`, `#10749`, `#10751`, `#10752`)

Status: **read** (21 of 22 cipher words, 95.5%; three of the four letters complete; `#10745` 4 of 5 words, read under the short-text floor of 19 Nov 2026 with 1 hole, `latrs` before `-revoltosos`). Until the write-up of 15 Dec 2026 the folder was labelled read in part.

## Summary

Four letters from General Bernardo Reyes in Monterrey to Generals Emiliano Lojero (Matamoros) and Lorenzo García (August 1890 – November 1891, CEHM-Carso Fondo DLI-1) share a proposed two-digit homophonic substitution key (`48` distinct groups across `134` tokens, zero conflicts). The key is structurally distinct from `reyes1886`, `meza1901`, and `limantour1909`: tens digits divide into three homophonic row families (`A = {1, 5, 9}`, `B = {2, 6, 7}`, `C = {3, 4, 8}`) and units digits `0..9` fix the letter column across all three rows of a family.

A fifth letter from the same volume (`#10753`, `DLI-1.7.4072`, 4 Dec 1891, 13 groups) was tested separately and could not be assigned confidently. It is in another key, that of Major Hernández, and reads *Silvestre Ruiz* (Tarruck Wheeler, issue #4295, [hernandez1891](../hernandez1891/NOTES.md)).

## Internal check

The split and key were saved locally before the recorded decode. This was an internal comparison without a public pre-measurement timestamp. Agreement is with the proposed reading. No independent reference plaintext was used.

The surrounding Spanish, including *dos hombres que … de … entre los* and *del … del …*, helped recover the key from #10745 and #10752 page 1. The initial 32 assignments cover 56 of 76 reserved groups. The three row predictions bring coverage to 60. The full 48 assignments include fills from the reserved text. All covered positions agree with the later transcription of the reading. The same-column matches are descriptive because that pattern also guided the fills.

The initial output was `?onte?a?or`, `gavi?l?t?ene??r?a`, `seten?a?o?bres`, `??ndaral??nas?entes`, `unirse??`, `ca?arino`. The September letter gives Santiago Montemayor in clear. The November copy uses *gavilla* in clear. The key by itself did not supply every letter of either name. The last name Garza is editorial.

Only seven complete five-letter windows survive the gaps on the reserved text. In 10,000 random permutations of the 32 assignments, seven scored at least as well. The whole-text validation includes later inferences.

## Transcription doubts

- `10752p1_R1` pos 2 (`13` vs `73`) — read: `13` (`o` in `con`); checked: image, decode; enlarged CEHM scan shows straight vertical `1` without horizontal crossbar, and `13 = o` fits `con` identically with other `13 = o` tokens.
- `10751_R1` pos 9 (`48` vs `43`) — read: `48` (`i` in `tiene`); checked: image, decode; enlarged scan shows closed lower loop `8`, and `48` follows the `C`-family column `8 = i` (`18, 58, 98, 48`).
- `10751_R2` pos 8 (`69` vs `67`) — read: `69` (`h` in `hombres`); checked: image, decode; enlarged scan shows closed top loop `9`, and `67 = l` is already fixed in `gavilla` and `unírsele`.
- `10751_R2` pos 9 (`13`, faint `1`) — read: `13` (`o` in `hombres`); checked: image, decode; vertical `1` stroke is faint under letterpress ink bleed, confirmed by `13 = o` across all four letters.
- `10752p2_R1` pos 19 (`10`, under CEHM watermark) — read: `10` (`s` in `gentes`); checked: image, decode; digits `10` remain visible beneath the translucent watermark and match `10 = s` elsewhere in the corpus.

- `10752p2_R1` pos 1 — read: 42 or 92. Checked: image, decode. The curved first stroke also resembles the next 9. Both values give m in the proposed key. Treat 42 as tentative.
- `10752p2_R2` pos 3–4 — read: 18 and 71, tentatively. Checked: image, decode. A separate first look gave 15 and 11. The local forms and Spanish favour 18 and 71.

- `10745_R2` pos 4 (`58` vs `55`) — read: `58` (`i` in `espía`); checked: image, decode, transcription; enlarged, the faint second figure has the thin lower-left loop and cross-stroke of the hand's `8` (as in `18` of R1) and lacks the heavy starting blob of its `5`. `55` would give `espaa`.
- `10745_R3` pos 5 (`50` vs `53`) — read: `50` (`s`); checked: image, decode, transcription; the last figure is a closed `0`, not a `3`.

## Remaining gaps

- `10745_R3` — blocker: too-short. The scan gives 67.55.60.71.50, hence *latrs*, joined by a dash to *revoltosos*. *latr[o]s* (an o left out, "thieves") would fit the sense; it occurs once and no parallel tests it, so it is a proposal and counts as a hole.

## Escalation

- [x] siblings: checked neighboring Fondo DLI-1 items in CEHM-Carso (`#10745, #10749, #10751, #10752, #10753`); `#10753` (4 Dec 1891, Reyes to Hernández) did not give a convincing match and was excluded.
- [x] clear-pages: checked full letterbook pages for all four items; none carries an interlinear or separate contemporary decipherment.
- [x] known-keys: tested `reyes1886`, `meza1901`, `limantour1909`, and `diaz1886` keys; none matches the 1890–1891 table.
- [x] print: checked CEHM catalogue records (50610, 51373, 59137, 60935), DECODE, Lasry, Cryptiana/Tomokiyo, Zenodo, and Google Books full-text searches; no printed edition or reading found.
- [x] key-rebuild: the 48 observed assignments apply without a second value. Several are singletons.
- [x] retry: the enlarged scan confirms the five figures in #10745 R3 (checked again at the write-up, 15 Dec 2026, with the 58 of R2). On #10752 page 2 compare 18 with the 8 of 58 and 71 with the preceding line.

## AI Disclosure

Gemini and Claude assisted with the transcription, decipherment and draft. Codex checked samples and ran separate controls. These are internal reviews. No maintainer reading grade is supplied.
