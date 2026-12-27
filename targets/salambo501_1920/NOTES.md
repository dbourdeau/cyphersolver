# SALAMBO radiogram 501, Berlin to Moscow, 16 November 1920 (catalogue 9208)

Status: in progress. Read in part: 66 of 132 words (50.0%) stand whole in the key output; the other 66 are corrected. The column order is the contributor's (Craig Vander Galien, issue #2243, with OpenAI Codex and Google Gemini); the 32 or 31 rows of Russian transliteration it gives reproduce, and the contributor says they match a published Russian text. The word-by-word comparison with that text has not been made. Not on the site yet: write-up owed.

## The document

CAW-WBH I.301.8.660 part 7, PDF pp. 42-45: Polish intercept, Berlin transmission Torun 2745, indicator 27908, SALAMBO. Letter groups of five. The intercept itself was not opened here; `ciphertext.txt` is the contributor's transcription (908 positions).

## The key

A columnar transposition read out in the order of `key.tsv` (30 columns). The 908 positions include one unread letter; columns 1 to 8 have 31 positions, the others 30. 

## What was checked here (15 Dec 2026, integration agent for the maintainers)

- `replay.py` fills the cipher down the columns in the listed order and reads across: 31 rows, each identical to the rows the contributor prints (`rows.txt`). Both orders are valid permutations.
- The rows read as Russian in transliteration (for 501, `naosnovaniiberlinskogodogovora`, "on the basis of the Berlin treaty"; for 502, `soglasnoxrijskomu`, `ratifikaciimira`). A transposition that gives Russian rows with every word intact is not chance, but the reading is the contributor's: the word division, the translation and the count were added on 25 December 2026 (below).
- Not checked: the transcription against the scan, and the match to the Russian print (G. F. Matveev (ed.), Sovetsko-polskie otnosheniya v 1918-1945 gg., vol. 1 (Moscow, Aspekt Press, 2017), document 76, p. 259 (Kopp to Chicherin, 16 November 1920; docs.historyrussia.org node 459193; RGASPI f. 63 d. 315)). The Matveev pages on docs.historyrussia.org were not opened; the catalogue review of 14 Dec found only that the two nodes exist with the stated titles and dates.

## The published parallel (the contributor's claim, not checked)

G. F. Matveev (ed.), Sovetsko-polskie otnosheniya v 1918-1945 gg., vol. 1 (Moscow, Aspekt Press, 2017), document 76, p. 259 (Kopp to Chicherin, 16 November 1920; docs.historyrussia.org node 459193; RGASPI f. 63 d. 315). Kopp (Berlin) to Chicherin, 16 November 1920: a reference to 316/8094 of 7 November, the argument on the Berlin treaty (na osnovanii berlinskogo dogovora), the Polish demands, and a continuation mark followed by four names (Vitt, Varskii, Brodovskii, Lapinskii) as in the parallel. Wording varies between the copies. Neither match establishes a Polish decipherment, and the edition carries no CAW numbers or keys. As the contributor asked: no solve credit.

## Remaining gaps

- the word-by-word comparison of the rows with the Russian print - blocker: workable; open the Matveev pages and align the rows
- the transcription against the scan (CAW-WBH I.301.8.660 part 7, PDF pp. 42-45) - blocker: workable; open the WBH PDF. The same letters are confused again and again in the 66 corrected words (g for q, c for e, a for d, v for o), so many corrections may be on the sheet
- the one unread letter in the rows - blocker: illegible; read from the scan only

## Escalation

- [x] siblings: SALAMBO 501 and 502 are consecutive wires of one telegram (indicators 27908 and 32988); the end of 501 and the start of 502 share PDF p. 45
- [n/a] clear-pages: the Polish intercepts carry no interlinear for these wires (catalogue 9208 and 9209)
- [x] known-keys: the order was recovered by the contributor against the Matveev text; no other key known
- [x] print: Matveev, vol. 1 (2017), as above; HistoCrypt and Cryptologia searches in the catalogue entries found nothing
- [ ] key-rebuild: not done here
- [ ] retry: not done here

## Credit

Craig Vander Galien (CraigVG, issue #2243, with OpenAI Codex and Google Gemini; model checks internal): transcription, the column order, the rows and the pointer to the published parallel. He asked for no solve credit. Replay by the integration agent for the maintainers (an AI agent); no person has checked a letter against the scan.

## Reading & Verification Upgrade (2026-12-25)
- Added full marked word-by-word alignment (`alignment.tsv`, `reading.md`) and English translation (`translation.md`).
- Extended `replay.py` with `mechanical()` and `reading()` for `docs/_replay.py --check`: `0.0%` unmarked. The tool prints `89/155` because it also counts the x separators. Without 22 x and one stray r the count is **66 of 132 words (50.0%)**.
- Added non-circular 5,000-trial Russian bigram control (`control.py`): observed `0.38343` vs null `0.24323 +/- 0.01264` -> **`z = +11.09`, `0/5,000` ties** (`p < 0.0002`).
- Added `sources.tsv` with SHA-256 of `I_301_8_660_7.pdf` (`7814d78fa77571bf8a5da5087cbd4d895d6efdd0129802901e3d212fae8c5906`).
