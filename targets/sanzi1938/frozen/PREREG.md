# sanzi1938: frozen plan for the mechanical replay (written 14 Dec 2026, before decode.py exists)

Files frozen by SHA-256 below: `transcription.txt` (what the images show) and `key.json` (the system as the
instructions and the filed tables give it).

What was already done by eye before this freeze, stated so it is not mistaken for a blind result: while reading the
images the agent checked the document's own arithmetic for the three examples with a calculator one-liner
(divmod of each dividend by 9999 gives the written quotient and remainder). That checks the clerk's sums. It is not
the test below.

## Test (one run)

`decode.py` takes, for each example, only the cipher-side items of `transcription.txt` (section, page, table,
remainder, eight-digit 電鑰) and `key.json`, and must:

1. Rebuild the quotient: the high part = the section's first value + 60 x (page - 1) + 10 x (table - 1) + (index of
   the first 電鑰 digit in the row labels); the seven low digits = the digit whose row is each of the next seven 電鑰
   digits (`row_of_digit` inverted).
2. Multiply by the divisor and add the remainder; left-pad with zeros to a multiple of four digits; split into
   four-digit groups; look each up in `targets/sunyatsen/tw.csv`.

Pass mark, fixed now: all three examples give exactly the clear text written on the image (13 of 13 characters,
3 of 3 quotients equal to the written quotient).

## Controls (fixed now)

- **Shuffled tables:** 1,000 keys in which each of the seven digit columns gets an independent random permutation
  of the row labels and the high-part row order is permuted (seed 1938). Report how many of the 13 characters
  each control key reproduces; the best of 1,000 must be at most 1 of 13 for the result to count.
- **Wrong divisor:** every divisor from 9000 to 9998 with the true tables. Same report and same bound.

A failure is reported as a failure; the transcription is not edited after this freeze (corrections, if any, go in a
separate file).
0901278756b6c262025e6caa8bc5dd2587d03d53b49d380832d1ee8b94ae4f35  transcription.txt
5126f4807120431945a2188bcb7d744741eb53e7a0130d3aaa173a069afe151d  key.json

