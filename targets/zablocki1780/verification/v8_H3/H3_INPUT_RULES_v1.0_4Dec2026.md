AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person.

# H3 input rules for the key v8 held-out test (Nos 311, 316, 317, 318, 324, 325, 328, 334, 337, 338, 339, 340, 344), v1.0 4Dec2026

Written by the PC session (McBLawAlliedPC) on 4 December 2026, about 12:10Z, BEFORE the H3 inputs were converted and
before any measure.py or scorer A run. Nobody has decoded any H3 copy. It is frozen in MANIFEST_v8_H3.sha256 and in
the stamp of this folder. It adds nothing to PREREG_H3_v8_v1.0_4Dec2026.md (sha256 b6ee3e54..., #1023
issuecomment-7401931329). It fills in the H3 facts for rules H2-1 to H2-6 (H2_INPUT_RULES_v1.0_4Dec2026.md, md5
e3d76c4ec3403e67faee5129656e834a, unchanged) and H3-7 to H3-12 (prereg section 5). No rule is changed.

Inputs: the 26 blind copies in PC3\h3_returns (FREEZE_RETURNS_H3.txt sha256
0b98798cdc8c17b2c9fa9859da9d93531f94831f335de8587e41ee624411e70c; returns stamp manifest
7fd5ac8fa1eace8fb756e8137d7a97ce141b2e59b025e24d1582973116039f88), copied unchanged to src/. Key: key_v8.tsv
(sha256 f90fb1b2c1577a71cc610aa2164e5175afbe45acda89417d21a38df68f57cf82) and key_v8_SP.tsv (md5
d7ce131537d6f17a73b8c4a0e9a7a67f; re-exported today from key_v8.tsv by export_key.py v1.0 and byte-identical), both
copied from targets/zablocki1780/verification/v8_H2/. Protocol files: the 13 PROTOCOL_v8_H3_No<N>.json from the prereg
zip (verification/), unchanged.

Scripts, unchanged copies from v8_H2/scripts (md5 as the prereg): to_holdout.py v1.0 6e08954287ccba71a27a7ef3114c9826;
cut_clear.py v1.0 a2edcbea2d4b63624d51d1376c067c11; export_key.py v1.0 103fe87b08e55ac33dd585a7fdb521ff; scorer_A.py
f6159b86220f9c0ecd87148df6452108; zcommon.py 25d9573304d72c2ea995f12d47f30295. convert_h3.sh is convert_h2.sh with the
set name H3 and the 13 H3 numbers, plus step W1 below.

Note: the PC handover file gave key_v8_SP.tsv's md5 as 103fe87b... in error; that is export_key.py's md5. The H2 rules
and the file both give d7ce1315.... The prereg does not state this md5.

## H2-1 Clear copy: the numbered despatch only

Every clear copy goes through cut_clear.py v1.0 before to_holdout.py, no exception.

- No 328: the copyist added a note line at the end, '# PARTS: none. No second letter, ...' (line 58, after the last text
  line). It starts with '# PART', so cut_clear.py will treat it as a part line, but no labelled line follows it, so
  nothing is cut. Expected kept 34 lines.
- The other 12: no '# PART' line; nothing cut.
- Expected kept lines: 311 32, 316 51, 317 49, 318 51, 324 96, 325 37, 328 34, 334 38, 337 48, 338 27, 339 61, 340 43,
  344 39.

## H2-2 and H3-10 Clear passages of the cipher copies (no further cut)

The cipher originals carry clear French in five despatches. The cipher copyists recorded these in '#' lines only:

- No 316: a 4-line clear paragraph and the signature after the cipher.
- No 317: clear text on s68R.
- No 318: 24 clear lines on s74R and s75L.
- No 324: two clear paragraphs on s99.
- No 325: 5 clear lines on s105R.

Braced clear inserts in cipher data lines become breaks (H2-5):

- No 334 s134L12 '{P.S.}'.
- No 338 s153R13-R15: whole clear lines given as braced tokens.
- No 340 s161L04-L09: whole clear lines given as braced tokens.

The catchword line s68LCW '{La}' (No 317) is dropped by the converter as a catchword.

As H2-2: the reference and clear stream are the whole numbered-despatch clear copy, and no cut point is looked for in
the other copy. These passages cannot add a hit to scorer A's R and lower the char score. Nos 316, 317, 318, 324, 325,
338 and 340 are flagged as despatches whose char figure carries this loss. Nothing is
compensated.

## H3-9 Partial clear copies

