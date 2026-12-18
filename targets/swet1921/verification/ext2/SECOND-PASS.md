# Blind second transcription pass (18 Dec 2026): Nos. 621 and 676

A separate model run, which had not transcribed, measured or read these telegrams, transcribed the two sheets from the page images without opening the frozen transcription, the results or the reading. Its transcription was hashed before the comparison (`PASSE-OPUS-EXT2.sha256`: `data/passe-opus-11197.txt`, `data/passe-opus-11202.txt`). Illegible digits and undecidable overstrikes are marked `?`. Nothing was changed in the frozen files. The Russian reading itself still has one reader, who also ran the measurement.

## 621 (catalogue 11197)
After removing the omitted service counter, **52 of 52 groups are identical**, and the decoded text is identical character for character (171 signs). Of the restored word [в] (group 35, `10475`, first digit): the second pass read `1`, but the glyph carries a middle bar that the other 1s of this hand lack, so a 4 is not excluded. The word stays restored, not counted.

## 676 (catalogue 11202, typed)
After removing the service counters, 115 groups on both sides, **7 differ** (positions counted from the opener, which is group 1):

| group | frozen | second pass | nature | effect |
|---|---|---|---|---|
| 16 | 58835 | 5?835 | overstruck 5, second digit 3 or 8 | продовольственного: only 8 gives the word (3 gives a different sequence) |
| 18 | 86811 | 86?11 | third digit 0 or 8 | России: only 8 gives the word |
| 38 | 000?1 | 00011 | overstrike, a clear 1 on top | the second pass reads вопроса directly |
| 58 | 31773 | 3177? | overstrike 3 or 7 | странах: only 3 gives the word |
| 87 | 36204 | 36?04 | dark overstrike, 2 probable | дословно: only 2 gives the word |
| 95 | 61920 | 619?0 | overstrike 2 over 3, 2 probable | Россией: only 2 gives the word |
| 114 | 37007 | 37?07 | 0 or 8 | indicator group, outside the payload: no effect |

In five payload cases the image leaves two candidates and the key keeps one: the frozen transcription chose, without saying so, the digit that gives sense. This is not an error, but those words are not confirmed by the image alone. They are counted separately (class K in `FICHE-LECTURE.md`): not counted in the strict figures (60/70 = 85.7 % sure only; 62/70 = 88.6 % sure + probable) and counted as probable in the alternative base (67/70 = 95.7 %). Another reader of groups 16, 18, 58, 87 and 95 is needed before any 95 % is announced for 11202. Re-decoding with the frozen table and the frozen order reproduces `results/11202.txt` exactly (score 1.325).
