# Cold check of the 33/9 reading (26 Dec 2026)

Done by an agent that did not build the transcription, key or scripts. I did not open REPORT.md or PLAN.md until after
step 2. My crops and zooms are in `coldcheck_crops/` (`zoom/` holds the 4x and 8x line zooms). `zoom.py` is the zoom helper and `vnull.py` is
the extra null described below.

## 1. Hashes and reruns
- **SHA-256:** every file in `blind/frozen/` matches its `.sha256` file: ADJ_classes.md, ADJ_settled.tsv, T1_signs.md, T1_transcription.tsv,
  T2_signs.md, T2_transcription.tsv, T3_signs.md, T3_transcription.tsv and merged.tsv (5e383fa4...). `PLAN.md` matches
  the second hash in `PLAN.sha256` (3a12ed44..., the version with the addendum).
- **variants.py, run twice:** the two outputs are byte-identical (sha256 e703af19...), and both are identical to `run5_tiers.txt`. The script counts 212 entries:
  145 exact (68.4%), 15 more by spelling variant, 52 unread, so 160/212 = **75.5%** read.
- **solve.py shuffle 100:** the real key reads 145 of 212; the shuffled keys read at most 7 (median 2, 95th percentile 5). It is deterministic (seed 7): a second run gives the same numbers.
  With 200 shuffles the maximum is 9 (median 2).
- **Extra null, mine:** I put the T1+T2 count itself (variant rule included) under 100 shuffled keys. The real key reads 160; the shuffled keys read at most 15 (median 6).

## 2. Blind sample (seed 2612: `random.Random(2612)`, `sample(T1+T2 list, 12)`, then `sample(T3 list, 5)`)
I copied the signs from my own zooms of the TIFFs, then compared them with merged.tsv and applied run3_key.json by hand.
**Not blind:** R01 2. Its line had already appeared on screen when I looked at the head of merged.tsv to learn the file format.

| entry | tier | my copy vs merged | reading | stands on the image? | meaning |
|---|---|---|---|---|---|
| R06 2 | T1 | identical | agraria | yes | agrarian (fem.) |
| R17 4 | T1 | identical (the first dot of `:I` sits close to line 3; I judged that it belongs to line 4) | rescripto | yes | rescript: a written ruling by a sovereign or pope |
| R01 2 | T1 | identical (not blind) | abigarrado | yes | motley, many-coloured |
| R07 1 | T1 | `I` vs `{l}` (both give l) | venalidad | yes | venality, being open to bribes |
| R04 10 | T1 | identical | denuesto | yes | insult, affront |
| R04 9 | T1 | identical | desazón | yes | unease; insipidness |
| R20 2 | T1 | at 4x I read the second sign as two strokes. At 8x it is three strokes with a hairline, as merged has it | politeísmo | yes | polytheism |
| R15 5 | T2 | identical | perifracear = perifrasear | yes, in the writer's c-for-s spelling | to talk round a thing, periphrase |
| R13 1 | T2 | **differs:** I read the first sign as `Ib`, merged has `{F}`. At 8x there is a short top bar on the right, so F is defensible | punca = "puncha" | **no as counted.** "puncha" (a thorn) comes only through the h-dropping rule (ch→c), which is not a spelling variant. The proverb on R13 1-3 (and REPORT.md itself) reads **nunca** ("nunca buena guerra ni mala paz"), which needs `Ib`. The entry counts as read either way, but the counted word is wrong | never |
| R08 3 | T1 | identical | capcioso | yes | captious, insidious |
| R27 7 | T1 | identical | ingénito | yes | innate, unbegotten |
| R13 4 | T1 | identical | nómada | yes | nomad |
| R10 1 | T3 | identical, including the overline above the second stroke | desde(m/u)ar | unread under the key. Read as a tilde, the overline gives **desdeñar** | to disdain |
| R12 3 | T3 | identical. My "u-shape" is merged's `{u}`. There is a clear gap before the second group | "ual / ageno" | unread as frozen. If the u-shape is the two-stroke m (every entry in column M opens with it), it reads **mal ajeno** | another's misfortune |
| R24 12 | T3 | at 4x I read `Ib`. At 8x there are two projections on the right, blotted, so merged's `[Ibb|XX]` is defensible | ibc(m)ria | unread. With `Ib` it reads **incuria** | negligence |
| RX 1 | T3 | **not an entry:** the row is the pointer `=R24:9` to R24 line 9, which is already counted. It should leave the denominator (160/211 = 75.8%) | — | — | — |
| R19 1 | T3 | identical (at 8x, four strokes split II II) | mmnoteismo | unread. **monoteísmo** needs III where there are two strokes (slip or lost stroke) | monotheism |
| R03 6 (drawn to replace RX 1) | T3 | identical | ca + 7 strokes + p/f + o | unread. I found no word | — |

