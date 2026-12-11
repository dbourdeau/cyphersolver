# Reading of Annex to No 249 (Bernard Zabłocki, no date on the sheet; follows No 248 (4 Feb 1792))

PRIVATE working paper. Nothing sent, posted or filed. Version 1.0, 3 Dec 2026.

Source: cipher despatch in AGAD, Zbiór Popielów 14, as transcribed in `<workdir>/zab_read_b1/CIPHER_No249annex.txt` and decoded in `<workdir>/zab_decode_b1/DECODE_No249annex.txt` with key v6.3 (`key_v6_3.tsv`). No clear copy of this despatch is known to this project; this is a first reading. The key was recovered by AI tools and no person has checked each group by hand; the same holds for this reading. No outside source was consulted for it.

**How to read the text.** Plain words rest on key values of status S or P. A word followed by ° contains one group read with a tentative (T) key value (°° = two). `<word?|code>` is a guess for a group that has no key value or is doubtful in the transcription: it is not a reading. `<word??|code>` is a guess from the sentence where the key's alphabetical order only roughly agrees. `<word?|Tcode>` replaces a T value that breaks the sense. `[code]` is a group left open; `[?code]` a doubtful group left open. «x» is a decoded value kept as it stands because it gives no word; ‡ marks an S/P value that breaks the sense (listed in the notes). Letters in square brackets, as in mora[le], are supplied by the editor. `{…}` is clear text in the original that was not transcribed. Spelling follows the key (étoit, tems, connoissance). Capitals and accents on names are editorial.

## 1. French text

`[s319R]` j'ai vu le Général Heymann, il s'est montré <pénétré?|748> de toutes les bontés de Votre Majesté; sa réponse suivra samedi°; il n'est pas° effectivement au service du Roi de Prusse mais il m'a dit lui même qu'il a une pension du Roi de deux mille écus. ¶ Mr Bischo«?»‡<w-?|1733><-er?|?3017>der est <parti??|739> ce matin° pour Vienne. Mr Heymann m'a dit que le rés°ultat des dernières délibér°ations de Potzdam° sont des mesures sérieuses contre la France; que le Duc de Brunswick aura le <commande-?|2415>ment en Chef° des troupes, «tout ce»‡ fera de concert° avec l'Empereur et la Russie; il m'a dit avoir encore appris de Bischofwerder qu'on exigera de la Russie pour condition, qu'elle laisse° la Pologne en <repos?|T1146>. je lui ai répondu; cela console un peu, mais cela ne suffira pas. [3078] [3088]

## 2. English translation

Same gaps and the same tags as the French; the word inside a tag is the English for the guess. T marks (°) are not repeated in the English.

I have seen General Heymann; he showed himself <deeply touched?|748> by all Your Majesty's kindnesses; his answer will follow on Saturday; he is not actually in the service of the King of Prussia, but he told me himself that he has a pension from the King of two thousand écus. ¶ Mr Bischo«?»‡<w-?|1733><-er?|?3017>der <left??|739> this morning for Vienna. Mr Heymann told me that the result of the last deliberations at Potsdam is serious measures against France; that the Duke of Brunswick will have the <command?|2415> in chief of the troops; «tout ce»‡ [sense: everything] will be done in concert with the Emperor and Russia; he told me he had further learned from Bischoffwerder that it will be required of Russia, as a condition, that she leave Poland in <peace?|T1146>. I answered him: that consoles a little, but it will not be enough. [3078] [3088]

## 3. Counts

Counted by `build.py` from the transcription, the key and the tagged text; the first two lines were checked against `COVERAGE.tsv` of the decode and agree.

