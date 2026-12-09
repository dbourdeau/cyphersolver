# Pre-registration, test 2 of frozen K1: catalogue 7142 against a newly found clear text (9 Dec 2026, round 2)

New crib: item 8 of vol. 7 (part 01 pp. 21-22), the Shanghai taotai's clear telegram to Duanfang of GX34/7/17, which
Duanfang's 7142 (GX34/7/18) forwards to the Ministry. Found in round 2 from the volume index (vol. 1 part 02 p. 20).
Not used in building K1. Exposure: 7142 was already decoded with K1 in test 1 (round 1); the crib itself is new.

Key: frozen/K1_wu_key.tsv unchanged (sha256 3bca79bf...), grades A and B. Input: settled transcription
data/settled_7142.tsv (A and B agreement; for unsettled groups A's reading if it has no '?', else B's).
Method: decode the body (after 0582) with K1; align the decoded string to the crib text (data/item8_taotai_clear.txt,
from 日領函稱 onward) by Needleman-Wunsch (match +3 if same character, mismatch -1, gap -1; undecoded groups match
nothing). Measure: share of K1-decoded body groups whose character equals the aligned crib character.
Null: 1000 random permutations of K1's code-to-character assignment, same alignment and measure.
Pass mark (fixed now): real share >= 50% AND >= the maximum of the 1000 nulls.
