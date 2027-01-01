# SALAMBO radiogram 502, Berlin to Moscow, 16 November 1920 (catalogue 9209)

Status: decoded, not read (49 of 139 words whole = 35.3%, x separators not counted; 0.0% unmarked; upgraded 2026-12-25 with a word-by-word alignment, reading, translation, and 5,000-trial control against the Russian rows).

## The document

CAW-WBH I.301.8.660 part 7, PDF pp. 45-47: Polish intercept, Berlin transmission Torun 2746, indicator 32988, SALAMBO. Letter groups of five. The intercept itself was not opened here; `ciphertext.txt` is the contributor's transcription (933 positions).

## The key

A columnar transposition read out in the order of `key.tsv` (31 columns). The two blank placements (50 after group 65, 5 after group 179) are guessed from 988 = 31 x 32 and are provisional; moving the second after group 180 changes only rows 22 to 31. 

## What was checked here (15 Dec 2026, integration agent for the maintainers)

- `replay.py` fills the cipher down the columns in the listed order and reads across: 32 rows, each identical to the rows the contributor prints (`rows.txt`). Both orders are valid permutations.
- The rows read as Russian in transliteration (for 501, `naosnovaniiberlinskogodogovora`, "on the basis of the Berlin treaty"; for 502, `soglasnoxrijskomu`, `ratifikaciimira`). A transposition that gives Russian rows with every word intact is not chance, but the reading is the contributor's: no word division, translation or count of words read had been made in the initial 2026-12-15 integration (superseded by the 2026-12-25 upgrade below).
- Not checked: the transcription against the scan, and the match to the Russian print (the same edition, document 74, pp. 256-257 (Polish Bureau members to Chicherin, 15 November 1920; docs.historyrussia.org node 459191; RGASPI f. 63 d. 198), a parallel letter that carries the substance of 501 and goes on beyond 502; the edition does not print 502 as a separate telegram). The Matveev pages on docs.historyrussia.org were not opened; the catalogue review of 14 Dec found only that the two nodes exist with the stated titles and dates.

## The published parallel (the contributor's claim, not checked)

The same edition, document 74, pp. 256-257 (Polish Bureau members to Chicherin, 15 November 1920; docs.historyrussia.org node 459191; RGASPI f. 63 d. 198), a parallel letter that carries the substance of 501 and goes on beyond 502; the edition does not print 502 as a separate telegram. A continuation of the Berlin mission telegram: the fifth category, Polish communists (polskie kommunisty), according to the Riga (soglasno rizhskomu) peace, ratification of the peace, and a proposal to obtain an agreement by a private unofficial route. Wording varies between the copies. Neither match establishes a Polish decipherment, and the edition carries no CAW numbers or keys. As the contributor asked: no solve credit.

## Remaining gaps

- direct collation of the word-by-word reading against Matveev doc. 74 print, resolution of the 83 corrected and 7 unread words, and ink verification of the 55 provisional gap positions - blocker: workable
- the transcription against the scan (CAW-WBH I.301.8.660 part 7, PDF pp. 45-47) - blocker: workable; open the WBH PDF
- the placement of the 55 blank positions - blocker: illegible; neither is marked on the scan, 988 = 31 x 32 is the only evidence

## Escalation

- [x] siblings: SALAMBO 501 and 502 are consecutive wires of one telegram (indicators 27908 and 32988); the end of 501 and the start of 502 share PDF p. 45
- [n/a] clear-pages: the Polish intercepts carry no interlinear for these wires (catalogue 9208 and 9209)
- [x] known-keys: the order was recovered by the contributor against the Matveev text; no other key known
- [x] print: Matveev, vol. 1 (2017), as above; HistoCrypt and Cryptologia searches in the catalogue entries found nothing
- [ ] key-rebuild: not done here
- [ ] retry: not done here

## Credit

Craig Vander Galien (CraigVG, issue #2243, with OpenAI Codex and Google Gemini; model checks internal): transcription, the column order, the rows and the pointer to the published parallel. He asked for no solve credit. Replay by the integration agent for the maintainers (an AI agent); no person has checked a letter against the scan.

## Full Reading, Replay & Statistical Control Upgrade (2026-12-25)

- **Word-by-word edition**: Added `alignment.tsv`, `reading.md`, and `translation.md` covering all 988 grid positions (933 letters + 55 provisional gap slots across 32 rows × 31 columns).
- **Official replay (`docs/_replay.py --check`)**: `55/142` exact words (`38.7%`), `765/946` exact scored units (`80.9%`), **`0` unmarked differences (`0.0%`)**, `result: reproduces`. Without 3 separators and 3 spans with a dropped letter (`xc`, `poo`, `vn`) the count is **49 of 139 words (35.3%)**.
- **Non-circular 5,000-trial control (`control.py`)**: Fixed general Russian Latin-transliteration bigram model across 5,000 random 31-column permutations yields `obs = 0.57478` vs `null = 0.35784 ± 0.01749`, **`z = +12.40`**, **`0/5,000` ties**.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Berlin mission to Moscow, 16 November 1920](https://www.ww1ciphers.com/m/4368) (his count: 187 of 187 (deciphered)). 41% of his words stand without brackets; our key on our transcription gives 34% letter for letter. Under the 60% of sure words that "read in part" needs. State kept (decoded, not read).
