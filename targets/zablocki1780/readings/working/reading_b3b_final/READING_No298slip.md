# Reading of the cipher slip of 8 Dec 1792 (file 298slip) (Bernard Zabłocki, no place, 8 Dec 1792)

PRIVATE working paper. Nothing sent, posted or filed. Version 1.0, 3 Dec 2026.

Source: cipher despatch in AGAD, Zbiór Popielów 14, as transcribed in `<workdir>/zablocki1780/stamp_read_b3_zab_read_b3_w8_114732/CIPHER_No298slip.txt` and decoded in `<workdir>/zablocki1780/stamp_decode_b3_114906/DECODE_No298slip.txt` with key v6.3 (`key_v6_3.tsv`). No clear copy of this despatch is known to this project; this is a first reading. The key was recovered by AI tools and no person has checked each group by hand; the same holds for this reading. No outside source was consulted for it.

**How to read the text.** Plain words rest on key values of status S or P. A word followed by ° contains one group read with a tentative (T) key value (°° = two). `<word?|code>` is a guess for a group that has no key value or is doubtful in the transcription: it is not a reading. `<word??|code>` is a guess from the sentence where the key's alphabetical order only roughly agrees. `<word?|Tcode>` replaces a T value that breaks the sense. `[code]` is a group left open; `[?code]` a doubtful group left open; `[--]` is a dash in the line of the original that the decoder counts as a group with no value. «x» is a decoded value kept as it stands because it gives no word; ‡ marks an S/P value that breaks the sense (listed in the notes). Letters in square brackets, as in mora[le], are supplied by the editor. `{…}` is clear text in the original that was not transcribed. Spelling follows the key (étoit, tems, connoissance). Capitals and accents on names are editorial.

## 1. French text

`[s411S]` {clair, non transcrit: "Ayant l'honneur d'adresser a Votre Excellence"} mon rapport au Roi, je la prie <inst-?|112c>amment d'en faire faire le dé<-chiffre-?|T2385>ment par quelqu'un, en qui Votre Excellence° met une entière confiance, ne voulant [441] pour tout au <monde??|445> que notre [--] <ami?|2074a> soit com°<-pro-?|?572>mis. Zabłocki.

## 2. English translation

Same gaps and the same tags as the French; the word inside a tag is the English for the guess. T marks (°) are not repeated in the English.

{clear, not transcribed: "Ayant l'honneur d'adresser a Votre Excellence"} my report to the King, I beg you most <earnest-?|112c>ly to have it de<-cipher-?|T2385>ed by someone in whom Your Excellency places entire confidence, not wishing [441] for anything in the <world??|445> that our [--] <friend?|2074a> should be com<-pro-?|?572>mised. Zabłocki.

## 3. Counts

Counted by `build.py` from the transcription, the key and the tagged text; the first two lines were checked against `COVERAGE.tsv` of the decode and agree.

- Groups in cipher: 55. Punctuation and paragraph marks: 5. Word groups: 55 - 5 = **50**.
- Check: S 33 + P 8 + T 3 + no key value 5 + doubtful in the transcription 1 = 50 (= 50).
- Read from S/P key values: 33 + 8 = **41** of 50 = 82.0%. Of these, 0 place(s) in the French text carry ‡ (value breaks the sense; a place can cover more than one group).
- T (tentative) values used: **3** of 50 = 6.0%. Kept as decoded (°): 2. Replaced by a guess (`|T…` tags): 1. 2 + 1 = 3.
- Gaps (no key value or doubtful): 5 + 1 = **6** of 50 = 12.0%.
  - Bounded guesses, key order and sentence agree (B): 2.
  - Sentence guesses, key order only approximate (W, shown with ??): 1.
  - Doubtful groups where the key value of the digits as read fits (D): 1.
  - Doubtful groups read with one digit changed (D2): 0.
  - Guesses in all: 2 + 1 + 1 + 0 = **4**.
  - Left open: 1 in the sentence + 0 opening/closing groups + 1 dashes in the line = **2**.
  - Check: 4 + 2 = 6 (= 6).
- None of the 4 guesses is counted as read. Read on S/P alone: 41/50 = 82.0%. With T: 44/50 = 88.0%. If every guess were right: 48/50 = 96.0%.
- This is not the project's "read" bar: that needs a measured share of tokens read as sense, which was not measured here.

