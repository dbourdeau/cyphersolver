# Notes: R0003637, image 00198 (8/19 April 1742, despatch no. 6)

An addition to `hopken1740_code3`, whose key does the reading. The key is the work of uppla (PR #1428); no file of theirs is changed.

- Source: Stockholm, Riksarkivet, Diplomatica Turcica, SE/RA/2119/2119.1/I/9/28, image 00198 (catalogue 2244), https://sok.riksarkivet.se/bildvisning/R0003637_00198
- Two blind readers transcribed the page without the key; they agreed on 227/230 groups, a third settled the rest. That text is kept in transcription_blind_frozen.txt (SHA-256 a055c350e5b97cee96c4bbc863dd89c3234601aa76b7c6722af391ad1aad58ca).
- Afterwards every group was compared with the scan again; transcription.txt carries the corrections below.
- Read: 118 of 122 words exactly as the key gives them (96.7 %); words with a bracketed part count as holes. The key is `../key.tsv`.
The values in key_additions.tsv come from context only; they are bracketed in the reading and not used by replay.py.
- Control: 1,000 keys with shuffled values; the real key scores z = 3.67 on Swedish letter triplets and no shuffled key reaches it.

## Corrections after the blind pass

- 198R L02 g3: 2624 -> 2824 (the second digit is an 8 on the scan; both blind readers had flagged it); the key then gives "på Conjuncturerne".
- clear words: L03 "huru mycket" (was "finns mycket"), L15 "hälst när" (was "först med"), L18 "wähl behaga hehla" (was "mycke behaga hela"); two clear sentences on the right page added to the reading.
- translation: the return visit was to the French ambassador, not the Swedish; the Khan is the Khan of Crimea as far as the volume shows (see Notes).

## Notes

**The Khan.** The volume holds a letter of the Khan of Crimea to the King of Sweden, sent home with Carlson's despatches (images 227-229, read in the parent folder). "Chan" on this page is taken to be the same man; the page itself does not say so.

## Transcription doubts

- 2824 (198R L02 g3) - read: 2824; checked: image, decode, transcription; both blind readers had 2624 and flagged 6 or 8.
- 1867 (198L L07 g7, L09 g3) - read: 1867; checked: image, decode, transcription; one reader had 1267, the tie-breaker 1867.
- 2243 (198L L01 g4) - read: 2243; checked: image, decode, transcription; blot on the last digit, both readers agree.
- 1978 (198R L07 g10) - read: 1978; checked: image, decode, transcription; one reader had 1976, the tie-breaker 1978.

## Remaining gaps

- 2391 (198L L14, a word before "af någon annan") - blocker: open-codes; not in the key and the sense does not fix it.
- 1577 in in[bro]tt and 2101 in [puissan]ce (198L L08, L15) - blocker: open-codes; values from context only, bracketed.
- 1452 in efter[try]ck (198R L06) - blocker: open-codes; the key has "hvadtry"; its only gloss (train_1742_E.tsv, 555R_08, "hvad trygghet") fits "try" alone.

## Escalation

- [x] siblings: the other pages of these two addenda and the parent folder were searched for the open groups.
- [x] clear-pages: the clear text on the page and next to it was read; none of it deciphers the open groups.
- [x] known-keys: the other Höpken-Carlson keys in the repository were tried; only `../key.tsv` reads the page.
- [x] print: no printed edition found (see PRIOR_ART.md).
- [x] key-rebuild: n/a, the owner's key already reads the page.
- [x] retry: every open or doubtful group was looked at again on the scan.