The clear copies of Nos 318, 325 and 334 may be partial: f62, f88v and f116v end on a catchword with no further leaf in
the series. The reference is the whole clear copy as written. No matching against the cipher copy. No despatch is a
plainly different letter, so none is a FAIL.

## H2-3, H3-8 and H3-12 A12 glimpsed lines

Continuation pages are every clear scan after the heading scan that holds text lines of the despatch, including the
headless continuation leaves given by P3 (H3-8). Scorer A specs:

| No  | heading scan | --glimpse specs                      |
|-----|--------------|--------------------------------------|
| 311 | z21 s36      | '[s37]:2'                            |
| 316 | z21 s62      | '[s63]:2' '[s65]:2'                  |
| 317 | z21 s66      | '[s67]:2' '[s69]:2'                  |
| 318 | z21 s70      | '[s71]:2' '[s75]:2'                  |
| 324 | z21 s100     | '[s101]:2' '[s102]:2'                |
| 325 | z21 s103     | '[s104]:2'                           |
| 328 | z21 s114     | '[s115]:2'                           |
| 334 | z21 s132     | '[s133]:2'                           |
| 337 | z21 s148     | '[s149]:2' '[s151]:2'                |
| 338 | z21 s152     | '[s153]:2'                           |
| 339 | z21 s155     | '[s156]:2' '[s158]:2' '[s159]:2'     |
| 340 | z21 s159     | '[s160]:2' '[s162]:2'                |
| 344 | z21 s174     | '[s175]:2'                           |

Limits, reported and not compensated (as H2-3):

- No 324 s101 and s102 are double pages (s101L and s101R; s102L and s102R). to_holdout.py writes one marker per scan,
  so only the left page's first two lines are removed; the right page's top lines stay in the stream.
- s159 holds the end of No 339 (s159L) and the start of No 340 (s159R). No 339 gets '[s159]:2'; for No 340 s159 is
  the heading scan and gets no spec.
- Exposure (H3_HEADER_NOTES.md): items 5-7 (s65R, s69R, s75R) lie on continuation pages covered above. Items 8-10 (No
  324 s100R three lines; No 325 two lines of the f88 sheet seen on the s101R strip; No 340 s159R first text line) are on
  heading pages and are reported, not compensated. Cipher items 1-3 do not touch the clear stream. PACK_NOTES_H3.md
  section 6 adds the 600 px layouts and contact sheets, where clear words were legible in passing; reported, not
  compensated.

## H2-4 Key files

measure.py uses key_v8_SP.tsv, as each PROTOCOL_v8_H3_No<N>.json names. Scorer A uses key_v8.tsv. The headline R counts
S and P values only.

## H2-5 Other fixed handling

- Conversion only by to_holdout.py v1.0 as written: catchword lines dropped, doubt marks moved to the end, '{clear}'
  inserts become breaks.
- No interlinear ('i') lines occur in the 13 cipher copies.
- Split and joined groups stand as the copyists froze them. No 344 s176L13 '23 21' stays two groups (copyist's note:
  possibly one group 2321). Nothing is re-read or re-split (A13).
- A13: a group ending in '?' is no value. Doubtful groups stand as copied: No 340 has 33; No 317 '2395?'; No 344 the
  abraded patch '2?'.
- A10: no wavy-underlined group ('~') occurs in the 13 cipher copies.
- A8 marks counted only; A9/A11 second line only; scorer A defaults.
- One measure.py run and one scorer A run per despatch, after the manifest hash is posted on #1023.

## H2-6 A '#' inside a text line

Checked by grep before conversion: no ' #' occurs inside any clear text line or cipher data line of the 26 copies.
Nothing is lost this way.

## H3-7 Overlay crops

No cipher pack uses an overlay scan (PACK_NOTES_H3.md), so no cipher stretch is covered. H3-7 gap: none, for all 13.
The 159 white wedges on 7 clear crops (pack notes) are not text; nothing is supplied for them.

## H3-11 Blank number or day

Nos 339 and 340 are named by the prereg numbers. The blank day in No 340's header is copied as blank and changes
nothing.

## W1 Windows line endings (platform step, not a rule change)

The scripts open files in text mode, so on Windows they write CRLF line ends. The inputs, keys and all filed v8
outputs use LF. Straight after conversion, convert_h3.sh changes CRLF to LF in the files the scripts wrote (src/CUT_LOG.tsv,
src/CLEAR_cut_No*.txt, holdout_H3_*, reference_H3_*, cipher_No*, clear_No*, CONVERSION_NOTES_H3_*), and logs a count.
No other byte changes. This makes the hashes the same as a Linux run of the same scripts would give.
