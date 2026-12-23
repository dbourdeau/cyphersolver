# capilupi1546, system Y: blind second reading of 04r, 05r, 05v, 06r, 06v, 07r (22 Dec 2026)

Two blind readers (sub-agents, Claude Opus 5.6) each read the whole cipher text from the images with a legend of sign shapes only: no key, no values, no published transcription, no list of doubtful places. The rule (`RULE.md`, in French, SHA-256 `6ca1201f3d31c581a834740dec57ddb102be6df0f9f36d19604a9f16c19f1371`) was written and hashed before any reader was started; the hash was not published beforehand, so the timing is by our record.

- A sign of the published transcription is changed only where both readers give the same other shape. Where they agree with it, or disagree with each other, it stays.
- The published key is applied unchanged. A hole becomes a sure word only if the key, on the corrected signs, gives exactly the letters of the published reading. No word is promoted by its sense.
- The rule is symmetric: a sure word whose letters no longer come out becomes a hole.
- One application, no third reader.

Limits: both readers are the same model, so their errors may be correlated. No person has checked these signs.

## Result

| sure words | before | after |
|---|---|---|
| 04r | 114 of 118 | 116 |
| 05r | 130 of 148 | 133 |
| 05v | 8 of 10 | 9 |
| 06r | 129 of 144 | 134 |
| 06v | 92 of 102 | 95 |
| 07r | 40 of 42 | 41 |
| system Y with 02r (not re-read) | 635 of 692 (91.8%) | **650 (93.9%)** |

Both readers gave the same other digit, or marked the digit as struck out, at 26 places of 3,601 (`changes.tsv`). 23 are applied. They close 18 holes and open 3: *dite* (now *disse*, which fits *quel che mi disse Farnese cerca*), *el* (now *l'*) and *riprenderlo*.

**Three places are not applied, against the letter of the rule.** At 05r line 9 digit 21, 05r line 17 digit 26 and 07r line 2 digit 35 both readers see a 9, which gives *fece*, *più* and *che*. The blind sign sheets C and R of 18 Nov 2026 answered 7 at the same three places. The rule had not foreseen a recorded contrary answer. We keep them as holes; with them the total would be 653 of 692 (94.4%). Either way it is under 95%.

**Agreement with the sign sheets.** Sheets C and R corrected 16 digits; those outside 02r had not been recoded in this folder. On the folios read again, the readers gave the sheet's corrected digit without knowing it at every corrected place but one: at 05r line 10 digit 37 (*dispiacque*) they disagree, so it stays. All five 'mm' places (code 11) and both *mignor* are among them.

Seen by both readers but outside the rule, which only changes signs: a 1 where we have a dot (05r line 3, {Vostra}), a missing 9 (05v line 1, {ho}) and a 7 too many (06v line 13, [lungo]). Each would give the word.

Control: the readers agree with the published digits on 3,573 and 3,572 of 3,601 (99.2%), all words together. The key test of 12 Nov on 05r, run again on the corrected digits, gives M 0.8237 (0.7962 before; best of 200 shuffled keys 0.175). 05r is no longer unseen, so this is a check, not a new validation.

Images: Estense, CC BY-NC-SA, linked from NOTES.md, not copied here.