- Groups in cipher: 172. Punctuation and paragraph marks: 13. Word groups: 172 - 13 = **159**.
- Check: S 119 + P 23 + T 10 + no key value 6 + doubtful in the transcription 1 = 159 (= 159).
- Read from S/P key values: 119 + 23 = **142** of 159 = 89.3%. Of these, 2 place(s) in the French text carry ‡ (value breaks the sense; a place can cover more than one group).
- T (tentative) values used: **10** of 159 = 6.3%. Kept as decoded (°): 9. Replaced by a guess (`|T…` tags): 1. 9 + 1 = 10.
- Gaps (no key value or doubtful): 6 + 1 = **7** of 159 = 4.4%.
  - Bounded guesses, key order and sentence agree (B): 3.
  - Sentence guesses, key order only approximate (W, shown with ??): 1.
  - Doubtful groups where the key value of the digits as read fits (D): 1.
  - Doubtful groups read with one digit changed (D2): 0.
  - Guesses in all: 3 + 1 + 1 + 0 = **5**.
  - Left open: 0 in the sentence + 2 opening/closing groups = **2**.
  - Check: 5 + 2 = 7 (= 7).
- None of the 5 guesses is counted as read. Read on S/P alone: 142/159 = 89.3%. With T: 152/159 = 95.6%. If every guess were right: 157/159 = 98.7%.
- This is not the project's "read" bar: that needs a measured share of tokens read as sense, which was not measured here.

### Guesses and their bounds (B, W, D2)

Neighbours are taken from `key_v6_3.tsv` in code order (H to Y run from 1 to about 1776; A to G from 1806 to about 3334; numbers above 3400). T neighbours can themselves be wrong, so the nearest S/P neighbours are given too.

| group | guess | class | times | nearest valued code below | nearest valued code above | nearest S/P below | nearest S/P above | remark |
|---|---|---|---|---|---|---|---|---|
| 748 | pénétré | B | 1 | 746 peine (T) | 750 -pens- (P) | 745 payé (P) | 750 -pens- (P) |  |
| 1733 | w- | B | 1 | 1732 -w- (P) | 1734 We- (T) | 1732 -w- (P) | 1735 -we- (P) |  |
| 739 | parti | W | 1 | 737 particulière- (S) | 740 par- (T) | 737 particulière- (S) | 741 pas (S) | sentence; the slot (after particulière-, before pas) fits a form of partir, not the bare participle at 733 |
| 2415 | commande- | B | 1 | 2414 combat (T) | 2417 commission (T) | 2413 combien (P) | 2420 commence- (S) | also No 262 |

### Doubtful groups taken at the key value of the digits as read (D)

| group (digits as read) | key value used | key status | times | remark |
|---|---|---|---|---|
| ?3017 | -er | S (-er) | 1 |  |

### Groups left open

| group | class | times | remark |
|---|---|---|---|
| 3078 | open, opening/closing group | 1 | opening/closing group |
| 3088 | open, opening/closing group | 1 | opening/closing group |

## 4. Notes

**What the text says (people, places, events).**
- A sheet headed "Annexe au No 249", with no date of its own; No 249 itself was not found in the scans read.
- "le Général Heymann" is not actually in Prussian service but says he has a pension of two thousand écus from the King of Prussia. His answer to the King of Poland's kindnesses is to follow on Saturday.
- Bischoffwerder left "ce matin" for Vienna.
- Heymann reports the result of the last deliberations at Potsdam: serious measures against France; the Duke of Brunswick to command in chief; all in concert with the Emperor and Russia. Russia is to be required to leave Poland in peace. Zabłocki's reply: that consoles a little but will not be enough.

**Places where the decode looks wrong (candidates for key review).**
- 1146 "répon-" (T), s319R10: "qu'elle laisse la Pologne en .." wants *repos*, the next word after 1145 répon- (S) in the alphabet.
- 3383, decoded as the mark "?", s319R04: stands inside the name Bischo..werder where -f (3183) is wanted. Likely a misreading of 3183 in the transcription or a slip in the original. It is counted as a mark in the decode counts.
- 1508c "tout_ce" (P), s319R07: sense is *tout se fera*.
- 1138 "-res" (T), s319R05: used for the *rés-* of résultat; the syllable *-ul-* is not written.
- 368 "mandé" (S): used for the *-man(n)* of Heymann (other values man, mand are listed).
- 66 "il_n'est_pas" (T), s319R02: fits.
