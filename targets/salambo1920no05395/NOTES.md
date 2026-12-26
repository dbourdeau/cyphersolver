# Viktor Kopp to Georgy Chicherin, SALAMBO radiogram 05395 of 6 December 1920 (Cat. 12121)

Status: not read (decoded, not read: frozen 25-column SALAMBO Family 05 key from `targets/chicherin1920no7808` / `targets/kopp1920no796` confirmed at high statistical significance on all 395 cells, revealing a bilingual Russian relay preamble from Kopp followed by a German-language message concerning the *Russischer Kommunistischer Jugendverband*, a congress session/resolution, and an urgent summons to Berlin).

## Summary

CAW-WBH, NDWP Division II, `I.301.8.660` part 5, PDF pp. 136–137 (Toruń reception `4082`; Sheet I is PDF p. 137 with clear header `berlin nr 87 w 96 - tschitscherin moskau - funkspruch nummer 6 vom sechsten dezember 1920 [salambo] nul piat deviat piat tri deviat stop`; Sheet II is PDF p. 136 with closing `05395 - Kopp ar -`). The Polish clerk uses a macron/bar (`ū`) to distinguish `u` from unbarred `n`. Trimming 6-letter `kloder` -> `klder` (Sheet I L05), padding 4-letter `pore` -> `pore?` (Sheet I L08), and localizing 1 dropped 5-letter group (`?????`) at the exact group boundary between `lpoio` and `exsin` (Sheet II L05, wire offset 350, inside plain col 01) yields exactly 395 cells matching closing indicator `05395`.

## Transcription doubts

- Opening indicator is spoken as `nul piat deviat piat tri deviat` (`059539`, a transmission garble of `05395`); closing indicator on Sheet II is cleanly `05395 - Kopp ar -`, matching the 395-cell grid.
- Sheet I L05: crossed-out false start `dtd` before `dtram` is omitted; 6-letter `kloder` is trimmed to `klder` (which restores `freund[e]` on row 08 and `getroft[e]n` on row 09).
- Sheet I L08: 4-letter `pore` is padded to `pore?`.
- Sheet II L05: 1 missing 5-letter group (`?????`) is inserted at the exact group boundary between `lpoio` and `exsin` (wire offset 350, plain col 01 rows 03–07).
- The ciphertext contains 0 occurrences of `c`, `h`, `j`, `y` (absent from the Soviet SALAMBO Russian-Latin alphabet), and ~10–15% single-cell reception/transliteration garbles occur across the German body (`besxluii` for `beschluss`, `nvtvewdig` for `notwendig`, `niiktotatt` for `nicht statt`, `nappkkerlin` for `nach berlin`).

## Remaining gaps

- needs-second-reader: full word-by-word ink collation and paleographic audit of the garbled German cells to upgrade from `decoded, not read` to `read in part`.

## Escalation

- [x] print: transcribed directly from high-resolution scans of `I_301_8_660_5.pdf` pp. 136–137 (respecting clerk's barred `ū` vs unbarred `n`).
- [x] known-keys: matched closing indicator `05395` to SALAMBO Family 05 (`targets/chicherin1920no7808` / `targets/kopp1920no796`, `W=25`).
- [x] siblings: verified 0 collisions for `#12121`, `05395`, and `059539` across `origin/main` and GitHub PRs.
- [n/a] clear-pages: no clear companion sheet in the intercept file.
