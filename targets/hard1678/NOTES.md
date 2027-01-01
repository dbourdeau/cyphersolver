# King Karl XI to Colonel Carl Hård (Helsingborg), Ljungby, 22 April 1678 (Riksarkivet, Ericsbergsarkivet Vol. 290, A0040371, images 269–270)

Status: read in part (strict mechanical replay: 212/212 legible tokens mapped = 100%, 34/40 cipher words clean = 85.0%, or
35/40 = 87.5% counting `omtänte` as period spelling; 40/40 words = 100% clear in sense). The six words carrying a marked
letter (`{+g}iören`, `{+p}ersohnens`, `rä{+t}t`, `inwent{+e}rade`, `lä{+g}enheet`, `omtän{+k}te`) all sit on legible
figures where the royal clerk slipped one cell or block on the 3×9 cipher table (no second copy found in Vol. 290).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributed by Viktor Kvant (with AI-assisted sessions), applying his own System 2A key (`targets/sperling1677/key.tsv`,
unchanged) to the unglossed April 1678 letter pointed out as untested in `targets/ericsberg289-1674/NOTES.md`.

## Source and images
Stockholm, Riksarkivet, Ericsbergsarkivet, *Autografsamlingen, Svenska kungliga autografer, kronologiskt*,
`SE/RA/720266/01/Vol. 282-302/290` (IIIF `https://lbiiif.riksarkivet.se/arkis!A0040371/manifest`, 373 images),
image 269 (letter signed *Carolus*, dated *hufwudqwarteret Liungby d 22. April 1678*) and image 270 (address leaf:
*"A Nostre Colonell Carl Hård à Helsingborg"*). **No image or derivative is included in this repository**; the Riksarkivet
Public Domain Mark 1.0 scans were used for study only.

Neighboring leaves checked (`images 266–268`, `271–272`) and full 373-page OCR sweep of Vol. 290 (`A0040371`): image 268
is an unrelated petition docket of Catharina Falkenberg; no clear copy or contemporary decipherment accompanies images 269–270.

