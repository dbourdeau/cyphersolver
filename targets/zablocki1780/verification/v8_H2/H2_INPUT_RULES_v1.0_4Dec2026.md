# H2 input rules for the key v8 held-out test (Nos 239, 243, 246, 113, 125, 196), v1.0 4Dec2026

Written by an AI agent on 4 Dec 2026 (Brisbane), BEFORE any H2 decode, measure.py run or scorer A run, and before the
H2 inputs were converted. No person has checked it. It is frozen in MANIFEST_v8_H2.sha256 and in the stamp of this
folder (stamps/). It adds nothing to PROTOCOL_v7_prereg.md (MANIFEST_v7_prereg.sha256 d5513523...). It applies the H1
rules (h1/measure/H1_INPUT_RULES_v1.0_4Dec2026.md, md5 9736c3128414a972877890324821ea7d, frozen in MANIFEST_v7_H1.sha256
7c4fc672...) unchanged to the H2 copies. Rules H2-1 to H2-5 are H1-1 to H1-5 with the H2 facts filled in. No H1 rule is
changed. H2-6 records one conversion fact that H1 did not meet; it is handled by the H1 rule (converter as written).

Inputs: the blind copies in h2/returns (returns manifest SHA-256 faded2424a525af40d4e683c3ad1dc1babdd6ef15fa395fe5775ca1160d8ccf4,
RFC 3161 2026-12-04T01:15:19Z), copied unchanged to src/ (md5 equal to the FREEZE_CIPHER/CLEAR files; all 24 manifest
lines re-checked OK). Key: freeze_v8/key_v8.tsv (sha256 f90fb1b2c1577a71cc610aa2164e5175afbe45acda89417d21a38df68f57cf82,
md5 faef795c...) and key_v8_SP.tsv (md5 d7ce1315...; re-exported from key_v8.tsv by export_key.py v1.0 and byte-identical,
1,415 S/P codes); key freeze manifest SHA-256 da1f35c4f172ff7d8e870f059218a0c336580bef88fb0e22c673df7e1683d53b
(RFC 3161 2026-12-04T00:57:42Z). Protocol files: PROTOCOL_v8_H2_No<N>.json copied unchanged from
freeze_protocol/verification (frozen 3 Dec 2026 22:16Z with the pre-registration).

Scripts, all unchanged copies: to_holdout.py v1.0 (md5 6e08954287ccba71a27a7ef3114c9826), export_key.py v1.0
(103fe87b...), cut_clear.py v1.0 (a2edcbea2d4b63624d51d1376c067c11, from freeze_v7/scripts, as H1), scorer_A.py
(f6159b86220f9c0ecd87148df6452108), zcommon.py (25d9573304d72c2ea995f12d47f30295). convert_h2.sh is convert_h1.sh with
the set name H2 and the six H2 numbers.

## H2-1 Clear copy: the numbered despatch only (= H1-1)

Every clear copy goes through cut_clear.py v1.0, the rule applied to all v7 and v8 training clear copies: a '# PART' line
marked '(not transcribed)' changes nothing; any other '# PART' line after a kept text line starts a second item and every
labelled line from there on is cut. Applied to all six files, no exception, before to_holdout.py.

- No 243: the clear copy has a second, unnumbered letter of the same date in another hand (z373 s534, R01-R22 and the
  3-line postscript R23-R25), opened by '# PART: second letter, same date, another hand, no number'. cut_clear.py cuts
  it: expected kept 66 lines (s531 16, s532 34, s533 16), cut 25. This letter is not the decipherment of the despatch.
- No 196: the clear transcriber did not transcribe the other items on s304-s308 (other dates); there is no PART line and
  nothing is cut. Expected kept 37 lines (s302 20, s303L 17).
- Nos 239, 246, 113, 125: no PART line; nothing cut.

## H2-2 Ends and clear passages of the copies (= H1-2: no further cut)

Known facts: all six cipher copies and all six clear copies end within the images given (transcribers' End notes; the
clear copies end with the signature). The cipher copies of four despatches carry clear French text:

- No 243: the cipher block ends at s305L12 ('... 10640 2000 557.'); clear French follows on s305L and the whole of s305R.
  The cipher transcriber summarised it in '#' lines and did not transcribe it as lines.
- No 113: a 6-line clear French paragraph precedes the cipher on s107R, given in a '#' line only (cipher lines are
  numbered from the first cipher line).
- No 239: s299R11-R13 clear passage in braces. No 246: s312L10-L15 whole clear lines and braced clear inserts on
  s312L16, L17, L19.

Rule, as H1-2: no further cut on either side, and no cut point is looked for in the other copy.

- The reference for measure.py and the clear stream for scorer A are the whole numbered-despatch clear copy (after H2-1),
  including the parts of the despatch that the cipher copy carries in clear (No 243 s305L/R text, the No 113 opening
  paragraph, the No 239 and No 246 passages). This is what H1 did: the H1 No 240 and No 241 clear copies hold the passages
  that their cipher copies carry in clear (No 240 s301R17-s302L11, No 241 s303L10-s303R04), and the frozen H1 references
  keep them.
