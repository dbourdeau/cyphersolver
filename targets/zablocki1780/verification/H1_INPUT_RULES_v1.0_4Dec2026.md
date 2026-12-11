# H1 input rules for the key v7 held-out test (Nos 240, 241, 312, 123, 178, 183), v1.0 4Dec2026

Written by an AI agent on 4 Dec 2026 (Brisbane), 2026-12-03 ~23:40Z, BEFORE any H1 decode, measure.py run or scorer A
run, and before the H1 inputs were converted. No person has checked it. It is frozen in MANIFEST_v7_H1.sha256 and in the
stamp of this folder (stamps/). It adds nothing to PROTOCOL_v7_prereg.md (MANIFEST_v7_prereg.sha256 d5513523...);
it writes down how the known facts of the H1 copies are handled, using rules already written where one exists (H1-1,
H1-3, H1-5), and states the rule used where the protocol and scorer A are silent (H1-2, H1-4).

Inputs: the blind copies in h1/returns (returns manifest SHA-256 c3fa3ffbb489c5708e293a79d3fb0e1a12883fc2cc3559d5bfa2e6637cbbd8a7,
RFC 3161 2026-12-03T23:29:23Z). Key: freeze_v7/key_v7.tsv and key_v7_SP.tsv (key freeze manifest SHA-256 716920de...).

## H1-1 Clear copy: the numbered despatch only (existing rule)

Every clear copy goes through cut_clear.py v1.0 (frozen with key v7: freeze_v7/scripts/cut_clear.py, md5
a2edcbea2d4b63624d51d1376c067c11), the rule applied to all 24 v7 training clear copies (freeze_v7/align/CUT_LOG.tsv):
a '# PART' line marked '(not transcribed)' changes nothing; any other '# PART' line after a kept text line starts a
second item and every labelled line from there on is cut. Applied to all six files, no exception, before to_holdout.py.
Expected: No 183 loses the second letter ('# PART: Sire.', z373 s242R and s243L); No 123 keeps all its lines (its first
PART line opens the despatch, the gazette PART is '(not transcribed)'); the other four have no PART line.

## H1-2 Ends of the copies (protocol and scorer A silent; rule fixed here)

Known: the cipher copies of No 241 and No 123 stop at the end of the images given (the despatch runs on to z14 s304 /
s124, closed H2 scans); the clear copy of No 312 stops at the catchword 'est' at the foot of the back of the loose sheet
(z21 s40L). The transcribers already stopped at the end of the images given (BRIEF_CIPHER.md, BRIEF_CLEAR.md). Rule:

- No further cut on either side. No cut point is looked for in the other copy.
- Scorer A (binding R, A15 strict): every transcribed cipher group stays in the denominator, including the No 312 groups
  whose clear text lies past the end of the sheet. The A9+A11 second line is computed by scorer A as written, unchanged.
- measure.py (char): the reference is the whole numbered-despatch clear copy (after H1-1), including, for Nos 241 and
  123, the clear text past the point where the cipher copy stops.
- Reason: a cut point could only be found by decoding with the key or by matching content against the cipher, which is
  neither mechanical nor independent of the key. Leaving both ends uncut can only lower R and the char score, never raise
  them. Nos 241, 123 (cipher short) and 312 (clear short) are flagged in the report as despatches whose figures carry
  this loss. No compensating line enters the binding figures.

## H1-3 A12 glimpsed lines (existing rule, protocol section 4)

The protocol applies A12 to each H1 despatch's clear continuation pages. Continuation pages = every clear scan of the
numbered despatch (after H1-1) after the heading scan. Scorer A specs, '[s<scan>]:2' (first two written lines):

| No  | heading scan | --glimpse specs                |
|-----|--------------|--------------------------------|
| 240 | z373 s523    | '[s524]:2' '[s525]:2'          |
| 241 | z373 s526    | '[s527]:2' '[s528]:2'          |
| 312 | z21 s39      | '[s40]:2'                      |
| 123 | z372 s718    | '[s719]:2'                     |
| 178 | z373 s227    | '[s228]:2' '[s229]:2'          |
| 183 | z373 s239    | '[s240]:2' '[s241]:2'          |

Limits, reported and not compensated: to_holdout.py v1.0 writes one page marker per scan, and scorer A removes the
first n written lines after a marker, so on a double-page scan (s524, s527, s719, s228, s240) only the left page's first
two lines are removed; the right page's top lines stay in the stream (this includes the s719R top line of No 123 that
the packer saw, exposure log item 3). The heading-page exposure of No 178 (z373 s227 strip, part of one clear line, item
4) is not on a continuation page, so A12 as written does not remove it. Cipher-side exposures (items 1, 2, 5, 6) do not
touch the clear stream and are noted only.

## H1-4 Key files (protocol names the export; scorer A needs the status column)

measure.py uses key_v7_SP.tsv, as each PROTOCOL_v7_H1_No<N>.json names. Scorer A uses key_v7.tsv: it needs the
status column for A2 (headline S+P only; S+P+T line apart) and for the A7/A14 shuffles within each status class.
key_v7_SP.tsv carries no status column. The headline R counts S and P values only, by A2.

## H1-5 Other fixed handling (existing rules, recorded so nothing is chosen later)

- Conversion only by to_holdout.py v1.0 (md5 6e08954287ccba71a27a7ef3114c9826), as written: catchword lines dropped,
  interlinear lines (s301R03i in No 240, s302R08i in No 241) kept where the transcriber placed them, inner doubt marks
  moved to the end, '{clear}' inserts become breaks.
- A13: a group ending in '?' is no value. Nothing is re-read.
- A10: wavy-underlined groups (marked '~' by the transcriber, '≈' after conversion; at least s123L20 in No 123) are
  scored with and without by scorer A's own variant lines.
- A8 marks counted only; A9/A11 second line only; scorer A defaults (5,000 A14 shuffles per seed, 100 A7 shuffles).
- One measure.py run and one scorer A run per despatch, after the manifest hash is posted on #1023.
