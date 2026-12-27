# flemming1716: three corrections to the 1925 letter table, proposed from the old readings only (26 Dec 2026)

Written before any new letter of September 1716 is decoded (the two blind transcriptions of the held-out letter of
10 Sept are under way; nothing of them has been seen by this session). Found by `../keycheck/brackets.py` (every marked
departure of the eight readings, with the groups under it) and `../keycheck/ctx.py` (every occurrence of a group in
all 21 settled transcriptions of the target, decoded with key v2).

| group | key v2 (Feldman 1925) | proposed | evidence in the old papers |
|---|---|---|---|
| 19 | c | **b** | 5 of 5 places want b: Mek-len-b-urg (04-0248), herge-b-en (03-0139), trou-b-les (03-0321), appro-b-ation (03-0257), -b-eaucoup (04-0078). None wants c. |
| 48 | i | **k** | 2 of 2 want k: le c[omte] Gollof-k-in (04-0035), Gedanc-k-en (03-0318). |
| 92 | u | **w** | 6 of 6 are German or Russian w: Werder, gegenwärtigen (03-0318), Gollowkin twice (03-0318, 03-0321), wohl, wolte (03-0139). None is a French u. |
| 93-95 | v | **w** (93 and 94; 95 not seen) | 93: will, wohl, weiter (3 of 3); 94: wann (03-0139) and one place where "a fait" is wanted (04-0096, a slip either way). |

The pattern explains the errors: with these boundaries the table gives four numbers to every letter from b to w
(a 11-15, b 16-19, c 20-23, d 24-27 ... i 44-47, k 48-51 ... t 84-87, u 88-91, w 92-95), where the slip of 1925 has
b with three numbers, c and i with five, u with five and v with three. French v is written with u's numbers in this
cipher, so a v block would hardly be used; a w block is wanted for German and Russian names.

**Test fixed now, on letters not used to find it:** in every newly transcribed and settled letter of this session,
each occurrence of 19, 48, 92, 93, 94 and 95 is decoded both ways and judged in the reading of its word. The
correction is accepted for a group only if the new places that the sense decides favour the proposed value with no
place against it. Groups never seen in the new letters stay as key v2 has them and are reported as untested. Key v2
(frozen in `PRE_MANIFEST_v2.sha256`) is still the key of the held-out measurement; these corrections are applied only
after it.
