# Files of the blind sign check (26 Dec 2026)

The result is in ../blind_sign_check.md. These are the working files of the test, as text. The photographs and the crops
are private and are not here. `python score.py` counts everything again from these files.

If a person is to answer the same crops, do not show them this folder, and number the crops again first: the answer key
is now public.

| File | What it is |
|---|---|
| criterion_1_single_signs.md | criterion of test 1, byte for byte (SHA-256 900afc1cca7f1cdc9091ef74c9461efe4056c6ce2c6fa9c080556c603b1e7d3b). It was written together with a criterion for another target, diaz1901; that part stays because the hash covers the whole file. |
| criterion_2_whole_words.md | criterion of test 2, byte for byte (SHA-256 6e5af07f49dd224b132d562c9b5769503237ba2b407041fe6a52606efdfcc0a2) |
| sign_codes.tsv | neutral sign numbers S01-S20, the sign of the frozen key each stands for, and the word its example image came from. S11 was not shown to the readers. |
| answer_key.tsv | the 130 single-sign crops: 56 controls (`type` control) and 74 disputed positions (target), the expected sign, what the two transcriptions have there, and the place on the photograph (pixels) |
| not_located.tsv | six words with a letter for which no sign was found on the page; they stay probable |
| answers_reader1.tsv, answers_reader2.tsv | answers of the two readers of test 1 |
| location_check.tsv | result of the location check, one line per word |
| words_key.tsv | the eight whole-word images of test 2: image number, word, place on the photograph |
| answers_words_reader1.tsv, answers_words_reader2.tsv | answers of the two readers of test 2, one line per image: the signs in order; `none` is a sign with no example |

Word numbers follow the order of ../strict_count.md: W01-W60 letter 1, X01-X09 letter 2.

**Order.** By the file times of our own working copy (26 Dec 2026, local time): criterion 1 at 09:54, answer key 10:05,
answers of test 1 10:06 and 10:07, location check 10:11, criterion 2 10:12, word images 10:13, answers of test 2 10:14.
Neither criterion was published before its test, so this order rests on our record.

**Notes for a recount.**
- Item 017 (word W17) is a sign for which the reading has no letter. It is in the key with the expected answer `none` and
  is not scored; W17 is in not_located.tsv.
- W39 has one crop and one letter with no sign. The missing sign decides: it stays probable.
- The location check followed test 1. It was done by a model agent, which also cut the word images of test 2.
- W47 and X09: the sign more that both readers of test 2 saw stands between S and P. Both transcriptions write a dash
  there (`S-P`), and the key gives the dash no value. By the criterion the two words stay probable.
- The files are the working files unchanged, except that empty cells in the last column of sign_codes.tsv are now `-`.
