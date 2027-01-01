# Don Juan José de Austria's office cipher, 1677–79: a letter to Flanders and six dispatches of Falces from Vienna

Status: read in part, open avenues. One document is read: Don Juan José de Austria, 23 October 1677, 459 of 496 cipher words (92.5%).
The six Vienna dispatches are decoded, not read; each has a Spanish decipherment of the time.
Key state: partial. [key.tsv](key.tsv) is the table of December 2026 (180 numbers); [key_v2.tsv](key_v2.tsv) has the same values and 54 more.

## Don Juan José de Austria, San Lorenzo, 23 October 1677

Biblioteca Nacional de España, Mss/2415, ff. 73r–74v ([viewer](https://bnedigital.bne.es/bd/es/viewer?id=b3e43518-b2b7-46ed-8731-eb9fb1fcf117&page=78), images 78 right to 80 left). Found, copied and read by Carlos Ortega (coforfe) with Claude, issue #5923.
[Signs](texts/1677-10-23/cipher.txt) · [key output](texts/1677-10-23/mechanical.txt) · [Spanish](texts/1677-10-23/reading.txt) · [English](texts/1677-10-23/translation.md) · [script](letter1677.py)

Don Juan, first minister of Charles II, writes to a governor in Flanders. The volume and the subject point to the Duke of Villahermosa; the letter does not name him (inferred). The writer is known from the flourish at the end (inferred). The opening and the close are in clear.

- The governor's leave is not decided yet. The Prince of Vaudemont is to command the cavalry.
- The troops of the Emperor and of the Duke of Lorraine should take winter quarters on this side of the Rhine; a hundred thousand reales of eight are sent for it. On this rests "the rescue of this ship in the dangerous storm".
- The Emperor has called away the commissary general Capeliers, whom the governor wanted to use.

**How it was read.** The December table of this folder gave most of the text at once: the letter was read after matching with a key from outside it. Ortega added 49 values from this letter (the sense and the order of the table) and 5 from other letters of Don Juan in Mss/2415 with a decipherment of the time (334 *haviendo*, 387 *medio*, 431 *otro*, 464 *parece*, 471 *quenta*). 73 of the 1,035 numbers use a value taken from this letter. key_v2.tsv names the source of each value.

**Count.** 459 of 496 words. The contributor has 463 of 498. The contributor's program counts two full stops as words, and two words are holes here: *entenderá*, where the cipher has en-te-n-ra, and *recivirá*, where it has re-ci-vi-ri-a. 129 stands twice where the sense needs *on* and the table has *un*: holes.

**Tests.** On five lines of a letter of 10 March 1678 that were set aside (f. 18r), key v2 gives 95% of the letters of the decipherment of the time, the first key 92%, the best of 200 shuffled tables 37% (contributor's record, not run again). On the six Vienna dispatches key v2 changes little (`letter1677.py`, likeness of letters):

| Dispatch | key.tsv | key_v2.tsv |
|---|---:|---:|
| 1678-06-05 | 0.955 | 0.956 |
| 1678-06-12 | 0.939 | 0.939 |
| 1678-06-19 | 0.923 | 0.922 |
| 1678-08-21 | 0.928 | 0.928 |
| 1678-11-27 | 0.946 | 0.947 |
| 1679-02-05 | 0.796 | 0.814 |

Values that come from the letter of 1677 and fit there: 278 *estado*, 334 *haviendo*, 48 and 58 *i* (Alemania), 14 *m* (alumbre), 431 *otro*. In the dispatch of 5 February 1679, 498 stands where the text has *Su Santidad*, next to 496 and 497: one place, proposed, not in the table.

**Statistics.** `docs/_validate.py` passes the letter with key v2 (1 January 2027): 1,030 signs, -1.98 per letter, against -3.24 for the best of 200 random keys and -2.37 for the best key fitted to shuffled signs. `letter1677.py --pairs` writes its input, `validation.tsv`. Key v2 has 49 values from this letter, so this is a test against chance, not of a key made elsewhere.

**Not checked.** No page image was opened by the maintainers. The numbers were copied once by an AI model. No person has checked the copy or the reading.

**Next.** Six other letters of Don Juan in Mss/2415 (between ff. 9r and 41r) have decipherments of the time and would complete the table.

# The six Vienna dispatches: Falces to Villagarcía, 1678–79

**A partial numeric table for six Spanish dispatches.** Five dispatches from 1678
supply the proposed readings. The 5 February 1679 cipher gives a separate comparison.
The first line illustrates why the group count alone is a poor measure of success.

```text
f.269r.L01   588 81 140? 402?    402
             ?   de la  noticia noticia
```

The compared portion of the office text begins *de la noticia que se sirue de darme*. The table
reproduces part of the phrase but also repeats *noticia* and leaves `588` blank in
the scored string. The third group may be 120. An extra stroke could turn the fourth into 4021. The value for `402` rests on two occurrences in a single earlier
dispatch. Both the repetition and the unknown remain visible in the output.

The Biblioteca Nacional de España preserves Spanish office decipherments alongside the cipher
passages in [MSS/7942, volume 5 of Villagarcía’s correspondence][bne]. These inserts supply
the comparison text. The proposed assignments come from matching the groups to the inserts.
No historical key sheet was recovered. The output still has gaps, so each of these six documents is
classified as **decoded, not read**.

## The documents

The Marqués de Falces wrote from Vienna to the Marqués de Villagarcía.
The inserts cover an Italian league, Mantua and Guastalla, the prospects for peace
with France and, in February, the position of Rome and the movements of French troops.
The first five rows below correspond to T1–T5 in the table.

| Date | Cipher folios | Period insert | Scans with cipher | Scans with insert | Files |
|---|---|---|---|---|---|
| 1678-06-05 | 161v, 163r | 162r–v | 165L, 166R | 165R, 166L | [Cipher](texts/1678-06-05/cipher.txt) · [Output](texts/1678-06-05/mechanical.txt) · [Insert](texts/1678-06-05/period.txt) |
| 1678-06-12 | 164v, 166r | 165r–v | 168L, 169R | 168R, 169L | [Cipher](texts/1678-06-12/cipher.txt) · [Output](texts/1678-06-12/mechanical.txt) · [Insert](texts/1678-06-12/period.txt) |
| 1678-06-19 | 171r–v | 170r | 174R, 175L | 173R | [Cipher](texts/1678-06-19/cipher.txt) · [Output](texts/1678-06-19/mechanical.txt) · [Insert](texts/1678-06-19/period.txt) |
| 1678-08-21 | 209r–v | 210r–v | 212R, 213L | 213R, 214L | [Cipher](texts/1678-08-21/cipher.txt) · [Output](texts/1678-08-21/mechanical.txt) · [Insert](texts/1678-08-21/period.txt) |
| 1678-11-27 | 241v, 243r | 242r–v | 245L, 246R | 245R, 246L | [Cipher](texts/1678-11-27/cipher.txt) · [Output](texts/1678-11-27/mechanical.txt) · [Insert](texts/1678-11-27/period.txt) |
| 1679-02-05 | 269r–v | 270r–v | 272R, 273L | 273R, 274L | [Cipher](texts/1679-02-05/cipher.txt) · [Output](texts/1679-02-05/mechanical.txt) · [Insert](texts/1679-02-05/period.txt) |

[BNE Digital][card] divides the volume into sections. Use the section starting at
scan 1 for the three June letters. For the section starting at 177, subtract 176
from the scan number to get the one-based page. L and R mark the left and right
sides of each scan. The cipher and the period text have different line divisions.
The files contain the enciphered passages and the matching portions of the inserts.

## How the partial key was obtained

A comparison of recurring numbers with the Spanish words and syllables in the five
1678 inserts yielded the [proposed key](key.tsv). For instance, both `5` and `8`
can give *que*, while `9` and `81` can give *de*. Longer readings include
`270` for *emperador* and `372` for *Mantua*. The script checks occurrences of
the proposed signs. It does not infer their meanings from scratch.

Of the 180 numeric proposals, 125 occur in at least two source dispatches and 55
in only one. These counts include four proposed nulls. Two punctuation marks
have their own rows. [Six other signs](unresolved.tsv) remain unassigned.
Occurrence counts exclude doubtful readings, cancellations and [nine specified
positions](excluded.tsv) where the group and the insert appear to disagree.
The nine positions remain in the cipher and in the mechanical output. Possible
scribal errors and omitted words are hypotheses.

The [evidence index](evidence.tsv) lists the 69 counted slots for the 55
single-dispatch proposals. Insert anchors follow the slots in order and point
to nearby words in the corresponding `period.txt`. They are proposed alignments,
including abbreviated or conflicting readings. For example, `402` occurs before
*para el negocio* on 171r and before a plural ending on 171v. Both examples come
from 19 June. A single matching span cannot independently establish every group
boundary. In particular, `54 87` in *sentir* supports a joint proposal, and a
missing word in an insert cannot prove a null. In the key, `attested_2plus`
means the sign occurs in multiple dispatches, regardless of fit.

## Independent model audit

Google Gemini transcribed the cipher and Spanish office passages. OpenAI Codex
checked the replay and selected enlargements. The original model versions were
not recorded. Claude Opus 5.5 (`claude-opus-5-5`) separately transcribed the 12
cipher folios and then the 11 office folios. Each pass was saved and hashed
before comparison with the draft. Subsequent decisions used all readings.
No human manuscript check or prospectively registered trial is claimed.

The 19 June pairing is less secure than the other five. Only 170r was supplied
for its office text. Opus did not inspect 170v. A later Codex check
of scan 174L found show-through and a marginal inscription but no clear
continuation of the insert. The cipher continues
`53 23 ≠ [?]` after the last aligned word, *destreça*. Do not assume these
signs were silent. On 164v L15.6–7, the narrow gap could indicate a single
7328. We retain 73 and 28. Joining them would leave 28 in only one dispatch
and reduce the recurring numeric set to 124. On 171v L09.8, Opus first read 74
but favored 24 on reinspection. On 241v L04.1 the 42 is clear. A missing
*li* group or a difference in the clerk’s spelling may explain the mismatch.

The inserts remain as first transcribed for reproducibility. At 162v lines
6–7 the fold obscures the end of the line. *diuersion* is likely in place of
*diuision* given the mechanical `di be r` before `si on`. On 242r line 2 the
stroke after *Inpe* remains ambiguous between t and r. Retain *Inperial*.
Neither passage enters the February reference.

## Reproduce the comparison

From the repository root use CPython 3.12 and run
`python3 targets/falces1678/compare.py` for the six current outputs and
`python3 targets/falces1678/checks.py` for the original replay and variants.
The 1678 figures measure fit to the five texts used to construct the table.

| February transcription | Assigned / active | Predicted letters | Edits / 614 | Agreement |
|---|---:|---:|---:|---:|
| Original, mixed bar treatment | 237 / 259 | 484 | 210 | 65.80% |
| Opus, same mixed rule | 237 / 259 | 492 | 207 | 66.29% |
| Revised, both cancelled | 237 / 258 | 483 | 208 | 66.12% |
| Opus, both cancelled | 236 / 258 | 489 | 208 | 66.12% |
| Revised, recurring assignments only | 227 / 258 | 447 | 228 | 62.87% |
| Revised, all question marks masked | 210 / 258 | 423 | 234 | 61.89% |

The [original](february-original.txt) counted the first barred 8 as cancelled
and the second as *que*. Both bear a horizontal bar. We treat both as
cancellations in the [revision](texts/1679-02-05/cipher.txt) and in the
[Opus replay](february-opus.txt). The latter uses the visible first-choice
digits at clipped edges, omits separators and treats the blot as cancelled.
The scripts also test both bars as active unknowns. This adds two active
positions but no letters. Equal distances can come from different strings.

Opus differed on 22 of 261 February slots in the digit comparison, excluding
separate differences in gutter conventions and cancellation marks. Seventeen
lacked a question mark. All 22 are now marked. Three first choices change
on the evidence of stroke shape (269v L13.10, L13.12 and L14.1). The other
19 retain the earlier digits. No table values changed.

Exclude cancelled groups. Count nulls, punctuation and assigned first choices
marked `?` as assigned. Unknowns, nulls and punctuation emit no letters.
Keep abbreviations. Apply NFKD, drop non-ASCII characters, lowercase and
keep a–z. Agreement is one minus full-string Levenshtein distance divided
by the longer length. The same 614-letter office reference is used throughout.
The original run with one literal placeholder per unknown gives 64.98%.

### Original sensitivity and shuffle comparison

The following checks refer only to the original February transcription.
Restoring the nine count exclusions promotes only 109. Neither it nor 157
occurs in February. Original recurring-only agreement is 62.54%.

Of 85 distinct assignments applied in the original February pass, nine are provisional and
account for ten slots. With seed 16790205, shuffle the outputs of those 85
used signs within class (18 letters, 54 syllables, 13 words), in key-file
order. Reject a class permutation if any sign keeps its original output,
including a homophone. Keep the same gaps and reference. Of 999 draws, none
reached 65.80% (range 21.99–28.18%, median 24.92%). This retrospective check
compares the table to deliberately scrambled alternatives. It cannot establish
independence, the accuracy of each assignment or a probability of historical correctness.

## Transcription doubts

Letter of 23 October 1677 (by the contributor):

- 265? (f. 73v.09) - read: 26 5; checked: image, decode; a point stands between 26 and 5
- line ends of f. 73v and f. 74v - read: covered by the binding, marked …; checked: image, decode; open
- 8 before *Lorena* (f. 74r.15) - read: 8 (*que*), where the sense needs *de*; checked: image, decode; a clear 8, kept as a hole

The six dispatches:

The [slot index](doubts.tsv) lists 101 positions including unresolved codes.
Below, each line has the source token, its place (folio, coded line, slot) and, after
"read:", the output of the revised reading. Checks compare image enlargements, mechanical context and Opus’s
pass; the contributor’s AI models made them, and the maintainers opened no image. Unresolved readings remain marked. Count coded lines and slots from 1,
including cancellations. `?` marks doubt, `[?]` a lost group and `~` a cancellation.
Output uses `?` for unknowns, `×` for cancellations, `∅` for possible nulls
and `·` for punctuation.

- `15?` (f.161v.L01.16) - read: `a`; checked: image, decode, transcription; Fold touches 15. A further digit could be hidden.
- `[?]` (f.161v.L07.14) - read: `?`; checked: image, decode, transcription; One upright and a trace after 470. Cannot identify the whole group.
- `[?]` (f.161v.L09.16) - read: `?`; checked: image, decode, transcription; Only a trace at the fold after 83. Even the slot boundary is uncertain.
- `143?` (f.161v.L10.15) - read: `mo`; checked: image, decode, transcription; Final curve of 143 runs into the fold.
- `42` (f.161v.L11.7) - read: `s`; checked: image, decode, transcription; Heavy retracing of the 2. Keep 42 in acordarnos.
- `[?]` (f.161v.L13.15) - read: `?`; checked: image, decode, transcription; Initial upright at fold. Comparison with assi cannot complete it.
- `48` (f.161v.L14.1) - read: `?`; checked: image, decode, transcription; 48 legible. Adjacent loss prevents splitting assi.
- `11?` (f.161v.L15.15) - read: `u`; checked: image, decode, transcription; Two uprights at fold. The expected end of razon does not fix the group.
- `~589` (f.163r.L07.12) - read: `×`; checked: image, decode, transcription; Horizontal stroke across 589 after defensa. Do not count as a second null.
- `14?` (f.163r.L10.15) - read: `?`; checked: image, decode, transcription; 14 at edge with rising stroke. The m in alumbre is only a conjecture.
- `~≠` (f.164v.L01.1) - read: `×`; checked: image, decode, transcription; Crossed opening sign before §. Distinguish the similar uncancelled marks.
- `[?]` (f.164v.L02.14) - read: `?`; checked: image, decode, transcription; Small curved trace after 81. Mantua in the insert is not a digit reading.
- `[?]` (f.164v.L03.15) - read: `?`; checked: image, decode, transcription; Trace at fold after 15. No full digit sequence.
- `[?]` (f.164v.L04.14) - read: `?`; checked: image, decode, transcription; Very little ink after 150. Slot extent uncertain.
- `76?` (f.164v.L06.14) - read: `te`; checked: image, decode, transcription; Tight strokes after 156. Second digit unclear.
- `[?]` (f.164v.L08.13) - read: `?`; checked: image, decode, transcription; Upright at fold just beyond the separator.
- `[?]` (f.164v.L10.13) - read: `?`; checked: image, decode, transcription; Single upright after 107. End of superior is missing.
- `95?` (f.164v.L11.13) - read: `za`; checked: image, decode, transcription; After underlined 151. Last stroke cut. Output za is suspect in empeñó.
- `135?` (f.164v.L12.14) - read: `as`; checked: image, decode, transcription; 13 and partial terminal stroke. as fits Influencias.
- `[?]` (f.164v.L13.14) - read: `?`; checked: image, decode, transcription; Trace after 143. No secure number.
- `[?]` (f.164v.L14.13) - read: `?`; checked: image, decode, transcription; Faint partial stroke after 140 before the title.
- `73` (f.164v.L15.6) - read: `po`; checked: image, decode, transcription; Opus grouped 7328. Narrow gap. If joined, 28 loses its second dispatch.
- `28` (f.164v.L15.7) - read: `r`; checked: image, decode, transcription; Opus grouped 7328. Narrow gap. If joined, 28 loses its second dispatch.
- `9?` (f.164v.L15.15) - read: `de`; checked: image, decode, transcription; Loop and descender at fold. de fits rezelos de Milan.
- `[?]` (f.164v.L17.14) - read: `?`; checked: image, decode, transcription; Faint edge after 18. Check the marginal insertion on 165v.
- `157` (f.166r.L02.13) - read: `chi`; checked: image, decode, transcription; Original notes question 157 against 151. Hook resembles the adjacent 127 ending more than the upright of 151 on L04. chi fits muchisimo. Sole instance.
- `~53` (f.166r.L11.11) - read: `×`; checked: image, decode, transcription; Bar across two numerals before §. 53 or 43. Neither is active. Opus saw a struck 83.
- `~[?]` (f.171r.L01.3) - read: `×`; checked: image, decode, transcription; Dark hooked stroke after 560. Cancellation versus flourish unresolved.
- `[?]` (f.171v.L01.16) - read: `?`; checked: image, decode, transcription; A narrow upright after 5 at the fold.
- `12?` (f.171v.L04.14) - read: `o`; checked: image, decode, transcription; 12 tight at edge. o fits alpes o el Turco.
- `[?]` (f.171v.L05.15) - read: `?`; checked: image, decode, transcription; Thin trace after 81. Italia is a contextual expectation.
- `[?]` (f.171v.L06.15) - read: `?`; checked: image, decode, transcription; Only an upright after 68. Could finish historia.
- `81?` (f.171v.L07.14) - read: `de`; checked: image, decode, transcription; 8 and edge stroke. de fits de hechar.
- `80?` (f.171v.L08.13) - read: `ga`; checked: image, decode, transcription; 80 near fold. ga does not account for Vezino. Check for another group.
- `53` (f.171v.L10.11) - read: `?`; checked: image, decode, transcription; 53 visible after 95. No secure text beyond destreça.
- `[?]` (f.171v.L10.14) - read: `?`; checked: image, decode, transcription; Curve at fold after the separator. No clear insert counterpart.
- `[?]` (f.209v.L02.15) - read: `?`; checked: image, decode, transcription; Upright beyond 81. Cannot supply the rest of desto.
- `11?` (f.209v.L03.14) - read: `u`; checked: image, decode, transcription; Two uprights in shadow. u is a poor fit in persuadiendome.
- `2?` (f.209v.L07.13) - read: `?`; checked: image, decode, transcription; Only 2 visible near fold. 294 is suggested by franzeses alone.
- `[?]` (f.209v.L09.13) - read: `?`; checked: image, decode, transcription; Short trace after 120. Could begin the rest of hallar.
- `110?` (f.241v.L02.13) - read: `da`; checked: image, decode, transcription; Final loop disappears at fold. da fits ajustada.
- `[?]` (f.241v.L04.14) - read: `?`; checked: image, decode, transcription; Trace after 107. Compare friburg without supplying bu.
- `113?` (f.241v.L06.14) - read: `no`; checked: image, decode, transcription; Two uprights and a trace. no fits reconoce in part.
- `1200?` (f.241v.L07.4) - read: `?`; checked: image, decode, transcription; Two small loops after 12. Compound or copying error unresolved.
- `72?` (f.241v.L07.13) - read: `di`; checked: image, decode, transcription; Only part of the group beyond 140. di fits diuision.
- `65?` (f.241v.L08.13) - read: `ra`; checked: image, decode, transcription; 6 with partial second digit. ra fits separados.
- `[?]` (f.241v.L09.13) - read: `?`; checked: image, decode, transcription; Little ink after 436. The plural ending is not secure.
- `[?]` (f.241v.L12.14) - read: `?`; checked: image, decode, transcription; Clipped group after 131 in Cleues.
- `72?` (f.241v.L13.13) - read: `di`; checked: image, decode, transcription; Hook at the fold. di fits dias across the break.
- `58` (f.243r.L10.4) - read: `?`; checked: image, decode, transcription; 58 visible between 181 and 25. Alemania does not settle the split.
- `140?` (f.269r.L01.3) - read: `la`; checked: image, decode, transcription; Original 140, Opus 120. Looped 4 and 2 look similar.
- `402?` (f.269r.L01.4) - read: `noticia`; checked: image, decode, transcription; Original 402?, Opus 4021?. An extra stroke merges with the comma. The insert has one noticia.
- `73?` (f.269r.L03.5) - read: `po`; checked: image, decode, transcription; Original 73, Opus 13?. First digit unresolved.
- `476?` (f.269r.L03.9) - read: `?`; checked: image, decode, transcription; Original 476, Opus 436. Middle digit unresolved. No assignment for 476.
- `196?` (f.269v.L01.8) - read: `ajusta`; checked: image, decode, transcription; Original 196, Opus 126. The middle stroke slightly favors 196.
- `11?` (f.269v.L01.12) - read: `u`; checked: image, decode, transcription; Tight final strokes. Do not infer digits from the following n.
- `113?` (f.269v.L02.4) - read: `no`; checked: image, decode, transcription; Original 113, Opus 143. Middle stroke unresolved.
- `110?` (f.269v.L03.5) - read: `da`; checked: image, decode, transcription; Original 110, Opus 140. Crossed middle stroke favors 110.
- `156?` (f.269v.L03.8) - read: `es`; checked: image, decode, transcription; Original 156, Opus 155. Last digit unresolved.
- `131?` (f.269v.L03.9) - read: `le`; checked: image, decode, transcription; Original 131?, Opus 531?. Descending stroke may be 5. Compare tiempo. Retain 131 pending review.
- `81?` (f.269v.L03.10) - read: `de`; checked: image, decode, transcription; Original 81, Opus 8?. An upright follows 8. Keep 81.
- `113?` (f.269v.L05.3) - read: `no`; checked: image, decode, transcription; Original 113, Opus 143. Middle stroke unresolved.
- `104?` (f.269v.L06.11) - read: `fu`; checked: image, decode, transcription; Original 104, Opus 101. Last digit unresolved. Compare Veo.
- `56?` (f.269v.L08.3) - read: `c`; checked: image, decode, transcription; Original 56, Opus 36. First digit unresolved. Neither option gives te.
- `~[?]` (f.269v.L08.8) - read: `×`; checked: image, decode, transcription; Solid blot after 52. Count as cancellation. Underlying digits lost.
- `81?` (f.269v.L08.14) - read: `de`; checked: image, decode, transcription; Final upright at the right margin. de fits only locally.
- `52?` (f.269v.L09.1) - read: `s`; checked: image, decode, transcription; Original 52, Opus 42. Both readings give s.
- `94?` (f.269v.L09.13) - read: `gu`; checked: image, decode, transcription; Last stroke clipped. gu fits the start of segun.
- `13?` (f.269v.L10.3) - read: `f`; checked: image, decode, transcription; Original 13, Opus 73. Curved stroke could be 7. Keep 13 pending review.
- `48` (f.269v.L10.12) - read: `?`; checked: image, decode, transcription; 48 visible between 181 and 15. Compare 58 between 181 and 25 on 243r.
- `[?]` (f.269v.L10.14) - read: `?`; checked: image, decode, transcription; Upright clipped after 15. Cannot determine the extent.
- `140?` (f.269v.L11.7) - read: `la`; checked: image, decode, transcription; Original 140, Opus 180. Looped 4 resembles 8.
- `147?` (f.269v.L11.10) - read: `is`; checked: image, decode, transcription; Original 147?, Opus 142. Hooked ending. Also compare 143.
- `8?` (f.269v.L12.13) - read: `que`; checked: image, decode, transcription; 8 tight at edge. que conflicts with the passage about the king.
- `101?` (f.269v.L13.10) - read: `be`; checked: image, decode, transcription; Original 107, Opus 101. Revise to 101. The last upright has a cross stroke.
- `99?` (f.269v.L13.12) - read: `su`; checked: image, decode, transcription; Original 79, Opus 99. Revise to 99. Two closed loops.
- `5?` (f.269v.L13.13) - read: `que`; checked: image, decode, transcription; Right edge cuts the curve after 79. que uncertain.
- `170?` (f.269v.L14.1) - read: `pa`; checked: image, decode, transcription; Original 110, Opus 170. Revise to 170. Middle stroke curves like 7.
- `12?` (f.269v.L14.13) - read: `o`; checked: image, decode, transcription; 12 beside fold. o does not securely account for the clause.
- `51?` (f.269v.L15.2) - read: `?`; checked: image, decode, transcription; Original 51?, Opus 81. S-shaped initial favors 51.
- `141?` (f.269v.L15.3) - read: `?`; checked: image, decode, transcription; Ambiguous final stroke next to 170. Do not supply a value from paz.
- `9?` (f.269v.L16.13) - read: `de`; checked: image, decode, transcription; Loop at edge. de conflicts with sobre.
- `130?` (f.269v.L17.2) - read: `ya`; checked: image, decode, transcription; Original 130?, Opus 1130?. Possible extra leading stroke.
- `~8` (f.269v.L17.6) - read: `×`; checked: image, decode, transcription; Bar through 8 on both final lines. Both treated as cancelled. A distinct sign remains possible.
- `~8` (f.269v.L18.2) - read: `×`; checked: image, decode, transcription; Bar through 8 on both final lines. Both treated as cancelled. A distinct sign remains possible.

## Remaining gaps

- letter of 1677: 23 words at line ends in the binding - blocker: needs-physical-access
- letter of 1677: 60, 149, 191, 354, 451, 454 - blocker: open-codes; once each, in none of six other letters with a text of the time, except 60, which stays ambiguous
- letter of 1677: clerk's slips and 129 for *on* - blocker: no-key-material
- the six dispatches - blocker: workable; run key v2 on them again and settle the provisional values

Details for the six dispatches:

- the five 1678 texts, 26 unassigned slots - blocker: open-codes; twenty are
  unreadable. The other six are [listed separately](unresolved.tsv), including
  three fragments (`2?`, `14?`, `1200?`). Compare `48` at 161v L14.1 and 269v L10.12.
- February 1679, 21 revised gaps - blocker: open-codes; of these, one repeats `48`, one is unreadable
  and 19 have first-choice digits outside the 1678 inventory. These include
  three instances each of `20` and `30`. See the February rows in the slot index.
- clipped edges and cancellation marks - blocker: illegible; to be looked at in a
  better witness where available. The number of lost groups is uncertain.
- the 55 provisional proposals and the nine count exclusions - blocker: workable; check the proposals, including the four possible
  nulls, against their insert contexts, and resolve the exclusions.
  Seek a second witness for 157, the doubled noticia and the two barred 8s.

## Escalation

- [x] siblings: Compared six dispatches in MSS/7942. Other correspondence may add examples.
- [x] clear-pages: Located all six office inserts. See the folio table above.
- [x] known-keys: the letter of 1677 was matched with this key. Against the linked Carpio and Balbases reconstructions, the 176 nonempty numeric readings match 0 of 36 and 2 of 47 shared digit strings respectively. Other candidate tables remain unchecked.
- [n/a] print: no edition of the letter of 1677 was found by the contributor; editions for the dates of the dispatches were not checked. The earlier Genoa study gives context.
- [x] key-rebuild: Built the partial numeric table from the five 1678 pairs. Preserve unresolved values.
- [x] retry: Compared the two model readings and replayed both scripts. Remaining doubts are indexed above.

## Prior work and credit

Brice Dudout found the Villahermosa correspondence, in which the letter of 1677 stands (lead 2253, issue #254). Carlos Ortega (coforfe) found the letter itself, copied it, added the values of key_v2.tsv and read it (issue #5923, CC BY 4.0, https://github.com/coforfe/carta-juan-jose-austria-1677). The contributor found no earlier reading of it.

CypherSolver's [earlier search of the Villagarcía volumes][sweep] and work on
[Carpio][carpio] and [Balbases][balbases] provide context for this reconstruction.
Juan Carlos Rodríguez Pérez discusses inserted decipherments in Villagarcía’s earlier
Genoa correspondence in [his study of the Italian embassies][study], pp. 544–545.
The present contribution proposes specific readings for MSS/7942. Historical priority is open.

fauxnatty used Google Gemini for the original numeric reconstruction and OpenAI
Codex and Python for review and replay. Images from the Biblioteca Nacional de
España ([CC BY 4.0][cc]). The files contain transcriptions, tables, notes and code.

[bne]: https://datos.bne.es/edicion/a5095911.html
[card]: https://bnedigital.bne.es/bd/card?id=3c89c154-734d-4ec8-829f-93bfe37858cf
[cc]: https://creativecommons.org/licenses/by/4.0/
[sweep]: https://github.com/dbourdeau/cyphersolver/blob/b4168df879d21052c49a268f63ad77b06cf1598d/research/chrome_pass_2026-11/make_candidates.py#L128-L134
[carpio]: https://cyphersolver.com/carpio1677.html
[balbases]: https://cyphersolver.com/balbases1677.html
[study]: https://www.academia.edu/97519339/Las_embajadas_italianas_del_Marques_de_Villagarc%C3%ADa_correspondencia_y_noticias_durante_el_periodo_Genov%C3%A9s_1672_1677_
