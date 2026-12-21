# Notes: R0003635, image 00157 (early 1741)

An addition to `hopken1740`, whose key does the reading. The key is the work of D. Bourdeau (key.tsv) and lccompany (key_1741.tsv, key_1742.tsv); no file of theirs is changed.

- Source: Stockholm, Riksarkivet, Diplomatica Turcica, SE/RA/2119/2119.1/I/9/26, image 00157 (catalogue 2247), https://sok.riksarkivet.se/bildvisning/R0003635_00157
- Two blind readers transcribed the page without the key; they agreed on 219/223 groups, a third settled the rest. That text is kept in transcription_blind_frozen.txt (SHA-256 b585eb12cc7ac7fc246fa840a79ad6adbeed99db6565b9150058d8f0f312ea57).
- Afterwards every group was compared with the scan again; transcription.txt carries the corrections below.
- Read: 80 of 86 words exactly as the key gives them (93.0 %); words with a bracketed part count as holes. The key is `../key_1742.tsv`.
key_additions.tsv marks two kinds of value: "glossed" (a contemporary gloss gives it; used by replay.py) and "recovered from context" (bracketed in the reading, not used).
- Control: 1,000 keys with shuffled values; the real key scores z = 3.71 on Swedish letter triplets and no shuffled key reaches it.

## Corrections after the blind pass

- L04 g7: 1261 -> 1251; L08 g8: 1630 -> 1530; L14 g9: 1364 -> 1384 (sin billet); L15 g12: 1306 -> 1305 (o). All four are plain on the scan.
- translation: the envoy who moved up from Silivri is the Russian ambassador (named in clear at the foot of image 00156), not Ulfeld; "pretended", not "present", indisposition (strokes over 1373 and 1602).

## Notes

1887 = if rests on a contemporary gloss: at the foot of image 00193 the writers cancelled 1887 1364 1749 ... and wrote the words "ifrån ... Cagnonis huus" in clear above.

## Transcription doubts

- 1662 (L11 g13) - read: 1662; checked: image, decode, transcription; overwritten, 1762 possible (pa in the key, which does not fit); left as read.
- 1222 (L02 g14) - read: 1222; checked: image, decode, transcription; the tie-breaker noted 1282.
- 1183 (L06 g11) - read: 1183; checked: image, decode, transcription; gives ég in "égit".
- 1611 (L01 g2) - read: 1611; checked: image, decode, transcription; both readers agree; not in the key.

## Remaining gaps

- 1611 (L01, "n[..]tit up ifrån Selivre", a verb of moving) - blocker: open-codes; not in the key and not guessed.
- 1307, 1530 in [Ul]fe[ld] and 1045 [Bonneval] - blocker: open-codes; values from context only.
- 1662 in an[na]n, 1243 in repe[te]rade, 1209 in [we]ta - blocker: open-codes; values from context only.

## Escalation

- [x] siblings: the other pages of these two addenda and the parent folder were searched for the open groups.
- [x] clear-pages: the clear text on the page and next to it was read; none of it deciphers the open groups except 1887.
- [x] known-keys: the other Höpken-Carlson keys in the repository were tried; only `../key_1742.tsv` reads the page.
- [x] print: no printed edition found (see PRIOR_ART.md).
- [x] key-rebuild: n/a, the owner's key already reads the page.
- [x] retry: every open or doubtful group was looked at again on the scan.
