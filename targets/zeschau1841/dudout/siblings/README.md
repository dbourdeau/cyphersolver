# R5006, R5007 and R5008: transcription, period marks, and a failed solver run (30 Dec 2026)

The three sibling letters of R5005 (HStAD 10731 Nr. 12), transcribed from the DECODE images. No image is included. **Nothing is read here.**

| Letter | Language | Digits | Groups | Types | In the forms | Types also in R5005 (share of groups) |
|---|---|---|---|---|---|---|
| DECODE R5006 | French | 691 | 240 | 96 | 240/240 | 97.9% |
| DECODE R5007 | German | 949 | 349 | 101 | 349/349 | 92.6% |
| DECODE R5008 | German | 260 | 98 | 49 | 98/98 | 93.9% |

With the digits shuffled (1,000 draws a letter), at most 71%, 71% and 81% of groups are in the forms, and at most 56%, 58% and 70% are of a type seen in R5005. `check_siblings.py` prints all of this.

## Transcription

Two passes over enlarged strips, the second with other crops and in reverse line order; no digit differed. Both passes were made by the same model in one session, so this is not a blind copy, and the zero does not measure the error rate. Digits written over another are in square brackets. One is doubtful: R5006_08 `5584`, which could be `5581`. `53386` at the foot of a page of R5007 is a catchword, repeated at the head of the next page, and is not counted.

## The marks show where the period reader cut the groups

A reader marked parts of all three letters: slashes and lines above (R5006 lines 1-3, a few in R5007), dots under a digit (R5006 lines 7-11, R5007 lines 1-6), ticks above (R5008 lines 3-5). Of 249 marks, 246 stand at a boundary given by the rule of `../segment.py`; about 36% of digit positions are such boundaries. The three others are dots: R5006_09 inside `0066`, and R5006_11 inside `46` and `508`. The marks were read with the rule already known, 16 of them are faint, and unmarked stretches are not evidence either way.

This is evidence for the segmentation from the page itself. The long curves under the lines are tails of the digit 9 and mark nothing. R5006 lines 4-6 carry faint strokes at about one per digit, which we could not explain.

## One table

The four letters share long runs, for example `563 0066 734 16 593 83`, `06 7778 18 711 0011`, `764 591 531 764` and `988 243 294 733` (R5005 and R5006), `268 568 796 11` and `911 206 0066 533` (R5007 and R5008). `563 0066 734` is in R5005, R5006 and R5007. The four letters together have 195 types in the forms.

Immediate repetition, absent from R5005, occurs twice in R5007: `296 296` within line 13, and `533 533` from line 13 to line 14, which may be a copying slip at the line break.

## Clear text around the cipher

- R5006: "J'accuse la réception de Vos rapports inclus le nº 17. du 22. Mars" [cipher], then a new paragraph on the Kühnel succession.
- R5007: "... vorzustellen und angelegentlich zu empfehlen:" [cipher] "mittelst amtlichen Schreibens und des darüber zu fertigenden speciellen Verzeichnißes ... dem Consul Herrn Gütschow anvertrauen, und ...". The end of the cipher belongs to the sentence that follows: it names what is to be entrusted to Gütschow with an inventory.
- R5008: "Indem ich noch den Eingang Ihrer Berichte NN. 21 und 22 vom 16n und 17. dieses Monats bekenne," [cipher] "habe ich die Ehre mit ausgezeichneter Hochachtung zu seyn".

## Solver run on R5005 + R5006: failed

The protocol of 30 December (trigram model of French syllables with phrases from the register summary reported by flowtestpro-svg in #5345, six proposed values fixed, block a2 of R5005 held out) had stopped at 14 of 24 synthetic letters recovered, where 16 were needed. An addendum, hashed before the run, added R5006 to the construction part and changed nothing else.

| Step | Result |
|---|---|
| Synthetic letters recovered | 20 of 24 (bar: 16), so the run went ahead |
| Held-out score of the frozen key on a2 | -5.785; bar -5.184 |
| 200 keys from shuffled construction text | 54 score as high or higher (best -5.382) |
| 20 keys solved with phrases on another subject | 16 score as high or higher (best -5.175) |

The key is worthless and is not given. No value is confirmed or refuted by it. Since the method recovers most synthetic letters of this size, the synthetic letters probably differ from the real table in some way that matters, such as more whole words, nulls, or one of the six fixed values being wrong. We did not test which.

The German letters were not used: that needs a German model, and the assumption that a group has the same value in both languages.

## Files

`ct_R5006-R5008.txt` (digits), `R5006-R5008_groups_marks.txt` (groups and marks), `check_siblings.py`.