- Reason (as H1-2): finding where those passages sit in the clear copy means matching content between the two copies,
  which H1-2 ruled out as not mechanical. Leaving them in cannot add a hit to scorer A's R (they have no cipher groups)
  and lowers the char score (extra reference letters with nothing decoded against them). Nos 243, 113, 246 and 239 are
  flagged in the report as despatches whose char figure carries this loss (largest for No 243 and No 113). No
  compensating line enters the binding figures.
- Braced clear inserts in cipher lines become breaks ('|' in the holdout, dropped in the scorer A cipher file), as H1-5.

## H2-3 A12 glimpsed lines (= H1-3, protocol section 4)

Continuation pages = every clear scan of the numbered despatch (after H2-1) after the heading scan, that holds text lines.
Scorer A specs, '[s<scan>]:2' (first two written lines):

| No  | heading scan | --glimpse specs                                  |
|-----|--------------|--------------------------------------------------|
| 239 | z373 s521    | '[s522]:2'                                       |
| 243 | z373 s531    | '[s532]:2' '[s533]:2'                            |
| 246 | z373 s541    | '[s542]:2' '[s543]:2' '[s544]:2' '[s545]:2'       |
| 113 | z372 s619    | none (s620 is blank; the despatch is on s619)    |
| 125 | z372 s734    | '[s735]:2'                                       |
| 196 | z373 s302    | '[s303]:2'                                       |

No 243 s534 is cut by H2-1 and gets no spec. Limits, reported and not compensated (as H1): to_holdout.py writes one page
marker per scan and scorer A removes the first n written lines after a marker, so on the double-page scans s532, s542,
s543 and s544 only the left page's first two lines are removed; the right page's top lines stay in the stream. Exposure
log (h2/H2_PACK_NOTES.md): item 5 (s735 first text line; fragments of one line on s303, s542-s544; one line on s545) lies
on pages covered above, subject to that limit. Item 6 (layout_clear_250px.jpg: the first pages of the six clear copies at
250 px, some words legible) is on the heading scans, which A12 as written does not cover; not compensated, reported (as
H1 No 178 item 4). Cipher-side exposures (items 1-3, 7, 8) do not touch the clear stream and are noted only.

## H2-4 Key files (= H1-4)

measure.py uses key_v8_SP.tsv, as each PROTOCOL_v8_H2_No<N>.json names. Scorer A uses key_v8.tsv (status column for A2,
A7, A14). The headline R counts S and P values only, by A2.

## H2-5 Other fixed handling (= H1-5)

- Conversion only by to_holdout.py v1.0 as written: catchword lines dropped, inner doubt marks moved to the end, '{clear}'
  inserts become breaks.
- Interlinear lines kept where the transcriber placed them. No 125: 's124R12i 35?' is a line of its own between s124R12
  and s124R13; the transcriber notes it belongs at the end of s124R13 (replacing a struck group). It is NOT moved: H1
  kept s301R03i (No 240) and s302R08i (No 241) where placed although their notes also placed them elsewhere. The group
  is doubtful ('35?'), so by A13 it is no value either way.
- Split groups, No 239 (s299R05 '24281230' -> 2428 1230; s299R09 '23342830' -> 2334 2830; s299R13 '30143338' -> 3014
  3338; s299R14 '20521435' -> 2052 1435) and the joined-by-a-stroke pair s299R03 242 1207: the splits are the
  transcriber's, made on the image before the freeze; they stand as frozen. Nothing is re-read or re-split (A13).
  Single-digit and two-digit groups (e.g. No 243 '6', '5', '2'; No 239 '65') stand as written.
- A13: a group ending in '?' is no value. Nothing is re-read.
- A10: no wavy-underlined group ('~') occurs in the six H2 cipher copies, so the with/without lines are identical.
- Struck groups left out by the transcriber (No 125 s124R13 struck '47') stay out.
- A8 marks counted only; A9/A11 second line only; scorer A defaults (5,000 A14 shuffles per seed, 100 A7 shuffles).
- One measure.py run and one scorer A run per despatch, after the manifest hash is posted on #1023.

## H2-6 A '#' inside a clear text line (new fact; H1 rule applied: converter as written)

No 246 clear line z373_s544R09 reads 'peuvent être acquittées avec la somme (de 200. #; mais que je ne', where '#' stands
for the scribe's currency sign (transcriber's note). to_holdout.py v1.0 strips inline comments at ' #', so the line is cut
after '200.' and '; mais que je ne' (4 words) is lost from clear_No246.txt and reference_H2_No246.txt. to_holdout.py does
not log this. Rule: the converter is used as written (H1-5; its md5 is fixed in the pre-registration) and the frozen copy
is not edited. The loss can only lower No 246's figures; it is reported, not compensated. No other ' #' occurs in a text
line of the twelve H2 copies (checked by grep before conversion).

## Not settled here

h2/H2_PACK_NOTES.md records that the H2 fetches (2026-12-04T01:00:35Z to 01:02:23Z) may predate the posting of the key v8
hash on #1023; the key was frozen and stamped at 00:57:42Z, before the first fetch. That order question belongs to the
H2 record and the report, not to these input rules.
