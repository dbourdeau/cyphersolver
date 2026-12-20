# Notes on sziber1916 (catalogue 7188)

## Summary

This 25 May 1916 Hungarian postcard sent from Mezőkövesd to Margitka Sziber in Szomolya (u.p. Bogács; HCPortal 1173) uses the exact same numeric-punctuation substitution cipher as the earlier 2 November 1915 companion card (`targets/sziber1915`, HCPortal 1172, catalogue 7187). Whereas the 1915 card enciphered the entire 10-line message, this 1916 card writes the body in clear Hungarian (later lightly crossed out in pencil) and enciphers only the top salutation (`Kedves Margitkám!`, 15 tokens) and bottom closing signature after clear `maradok` (`hű kedvesed (Árpád)`, 15 tokens).

All 30 cipher tokens decode verbatim under the `sziber1915` key table, identifying the sender as Árpád and confirming the reading previously reported in `JOPPA5/hcsolve` (`ciphers/hcp-1173/SOLUTION.md`).

## Transcription doubts
- `5 1` (L02, `crops/signature_line.jpg`) - read: `hű`; checked: image, decode; two small vertical dots appear between `5` (`h`) and `1` (`u`/`ű`), marking either a separator or the double-acute on `ű`, and `5 1` maps cleanly to `hu` (`hű`).
- `1,` in `Margitkám` (L01, `crops/greeting_line.jpg`) - read: `i`; checked: image, decode; the comma under `1,` sits close to the following `8,`, matching `1, = i` in `sziber1915`.

## Escalation
- [x] siblings: Exact sibling of `targets/sziber1915` (HCPortal 1172, catalogue 7187, 2 November 1915) and the broader Szomolya–Mezőkövesd series (HCPortal 1174).
- [x] clear-pages: The body of this very card is in clear Hungarian and confirms the `Számtalanszor csókollak ... mindnyájatokat` closing formula enciphered on `sziber1915`.
- [x] known-keys: Exact reuse of `targets/sziber1915/key.tsv` (14 of its 25 entries appear here).
- [x] print: Master scans published via Tobias Schrödel's collection on HCPortal (1173).
- [x] key-rebuild: Complete for all 14 distinct symbols on this card.
- [n/a] retry: Not needed; 5,000-permutation control passes with 0/5,000 exceedances.
- [n/a] physical: Not needed for the cipher passages.
