# lead 2330: ASF MdP 427 cc. 48r and 237r, two bare Babbi-key leaves of June 1554

**Status:** both leaves read in part. c. 48r is borderline read (5 holes in ~125 words); c. 237r is ~90% read (raw-scan cold check done 10 Dec).
**Contributor:** Jason Alan Merchant (Houston, TX), with Google Gemini (transcription) and Anthropic Claude (decode, controls, grading).
None of it has been checked by a second person.

## Documents
| Leaf | Inventory VI | Role |
|---|---|---|
| 427 c. 48r | p. 127: "Biglietto in cifra.", c. 48, no note; follows c. 47 (Spatafora → Pero Gelido, 2 Jun 1554) | bare, 12 lines |
| 427 c. 237r | filed 6 Jun 1554 | bare, 19 lines |

Images: ASF PAD unit 427, linked, not reproduced.

## System and key
- The figure cipher of `targets/babbi1555`, used unchanged: the round-2 table, `freeze/scripts/babbi_lib.py`.
- Added: values from the glossed 456 c. 281r (see `babbi1555_addendum_456_281r.md`).
- Word signs attested on the repo's own 1555 slips (freeze/transcripts S_444_127, S_445_368, S_445_386 against slips 444 c.126r and 445 c.367r):
  - 5^2/52^ per (6 places)
  - 53 come
  - 6^8 quale
  - 55^ più
  - 38^ non
  - 67/6^7 quel (the round-2 table's 67 = u is an aligner split; see `align_445_368.txt` L01 "che con quel cap.no" = 20 92 93 67 52)
  - 93 con
  - 84 Duca
  - overdotted letter pairs as nulls

## Tests
Control: mean character-trigram log-probability against an Italian trigram model built from wordfreq's top 20k words.
The model is independent of these texts; 300 shuffled tables each.
- c. 48r (blind Pass 1): -4.01, against shuffled max -4.16 (mean -5.18)
- c. 237r: -3.93, against max -4.12 (mean -5.14)

No frozen held-out test was run. These are bare pages; the key was built elsewhere.

## Writer
Francesco Babbi, Cosimo I's agent at Ferrara: **probable**.
- The ASF credits the cipher to Babbi (Cifrari II serie F. III).
- The figure hand matches his signed 444 c. 113r (Ferrara, 28 Mar 1555), including the "Cu." closing.
- 456 c. 281r (Gelido network) is in another hand, so the key was not his alone.
- Content: "questo Duca" (Ercole II); Modena vs "qua"; Achille de Lodron.
- Inventory VI: Lodron writes from Ferrara on 3 Jun 1554 (cc. 132-133); Babbi from Ferrara on 7 Jun (cc. 293-294).

## Remaining gaps
- c. 48r: [3^6], [7^2] (2), [7^3], [69]; [52] (?cap.no) - blocker: open-codes.
- c. 48r: the Pass-2 figure changes other than L04 are not checked on the image - blocker: needs a check.
- c. 237r: word signs 7^8, 7^3, 7^2, 75 - blocker: open-codes.
- c. 237r: about 10% unread; 7 of 19 lines checked on the raw scan, the rest not figure by figure - blocker: illegible/unchecked.

## Prior publication
None found.
- No catalogue page, issue or PR for 2330.
- 9 Apr 1554 Serristori checks aside, no edition of Babbi's 1554 letters was found. Not searched: MAP database.

## Update 10 Dec (c. 237r Pass 2)
- Automatic Pass-2 cut with the overdot rule (`p2dec.py`, `decryption_427_237r_pass2.txt`).
  It reproduces every word sign of the reading: questo Duca, quel, qua, quale, non, per, come, and the null runs at L09, L17, L19.
  9u = o fills 5 more word-final -o.
- Still unread: 7^8, 7^3, 3^1 (L18), 2^8 (L19 null run?), 75/L09 end.
  Also "[h]auendo" in L01 decodes as p (17), which may be a 13/17 misreading. These are one-figure slips throughout.
- Raw-scan check of 237r: pending.

## Update 10 Dec: 237r raw-scan cold check
- 65 = V. Ecc.a, slip-attested (S_444_127 L13 vs slip_444_126r).
- Confirmed on the scan: L01 13 (h) in "hauendo"; L06 dotted 9. gives "briglia" (the b is 9., not y. as Gemini's note said); L08 "miglia" (2, not 7); L10 "dal Bagnio" (dotted 9. = b); L19 overdot on 1y (null) before "scriue".
- New reading: L10-11 "quel Sebastiano dal Bagnio, il quale lo facci esaminare sopra la pratica che ha tenuto questo tesoriero".
- Open on the scan: one extra sign in "Se?bastiano"; "-nare" vowel; blotted 24 in "fore?sterie" and "Lodeua"; L19 opening ("il Duca" not confirmed).
