# gerlach1252, pp.188-207: the cipher pages after p.180 (Brice Dudout, 2 Dec 2026)

**Read in part: pp.194 and 204 only. The single pre-registered key test on a held-out batch FAILED (S = 0.755 < 0.85).**
More pages may follow in a later pull request if the reading improves.

## Scope and prior work

- Wellcome Collection MS.309 (b19695561), Johann Gerlach, *Occulta scripta chymica*. The Wellcome description says pp.188-209
  are "mainly in cipher". Images: Wellcome IIIF, **Public Domain Mark**, credit "Wellcome Collection"; fetched with plain
  `curl` at 2000 px (`FETCH_LOG.txt`). The images are not committed here.
- Not covered by any file or open pull request (checked 2 Dec 2026): `main` has pp.7-19 and 124-160; PR #1047 (Malcolm
  McBratney) has pp.20-123 and 161-178, and its batch P records pp.179-180 as clear text and stops there; our PR #1143 is
  pp.8-13 only. Catalogue entry 1252 says "179-207 partly", not worked.
- On the images the cipher pages are **pp.188, 189 (both mixed with Latin recipes in clear), 190, 194, 196 (lower half),
  197-207** (p.207: 12 cipher lines, then clear). pp.181-187 and 191-193 are clear Latin; p.195 is a psalm in clear.
- pp.259-261 are **not new**: p.259 is show-through of p.260; pp.260-261 are Kohn's key and note. With key_v2 the note
  decodes as "in my end is my beginning / Julius Kohn London November 1889", which is the Wellcome catalogue's text.

## Method

1. **Blind transcription** in three batches by three separate Claude Opus 5.5 sessions with no key: Q1 = pp.188-196
   (scans 0193-0195, 0199, 0201), Q2 = pp.197-201 (0202-0206), Q3 = pp.202-207 (0207-0212). Each worked from the label
   sheet only (`blind/Q*/SHEET.md`, names of shapes, no letter values) and was told not to decipher (`blind/Q*/PROMPT.txt`).
   Packets hashed before transcription (`blind/FREEZE_packets.sha256`); each `BLIND.tsv` hashed when written
   (`blind/FREEZE_blind_*.sha256`). 403 lines; 8,282 signs in the key, 195 doubt-marked, 36 `#` (sign not on the sheet).
   `transcription_p188-207.tsv` is Q1 + Q2 + Q3 concatenated under one header; the frozen files are `mesure/BLIND-Q*.tsv`.
2. **One decode** with `../../key_v2.tsv` unchanged (sha256 `b4706238…8555`, the file on `main`):
   `decryption_p188-207.txt` (`tools/show.py` over `tools/gtools.py`, one line per transcription line, `?` kept on
   doubt-marked signs). `tools/upstream_decode_once.py` is an unchanged copy of `../../blind/p138-150/decode_once.py`,
   hashed in the freeze for its label mapping.
3. **Pre-registration** (`mesure/PREREG-G1252-Q3.md`, in French, kept byte for byte; sha256 `98dfcae5…cba`) stamped RFC 3161
   by freetsa.org at **2026-12-02 11:44:52 UTC** (`.tsq`, `.tsr`), before Q3 was decoded. Training and calibration on Q1 and Q2
   only (`mesure/calib2.log`).
4. **One measure** on Q3 (`tools/measure.py`, which refuses a second run): S = 1 − Σ edit distances / Σ letters, each decoded
   word against the nearest word of a frozen lexicon (Levenshtein ≤ 2, else counted wholly wrong). Lexicon = the published
   Gerlach readings and decryptions on `main` (pp.7-19, 124-160) and the readings of PR #1047 as of 2 Dec 2026, plus
   `lang/lexicons/la.json.gz` (frequency ≥ 2). The source files are not copied here: all but one are files of `main`, with
   the hashes in `mesure/FREEZE.sha256`; `lexique/src/pr1047_reading_p20-178_de.md` is the readings of #1047's batches
   joined (sha256 `3230c3ba…`). Controls: 200 keys with the letter column permuted (seed 20261202).
   Pass rule fixed before: S ≥ 0.85 **and** S ≥ best control + 0.30.

## Result of record: FAIL

| | value |
|---|---|
| S on Q3 (pp.202-207) | **0.755** |
| best of 200 controls / mean | 0.384 / 0.233 |
| margin over the best control | +0.371 (holds) |
| rule | S ≥ 0.85 and margin ≥ 0.30 |
| verdict | **FAIL** |

Calibration (training batches, not a test): Q1 0.893, Q2 0.901. Per page in Q3 (reported, not decisive): 0.87, 0.84, 0.73,
0.67, 0.67, 0.72.

**Cause, seen only after the measure:** pp.203-207 are in **Italian**, and the lexicon had no Italian. The calibration had
already shown Latin on pp.199-201, and the Latin lexicon was added before the pre-registration; Italian was not foreseen.
Post hoc, **not decisive** and not a second test (`mesure/POSTHOC-non-decisif.txt`, `tools/posthoc_it.py`): with
`lang/lexicons/it.json.gz` added, S = 0.862 (controls max 0.436). Q3 is spent. This FAIL does not refute Kohn's key, which
is the key of record for the whole volume; it says our blind transcription and the frozen lexicon did not pass on
pp.202-207. Q3 also has a reader slip of its own: SIG+SEVEN ("de") written where the hand has a g (ARW shape, confirmed by the sign plate below).

## Reading (pp.194 and 204)

One German and one Italian page, each a full page (together over 300 characters). `reading_p194.md`, `reading_p204.md`,
with `translation_p194.md`, `translation_p204.md` and the unchanged decode lines `decryption_p194.txt`, `decryption_p204.txt`.

