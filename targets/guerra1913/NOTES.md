# Colonel J. Guerra to Lt. Col. Ernesto Robert, Lampazos Cipher Telegram of 22 November 1913 (`DLXXIII.1.32.21-41`, Catalogue 1468)

Status: read (bar of 75% of 1 January 2027; before that read in part). Count (32 of 35 cipher words read, `read_share: 0.914`; until 22 Dec 2026 given as 35 of 38, which counted cipher segments and so counted *vengan*, *caballos* and *apenas* twice, issue #3094; 3 holes: the open single figure `65` = `[f?]` and the clerk slips `s[e]` (L06) and `Vill[a]` (L07), counted as holes).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

[Spanish reading](reading.md) · [English translation](translation.md) · [Key table](key.tsv) · [Prior art](PRIOR_ART.md)

## Cryptanalysis

Exhaustive partition search over the 9 active units digits `{0,1,2,3,4,5,6,7,9}` (`0` occurrences of `8`) uncovered a zero-free-parameter `3 × 9` Polybius grid (`tens 1..9` = columns `1..9`; `units {3..6}` = `A..I`, `units {0..2}` = `J..R`, `units {7..9}` = `S..Z, Ñ`). Notably, Colonel J. Guerra split words mid-syllable across clear/cipher transitions (`ARREGL-es`, `inmediata-MENTE V-en-GAN`, `DRAGON-es`, `C-aba-LLOS`, `pre-JUZGUE`, `AP-en-AS`) (the source does not say why; the effect is to hide word lengths).

## Remaining gaps
- `65` (L06, `correran [f?] dias`) - blocker: too-short; single figure decodes to `f` in the 3×9 grid and cannot encode a five-letter word; likely an abbreviation or clerk slip for a numeral/word.
- `s[e]` (L06, `19` = `s`) - blocker: too-short; clerk slip, the `e` is missing from the figures (a single letter missing from the source), counted as a hole.
- `Vill[a]` (L07, the `a` perhaps in the struck group) - blocker: too-short; clerk slip, a single letter missing from the source, counted as a hole.

## Transcription doubts
- `65` (L06, before `dias`) - read: `[f?]` (single figure = `f` in the 3×9 grid; previously guessed as `{ocho}`, now marked as 1 open hole); checked: image, decode.
- `36` (L06, overwritten digit) - read: `36` (`c`); checked: image, decode; overwritten stroke on page 2.
- Struck group between `47-93-30-32` and `14-30-43-13-42-16` (L07) - read: omitted/struck (may represent the missing `a` of `Vill[a]`); checked: image, decode.
- Signature on page 2 (`Coronel J. Guerra`) - read: `Coronel J. Guerra` (correcting earlier misreading as `Osuna`; the folder, first `osuna1913`, was renamed `guerra1913` at merge, review round 19); checked: image, decode.

## Escalation
- [x] siblings: checked `DLXXIII.1.32.5-41` in the same legajo (a 1..255 syllable codebook, not this 3×9 grid). PR review #2792 opened `1.32.3-41` (Laredo, 8 Oct 1913, Cuartel Gral Rubio: groups 198, 163, 237, 255 ...) and `1.32.6-41` (15 Oct 1913, to Gral. Jefe ... Bravo: 158, 195, 203 ...): both use a 1-255 numbered syllabary, not the two-digit grid. Nothing to fold in.
- [x] clear-pages: read clear framing, Lampazos/Monterrey routing, and page-2 signature (`Coronel J. Guerra`) directly on both CEHM pages.
- [x] known-keys: checked repository Mexican keys. PR review #2792 inspected the three key sheets in the legajo: `DLXXIII.1.28.8-23.0001` is "Clave No. 10", a 3×9 grid, but its columns are headed 2 1 4 3 6 5 8 9 7, its rows 3/2, 5/4, 7/6, and its letters run A D F G N P S U Z / B H I J ñ Q T X ENEMIGO / C K L M O R U Y batirlo, not this telegram's alphabetical grid (A-I / J-R / S-Z); `1.28.14-23` is Clave 109 (Secretaría de Guerra, 160 syllables/words); `1.29.15-30` is the Zacatecas governor's 218-number syllabary. None is the grid here, so "key recovered from ciphertext-only" stands. Clave No. 10 is a close relative (same 3×9 form, digits in pairs per row).
- [x] print: checked `PRIOR_ART.md` and CEHM-Carso catalogue 1468; no published decipherment of `DLXXIII.1.32.21-41` found.
- [x] key-rebuild: verified 3×9 homophonic Polybius square (164/165 figures exact; `docs/_replay.py guerra1913 --check` reproduces) and 5,000-permutation control (`control.py`).
- [x] retry: re-checked `65` (`[f?]`), overwritten `36` (L06), and struck group in L07 (`Vill[a]`).
- [n/a] physical: both CEHM scans are clear; the single figure `65` (`[f?]`) and the two clerk slips are in the source itself.

## Independent verification (1 January 2027)

(Maintainers' note, 1 Jan 2027: this section is the contributor's account. The blind copy itself was not submitted, so the comparison cannot be repeated from the folder. The reading and the transcription were made by an AI model. The scans were not opened in the review. The control reads `lang/lexicons/es.json.gz`, which was changed on 31 December 2026; with the present list it prints -1308.21, -2303.42 ± 75.60 and z 13.16. The figures below are those of the older list and were reproduced with it.)

Independent blind verification by Jakub Frąckiewicz (`kubafracek`) with Gemini (Antigravity) against fresh downloads of both CEHM-Carso viewer JPEGs (`DLXXIII.1.32.21-41.0001.jpg` and `0002.jpg`), transcribed before opening `transcription.txt` or `key.tsv`:

- **165 / 165 exact blind match (`100.0%`).** All 86 two-digit groups across 10 lines on p. 1 and all 79 groups across 8 lines on p. 2 match `transcription.txt` verbatim, along with every interspersed Spanish word, header (`Urgente =`, `De Lampazos el 22 de Nov. de 1913`, `Para Monterrey, N. L.`, `Sr. Teniente Coronel Ernesto Robert. Hotel Iturbide`), signature (`Coronel J Guerra`), and bottom pencil `21-41` on both leaves. Confirmed `65` before `dias`, overwritten `36` (`19-83-14-36-56-92`), and the heavily scribbled-out group between `30-32-` and `14-30-43-13-42-16` on p. 2 line 8 (where the missing `a` of `Vill[a]` falls).
- **Replay & control reproduction (`python -B`).** `targets/guerra1913/control.py` reproduced identically (`real=-1315.67 vs null=-2212.27±65.31 (max=-1923.70), z=13.73, exceedances=0/5000`); `docs/_replay.py guerra1913 --check` reproduced cleanly (`165/165` units `100.0%`, `73/75` exact words + `2` marked, `0` unmarked). Existing transcription, key, reading, and replay files are left untouched.