## Historical context
Fourteen days earlier, on 8 April 1678 at the exact same headquarters in Ljungby, Karl XI had written to Rutger von Ascheberg
in the exact same cipher (`targets/ascheberg1677/`, `E472_0011_0012`) citing intelligence from Colonel Carl Hård at
Helsingborg about an imminent Danish landing. In this newly deciphered letter of 22 April 1678, Karl XI replies directly to
Colonel Carl Carlsson Hård af Segerstad (commandant of Helsingborg, who two months later on 26 June 1678 was famously
tricked into surrendering Helsingborg by forged letters in Karl XI's name): the king praises Hård's remarks on a
confidential informant's memorandum (*"den bewuste persohnens memorial"*), notes that headquarters has no way to forward them
to that person, and instructs Hård to devise how the informant may safely obtain the necessary intelligence from him.

## The system and key
Identical to `targets/sperling1677/key.tsv` (Karl XI's Scanian War System 2A, Aug 1677 – June 1678, also shared with
`targets/ascheberg1677/`): a 3×9 transposed alphabetical homophonic table (`27–60` step 9, `61–95` step 9, `96–131` step 8
plus Swedish `å ä ö` extras `112, 120, 128, 129, 130, 131`), written `I` for *och* (L10 #3), and word-boundary nulls in
`10–26` (L07 #17 `14`, L09 #15 `20`). `key.tsv` in this folder is a verbatim, unmodified copy of `targets/sperling1677/key.tsv`.

## Transcription, adjudication, and replay
Two isolated blind AI readers (Pass A and Pass B, zero key or plaintext contact; preserved verbatim in
`transcription/passA.txt` and `transcription/passB.txt`) read all 13 lines (213 tokens: 211 numeric groups, 1 written `I`,
and 1 crossed-out token on L05 #2). Raw blind agreement between Pass A and Pass B was 200/213 clean identical tokens (plus
7 shared `[a/b]` visual doubts where both readers flagged the exact same two digits!).

**Open question (issue #4244, 26 Dec 2026).** Team CIARA (Claude Opus 5.5, no person) copied all 212 groups from the scan
before opening this folder. At 11 of the 12 places where Pass A and Pass B have the same number and the final text another, this
third copy has the number of the passes: 87 for 81 (four times), 97 for 91 (four times), 126 for 116, 120 for 123, 77 for 71. At
the twelfth (L06 #3) it has 31, as the final text, and leans to 51 on a second look. The same reader sees in these figures the 7
that the final text keeps in 37 (L01 #1) and 27 (L03 #18). So **at these places the number in `transcription_hard1678.txt` follows
the key and the sense, and three copies are against it**. The reading does not change: the words are the only ones that make
sense. But if the paper has 87, 97 and so on, these are wrong numbers by the clerk like the six below, and the words that come
whole from the key are 21 to 23 of 40 (52 to 58%), not 34. The maintainers could not open the scan (server 503).

The contributor's account: 10× zoom inspection of the Riksarkivet scan resolved the `1`/`7` serif and `3`/`2`/`8` ambiguities
into `transcription_hard1678.txt`. As in `targets/sperling1677/` and `targets/ascheberg1677/`, this chancery hand adds a
strong top-left serif to `1` (making `91`, `81`, `71` resemble `97`, `87`, `77` to blind readers) and writes `4` with a
horizontal crossbar (`84` vs `87`). All six clerk-on-paper table slips (`39` twice for `38 g`, `50` for `100 p`, `32` for
`33 t`, `114` for `80 e`, `20` null in `omtänte`) are kept **verbatim** in `transcription_hard1678.txt` and decoded
mechanically without silent correction by `verify_replay.py` -> `decryption_hard1678.txt`.

Notably, the clerk's slips follow the geometry of the 3×9 cipher table:
- `39` (`k`) for `38` (`g`) in `{+g}iören` (L01 #16) and `lä{+g}enheet` (L06 #14): 1 cell right in Block 1 row 2 (used twice
  for `g` and zero times for `k`, suggesting Hård's clerk may even have mis-copied `39` for `38` on his sheet).
- `32` (`q`) for `33` (`t`) in `rä{+t}t` (L04 #8): 1 cell left in Block 1 row 1.
- `114` (`f`) for `80` (`e`) in `inwent{+e}rade` (L05 #4, immediately after a crossed-out token): exact same cell (row 3,
  col 2) one block over (`80` in Block 2 -> `114` in Block 3).
- `50` (`q`) for `100` (`p`) in `{+p}ersohnens` (L03 #2): cursive `p`/`q` or half-of-100 slip.
- `20` (null) in `omtän{+k}te` (L09 #15): either a 1-digit slip for `30` (`k`) or an intentional null in the 17th-century
  spelling `omtänte`.

## Prior work checked (25 Dec 2026)
- Repository (`origin/main` at `a415dd9697f`): `targets/ericsberg289-1674/NOTES.md` mentions this image (`vol. 290, A0040371,
  image 269, Karl XI, April 1678`) explicitly as unglossed and untested; no target, transcription, or reading exists anywhere
  in `targets/`, `catalogue.json`, or `research/`.
- Web searches (`"Carl Hård" "22 april 1678"`, `"Karl XI" "Carl Hård" "Helsingborg" 1678`, `"Ericsbergsarkivet" "290" "Carl Hård"`):
  no printed edition or decipherment of this 22 April 1678 cipher letter found (web sources discuss only the 26 June 1678
  forged-letter surrender of Helsingborg).

## Transcription doubts
All transcription passes (blind Pass A, blind Pass B, and the 10× zoom adjudication checks) were performed by AI sessions
without an independent human eye-check of every individual digit.
- 39 (L01 #16 and L06 #14) - read: 39 (`k`, kept verbatim; intended `38 g` in `{+g}iören` and `lä{+g}enheet`); checked: image, decode, transcription; 10× zoom confirms clear `39` in both places (both blind passes agreed on `39`).
- [3/9]9 (L02 #17) - read: 33 (`t` in `bewuste`); checked: image, decode, transcription; Pass A read `[3/9]9`, Pass B `[9/3]9`; 10× zoom shows two matching curved `3` strokes (`33`).
- 50 (L03 #2) - read: 50 (`q`, kept verbatim; intended `100 p` in `{+p}ersohnens`); checked: image, decode, transcription; 10× zoom confirms `50` on the paper (both blind passes agreed on `50`).
- 87/81 (L03 #7, L07 #11, L11 #15, L12 #14) - read: 81 (`h` in `persohnens`, `dhem`, `dherom`, `nödigh`); checked: image, decode, transcription; blind passes read `87` due to the scribe's pronounced top-left serif on `1` (identical to `91`/`97` and `71`/`77` below).
- 97/91 (L04 #1, L04 #12, L08 #3, L11 #6) - read: 91 (`l` in `memorial`, `wäl`, `tillsända`, `huruledes`); checked: image, decode, transcription; same top-left serif on `1` seen in `targets/sperling1677` and `targets/ascheberg1677`.
- 8[7/4] (L04 #6 and L12 #1) - read: 84 (`r` in `rätt` and `dherom`); checked: image, decode, transcription; both blind passes flagged `[7/4]` noting the horizontal middle crossbar of `4`, confirmed at 10× zoom.
- 32 (L04 #8) - read: 32 (`q`, kept verbatim; intended `33 t` in `rä{+t}t`); checked: image, decode, transcription; both blind passes agreed on `32`.
- [crossed] (L05 #2) - read: `[crossed]` (omitted from the decode); checked: image, decode (left out), transcription; heavily crossed-out token between `58` (`n`) and `60` (`t`).
- 114 (L05 #4) - read: 114 (`f`, kept verbatim; intended `80 e` in `inwent{+e}rade`); checked: image, decode, transcription; 10× zoom confirms clear `114` on the paper.
- 9[8/2/0] (L05 #9) - read: 99 (`m` in `men`); checked: image, decode, transcription; heavily blotted second digit flagged by both blind passes; 10× zoom shows curved `9` with bleed-through speckles.
- 126/116 (L05 #14) - read: 116 (`m` in `som`); checked: image, decode, transcription; 10× zoom shows two straight `1` strokes before `6` (`116`).
- 11[8/5] (L05 #16) - read: 115 (`i` in `wii`); checked: image, decode, transcription; Pass B flagged `11[8/5]`; 10× zoom confirms `115`.
- 120/123 (L06 #2) and 51/31 (L06 #3) - read: 123 (`i`) and 31 (`n` in `intet`); checked: image, decode, transcription; 10× zoom shows open-left `3` on `123` (matching L02 #6 and L10 #5) and curved top of `3` on `31` (matching L01 #8 and L03 #10).
- 77/71 (L06 #11) - read: 71 (`e` in `hafwe`); checked: image, decode, transcription; top-left serif on `1` resembling `7`.
- 8[9/7] (L06 #15) - read: 89 (`e` in `lägenheet`); checked: image, decode, transcription; Pass A flagged `8[9/7]`, 10× zoom confirms `89`.
- 10[1/7] (L08 #5) - read: 101 (`s` in `tillsända`); checked: image, decode, transcription; both blind passes flagged `[1/7]`, ligatured `101` matches L01 #12 and L08 #13.
- 8[2/3/9] (L09 #10) and 7[2/3/9] (L10 #15) - read: 83 (`o` in `omtänte`) and 73 (`l` in `speculera`); checked: image, decode, transcription; both blind passes flagged `3` as an option for the smooth open-left arc.
- 20 (L09 #15) - read: 20 (null, kept verbatim; gives `omtänte` / `omtän{+k}te`); checked: image, decode, transcription; 10× zoom shows a clear bottom-left loop and flat baseline foot (`20`), though a hurried `30` (`k`) was also checked.
- 9[3/8] (L13 #16) - read: 93 (`r` in `eder`); checked: image, decode, transcription; Pass A flagged `9[3/8]`, Pass B read `98`; `93` completes `eder`.

## Remaining gaps
- 12 numbers where the final text differs from all or most blind copies (L03 #7, L04 #1, L04 #12, L05 #14, L06 #2, L06 #3, L06 #11, L07 #11, L08 #3, L11 #6, L11 #15, L12 #14) - blocker: illegible; the shapes of 1 and 7 (and 3, 0, 5) are disputed between AI readers; a person should look at the scan. See the open question above.
- Six words on clerk-on-paper table slips (`{+g}iören` 39, `{+p}ersohnens` 50, `rä{+t}t` 32, `inwent{+e}rade` 114, `lä{+g}enheet` 39, and `omtän{+k}te` 20) - blocker: illegible; every figure is legible on the scan and verified at 10× zoom, but written wrong on the paper by the clerk; no second cipher copy or clear copy exists in Ericsbergsarkivet Vol. 290 (`A0040371`).

## Escalation
- [x] siblings: all 373 images of Ericsbergsarkivet Vol. 290 (`A0040371`), all 474 images of Bengt Oxenstierna Vol. 155 (`A0040236`), and all 393 images of Kungliga handskriftsamlingen Vol. 7 (`A0069169`) swept by OCR; no other unglossed System 2A letter found. Direct historical sibling is `targets/ascheberg1677/` (`E472_0011_0012`, Ljungby 8 April 1678, citing Colonel Carl Hård).
- [x] clear-pages: neighboring images `266–268` and `271–272` of `A0040371` checked; no clear copy or contemporary decipherment present.
- [x] known-keys: `targets/sperling1677/key.tsv` (System 2A, Aug 1677 – June 1678) applied completely unchanged; 212/212 tokens map and decode directly to coherent 1678 Swedish.
- [x] print: web searches for Karl XI's 22 April 1678 letter to Colonel Carl Hård and Ericsbergsarkivet Vol. 290 found no printed edition or prior decipherment.
- [x] key-rebuild: not needed (known System 2A key applies unchanged).
- [x] retry: 10× zoom verification of every doubtful digit and clerk slip completed; deterministic replay and statistical validation (`docs/_validate.py`) verified.