### Guesses and their bounds (B, W, D2)

Neighbours are taken from `key_v6_3.tsv` in code order (H to Y run from 1 to about 1776; A to G from 1806 to about 3334; numbers above 3400). T neighbours can themselves be wrong, so the nearest S/P neighbours are given too.

| group | guess | class | times | nearest valued code below | nearest valued code above | nearest S/P below | nearest S/P above | remark |
|---|---|---|---|---|---|---|---|---|
| 112c | inst- | B | 1 | 111 insist- (P) | 113 instance (T) | 111 insist- (P) | 113b ins- (P) | inst-amment |
| 445 | monde | W | 1 | 438 montre- (T) | 446 Je- (T) | 436 mission (P) | 450 moi (S) | sentence ("pour tout au monde"); strict order would put monde after moi (450) |
| 2074a | ami | B | 1 | 2073 ample (T) | 2075 ame (T) | 2071 ami- (S) | 2081 ancien- (P) |  |

### Doubtful groups taken at the key value of the digits as read (D)

| group (digits as read) | key value used | key status | times | remark |
|---|---|---|---|---|
| ?572 | -pro- | S (-o-) | 1 | key value -o- (S); "pro" is on record as another value of 572 |

### Groups left open

| group | class | times | remark |
|---|---|---|---|
| 441 | open | 1 | after "ne voulant"; the slot lies between mission (436) and moi (450) |
| -- | dash in the line | 1 | dash in the line; no value |

## 4. Clear passages (not transcribed)

The words below are the opening words of each clear passage as the transcription header records them (the header gives them without accents). The passages themselves were not transcribed and are not part of this reading or of the counts.

- One clear line at the head of the slip, before the cipher: "Ayant l'honneur d'adresser a Votre Excellence". The sentence runs straight on into the cipher. Not transcribed here; the header gives it in full as above. The header notes: no place, no number, no signature in clear, and the address is to a minister, not to the King.

## 5. Notes

**What the text says.**
- One sentence. With the clear line before it: "Ayant l'honneur d'adresser à Votre Excellence mon rapport au Roi, je la prie instamment d'en faire faire le déchiffrement par quelqu'un, en qui Votre Excellence met une entière confiance, ne voulant .. pour tout au monde que notre ami soit compromis. Zabłocki." (inst-, -chiffre-, monde, ami and -pro- are guesses; one group is open.)
- It is a cover note to a minister ("Votre Excellence"), sent with a report to the King, asking that the report be deciphered only by a trusted hand, so that "notre ami" is not compromised.

**What the slip shows about the 297/298 numbering.**
- It is dated 8 Dec and the transcription header places it, by date and foliation (367), with the 8 Dec despatch (fols 365-366), not with No 298 of 11 Dec on which it lies.
- The text agrees. The 8 Dec despatch is exactly a report to the King that names a source and repeats his confidences: Count Charles Brühl on the French offers to the King of Prussia, the Duke of Brunswick, Spielmann and the retreat. "Notre ami" fits Brühl, whom No 297 describes as under the King of Poland's protection. That identification is the editor's inference; the slip names no one.
- So the 8 Dec report went to the King through a minister with a request for special handling. It gives no despatch number. It does not settle whether the 8 Dec despatch is a second 297 or a first 298; it does show that this despatch was treated differently from the regular series, which is a possible reason for the irregular number.
- The last five groups (Za- -blo- -c -ki and the stop) are the same as the last five of No 298 of 11 Dec (header).

**Places where the decode looks wrong (candidates for key review).**
- 2385 "frère" (T), s411S02: le de frère -ment = *déchiffrement*; 2385 lies by 2380 cher-, where chiffre fits the order, and frère is 3285 (S).
- 445, s411S03: "pour tout au 445" wants *monde*; the slot (mission 436, moi 450) would put it a few places higher. 441 before it is open.
- 572 "-o-" (S), doubtful here: com- -pro- mis, with the recorded other value "pro".
- 1707 "Votre_Excellence" (T): fits, the clear line has the same words. 2426 "com-" (T): fits.
- [--] after 540 "notre": a line filler (header).
