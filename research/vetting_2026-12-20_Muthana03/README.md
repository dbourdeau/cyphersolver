# Vetting, Muthana03 (2026-12-20)

Ten leads vetted under `research/VET.md`, reserved in issue #2829. Run by Muthana03 with Claude Code (Anthropic Opus 5.5
coordinating, three Fable agents). `python research/vet.py --check vetting.json` prints `result: pass`. Per-lead notes
(what was looked at, routes that worked and blocked) are in `notes/<id>.md`.

**Revised 21 Dec 2026 after review (rebased on main):** leads 11290, 11293 and 7050 were promoted to the catalogue and
7276 and 7275 were closed on main on 18-19 Dec, so their blocks are removed from `vetting.json`. Their findings are kept
in the table below and in `notes/<id>.md` for the catalogue entries. `vetting.json` now holds 7041, 3644, 3985, 10789
and 3999, and `python research/vet.py --check vetting.json` prints `result: pass` on the rebased branch.

| Lead | Verdict | In short |
|---|---|---|
| 7041 | open | DoJ word-code cablegram, San Juan to Gregory, 17 Apr 1917 (M1085 roll 302 frame 0442): no translation filed. A reading in part with the one-part code and the glossed drafts of the same roll followed in issue #2840. |
| 11290 | partly_read (block removed; on main) | Reyes archive telegrams: Escontría 1902 has its typed clear text filed beside it (DLI.34.6728.1); 4925, 5406 (continues on DLI.28.5406.2) and 6603 unread, five held keys fail. |
| 3644 | partly_read | Laurens to Bourdieu 1782: Laurens Papers vol. 15 prints four of the code numbers (68, 36, 54, 23) in the Franklin postscript; 29, 21, 55, 57, 56, 67, 20 open. |
| 7276 | read (block removed; on main) | Van Bleiswijk to the Constantinople legation, 1774: glossed above every cipher line. |
| 3985 | read | Johann Friedrich to Brück, 1549: every group glossed; f. 3v carries a longer passage the lead missed, also glossed. |
| 7275 | duplicate (block removed; on main) | Same document as target `albornoz1646` (PARES 403 on the first request; leaf not seen here). |
| 7050 | duplicate (block removed; on main) | Same volume as target `buys1800`; dispatch No. 26, recorded there without a clear copy, has one on scan 0451 right. |
| 10789 | not_cipher | Göbel's notebook: Q-code radio traffic and Morse practice. |
| 11293 | unvetted (block removed; on main) | Vespucci 1514, BNCF Teca serves 865 px only; interlinear words may be a decipherment. |
| 3999 | unvetted | Mémoire vive behind an Anubis proof-of-work page; views 338, 348-349, 363-364, 448, 545-546 need a person's browser. |

Blocks met and left alone: PARES (403), Google Books (403 after a few requests), Mémoire vive (Anubis), BNCF Teca
(low resolution only).
