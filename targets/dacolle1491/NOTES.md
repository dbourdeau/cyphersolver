# dacolle1491: Ser Antonio da Colle to Niccolò Michelozzi, Rome 1491-92, and a Medici-circle letter on the Baglioni (catalogue 11298, 11348, 11349, 11294)

Status: **decoded, not read; the frozen test failed** (22 Dec 2026). The key of `targets/michelozzi1490` (Lorenzo de' Medici to the same Michelozzi, 1489-90) gives Italian words here, but it did not meet the bar set in advance. Next section.

## 22 December 2026: the key of Lorenzo's letters

The key was built only from the glosses of Ginori Conti 29.132 and frozen. Two model readers (Claude Opus 5.6) then transcribed cc. 40r, 41r, 44r and 29.137 c. 16r from enlarged crops, without the key or the earlier transcription (`transcription_blind_A.txt`, `transcription_blind_B.txt`). c. 44r (11349) is transcribed for the first time.

| Test (bars: coverage 0.80, above all 2,000 controls, z >= 4) | Coverage | Score | Best control | Rank | z |
|---|---|---|---|---|---|
| Reader A, cc. 40r + 41r + 44r (main) | 0.742 | -1.059 | -0.939 | 29 of 2001 | 1.73 |
| Reader B, same leaves (control) | 0.814 | -1.054 | -0.988 | 12 of 2001 | 2.04 |
| Reader A, 29.137 c. 16r (information) | 0.857 | -0.885 | -0.933 | 1 of 2001 | 2.52 |
| Reader B, 29.137 c. 16r (information) | 0.796 | -0.874 | -0.899 | 1 of 2001 | 2.34 |

**The test failed.** The same key passed its own held-out test on a glossed leaf of Lorenzo (0.849 against 0.332), so what is open is whether these letters use it. Da Colle's hand has signs that Lorenzo's glossed runs do not show: b, +, 4, f, e, y, and both readers saw a bar with two dots where the key separates c and n.

With values for those signs inferred afterwards from these same letters (`key.tsv`, "proposed"), phrases appear: "Camillo Vitello con tre de Baglioni {erano stati a Todi}", "le genti de l'arme", "da parte a parole {pero ha promesso}", "il Malleacense" twice, and on c. 44r a list, "Soderino Ridolfo Rucellaio", of those who mean to remove a ser Giovanni. These values were fitted to the text and have no test of their own. `decryption_2.txt` marks what rests on them: 18 words, mostly il, di, de, le and cose, stand on the frozen key with both readers agreeing.

Declared before the test: the older transcription had been seen, and the group "e r q π ÷ 6" had looked like "baroni"; it was left out of the measure. "Malleacense" could be the bishop of Maillezais; that is a guess.

What would settle it: a further letter of da Colle in this cipher, or one with a gloss, tested with `key.tsv` frozen as it stands.

Earlier status: attempted, open (20 Dec 2026). No key found and nothing is read. Attempt notes by Brice Dudout (issue #2801,
19 Dec 2026), filed here by the round-18 intake so that his three transcriptions are kept in the repository. Three
period key sheets and the cribs on the repeated groups are untried, so the target is not blocked.

One folder for the da Colle family: catalogue 11298 (c. 40r), 11348 (c. 41r) and 11349 (c. 44r) are the same writer,
hand and system. Catalogue 11294 (Ginori Conti 29.137 c. 16r, another writer) is recorded here as a probable sibling
of the same family; it keeps its own catalogue entry until the sign sets are shown to be one key. The same family of
signs (Latin letters with ÷, π, ħ) is in `targets/michelozzi1483`, also unread.

## The documents

- **11298**: Ser Antonio da Colle to Niccolò Michelozzi, 27 Jan 1491. BNCF Ginori Conti 29.91.d (cc. 27-46), c. 40r
  (Manus 612819; Teca idr BNCF0003832102, seq. 79, 904 x 1165 px). 10 cipher runs, 152 tokens of 28 types.
- **11348**: the same to the same, Rome, 25 Feb [1491 Florentine style, so probably 1492], c. 41r (seq. 81). About 3
  cipher lines, 63 tokens of 24 types. Reported first by Brice Dudout in issue #2801 (19 Dec 2026, 13:00 UTC), about
  eleven hours before the Ginori Conti paging sweep promoted it (research/sweep_2026-12-19_ginori_conti_paging).
- **11349**: the same to the same, Rome 1491, c. 44r, about six cipher runs. Found by the paging sweep; not in the
  issue (which checked cc. 39-41) and **not transcribed**.
- **11294**: Medici-circle letter on the Baglioni of Perugia, about 1488-89. BNCF Ginori Conti 29.137 (cc. 1-39),
  c. 16r (Teca idr BNCF0003827870, seq. 31, 1021 x 681 px). 2 runs, 50 tokens of 22 types; "forse" and "disegna" read
  as clear words.

No image is in this folder.

## Files

- `transcription_A.txt`: pass A of c. 40r, c. 41r and 29.137 c. 16r, copied unchanged from issue #2801 (codes in
  its header). One pass by Claude Opus 5.5 agents, not checked.
