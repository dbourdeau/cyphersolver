# A second measurement on 113R L19-L33: Malcolm McBratney's KEY_v10, through a code shift (14 Dec 2026). Not a held-out test

Brice Dudout (`bdudout`, with Claude agents), 14 Dec 2026.

## What it is, and what it is not

113 right L19-L33 (301 numbers) was the held-out portion of this target. It was **burnt on 7 Dec 2026** by the one
held-out test of Viktor Kvant's System 2 table (`../RESULT_v1.json`, char 0.748, not validated). When this measurement
was made we knew that result and had read the passage word by word (`../../readings/113R_L19-L33_cipher_sys2.md`).
So this is a **second measurement on a known passage**. It has none of the force of a held-out test, and it is filed
outside the `tools/holdout` convention on purpose: its result file is named `SECOND_MEASURE_keyv10.json`, not
`RESULT_*`, and has no `tool` field, so `tools/holdout/check.py` does not take it for a held-out result.

It asks two things: how well does KEY_v10, through a code shift, read this letter, and what does it add to the word
reading?

## The key and the remapping

KEY_v10 is Malcolm McBratney's (`mmcbratney`) state of the main Bonde number table
(`targets/bonde1676/despatches/keys/KEY_v10.tsv`, md5 f780c0f3, SHA-256 46298112...14959ca7; frozen 12 Nov 2026 by the
contributor's record, issue #453, no RFC 3161 stamp). By `targets/bonde1676/despatches/keys/LINEAGE.md` it was built from
the glossed despatch of 11/21 Nov 1675 (image 102R), the 1676 memorial and Bonde's despatches of 1676-1678, in gloss
tiers (A, B, G, H) and context tiers (F, P, Q, T); not from this letter. It is used unchanged in its file.

Applied directly to this code it agrees with our training key on none of 101 shared codes. Our training key
(`training_key.tsv`: 121 values voted on 113R L01-L18 and 114L only, 27 Nov 2026, never frozen or published before; H is
not in it; the "key v1" of its header is our own unpublished draft of 27 Nov, not `../key_v1.tsv`) was used to fix this
remapping:

| code of this letter | KEY_v10 code |
|---|---|
| 9-32 | n + 10 |
| 33-160 | n + 9 |
| 161-169 | 168 + ((n - 161) mod 3): KEY_v10's vowels 168 å, 169 ä, 170 ö |
| other codes (212, 216, 218, 220, 224, 243, 246 ...) | no value |

KEY_v10 writes w where our transcription conventions write v, so w is written v. Rows of KEY_v10 whose value is a
bracketed comment are skipped. The +10/+9 relation is the one Viktor Kvant found between his System 1 and System 2
(#1311).

**The 161-169 part is fitted, not a shift.** A uniform +9 would send 161 to 170 (ö). The rule above maps nine codes onto
KEY_v10's three vowels so as to reproduce our training key's vowel block. KEY_v10's own values at 161-169 are 161 i,
162 o, 163 u, 164 s, 165 n, 166 h, 167 e, 168 å, 169 ä: at 161, 164, 165, 166 and 167 exactly those of System 2. So the
å/ä/ö the shifted key gives at 161-169 are not evidence from KEY_v10, and the word reading counts nothing from them.

**Limit.** The rule was fixed on the training key only, and no variant was tried, but it was written by readers who had
already read H on 7 Dec.

Agreement of the shifted key (`replay_v10.py` prints these). The offsets and boundaries were chosen on the training key,
so the shuffle below is a description, not a significance test:
- with the training key: 99 of 112 shared codes; **90 of 103 outside the fitted 161-169 block** (95 of 112 if w and v
  are counted apart). Shuffled values agree on at most 14 of 112 (mean 4.7) over 10,000 shuffles;
- with the System 2 table: 88 of 98 shared codes; **85 of 89 outside the 161-169 block**. They differ at 11 (f/ff),
  30 (s/st), 37 (z/e) and 56 (z/t), System 2 first. Both are states of one family of Bonde tables, and System 2 is
  itself System 1 shifted, so this is a second derivation from other material, not an independent confirmation.

## The measurement (run once)

`PREREG-V10.md` (in French, as written and hashed before the run; an English translation, not hashed, is
`PREREG-V10.en.md`) sets: the frozen numbers of H (`../holdout_v1.txt`), the reference of 7 Dec unchanged
(`../reference_v1.txt`, the period gloss G10 word 4 to G19 word 3), the char metric of `tools/holdout/measure.py`, the bar
0.85 with a margin of +0.30 over the best control, 1000 shuffled controls, seed 1676000, and the prognosis
**0.70-0.78, not validated**.

| | score | best control | controls at or above | z | coverage | verdict |
|---|---|---|---|---|---|---|
| System 2, 7 Dec 2026 (held-out test v1) | 0.7484 | 0.2893 (of 200) | 0 | 12.19 | 0.9535 | not validated |
| KEY_v10 remapped, 14 Dec 2026 (this file) | **0.7233** | 0.2799 (of 1000) | 0 | 13.67 | 0.9502 | **not validated** |

The 0.7233 includes the fitted 161-169 rule. Post hoc, outside the plan, the same key without that block scores 0.6824
(`replay_v10.py`, step 5).

**Order: our record only.** `PREREG-V10.md`, `build_key_shift.py`, the shifted key, the training key and the input files
were hashed at 18:56:00Z (`SHA256SUMS-prereg.txt`; `run_measure_once.py` was not hashed before the run), and the result
was written at 18:56:09Z on 14 Dec 2026. Nothing was committed, stamped (RFC 3161) or posted before the run, so no third
party can check that order; PREREG's sentence that the order is "proved by the mtimes" is too strong, since file times
can be set. Since the passage was already burnt, this changes nothing in what the figure can mean.

## Files

| file | what | SHA-256 |
|---|---|---|
| `PREREG-V10.md` | the plan, written before the run (French working note, kept as hashed: it carries internal labels of our working threads, and its "le résultat de Kvant (0,748)" means our measurement of Kvant's table) | 21d061e0...9d5b7c12 |
| `PREREG-V10.en.md` | English translation of it, made afterwards, not hashed | |
| `SHA256SUMS-prereg.txt` | hashes taken before the run (KEY_v10.tsv there is the file named above; `holdout_v1.txt` and `reference_v1.txt` are `../holdout_v1.txt` and `../reference_v1.txt`, same hashes) | |
| `build_key_shift.py` | the script that built the shifted key; it read a copy of KEY_v10.tsv in its own folder (French comments) | f15bef1f...dc35b186 |
| `key_v10_shift.tsv` | the key that was measured (code, value, KEY_v10 code) | c705801f...1690caaf |
| `training_key.tsv` | our training key (113R L01-L18 and 114L only), used to fix the remapping | a115a296...8601d9f0 |
| `run_measure_once.py` | the script that ran the measurement; not runnable as filed (it imported a copy of `tools/holdout/measure.py` from our working folders, same `norm`, `load_key`, `score_char`): use `replay_v10.py` | 8d7ab5ed...d4d9560f |
| `SECOND_MEASURE_keyv10.json` | the result, written once (renamed from `RESULT_v10.json`, content unchanged) | 06f2036c...a30ef6b2 |
| `replay_v10.py` | replays everything above from repository files (KEY_v10 from `targets/bonde1676/`, `tools/holdout/measure.py`); writes nothing | |

`python targets/bonde1675code246/verification/v10_second_measure/replay_v10.py` prints `replay: ok` on this branch.
The decode itself is `../../decryptions/113R_L19-L33_v10shift.txt`.

## What it changes in the word reading

The reading (`../../readings/113R_L19-L33_cipher_sys2.md`) now uses KEY_v10, through the +10/+9 shift only, to fill
cells where System 2 has no value; a word is sure when every letter is then given (more lenient than the rule of
7 Dec, System 2 alone). Four words change class:

| word (line) | 113R code | KEY_v10 code, value, tier | System 2 | 7 Dec | 14 Dec |
|---|---|---|---|---|---|
| tillfyllest (L21-L22) | 85 | 94 y, F (context, memorial) | none | probable | sure |
| väl (L23) | 21 | 31 l, A (gloss of 1675) | none | probable | sure |
| spara (L24-L25) | 48 | 57 p, A (gloss of 1675) | none | probable | sure |
| the (L21) | 142 | 151 t, F (context, memorial) | none | restored | sure |

Count: **36 sure, 29 probable, 1 restored, 5 unresolved of 71 words (0.507)**, against 32/32/2/5 (0.451) on 7 Dec. By
letters 171 of 316 are sure (0.541) and 296 sure or probable (0.937). Still **read in part**.

Not counted, and why:
- hvadh (L22): 125 -> 134 h is a tier-Q value in KEY_v10 (proposed after decodes, not counted by its author), and the
  gloss has "hwad"; left probable.
- så (L27, L28), nåde (L30), än (L33): their å/ä come only from the fitted 161-169 rule (KEY_v10 itself, like System 2,
  has 161 i and 165 n) and from our draft key; left probable.
- 52 l (the gloss has "vill", ll), 101 g (egit, whose gloss reading differs; Kongelig, whose K is restored), 96 c and
  62 st (the cipher then gives "icke måste" where our gloss reading has "inte muste": to be looked at again on the
  image), 90 st and 30 st (in unresolved words), 138 i (unresolved word), 37 e (maiestetz, open).

## Credits

KEY_v10: Malcolm McBratney (`mmcbratney`; `bonde1676`, issue #453; his PR #1779, closed, follows it up on another
letter). System 2 table and the +10/+9 relation: Viktor Kvant (Precatio, #1311). Transcription of H, the remapping,
this measurement and the reading: Brice Dudout with Claude agents.
