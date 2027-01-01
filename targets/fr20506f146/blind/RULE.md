# Blind copy of f. 146r

**Material.** Another agent received 36 line images and a sheet of 37 sign shapes named S01 to S37, one specimen each. It had no values, language, text or shelfmark. One reader, one pass. The images are not included. The two dots of a word sign (S36) count as a sign, so there are 1,110 signs here against 1,091 in `transcription.txt`.

**Rule** (written and hashed before the reading; translated from French, SHA-256 of the French text f1474b18dc2bb3382760aa043d7b2854ea685bfc5d3d75085bae932d65285275)
1. Agreement = identical signs out of 1,110, after line-by-line alignment. Extra signs are counted apart. A "?" is a disagreement.
2. Pass: at least 95% agreement and at most 2% extra signs.
3. Each disagreement is looked at again on the image. If the image supports our copy, the word keeps its state. If it supports the reader, the copy is corrected. If it settles nothing, the word is at best probable.
4. The reader's agreement never raises a word: it confirms the shape, not the value.

**Result.** 1,085 of 1,110 (97.7%), 2 extra signs: pass. With the reader's first choice at doubtful places: 1,108 of 1,110. The first choice differs from our copy only at 18.14, in the struck signs that end line 36, and by one mark for the rubbed band of line 35.

**Format.** The reader added other readings in brackets and question marks. Our script would have counted the bracketed readings as extra signs, so the copy was put in a plain format after the reading. `copy.txt` is the reader's text as delivered (notes in French; SHA-256 82355a1b9db4b7202da829ce5017853f0dfd8d1b7e9d8fd3ff151f4bc5231a40). `copy_doubts_as_errors.txt` turns each doubtful sign into S98 and each sign off the sheet into S99. `copy_first_choice.txt` keeps the first choice.

**Review** (`review.tsv`). Of the 25 disagreements, 18 are settled for our copy and 7 are not settled: 9.34, 13.7, 21.4, 33.4, 34.31, 36.17, 36.18. Places are given as line.rank, two dots counted. No sign of the copy was changed. Two words went from sure to probable: `that` (13.7) and `declar` (33.4). The other five places are in words already restored or unread. The rubbed band of ink in line 35 shows no sign.

**Limits.** The review was made by the agent that made the first copy, which knew the text. The line images and the sheet come from that agent's own cutting. The specimen S04 was cropped and had lost its first stroke, which explains the disagreement at 18.14.
