# Notes: R0003635, image 00193 (6/17 March 1741)

An addition to `hopken1740`, whose key does the reading. The key is the work of D. Bourdeau (key.tsv) and lccompany (key_1741.tsv, key_1742.tsv); no file of theirs is changed.

- Source: Stockholm, Riksarkivet, Diplomatica Turcica, SE/RA/2119/2119.1/I/9/26, image 00193 (catalogue 2247), https://sok.riksarkivet.se/bildvisning/R0003635_00193
- Two blind readers transcribed the page without the key; they agreed on 157/158 groups, a third settled the rest. That text is kept in transcription_blind_frozen.txt (SHA-256 d2c7bbe2b10d6d45376d0d27f2b858c7f46cfb3b475a09dd3b46ddc3fbb8fe52).
- Afterwards every group was compared with the scan again; transcription.txt carries the corrections below.
- Read: 57 of 60 words exactly as the key gives them (95.0 %); words with a bracketed part count as holes. The key is `../key_1742.tsv`.
key_additions.tsv marks two kinds of value: "glossed" (a contemporary gloss gives it; used by replay.py) and "recovered from context" (bracketed in the reading, not used).
- Control: 1,000 keys with shuffled values; the real key scores z = 4.42 on Swedish letter triplets and no shuffled key reaches it.

## Corrections after the blind pass

- L10 g8: 1500 -> 1800 (är), plain on the scan with its stroke.
- reading: L13 1825 1282 1156 1316 1749 is "åter resan", the journey home (the ring over 1825 marks å); was "erresan".

## Notes

The two cancelled lines at the foot are not counted. They carry their own clear text above ("ej långt / ifrån ... Cagnonis huus") and give 1887 = if.

## Transcription doubts

- 1618 (L12 g8) - read: 1618; checked: image, decode, transcription; an ink blot touches the last digit.
- 1800 (L10 g8) - read: 1800; checked: image, decode, transcription; both blind readers had 1500.
- 1136 (L11 g3) - read: 1136; checked: image, decode, transcription; both readers agree; not in the key.

## Remaining gaps

- 1307, 1530 in [Ul]fe[ld] and 1045 [Bonneval] (L02, L08) - blocker: open-codes; values from context only.
- 1136 in [sy]sselsatt (L11) - blocker: open-codes; value from context only (also in V. Kvant's table, context only).

## Escalation

- [x] siblings: the other pages of these two addenda and the parent folder were searched for the open groups.
- [x] clear-pages: the clear text on the page and next to it was read; none of it deciphers the open groups except 1887.
- [x] known-keys: the other Höpken-Carlson keys in the repository were tried; only `../key_1742.tsv` reads the page.
- [x] print: no printed edition found (see PRIOR_ART.md).
- [x] key-rebuild: n/a, the owner's key already reads the page.
- [x] retry: every open or doubtful group was looked at again on the scan.