| page | language | words | characters | sure | probable | restored | unresolved | read by sense | sure only |
|---|---|---|---|---|---|---|---|---|---|
| 194 | German | 125 | 585 | 100 | 13 | 11 | 1 | 0.992 | 0.800 |
| 204 | Italian | 137 | 604 | 122 | 7 | 6 | 2 | 0.985 | 0.891 |
| **both** | | **262** | **1,189** | **222** | **20** | **17** | **3** | **0.989** | **0.847** |

Counts after the sign plate (next section). Before it: 91 and 116 sure, 207/262 = 0.790.

The restored letters were mostly two reader slips of the blind pass (ARW written for SIG+SEVEN "de"; in Q3 SIG+SEVEN
written for the ARW-shaped g), and m/n, d/k confusions; the plate below confirmed both slips on the image. Holes: p.194 "daselbe [?ir]" (*Jahr*?);
p.204 [?amarsato] (*amassato*?) and [?derofo] (L07-08). By the README rule (sure words only) both pages are **read in part**.

**What the pages say.** p.194: "Für die Schwindsucht", an oil from the ashes of white vine shoots, a spoonful in wine
morning and evening for six weeks; then how to make a tree bear fruit the same year (a branch torn off before sunrise at the
new moon of March, buried a span deep). p.204: the lapis philosophorum continued from p.203, forty days in the lamp furnace,
*nigrum, album, rubeum*, a hard breakable matter that multiplies "a di per di", projection one on twelve on fine cupel
silver into gold of 24 carats.

**Languages of the decode (not read):** German pp.188-198 (spiritus vini through five phials, sal tartari, sal armoniac,
a calx of Luna), Latin pp.199-203 (*lapis philosophorum*, *oleum philosophorum*, projection, multiplicatio), Italian
pp.203-207 (another lapis, multiplicatio, proiectio, *oleum vitrioli*). The other pages stay "decoded, not read".

## Other finds (not checked further)

1. p.188 lines 12-17: a block of alchemical and zodiacal symbols mixed with cipher signs that decode as the alphabet in
   order ("abc deffghik lmn … rsst uw … yz"): possibly the scribe's own sign table.
2. "B: A: M D:" in clear capitals closes sections in all three languages, and also the clear psalm of p.195 and the clear
   pages after p.207: a closing formula or monogram, not part of the cipher; not identified.
3. pp.260-261 use the "sheet only" signs GT (e), II and UPA (y), which confirms those values of key_v2.

## Deviations and limits

- The key is not new: it is Kohn's (1889), already applied by Malcolm McBratney (#439, #930, #1047). The test was of our
  blind transcription and of the key on these later pages (other languages), and it failed.
- The frozen files stay byte for byte, so the pre-registration is in French and the prompts and two scripts keep local paths.
- The blind readers did not zoom on every figure-4 sign (their reports say so). No sign was compared with the image after
  the decode; the reading of the two pages is a model's; the same agent's check of it is in the profile's note, not recorded as a reading_review (a reviewer other than the author records the review). A person's check of three sentences of each page against the images is still owed.
- The sign plate (next section) was answered by the contributor himself, not by an outside reader.

## Sign plate gerlach-p188-0312 (`plate-0312/`)

A blind sign plate, rule written and hashed before any vignette (`plate-0312/REGLE-SELECTION.md`, in French, kept byte for byte;
`REGLE-SELECTION.sha256`; v2 = four boxes widened or moved before any answer, `REGLE-SELECTION-v2.sha256`, `spec-v2.json`). One sign per
question, shown in its line and alone, with three-example shape options of the same hand (values confirmed by sure words, no letter value,
no plaintext on the page), text options (none / other shape, cannot tell, illegible, not a sign) and 4 hidden controls. Answered by Brice
Dudout on 2 Dec 2026 (`reponses-gerlach-p188-0312.json`); `key-gerlach-p188-0312.json` maps answers to shapes (pixel boxes and file names
only); scored by the rule fixed in advance (`DEPOUILLEMENT.md`).

- Controls 4/4. 26 questions: 22 targets (11 on p.194, 6 on p.204, 5 on p.197, a page not yet read) + 4 controls.
- 18 targets confirm the reading: on p.194 *oder, dem, aneinander, der* (L19)*, balde, erden* (SIG+SEVEN "de"), *Nemet, noch* (H = n),
  *warme* (HASH = m); on p.204 *Giorni, oglio, flegma, argento* (ARW = g), *quaranta* (L09, QQ), *untzia* (H). 15 words move from restored
  or probable to sure: p.194 91 → 100 (0.800), p.204 116 → 122 (0.891), both 207 → 222/262 = 0.847. Read by sense is unchanged (0.989).
- Both reader slips are confirmed (the blind reader's shape came back on 0 of 9 "de" targets and 0 of 4 "g" targets). The same slips at
  places not on the plate (p.194 L20 [de]r; p.204 ni[g]rum, fran[g]ibile, [g]aratti, vi[g]inti) stay restored.
- **The k sign ("anchor").** The 4 targets for k (*[k]olben* p.194 L07 and L10; *kolben*, *erkalten* p.197) were all answered "none /
  other shape", each with a note that the sign resembles g (ARW) but is different, an anchor shape. So in this hand the k of these
  words is neither the heart sign offered as the example of k nor g: it seems to be a shape of its own, close to ARW. *[k]olben* stays
  restored. Not checked further; a later plate would need true examples of that anchor shape.
- One measure only: no second plate on these targets. The key is not in question; the pre-registered test above stays FAIL.

Credit: Brice Dudout, with Claude Opus 5.5 (Anthropic). Key: Julius Kohn (1889). Images: Wellcome Collection (Public Domain Mark).
