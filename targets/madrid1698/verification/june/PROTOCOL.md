# Protocol for the letter of 5 June 1698, written before any copy of it, 2026-12-24
Document: BayHStA, Gesandtschaft Wien 115, images 112-116 left. Pages: p1 = 112; p2, p3 = 113 left, right;
p4, p5 = 114 left, right; p6, p7 = 115 left, right; p8 = 116 left (with its margin).
Known before writing this: small images of all pages were looked at. Letters of the time stand above the numbers on every page
(interlinear decipherment, fainter from p5 on). So this letter is already known in clear; nothing here is a new decipherment.
Question: does the key taken from the letter of 9 May 1698, unchanged, give those letters?
1. Key: verification/key_may.tsv, byte for byte the key.tsv of the May letter (59 numbers). No value is changed before the test.
   A number not in the key counts as an error. Numbers whose value is "-" give no letter.
2. Copyist A copies the numbers and the clear text, told to leave out the small letters above. Copyist B copies those small letters and
   the clear text, told to leave out the numbers. Neither has the key, the May letter, or the other's copy. Both are frozen (SHA-256) first.
3. Measure, once: page by page, the letters the key gives for A's numbers are aligned with B's letters (global alignment:
   match 1, mismatch 0, gap 0). v=u, j=i, y=i kept apart; case and accents dropped. "." or "?" of B (illegible) is left out of B's count.
   Score = matches / max(numbers of A that have a letter or are unknown, legible letters of B).
4. Controls: 200 keys with the letters permuted among the numbers (seed 5061698), same alignment, same score.
   The alignment favours the controls as much as the key.
5. Pass: score >= 0.85 AND >= best control + 0.30. Reported also per page.
6. Reading criterion: the key output, with the places of disagreement looked at again on the image, is divided into French words with the
   clear text around. "read" only if >= 95 % of the enciphered words are sure or probable; classes: sure / probable {x} / supplied [x] / open.
7. New values (numbers not in the May key) are proposed only after the measure, from the letters above, and marked as such.