On my first pass the signs agreed on 14 of the 17 entries I could locate. On recheck at 8x, merged's reading is defensible
at all three differences. All 11 T1 readings in the sample stand on the image. The T2 entry R15 5 stands. The T2 entry R13 1
counts, but as the wrong word.

## 3. Against the pass marks in PLAN.md
| pass mark | measured | met? |
|---|---|---|
| The run-1 key agrees with the clerk's legible values on at least 10 of 12 letters | I reran `openfast.py ADJ_settled.tsv 30 30000 nofix.json` (2 min 46 s) and got the same key as `run1_cipheralone.json`. Against the clerk's sheet (I read `view/m254_006_1051_left.jpg`), it agrees on a, c, d, e, g, h, i, m, n, o, and on l if the clerk's "L" is the tall stroke. It disagrees on b (the clerk draws a b-shape; the solve gives b to `Ibb`) and on f (the clerk has F = f; the solve has F = p and `Ibd` = f) | **yes, just** (10 of 12 on the plan's list; 11 of 13 counting i) |
| ≥95% of entries read | 160/212 = 75.5% with the variant rule. By the plan's own wording (a dictionary word, or one through an alternative already in the transcription), the count is 145/212 = 68.4% | **no** |
| Column-initial agreement ≥95% (R01-R05, R12-R18, R22-R26; Y = i) | 131/142 = 92.3% of all entries in those regions (strict first reading: 125/142). Among read entries: 105/111 = 94.6%. It reaches 96.3% only if the six proverb lines (R02 1-3, R13 1-3) are left out, which the plan does not say | **no as I measure it** |
| Shuffled-key maximum below 10% of entries | 7/212 at 100 shuffles, 9/212 at 200 (4.2%) | **yes** |

### Claims I could not reproduce
- REPORT.md's "column-initial letter agrees in 98 of 100 column entries". I get 131/142, or 105/111 among read entries.
- `run1.log`'s best of 98 dictionary hits. My rerun's best restart reaches 102 with an identical key, so the key reproduces but the hit counts in the log do not.
- I did not rerun the plants, did not check the merge rule sign by sign, and did not check the 84% T1/T2 agreement figure. The merge log does hold 43 segments with 12 taken, as reported.

### Problems in the count (inflations and losses)
- **The variant rule is wider than spelling.** `canon()` drops every h (so ch→c), drops s before any consonant, and
  collapses ll runs. This gives spurious T2 credits: **R18 2 "sll = ll"** (the digraph headword), **R13 1 "punca = puncha"**, and doubtfully
  R03 7 "callllones = callones".
- **Fragments credited as words.** The first group alone is scored, so 1-2-letter fragments count as exact reads: R01 5 "a", R02 2 "ca",
  R02 3 "go" (from "ries/go"), R04 1 "do", R13 3 "la". Some of them are genuinely read as part of a proverb, but the hit itself carries little evidence.
- **An entry lost to an open sign.** `{L}` is "?" in run3_key.json, although the clerk's sheet gives L. With `{L}` = l, R26 1 reads
  **lucubración** and R26 2 reads **lares**: 2 more entries. The plan forbids a key change after the merge, so they are not counted here.
- **Two more entries lost to sign classing:** R12 3 ("mal ajeno": the u-shape against the two-stroke m) and R10 1 ("desdeñar": the overline).

**Net:** the decipherment itself is real. The key reproduces from the cipher alone, every sampled T1 reading stands on the
image, and the nulls are far below. But the measured share is about 75%, well short of the 95% mark, and the
column-initial control does not reproduce at 98/100.

