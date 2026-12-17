# Catalogue 3892 · The four fish on Bryggen stick N B287

Status: attempted, open — known key applied, extent **none (text not read)**. This submission records a completed attempt. The inscription remains open.

The third sign is the test of whether the two four-sign groups repeat. **The third fish has three right fins. The third loop has four right punctures.** On [Nordby’s drawings, pp. 324–330][n] the sequences therefore give `arii` and `arai`. Changing the alphabet cannot make their equality patterns agree under a single one-to-one key. The most useful new evidence would be a close photograph of b9.3 under oblique light.

The [transcription](transcription.tsv) covers all 13 groups on both broad faces. The [alignment](decryption.tsv) gives each sign and its mechanical output. The [reading](reading.tsv) retains all 27 possible binary units as holes. **0/27 give secure sense** under the rule below. The separate counting exercise is already understood. No translation of the figurative passages is offered.

## Object and sources

[N B287, BRM 0/29888][r] is a broken wooden stick from Bryggen, Bergen. The carver is unknown. The working date of about 1250 follows Nordby, p. 324. [RuneS, find 3302](https://www.runesdb.de/find/3302) identifies the Bergen collection. Old Norse is a hypothesis for these groups. They need not make up a single text or all be linguistic.

- K. Jonas Nordby, [*Lønnruner* (Oslo, 2018), pp. 324–330][n]. Both faces and individual drawings, counts, interpretations and damage, based on his inspection. See also pp. 178–181 on the eight potential binary passages and pp. 220–221 on punctures. His printed values and hypotheses were known before these tests.
- Aslak Liestøl, [*Runer frå Bryggen*, Viking 27 (1963, published 1964), printed p. 18, PDF p. 15][l]. Read the scan. The printed fish sequence ends in **two** i's. He describes a repetition on the other side without naming a group. Identifying that group as b9 is an inference.
- Kristel Zilmer, [*Den multimodale middelalderen*, Norsklæreren 1 (2016), p. 55, figs. 3a–b][z], photographs of the fish and faces. See also [Liestøl’s photograph of the reverse][photo] via [Arild Hauge](https://arild-hauge.com/lonnr.htm). These support the layout. The small photograph of b does not resolve every puncture.
- [Runor][r] and the [Scandinavian Runic-text Database][s] (Uppsala University, SRD2014). Related database presentations are one line of evidence. The comparison below uses an identified older release. Public material only. No original, archive order or unpublished notes inspected.

### Matching by shape and position

The stick has two broad faces. The three database sections are textual divisions. Line 1 is the single band on a or the upper band on b in the overview, line 2 the lower band on b. The tall b10 signs span both. Group and position together identify a sign, e.g. b6.5. Line numbers are editorial.

| [Runor][r] | Nordby | Match and limit |
|---|---|---|
| §C, first bracketed set | a1 | Four fish, same four values. |
| §C, intervening point and final set | a2, a3 area | The terminal three-part `a(o)a` is a possible parallel to the faces by position. The point alone cannot identify the star. The database and the expanded count on p. 326 have different segmentation. |
| §A | b3 | Number initials in order. The record includes a tentative fifteenth `(f)`. The drawing and text on p. 327 support fourteen before loss. |
| §B, initial `grþþ` and gaps | probably b5.2 into b6 | The g and two þ shapes anchor the comparison. Five database dashes do not map one-to-one onto the remaining stave and five columns. |
| §B, ending | b8 and b9 | The joined a/l and g precede four loops. Runor flags the third value of the latter as uncertain, `ar(a)i`. |

No secure one-for-one database equivalent for b1, b2, b4, b7 or b10. Nothing from §A is used as a clear copy of a1.

## Key and units

The [key](key.tsv) is the medieval two-count system already applied to this stick by Nordby. An earlier physical key on the Schleswig rib [DR Schl12, side a, pp. 185–186 and 291][k] marks the three *ættir* (rows) in descending order and places within each from one. Nordby explicitly compares b4. The table gives the normalized values used here.

| Row / place | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| 3 | f | u | þ | o | r | k |
| 2 | h | n | i | a | s | — |
| 1 | t | b | m | l | y | — |

`y` represents the ýr rune. The local l/m reversal matters at 1/4. The comparison script tests it. No homophones, nulls or word codes are assigned in this table. A picture may contain several pairs. The 27 extra punctures on a1.4 are recorded separately from its fins.

One space in the transcription separates whole graphic signs, separators, detached marks or gaps. A comma separates components of one drawing. `?` marks damage, a doubtful feature or an unknown count. `~` separates alternatives. A caret `^` joins runes in b8 and represents an upward point in b2. In b9, `L/U+D` counts the left, upper-right and lower-right lobes. In b10 the first two question marks are lost positions and a question mark after a letter qualifies that letter. All word proposals below carry **[?]**. Plain letter strings are literal sign values, test inputs or cited parallels.

### The two four-sign groups

| Position | a1 left/right | Value | b9 left/(upper + lower) | Value |
|---|---|---|---|---|
| 1 | 2/4 | a | 2/(2+2) | a |
| 2 | 3/5 | r | 3/(3+2) | r |
| **3** | **2/3** | **i** | **2/(2+2)** | **a** |
| 4 | 2/3 + punctures | i | 2/(2+1) | i |

Count lateral fins only, excluding tail cuts. At grey threshold 140/255 on the native detail images, a vertical line at x = 340 crosses the third fish’s right fins at y = 157–160, 209–212 and 279–283. In b9.3 the upper-right strip has bands at 64–87 and 104–122 and the lower-right strip at 193–219 and 244–265. The left has two bands. [The recount](check_drawing.py) uses hand-selected areas. The counts also hold at thresholds 100 and 180. This checks the published drawing. Only reinspection can tell whether each drawn mark is deliberate on the wood.

Ignoring secondary punctures, the patterns are **ABCC** and **ABAC**. To repeat `arii` in b9 one right puncture in sign 3 must be discounted. To repeat `arai` in a1 one right fin in sign 3 must be supplied. The drawing gives no reason to choose either change. Liestøl’s report does not tell us which mark or group he counted differently.

| Proposed common string | Unit changes from a1 | From b9 | What a1 would need |
|---|---:|---:|---|
| `arii` | 0 | 1 | No change |
| `arai` | 1 | 0 | Add a right fin to III |
| `arni`, Árni [?] | 1 | 2 | Remove a right fin from III |
| `aria`, Ari [?] á [?] | 1 | 2 | Add a right fin to IV |

A unit is one mark added to or removed from one count, signs kept in order. Both name proposals are already in Nordby, p. 325. His additional suggestion of a dotted i would give `arie` directly or `arne` **after** the change to III. Neither a dotted reading nor the number 27 supplies the lost distinction at III. The three-letter Ari [?] alone leaves IV unexplained.

## Transcription doubts

The entries below record the image and output checks by location. Drawings were examined enlarged, with the printed discussions and database where aligned. Marks left open are visible in the files.

- a1.3–4 — read: `2/3 2/3+27`. Checked: image, decode, transcription. The third and fourth fin counts match. The puncture total follows Nordby. At the gill, contact makes the split between an outline and a puncture difficult. No automatic change to e.
- a2 — read: `2,2,3,2,2,3,1,3` [?] from the top clockwise. Checked: image, decode, transcription. Assignment near the east and northeast rays and the west endpoint are weak. Four intersecting lines could also form a divider.
- a3.1 — read: `2/3+?,2/4`. Checked: image, decode, transcription. Three external right cuts and a crack where a fourth might have been. An oblique low cut on the inside could belong to the outline.
- a3.2–3 — read: `1/1,3/2,1/4~3/6,?/1` then `2/2,2/4`. Checked: image, decode, transcription. Counting the two top inner details on each side changes 1/4 to 3/6. The bottom has one right branch only. Count one crossed inner branch on the last face. The order remains open.
- b1–3 — read: damaged start then 4, 5, 6, 7 strokes separated by points, nine wedges, then fourteen initials and loss. Checked: image, decode, transcription. Liestøl describes a longer tally through eight. No eighth group supplied here. In b2 six point down and three up. Reading up as row, as in b4, gives 3/6 = k. In the other order 6/3 is impossible. A tally of nine remains possible. The b3 initials denote one through fourteen.
- b4 — read: five columns ending 3/1 3/5. Checked: image, decode, transcription. First upper count doubtful, first two lower counts lost, third lower count allows 1 or 2. The last two columns support the direction of b2.
- b5–6 — read: `r? g`, then `r~b? þ þ stave?` and five upper counts `5 2? 2? 4 5`. Checked: image, decode, transcription. Damage affects the first loop and the fourth stave. The five lower row values are unavailable. The last stave itself is absent.
- b7 — read: four branch groups and five detached obliques with a possible point. Checked: image, decode, transcription. Lower pairs may have gone from the first two, upper counts are provisional, and an extra rune in the larger space cannot be assumed.
- b8 — read: `rau(i)(i)ua^lg` plus a detached cut. Checked: image, decode, transcription. Staves 4–5 may have lost branches. The a branch of the ligature is missing in the drawing. Its inclusion follows Nordby’s explicit correction on p. 330 and the database.
- b9.3 — read: `2/2+2` in the drawing. Checked: image, decode, transcription. Counting only disconnected ink blobs misses marks touching outlines. The database reservation about the third letter remains material.
- b10 — read: three shared staves with damaged tops on I and II. Checked: image, decode, transcription. II has two possible þ loops or one b. On III the dot reported by Knirk is doubtful. Branch order is unproved.

## Comparison with medieval Norwegian inscriptions

[compare.py](compare.py) searches Uppsala University’s [Scandinavian Runic-text Database][s], [SRD2014 download][zip] (ODbL/DbCL). It takes the 1,330 `N … M` rows in RUNTEXTX excluding N B287. The selection is geographical and chronological and includes fragments and other languages. A hit consumes one or more adjacent whole alphabetic fields within a record, without crossing a marked break. Counts are occurrences. A hit is only a parallel in the simplified transcription. RUNTEXT, FVN and ENGLISH help check segmentation, uncertainty and sense.

The optional ranking uses the project’s `lang.lm.DenseLM` with the 16 transliteration symbols and a space. There is no matching registered Old Norse model. The trigram table is built in memory on 2,912 word tokens (1,415 types) restricted to that alphabet in the same data. The ranking and lookup share their evidence. They cannot establish the language or validate a restoration independently.

### Controls and comparisons

- [replay.py](replay.py) enciphers and recovers six examples at the corresponding lengths and checks all 16 cells. As a check independent of its own encoder, N B266 has plain `þorþr` and the same five values in binary (Nordby pp. 323–324). Its futhark reverses l and m, neither used in that name. N B13 fish give `kuþkifi` (p. 220) and the last four N B384 faces give `sinu` (p. 335).
- With rows hidden as in b4, b6 and b7, constructed `runar`, `olafr` and `sinu` rank first. The b6 control also admits `olafs`. The words were selected in corpus. These are implementation checks. No held-out experiment or independent human verification.
- Adding a right fin to III of encoded `arni` and losing one from IV of `aria` produces identical fin counts. A solver forced to choose must fail on one of these controls.

### Results by group

| Test | Result | Interpretation |
|---|---|---|
| a1, b9 | Zero exact or reversed matches. Of 15 neighbours at unit distance each, a1 has `arni` (7) and `aria` (3), b9 only `aran` (2). | [N 614][ari] and N A147 have `ari a`, “Ari owns [it]”. N A9 divides `a ria`. N 406 divides `a ran` and N B399 is uncertain. These alternatives require a count change. |
| a2 | Pair opposite rays or neighbours, rotating the start and reversing direction. Eight distinct sequences per scheme. Moving one point from east to northeast gives 16 per scheme. No hits. | This tests regular orders only. The ray assignment and even the presence of writing remain open. |
| a3 | 96 sequences under each l/m convention. No hits, including a separate `aoa` comparison. | Keep the three figures in order. Interchange inner and outer components, vary the first cheek, include or exclude the top inner details and omit or try all rows for the lower 1. No preferred expansion. |
| b4 | 18 strings. Only `olafr` (14) matches. Widen the first upper count to 4–6 and 42 strings also admit `rolfr` and `kalfr`. | Ólafr [?] is Nordby’s restoration. The lost rows are essential. |
| b5, b8 | No match for `rg` or the 256 substitutions for b8.4–5 with the rest fixed. | No justified word division or restoration. |
| b6.5–9 | 243 strings. Only `runar` (40) matches. Allow 2–5 for both doubtful upper counts and seven strings out of 3,888 match. | Nordby’s rúnar [?] is plausible. N B584 has `rat runar`. Reading Ráð [?] þú [?] rúnar [?] here requires supplying an á and completing other signs. |
| b7 | Nine strings. Only `alfr` (1) matches. It ranks third by trigrams. With further lost upper marks, three of 294 strings match. | Nordby’s Álfr [?] depends on the mask. Ólafr [?] requires inserting another sign after the first. |

Exchanging l/m removes the narrow b4 and b7 hits. The b6 hit persists. Allowing matches **inside** longer sequences also weakens the results. For example, `arii` appears once across the boundary in N B59 and `arai` once across the boundary in N 191. Neither is the isolated sequence sought here.

### A falsifiable lead for b10

Liestøl already suggested Þórðr [?], with a warning about order. Take the five positions in each of Nordby’s last two transcriptions provisionally and ask whether a **single** order gives two attested whole fields. A constructed pair, `alofr` and `nurar`, recovers `olafr` and `runar` under the one intended order. On b10, only two of 120 permutations work for both staves.

| Stave | Printed order, doubts retained | Slots 3 2 1 4 5 | Slots 3 2 5 4 1 |
|---|---|---|---|
| I | `??a?nr` | `a??nr` [?] | `a?rn?` [?] |
| II | `r?oþ?þ?r` | `þorþr` [?] | `þorþr` [?] |
| III | `roþe?r` | `þorer` [?] | `þorer` [?] |

The two orders exchange equal r's. In the comparison data, `þorþr` occurs eight times and `þorer` ten times. Only [N B599][names], a long name list, contains both, on separate parts C and A. They represent Þórðr [?] and Þórir [?] as candidates here. The name list also contains Ólafr and Árni. Its length, the non-adjacent positions and different layouts give no basis for treating it as a copy.

**The first stave fails the same test.** Neither pattern has a whole-field match with the doubtful a retained. Reading the two loops as one b shortens II to `robr`, which has no one-field match in any order. Hypothetical i for e gives an attested `þorir` under the same orders, but a separate i cannot be assumed on a shared stave. No physical reading rule has been shown. The test was devised after seeing the proposal, so 2/120 is not a significance level. No name is entered in the reading.

## Measurement

[Cipher-only file](cipher.txt) and [reading](reading.tsv) use one graphic unit per possible binary sign, even for the star and the three compound pictures. The denominator follows Nordby’s eight possible binary passages. Counts are 4 + 1 + 3 + 1 + 5 + 5 + 4 + 4 for a1, a2, a3, b2, b4, b6.5–9, b7 and b9 respectively. The project counter finds **27 tokens, 23 distinct transcribed forms** including damage tags and secondary marks. These are not 23 different key cells.

The nine simple signs in a1, b2 and b9 yield 2/4 × 3, 2/3 × 3, 3/5 × 2 and 3/6 × 1. Their mechanical values are recoverable conditional on the system. **0/9** make secure words. Extending to the full 27, the replay checks each `[?sign]` against its source sign and counts **0/27 (0%)** as secure sense. There are no inserted words. The non-binary portions, tally, initials, fragments and shared staves are preserved in the full alignment. They cannot raise this score. The project’s 95% threshold is unmet. The project sentence checker tokenizes the English sign labels. Only the aligned sign count measures this item.

## Remaining gaps

- a1 and b9 — blocker: too-short — Two four-sign sequences differ at III. No secure word or clear parallel decides the intended counts.
- a1.4 and b9.3 — blocker: needs-physical-access — Inspect the contact at the gill and the four right punctures on b9.3 under oblique light. Public photographs leave their status uncertain.
- a2 and a3 — blocker: no-key-material — The table does not specify the grouping or order of rays and nested contours. The crack in a3.1 obscures a possible branch.
- b1 and end of b3 — blocker: illegible — The start of the tally and the end of the number series are damaged. The surviving initials have an existing interpretation.
- b2 and b5 — blocker: too-short — Nine opposed wedges can give one rune or a tally. The two fragmentary ordinary signs in b5 provide no secure word.
- b4, b6 and b7 — blocker: illegible — Loss of lower marks and staves prevents selection of rows. The name and instruction tests depend on restorations.
- b8 — blocker: illegible — Two possibly stripped staves and a detached branch leave the sequence unresolved.
- b10 — blocker: no-key-material — No demonstrated order for the shared staves. The first is badly damaged and the proposed paired reading fails to extend to it.

## Escalation

- [x] siblings — Checked B266, B13 and B384, other Bergen parallels and the [DECODE public search][de]. No matching record, attachments or clear duplicate located. No volume or correspondence series is involved.
- [x] clear-pages — Both faces and the surviving number exercise checked. No marginal, interlinear or other matching plaintext found.
- [x] known-keys — Applied the published row system, tested axis exchange and the local l/m reversal. No object-specific sheet located.
- [x] print — Searched N B287, B 287, BRM 0/29888, Bryggen, dates, fish and cipher rune terms and transcriptions. Checked the literature above, [Cryptiana][tom], the [project entry][cat] and available project DECODE lists. No full prior reading found. On p. 326 Nordby reports an alternative count for a3 in Liestøl’s notes. I found the [Runic Archives](https://www.khm.uio.no/english/collections/runic-archives/) description, but no public scan of those notes. They remain unchecked.
- [n/a] key-rebuild — The coordinate table is published. There is no established clear text from which to infer an extra rule for secondary dots or order.
- [x] retry — Rechecked damage, competing counts, direction, order, partial spellings, word boundaries and all proposed readings. No conjecture promoted.

## Reproduction

From this directory inside the repository, point the last two commands to local copies of the [thesis][n] and [database archive][zip]. The scripts check the input hashes. The first uses only the standard library. The second requires Poppler and Pillow. The third uses the repository’s `lang/lm.py` and NumPy.

```sh
python3 replay.py
python3 check_drawing.py /path/to/nordby.pdf
python3 compare.py /path/to/srd2014.zip
```

[Work log](WORKLOG.md) · External transcription and tests by [obvioussss](https://github.com/obvioussss) with OpenAI Codex (GPT-6), 16 December 2026. No first decipherment claimed.

[n]: https://www.arild-hauge.com/PDF/Lonnruner-Kryptografi_i_runeinnskrifter_fra_vikingtid_og_middelalder-K.Jonas_Nordby.pdf#page=324
[k]: https://www.arild-hauge.com/PDF/Lonnruner-Kryptografi_i_runeinnskrifter_fra_vikingtid_og_middelalder-K.Jonas_Nordby.pdf#page=291
[r]: https://runor.raa.se/inscription?id=f09cd436-95e1-438e-bb68-35c3e5f10dbb
[l]: https://www.mgh-bibliothek.de/dokumente/a/a146322.pdf#page=15
[z]: https://static1.squarespace.com/static/5d00b418d9cad80001fc3882/t/5d68dfa3521bde00013ccd0f/1567154084058/NL1-16_Zilmer.pdf#page=12
[photo]: https://arild-hauge.com/nb-no/b287.jpg
[s]: http://www.nordiska.uu.se/forskn/samnord.htm
[zip]: https://www.runforum.nordiska.uu.se/filer/srd2014.zip
[ari]: https://runor.raa.se/inscription?id=3157abdc-a91f-4263-9157-acd018a9f82e
[names]: https://www.runesdb.de/en/find/3518
[de]: https://de-crypt.org/decrypt-web/RecordsList?cmd=search&search=Bryggen%20B287%2029888%20Nordby&searchtype=OR
[tom]: https://cryptiana.web.fc2.com/code/unsolved.htm
[cat]: https://cyphersolver.com/solve/3892.html
