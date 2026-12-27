# Seven Miss Wooster initialism postcards, Barnet to Shenley, 1909–1910 (Catalogues #7192–#7197, #7199): not a cipher

Status: no write-up (not a cipher: word initials, found by Tomáš Pavuk before; the messages are not read). All seven postcards addressed to `Miss Wooster, The Grange, Shenley, Herts` (postmarked Barnet, 27 December 1909 – 13 February 1910; HCPortal 1322, 1334–1339) consist of rows of English word initials with recurring opening and closing formulas (plus clear text `"15. to 11."` and a small bracketed note on HCPortal 1322), not a keyed cryptographic cipher. Whether these seven catalogue entries are closed as `not a cipher` is for the maintainers to decide.

## What it is

- Seven picture postcards (Barnet Church and Julius Bendix *The Charterhouse Series No. 902*) sent weekly from Barnet to `Miss Wooster, The Grange, Shenley, Herts`.
- All seven address-side scans were downloaded from HCPortal and visually transcribed in full (`sources.tsv` records SHA-256 hashes for all seven scans; `reading.md` gives full line-by-line transcriptions of all seven cards).
- Punctuation is inconsistent across the cards: many letters have full stops, some are followed by short dashes, and **many letters have no full stop at all**.
- The earliest card, **27 December 1909 (HCPortal 1322, Cat. #7195)**, also contains **clear text** embedded among the initials: `"15. to 11."` on line 3 and a small bracketed note `(in mins)` (or `(in mms)`) at the end of line 2.
- All proposed expansions (such as `"My Own Darling"`, `"With Every Love ..."`, `"From Your [Ever Affectionate And] Devoted C."`) are **proposals / conjectures only**; **the messages themselves are not read**.

## Prior art (`JOPPA5/hcsolve`)

Tomáš Pavuk (`pavuk`) previously identified all seven postcards as word-initial abbreviations with full transcriptions in `JOPPA5/hcsolve` (`https://github.com/JOPPA5/hcsolve/tree/main/ciphers`, entries `hcp-1322` and `hcp-1334` to `hcp-1339`, 30 October 2026). Full card-by-card comparison between our transcriptions and Pavuk's is documented in `reading.md`. Key differences and corrections:

- **HCPortal 1322 (Cat. #7195)**: All 48 single capitals and `"15 to 11."` agree with Pavuk (`hcp-1322/NOTES.md`). For the bracketed clear-text note at the end of L2, both we and Pavuk note the middle strokes are run together (`(in mins)` / `(in mms)`, not secure). Our earlier draft had only a fragment `M. O. D. ... F. Y. D. C.` and missed L1 `G` and `A`, the clear text, and the `E D A A C E M C` ending.
- **HCPortal 1338 (Cat. #7194)**: All 35 letters agree with Pavuk (`hcp-1338/NOTES.md`).
- **HCPortal 1339 (Cat. #7196)**: All 33 legible letters and the overwritten/unresolved sign `[?]` at L3 sign 1 agree with Pavuk (`hcp-1339/NOTES.md`), including ambiguous L2 sign 4 (`H`/`B`), L4 sign 6 (`F`/`E`), and L5 sign 1 (`L`, vs sister-formula `Y`). Our earlier draft had only a fragment and assumed `Y` at L5 sign 1.
- **HCPortal 1335 (Cat. #7192)**: All 36 letters agree with Pavuk (`hcp-1335/NOTES.md`), including doubtful L2 sign 2/3 (`D`/`R`) and L3 sign 4 (`R` on crease). Our earlier draft had only a fragment.
- **HCPortal 1336 (Cat. #7193)**: Two differences with Pavuk (`hcp-1336/SOLUTION.md`): (1) L2 sign 3 has a heavy ink blot over a looped/crossed stem — our earlier draft read `Y`, whereas Pavuk leaves it open as `[J/L/H/F?]`; we now mark it `[?]` (`[J/L/H/F/Y?]`); (2) L2 sign 5 we read `B` while Pavuk notes `[B/R]`. The other 33 letters agree.
- **HCPortal 1334 (Cat. #7199)**: Two differences with our earlier draft vs Pavuk (`hcp-1334/NOTES.md`): (1) L2 ends with a retraced `D` (`... W. T. D. D / D. E. ...`), which our earlier draft misread as `I` (`... W. T. D. I. D. E. ...`); corrected to `D` in agreement with Pavuk; (2) L3 sign 4 is heavily inked — our earlier draft read `N`, whereas Pavuk reads `W` (noting `N` is not excluded); we record `W` (`N` not excluded). All other 44 signs agree (45 total including `B. L. T. N.`).
- **HCPortal 1337 (Cat. #7197)**: Our earlier draft normalized L1 sign 2 to `O` (`M. O. D.`), whereas the scan actually shows `G` (open arc with mid-bar, matching 1322 L1 sign 2; Pavuk reads `G`, noting `C` is not excluded). Corrected to `G`; all 33 letters now agree with Pavuk (`hcp-1337/NOTES.md`).

## Transcription doubts

- `1322` L2 bracketed note `(in mins)` / `(in mms)` and L3 `S. I.` (`S/I/J` shapes are closely similar) and L4 sign 5 `Y` (`T` not excluded).
- `1339` L3 sign 1 `[?]` (heavily overwritten/crossed-out stem, unresolved), L2 sign 4 `H`/`B`, L4 sign 6 `F`/`E`, L5 sign 1 `L` (written as `L` though sister formula has `Y`).
- `1335` L2 sign 3 `D`/`R` and L3 sign 4 `R` on a paper crease.
- `1336` L2 sign 3 `[?]` (`[J/L/H/F/Y?]`, heavy top ink blot) and L2 sign 5 `B`/`R`.
- `1334` L3 sign 4 `W`/`N` (heavy ink) and L2 sign 9 retraced `D`.
- `1337` L1 sign 2 `G` (`C` not excluded; open arc with mid-bar as on `1322`).

## Remaining gaps

- **The messages themselves are not read.** Because word-initial shorthand discards all letters after the first letter of each word, there is no key and no unique inverse; without external clear-text letters from the same correspondents, every expansion (including the recurring opening/closing phrases) remains a proposal.

## Escalation

- [x] prior art: cited and credited `pavuk` (`JOPPA5/hcsolve`, `hcp-1322`, `hcp-1334`–`1339`, 30 October 2026) and listed all transcription differences.
- [x] catalogue note: submitted full transcriptions of all seven cards (`#7192`–`#7197`, `#7199`); whether they are closed as `not a cipher` is for the maintainers to decide.
