# Notes: R0003637, image 00378 (10/21 July 1742, signed Edv. Carlson)

An addition to `hopken1740_code3`, whose key does the reading. The key is the work of uppla (PR #1428); no file of theirs is changed.

- Source: Stockholm, Riksarkivet, Diplomatica Turcica, SE/RA/2119/2119.1/I/9/28, image 00378 (catalogue 2244), https://sok.riksarkivet.se/bildvisning/R0003637_00378
- Two blind readers transcribed the page without the key; they agreed on 87/88 groups, a third settled the rest. That text is kept in transcription_blind_frozen.txt (SHA-256 342b888d355ba226cd10e75446d26caf7252be8a39f305088f15ed6052321bc5).
- Afterwards every group was compared with the scan again; transcription.txt carries the corrections below.
- Read: 42 of 44 words exactly as the key gives them (95.5 %); words with a bracketed part count as holes. The key is `../key.tsv`.
The values in key_additions.tsv come from context only; they are bracketed in the reading and not used by replay.py.
- Control: 1,000 keys with shuffled values; the real key scores z = 4.75 on Swedish letter triplets and no shuffled key reaches it.

## Corrections after the blind pass

- no group changed.
- clear words: L14 "jag ej hunnit att" ("I have not had time to"; was "funnit"), with the translation.

## Transcription doubts

- 1928 (L01 g5) - read: 1928; checked: image, decode, transcription; one reader had 1926, the tie-breaker 1928.
- 1452 (L11 g3) - read: 1452; checked: image, decode, transcription; ink clear; the key's value "hvadtry" is doubtful (see gaps).
- 1565 (L13 g9) - read: 1565; checked: image, decode, transcription; both readers agree; the key has "serali" from one gloss.

## Remaining gaps

- 1452 in [try]gghet (L11) - blocker: open-codes; the key has "hvadtry"; its only gloss (train_1742_E.tsv, 555R_08, "hvad trygghet") fits "try" alone.
- 1565 "[serali]" (L13) - blocker: open-codes; one gloss only; "the best and surest seraglio" is odd Swedish and may hide another word.

## Escalation

- [x] siblings: the other pages of these two addenda and the parent folder were searched for the open groups.
- [x] clear-pages: the clear text on the page and next to it was read; none of it deciphers the open groups.
- [x] known-keys: the other Höpken-Carlson keys in the repository were tried; only `../key.tsv` reads the page.
- [x] print: no printed edition found (see PRIOR_ART.md).
- [x] key-rebuild: n/a, the owner's key already reads the page.
- [x] retry: every open or doubtful group was looked at again on the scan.
