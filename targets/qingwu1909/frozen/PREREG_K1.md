# Pre-registration: held-out test of key K1 (Wu 午 code book), 9 Dec 2026

Written before any held-out telegram was decoded with K1.

## Key
`frozen/K1_wu_key.tsv`: 314 character entries recovered only from Duanfang's telegram no. 267 of 18 Feb 1909
(cipher forms 晚清國際會議檔案 vol. 7 part 06 PDF pp. 29-35, marked 午密) aligned with the Ministry's clear copy
(part 06 pp. 38-40, attachment to item 134). Codes come from agent B's blind transcription aligned to the clear
copy, plus agent A's image readings of pp. 29-31. Only entries graded A or B are used in the test.

Disclosure: during development agent A decoded catalogue 7151 (part 05 p. 4) once with an early 150-entry seed
of this key. 7151 is therefore reported separately and is NOT part of the held-out set.

## Held-out set (never decoded before this freeze)
Catalogue 7146 (part 06 pp. 8-9), 7147 (part 06 pp. 19-20), 7142 (part 01 pp. 11-13), 7152 (part 06 pp. 42-46,
part 07 pp. 1-2). All four carry the 午 marker (7152: 午 on the cover and in the address; the others per the catalogue).

Input: agent B's blind transcriptions (`helper_B/T<cat>.tsv`), primary reading only, made with no key knowledge.
Body = groups after the 午 marker (and after 密 if it follows); address groups are excluded.

## Measures
1. Coverage: share of body groups whose code is in K1 (grades A, B).
2. Coherence: share of adjacent decoded pairs (both decoded) that form a character bigram present in the
   T267 clear copy.
3. Null: 1000 random permutations of K1's code-to-character assignment (same codes, same coverage), coherence
   recomputed each time.

## Pass marks (per telegram, fixed now)
- Coherence of the real decode >= the maximum of the 1000 nulls AND >= 3 x the null mean. A telegram with
  fewer than 20 decoded adjacent pairs is reported as undecided.
- Overall pass: at least 3 of the 4 held-out telegrams pass.
- Secondary check (reported, not part of the pass): the decoded closing names agree with the sender named on
  the Ministry's docket.

A miss is reported as a miss.