- `tokens_c40r.txt`, `tokens_c41r.txt`, `tokens_c16r.txt`: the cipher tokens of each piece, clear text removed (152,
  63 and 50 tokens; `python docs/_check_profile.py --measure <file> --drop-first`; types 28, 24 and 22 with the "?"
  marks folded, as the contributor counts them). The round-18 review reproduced all six figures from the posted text.

## Shared groups (contributor's tokens; confirmed in the posted text by the round-18 review)

- `÷ π o z h`: c. 40r L15 and c. 41r L16.
- `7 h r 0` (c. 40r L23) and `7 h h° 0` (c. 41r L18).
- `÷ π ÷`: c. 40r L04, c. 41r L16, and 11294 run 2.
- `e r q π ÷ 6`: twice on c. 40r (L21, L22), and `r π ÷ 6` on L05. Each time right before clear text, so probably a
  name (Perugini? Baglioni?). Not tried as a crib.

## What was tried (Brice Dudout with Claude agents, 19 Dec 2026; issue #2801)

A protocol was hashed before any computation, with a hashed addendum for six further sheets (hashes not in this
folder). Bar fixed in advance: inventory coverage I >= 0.80, lexical coverage S >= 0.55, and S >= best of 2,000
permuted-value controls + 0.20. **All 14 tables rejected:** Ginori Conti 29.114.a cc. 1r, 3r, 5r, 7r, 12r (and 12r read
in reverse), 14r, 15r, 16r, 17r (columns a-e missing), 19r; ASF MAP LXXII 185; the "castellani" crib table of
`michelozzi1483`; Machiavelli VI/82 (`machiavelli1510v134`). Best scores: 11298, c. 5r S = 0.086 (best control 0.236),
c. 1r S = 0.079 (0.114), c. 14r S = 0.056, I = 0.80 (0.211); c. 41r, c. 14r S = 0.068, I = 0.84 (0.279); 11298 and
c. 41r together, c. 1r S = 0.074 (0.100); 11294, S = 0 with every table except c. 5r (0.082 against 0.190). The c. 15r
nomenclator names "Antonius de Colli", "Michelotius" and "Perusini", but it is rejected too (I = 0.76, S = 0). The 14
scores were not rerun here (no scripts posted). None of the texts is long enough for a held-out portion, so a passing
table would only have been a candidate. c. 41r was found after the first measurement and frozen in the addendum before
it was tested.

## Transcription doubts

- How many signs between f and π (c. 40r L05); `7 4` or a clear "et" (L15); clear "Gio(vanni)" or cipher `6 i o`
  (L17); q or g in `e r q π ÷ 6`; the sign under the ink blot (L23); + or a barred t (L24); "m(esser)" clear or cipher
  (L04) - read: as in pass A; checked: none yet (one pass); listed by the contributor for a better image.

## Remaining gaps

- A validated key for the da Colle letters (11298, 11348, 11349, 11294) - blocker: workable;
  untested Ginori Conti 29.114.a cc. 8r (syllabic), 10v-11r and 18r (a hand trial only, 5 Nov 2026); cribs on the
  repeated groups, under a fresh protocol.
- c. 44r (catalogue 11349): transcribed on 22 Dec 2026, decoded, not read.
- Sign doubts above - blocker: illegible at the served size for the listed signs only.

## Escalation

- [ ] siblings: c. 44r (11349) transcribed 22 Dec 2026; the other da Colle letters to Michelozzi in Ginori Conti 29.91 (cc.
  27-46; only cc. 39-41 checked by the contributor); the glossed Michelozzi letters in ASF MAP LI (see `michelozzi1483`)
- [ ] clear-pages: the clear text of the letters not yet used for cribs
- [x] known-keys: 14 period tables measured and rejected under a hashed protocol; [ ] 29.114.a cc. 8r, 10v-11r, 18r
- [ ] print: no edition found by the contributor; not searched further
- [ ] key-rebuild: nine values proposed on 22 Dec 2026, not validated
- [ ] retry: waits on the steps above

## Credits

Brice Dudout (direction), with Claude Opus 5.5 agents (transcriptions, key tests and notes), issue #2801; he reported
c. 41r first. The leads 11298 and 11294 come from Daniel Bourdeau's Internet Culturale sweep (18 Dec 2026), and 11348
and 11349 from his Ginori Conti paging sweep (19 Dec 2026).

Brice Dudout with Claude Opus 5.6 agents (22 December 2026): two blind transcriptions, c. 44r, the key test and the proposed values.
