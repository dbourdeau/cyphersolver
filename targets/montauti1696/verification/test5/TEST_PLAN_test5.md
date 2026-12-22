# Test 5 (held-out): the frozen key v5 on Codex 531 f. 20r (Florence, 7 January 1696), written 22 Dec 2026 before any reading

Why this letter: fully interlined (the recipient's decipherment over the figures), 17 cipher lines, one page, and neither the
builder nor any reader of this package has looked at it (f. 6r, which the builder saw, is another item). Chosen from
c531/INVENTORY.tsv by size and interline only.

Procedure, in this order:
1. A blind helper transcribes the cipher figures of f. 20r from Penn's full-size image (helper/BRIEF3.md rules; told to ignore
   the interline). It cannot avoid seeing the interline; it does not decode.
2. The builder decodes those figures with the frozen key (key_v5.json, SHA-256 114fcc08...) and the frozen decoder
   scripts/decode_runon.py (hash written in c531/FROZEN_test5.txt before the decode), without opening the image. The decoded
   letter string is hashed and time-stamped at once (c531/test5_decode.txt + its SHA-256 in FROZEN_test5.txt).
3. Only then a second helper, who has not seen the decode, transcribes the interline of f. 20r letter by letter, line by line
   (c531/test5_interline.txt).
4. Score (scripts/heldout6.py, hashed in step 2): both strings normalised (lower case, accents off, v=u, j=i, h dropped, double
   letters single, spaces and punctuation off). Score = matched interline letters / interline letters, by edit-distance
   alignment. Open codes and figures the decode leaves unread count as misses.
5. Control: the same score for 200 keys in which the letter values are permuted among the letter numbers (word codes kept);
   mean and best reported.

Pass mark: **90%** of the interline letters. Written before step 1. The result is recorded whatever it is.