# Second pass (26 Dec 2026, independent check of the Addendum-2 merge)

Done by an agent that built neither the merge nor the transcriptions. Crops and zooms are in `coldcheck2_crops/`.

## 1. Hashes and reruns
- `blind/frozen/P2.sha256`: T4_transcription.tsv, T5_transcription.tsv and CL_classes2.md all match. `merged2.sha256` matches
  `merged2.tsv` (3d6b3c27...); it is written relative to `decode/`, so check it from there. `PLAN.md` matches the third line of `PLAN.sha256` (a706f73c...).
- `python3 -I merge5.py` (with copies of the frozen files saved first) rewrote `merged2.tsv` byte for byte (3d6b3c27...) and
  `merge5_log.tsv` unchanged (26860809...): 51 differing segments, 14 taken. CL ruled both classes "separate sign", so no class merge was applied, as the rule requires.
- `run6_key.json` = `run3_key.json` plus `"Ib~": "n"` only, as Addendum 2 allows.
- `variants.py merged2.tsv run6_key.json`, run twice: both outputs are identical to each other and to `run6_tiers.txt` (def87675...).
  **148 / 211 exact = 70.1%** (14 more by spelling variant: 162/211 = 76.8%). Baseline rerun (merged.tsv, run3_key): 145/211, identical to `run5_tiers.txt` except that RX 1 has been dropped.
- `solve.py shuffle ... 100`: real 148; shuffled keys max 6, median 2, 95th percentile 5. solve.py still counts 212 entries (RX 1 included); variants.py counts 211.

## 2. The merge rule in the code
- `merge5.py` takes a segment only where T5's segment, aligned to the same span of merged.tsv, is identical to T4's. I checked
  10 log rows against the frozen T4/T5 lines (taken: R01 11, R07 2, R09 4, R10 1, R24 13; kept: R03 10, R05 10, R06 15, R11 11, R19 5).
  Every taken segment is a real T4 = T5 agreement. No line outside the 66 P2 lines changed. **Nothing is taken that the rule forbids.**
- T5 carries a `HEAD: x |` label at the start of 14 sign fields. Rerunning with the labels stripped gives the identical log and merged2, so it did no harm.
- **The code is stricter than the rule as written.** Where T5 differs from merged.tsv over a wider span than T4 does, a sign on which T4 and T5 agree is
  kept. Four cases: R03 10 (Ib -> Ibd), R11 11 (I -> {T}), R05 10 (Ib -> {L}) and R19 5 ([{T}|I] II -> {T} I I). Applying them gives two more exact
  entries, R03 10 **conferir** and R11 11 **estigma** (150/211 = 71.1%). I did not check them on the image, and the frozen count stays 148.
- Raised signs (`^`) are counted as ordinary signs (`nt()` drops the mark).
- One loss: R06 11 gains `{c}~`, which has no key value, so its spelling-variant credit (accecion = accesion) becomes unread.

## 3. Entries newly exact (T1) under merged2: three
**Not blind:** the merge log and the T4/T5 lines were on screen before I cropped, so I knew which signs had changed.
| entry | change | what I see (4x, 10x) | stands? |
|---|---|---|---|
| R01 11 apocrifo | Ib -> Ibd | The stem before the final III runs about 19 native px below the feet of the III, with a bar on its right in the upper half. This is the descending form `Ibd` (= f) | **yes** |
| R07 2 venatico | I -> {T} | The fifth sign has a small blob cap, heavier on the right with a slight left bulge. It is like CL's short-cap `{T}` tiles (R15 l2 p4, R20 l2 p5), and has none of the long tapered right flag of `{r}` (= y). Not a plain I | **yes, weakly** (short cap) |
| R24 13 incurioso | II [I/{c}] -> III | Three plain strokes, spaced like the final III of the same line. The third has a faint hairline at its top running to the D3 dot; no c-bowl | **yes** |

**Net:** the merge reproduces, follows the frozen rule, and adds 3 exact entries (145 -> 148/211, 70.1%). The two missed T4 = T5 agreements would add 2 more
(71.1%). The pass mark (95%) is still far off.
