# Notes: R0003637, image 00246 (10/21 May 1742, despatch no. 9)

An addition to `hopken1740_code3`, whose key does the reading. The key is the work of uppla (PR #1428); no file of theirs is changed.

- Source: Stockholm, Riksarkivet, Diplomatica Turcica, SE/RA/2119/2119.1/I/9/28, image 00246 (catalogue 2244), https://sok.riksarkivet.se/bildvisning/R0003637_00246
- Two blind readers transcribed the page without the key; they agreed on 114/115 groups, a third settled the rest. That text is kept in transcription_blind_frozen.txt (SHA-256 e5a639430ab73845213189b87770cf462ed405eb454456f14196a390e1be1aad).
- Afterwards every group was compared with the scan again; transcription.txt carries the corrections below.
- Read: 50 of 52 words exactly as the key gives them (96.2 %); words with a bracketed part count as holes. The key is `../key.tsv`.
The values in key_additions.tsv come from context only; they are bracketed in the reading and not used by replay.py.
- Control: 1,000 keys with shuffled values; the real key scores z = 4.38 on Swedish letter triplets and no shuffled key reaches it.

## Corrections after the blind pass

- no group changed.
- clear words: 246L L10 "deße saker" (was "dessa seder"); L12 "Detlikwähl lärer man snart kunna se dag härutinnan ..." (was an invented sentence, "erfara huru dessa saker komma att slutas"); 246R L16 "hon" (was "han").
- reading: the end "efter yttersta förmåga arbetar" was not on the page and is removed; the page ends at "hvar på jag efter".

## Notes

The sentence runs on to the next page, which is not part of this addendum.

## Transcription doubts

- 2824 (246R L15 g13) - read: 2824; checked: image, decode, transcription; cut off in one reader's strip, clear on the full scan.
- 1377 (246L L10 g4) - read: 1377; checked: image, decode, transcription; both readers agree; not in the key.
- 1802 (246R L18 g8) - read: 1802; checked: image, decode, transcription; both readers agree; not in the key.

## Remaining gaps

- 1377 in o[mö]geligit (246L L10) - blocker: open-codes; value from context only.
- 1802 in bi[spri]nga (246R L18) - blocker: open-codes; value from context only.

## Escalation

- [x] siblings: the other pages of these two addenda and the parent folder were searched for the open groups.
- [x] clear-pages: the clear text on the page and next to it was read; none of it deciphers the open groups.
- [x] known-keys: the other Höpken-Carlson keys in the repository were tried; only `../key.tsv` reads the page.
- [x] print: no printed edition found (see PRIOR_ART.md).
- [x] key-rebuild: n/a, the owner's key already reads the page.
- [x] retry: every open or doubtful group was looked at again on the scan.
