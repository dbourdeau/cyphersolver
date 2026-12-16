# SALAMBO radiogram 502, Berlin to Moscow, 16 November 1920 (catalogue 9209)

Status: decoded, not read (15 Dec 2026). The column order is the contributor's (Craig Vander Galien, issue #2243, with OpenAI Codex and Google Gemini); the 32 or 31 rows of Russian transliteration it gives reproduce, and the contributor says they match a published Russian text. The word-by-word comparison with that text has not been made. Not on the site yet: write-up owed.

## The document

CAW-WBH I.301.8.660 part 7, PDF pp. 45-47: Polish intercept, Berlin transmission Torun 2746, indicator 32988, SALAMBO. Letter groups of five. The intercept itself was not opened here; `ciphertext.txt` is the contributor's transcription (933 positions).

## The key

A columnar transposition read out in the order of `key.tsv` (31 columns). The two blank placements (50 after group 65, 5 after group 179) are guessed from 988 = 31 x 32 and are provisional; moving the second after group 180 changes only rows 22 to 31. 

## What was checked here (15 Dec 2026, integration agent for the maintainers)

- `replay.py` fills the cipher down the columns in the listed order and reads across: 32 rows, each identical to the rows the contributor prints (`rows.txt`). Both orders are valid permutations.
- The rows read as Russian in transliteration (for 501, `naosnovaniiberlinskogodogovora`, "on the basis of the Berlin treaty"; for 502, `soglasnoxrijskomu`, `ratifikaciimira`). A transposition that gives Russian rows with every word intact is not chance, but the reading is the contributor's: no word division, translation or count of words read has been made here.
- Not checked: the transcription against the scan, and the match to the Russian print (the same edition, document 74, pp. 256-257 (Polish Bureau members to Chicherin, 15 November 1920; docs.historyrussia.org node 459191; RGASPI f. 63 d. 198), a parallel letter that carries the substance of 501 and goes on beyond 502; the edition does not print 502 as a separate telegram). The Matveev pages on docs.historyrussia.org were not opened; the catalogue review of 14 Dec found only that the two nodes exist with the stated titles and dates.

## The published parallel (the contributor's claim, not checked)

The same edition, document 74, pp. 256-257 (Polish Bureau members to Chicherin, 15 November 1920; docs.historyrussia.org node 459191; RGASPI f. 63 d. 198), a parallel letter that carries the substance of 501 and goes on beyond 502; the edition does not print 502 as a separate telegram. A continuation of the Berlin mission telegram: the fifth category, Polish communists (polskie kommunisty), according to the Riga (soglasno rizhskomu) peace, ratification of the peace, and a proposal to obtain an agreement by a private unofficial route. Wording varies between the copies. Neither match establishes a Polish decipherment, and the edition carries no CAW numbers or keys. As the contributor asked: no solve credit.

## Remaining gaps

- the word-by-word comparison of the rows with the Russian print, and so any count of words read - blocker: workable; open the Matveev pages and align the rows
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
