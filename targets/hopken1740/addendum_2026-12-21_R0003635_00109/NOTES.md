# Notes: R0003635, image 00109 (early 1741)

An addition to `hopken1740`, whose key does the reading. The key is the work of D. Bourdeau (key.tsv) and lccompany (key_1741.tsv, key_1742.tsv); no file of theirs is changed.

- Source: Stockholm, Riksarkivet, Diplomatica Turcica, SE/RA/2119/2119.1/I/9/26, image 00109 (catalogue 2247), https://sok.riksarkivet.se/bildvisning/R0003635_00109
- Two blind readers transcribed the page without the key; they agreed on 245/246 groups, a third settled the rest. That text is kept in transcription_blind_frozen.txt (SHA-256 654b831a3e2de215f82d4cf4466062583259c524bb70f21fca6b59d37b83594c).
- Afterwards every group was compared with the scan again; transcription.txt carries the corrections below.
- Read: 94 of 98 words exactly as the key gives them (95.9 %); words with a bracketed part count as holes. The key is `../key_1742.tsv`.
key_additions.tsv marks two kinds of value: "glossed" (a contemporary gloss gives it; used by replay.py) and "recovered from context" (bracketed in the reading, not used).
- Control: 1,000 keys with shuffled values; the real key scores z = 3.8 on Swedish letter triplets and no shuffled key reaches it.

## Corrections after the blind pass

- R02 g9: 1502 -> 1507 (the last digit is a 7 on the scan); the key gives ska, "ganska".
- clear words: L03 "deße resterande Gewähr", the remaining muskets (was "penningar", monies); the clear sentences around the cipher are now in the reading.
- reading: 1476 1508 han is read [Kiai]han, the kiaya; 1471 1447 is "jag" (1471 = ja in the owner's own note, wordpairs_321_328_329.tsv).

## Transcription doubts

- 1507 (R02 g9) - read: 1507; checked: image, decode, transcription; the tie-breaker had 1502 with 1507 as the alternative.
- 1502 (R01 g2) - read: 1502; checked: image, decode, transcription; the last digit could be an 8; 1508 stands after 1476 on the left page, and 1476 1508 han would be the same title; left as read.
- 1330 (L01 g5) - read: 1330; checked: image, decode, transcription; gives "wij" where Swedish wants "som" (1300); a clerk's slip as far as the scan shows.
- 1476, 1508 (L01) - read: 1476, 1508; checked: image, decode, transcription; both readers agree; not in the key.

## Remaining gaps

- 1476 1508 in [Kiai]han (L01, R01) - blocker: open-codes; ki and ai come from context in two other parts of this folder, not from a gloss.
- 1694 in förnö[gd] (R02) - blocker: open-codes; value from context only.

## Escalation

- [x] siblings: the other pages of these two addenda and the parent folder were searched for the open groups.
- [x] clear-pages: the clear text on the page and next to it was read; none of it deciphers the open groups.
- [x] known-keys: the other Höpken-Carlson keys in the repository were tried; only `../key_1742.tsv` reads the page.
- [x] print: no printed edition found (see PRIOR_ART.md).
- [x] key-rebuild: n/a, the owner's key already reads the page.
- [x] retry: every open or doubtful group was looked at again on the scan.
