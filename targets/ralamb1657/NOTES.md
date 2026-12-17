# Clas Rålamb and Gotthard Vellingk, Constantinople 1657: the number code and two bare passages (catalogue 2258)

Status: in progress (status line added 9 Dec 2026). Key rebuilt from the glossed letters (images 22-23, 75) and applied to two bare passages: image 104, 4 of 4 words; image 114, 31 of 40 words verbatim (77.5%). The rest of the volume's bare runs are not yet read (see Remaining gaps and Escalation).

WAINUT, 6 November 2026. Work done with AI language-model agents viewing the images; no human palaeographer has checked
the signs. An independent AI language-model agent that took no part in the solve checked the folder (`VERIFY.md`); the
fixes it asked for are listed under "Independent verification and what changed".

Status (contributor's, after the maintainer's review of 6 Nov 2026): image 104 **not prose**, one deciphered phrase
(4 of 4 words verbatim); image 114 **not prose**, a list of 30 runs (31 of 40 words verbatim from the signs, 77.5%).
Images 22-23 and 75 carry a contemporary decipherment and are used only as the key source and the held-out test; they
are not claimed as read.

## Documents

Riksarkivet, Diplomatica Turcica, SE/RA/2119/2119.1/I/2/2, "E.o. ablegaterna Clas Rålamb och Gotthard Vellingk" (1657),
132 images, IIIF manifest https://lbiiif.riksarkivet.se/arkis!40008933/manifest (scripts need the header
`Referer: https://sok.riksarkivet.se/`). Despatches in Swedish to Charles X Gustav, with words and phrases in a number code.

| Image | What | Use here |
|---|---|---|
| 22-23 | letter of Clas Rålamb, Constantinople 27 May 1657 (end on 24); code with a decipherment written over the numbers | key source (`pairs_022_023.txt`) |
| 75 | copy of a letter of 22 May 1657, signed Clas Rålamb; code with decipherment above | held-out test (`transcription_heldout_075.txt`) |
| 114 | letter of June 1657 (continues on 115); 30 bare runs, no decipherment | **not prose**, list of runs (`reading_114.md`) |
| 104 | letter after 14 June 1657; one bare run of 33 groups, no decipherment | **not prose**, one deciphered phrase (`reading_104.md`) |

Links: https://sok.riksarkivet.se/bildvisning/40008933_00022, _00023, _00075, _00104, _00114.

The volume holds far more cipher than these pages. On 600-px contact sheets of the whole volume, number runs show on images
11, 12, 18-23, 25-29, 43, 46-47, 73-78, 104, 109, 112-116 (sheets of images 49-72, 85-103 and 121-132 were made but not
inspected in this round). Which of these carry a decipherment was checked only for 22, 23, 75, 104 and 114. Image 109 ends a
letter also dated Constantinople 27 May 1657 and may be a cipher duplicate of 22-23; not compared.

## System

A homophonic letter cipher (not a word code): each number stands for one letter, each letter has two to four numbers.
Seen values run 2-108. u/v/w and i/j/y are each treated as one letter in places (33 u/v, 17 i/y); 38 serves å and o;
77 serves y and ö. Numbers in the 800s noted in the catalogue entry were not met in the passages read here.
Sign conventions are in `SIGN_CONVENTIONS.md` (written before any key was applied).

## Key

Built from the 15 glossed runs of images 22-23 (about 330 groups). The decipherment is interlinear, so cipher and gloss
are aligned word by word. `key_frozen.tsv` is the key as it stood before the test: 54 numbers with a sure value,
1 doubtful (78 f), 2 open (72, 108). `key.tsv` keeps those 57 rows unchanged and adds what came after: 72 g, 86 d,
105 ö (confirmed by the image-75 gloss), 50 k (backed by the image-75 gloss "skatt", and holding in 114 and 104),
67 p and 7 z (context values from the bare runs alone, "passa silistrie" and "uiziren", each occurring once in a read
word), and lists 15, 93, 97 as open.

Exceptions in the key material (also noted at the foot of `key.tsv`):

- **79**: t in "totaliter" (image 22, the one place) but m twice in the held-out gloss of 75 (medel, månge). The image-22
  group stands at the line end next to the fold. It reads 79 on a 1.5x crop, but 74 (t) cannot be fully ruled out; if it
  is 74, the conflict goes away and 79 = m everywhere. 79 does not occur in the bare runs read here.
- **9**: l in many pairs, m once in 75 (förmögen), probably a slip. Every 9 in the bare runs reads l (til, aflifuas,
  silistrie, tilkommen, keiserlige).
- **77**: y in 23 (dyren), ö in 75 (förmögen) and in 114 L20 (marked as a change there).
- **31**: in pairs L10 ("trängsmål", `74 47 7? 36 35 31 5 75 46`) 31 stands where the gloss has s. A one-off; the other
  13 places of 31 in the pairs give h.
- **7**: in the same word the group cut at the crop edge, read `7?`, sits at the ä position, while `key.tsv` makes 7 = z
  from 114 "uiziren". The group is cut, so this is not a contradiction, but 7 = z rests on one bare-run word.

## Held-out test (image 75, not used for the key)

`python scripts/heldout.py` decrypts the image-75 cipher with `key_frozen.tsv` and grades it against the contemporary
interlinear decipherment of image 75 (not against our own reading). It prints two scores:

| Scoring | Groups | Right | Wrong | Not in the frozen key | Words exact |
|---|---|---|---|---|---|
| A. signs as written (L03 `45 8 . 4 31`) | 65 | 54 (83%) | 6 | 5 | 3 of 10 |
| B. gloss-guided variant (L03 `8 . 4` read as `84`) | 64 | 55 (86%) | 4 | 5 | 4 of 10 |

In L03 the clerk wrote a point between 8 and 4 (`45, 8. 4, 31`), at the height of the other separators, where the gloss
"underhåldet" needs one group 84 (r). That is most likely the clerk's slip, but the signs as written give two groups, so
the transcription now keeps them (`L03`) and gives the gloss-guided variant on its own line (`V03`). An earlier version
of this folder wrote `84?` in L03 and quoted only score B. The five codes missing from the frozen key are 50, 86, 105
and 72 twice; all four values were later confirmed by this same gloss (they are in `key.tsv`, not in `key_frozen.tsv`).
The wrong groups are 79 twice (m, see above), 9 once (m), 77 once (ö), and in score A the 8 and 4 of L03.

Limits of this test, stated plainly:

- **It is small**: 64 groups, 10 words. It supports the key but is not a strong figure on its own. The stronger evidence
  is that the frozen key alone turns the bare runs of 114 into Swedish sense ("skrifuit ... skrifuit", "togo uiziren
  fat", "aflifuas", "passa silistrie", "tilkommen").
- **The freeze is recorded by file times only.** There was no commit or hash at the time. `key_frozen.tsv` was last
  written at 13:37:43 on 6 Nov 2026; the first full-size crop of image 75 was made at 13:37:54 and the held-out
  transcription at 13:43. The SHA-256 of `key_frozen.tsv`, recorded afterwards, is
  `0bb9b0f8d63cc284f4e8d2497e96ea4ec0d9a4748a4759c68a3ed68d2b54e20d` (`FROZEN.sha256`); it is the file in this folder.
- **Image 75 was seen before the freeze**, but only at contact-sheet size: a 600-px tile on the sheet of images 73-84,
  made at 13:33 when the volume was surveyed for number runs. No value in the frozen key was taken from it, and the
  verifier found no frozen value that needs image 75 (the frozen key keeps 79 = t, which 75 contradicts, and lacks the
  four values 75 supplies).
- **`pairs_022_023.txt` was edited after the freeze** (last written 13:45). What changed was not recorded. The verifier
  ran `key_frozen.tsv` over all 15 pair lines of the final file: every word decrypts to its gloss word except two groups
  cut at the crop edge (L08 `3?`, L10 `7?`) and the 31 = s one-off above, so the frozen key and the final pairs agree.

## Reading of the bare passages

`python scripts/check_marks.py` rebuilds both decryptions from transcription + key and checks every mark (passes, exit 0).

- **Image 114**: 30 runs, 40 words. Verbatim from the signs 31 (77.5%), 1 with a marked change (förb{ö/y}n), 8 with a hole:
  5 where groups are lost in the binding of the volume (L02, L03, L06, L09, L14), 3 with a code not yet identified
  (15, 93, 97). The 93 in L15 is written over another figure and is transcribed `93?`; it may be 97 (both are open codes,
  so the hole stays a hole). Without the two bare-run context values 67 p and 7 z, 29 of 40 words would be verbatim.
  Status: **not prose** (a list of runs; the cipher forms no sentences of its own). Content: the Porte's assurance and
  how firmly "what they have once written stays written"; a mutiny in the camp in which the troops seized the Vizier, brought him to the Sultan and wanted him put to
  death, and the Sultan barely got him off by great intercession; the new Mufti, said to plan with the Tatar Khan and
  the Pasha of Silistra to join forces in support of the Russian. The clear frame given in the reading is an approximate
  working transcription; the cipher words in it copy the marked reading.
- **Image 104**: one short run (one phrase, 33 groups), 4 words, all verbatim: "romerske keiserlige residentens tålk",
  the interpreter of the Imperial (Habsburg) Resident, whom the Vizier uses. Every value used comes from a contemporary
  gloss (the frozen key, plus 50 k from the image-75 gloss). Status: **not prose** (one deciphered phrase, no ciphered
  sentence to score).

These two are bare letters, so this is a break with a key rebuilt from the sibling decipherments, not a transcription of a
decipherment. The glossed letters 22-23 and 75 are only the key source and the test; they are not claimed as read.
English versions: `translation_114.md`, `translation_104.md`.

## Transcription

Image 114 and image 104 were each transcribed in two passes from crops of the full-size scans (`transcription_*_pass1.txt`,
`_pass2.txt`); the passes agree group for group, and the reconciled files are `transcription_114.txt` and
`transcription_104.txt`. For the key pairs (`pairs_022_023.txt`) the numbers were copied with the interlinear gloss covered, as
`SIGN_CONVENTIONS.md` says, and the gloss was read onto separate `G` lines; the gloss ink is faint.

## Independent verification and what changed

`VERIFY.md` is the report of an AI language-model agent that did not take part in the solve. It wrote a blind
transcription of 10 sample lines of 114, the 104 run and the 75 numbers before opening any solver file: 297 groups
compared, 4 raw disagreements (1.7% of groups); after settling on 2x-3x crops, 1 place where the solver had normalised
to the gloss (75 L03) and 1 unresolved (114 L15), 2 of 297 groups (0.7%). It checked the pairs on the scan, reran the
key over all pair lines, reran the held-out test and the mark check, and tampered with copies to see the check fail.
Verdict: confirm, with minor fixes, none changing a status. Fixes made on 6 Nov 2026:

1. `transcription_heldout_075.txt` L03 now gives the signs as written (`45 8 . 4 31`); the gloss-guided reading is the
   separate `V03` line; `heldout.py` scores both and the word score is given (table above).
2. All scripts set standard output to UTF-8, so they run on a Windows cp1252 console (`heldout.py` crashed on "≠").
3. `transcription_114.txt` L15: `93` is now `93?`.
4. Key notes: the 31 = s one-off and the cut `7?` in "trängsmål", and the fold position of the image-22 79, are listed
   above and in `key.tsv`.
5. `reading_114.md`: the bold cipher words in the clear-frame table now copy the marked reading, marks and holes
   included (it had normalised forms such as "assistence", "förbön", "skrifwit", "aflifwas", "Viziren").
6. The freeze is now recorded (file times and hash above), with the post-freeze edit of the pairs file disclosed.

None of these changes the decryptions or the word counts (`check_marks.py` gives the same figures before and after).

**6 Nov 2026, after the maintainer's review.** The reading check asked for a `reading_review` on both entries. Both bare
images are short cipher runs set into letters in clear Swedish: the cipher does not build sentences of its own, and the
only sentences are in the clear text around it, which is an approximate working transcription and not our decipherment.
Following the precedent of other targets (runs set into a clear letter, a single cipher word in a clear holograph), both
entries are now marked **not prose**: 114 as a list of 30 runs with glosses, 104 as one deciphered phrase. The `read_share`
fields were removed and a `reading_review` was added to each (114 grade B, 104 grade A). No count changed: 31 of 40 words
verbatim for 114, 4 of 4 for 104.

## Remaining gaps

- Five runs of image 114 that go into the fold (L02, L03, L06, L09, L14) - blocker: needs-physical-access; groups lost in the binding; the original or a better scan is needed
- Open codes remaining: 97 (114 L04), 108 (22 L02), 2 (114 L02 gutter), and 28 (63 L11, `owänska[28]`, either an unattested `p` homophone or a scribal slip for `18`) - blocker: open-codes; codes `93` (`p`) and `15` (`x`) are now witnessed in images 63–64 (`wänskap`, `exaggerade`)
- Scribal slip or re-inking on image 64 L15 (`86` in `{s/d}lätte`, where image 75 glosses `86 = d`) - blocker: needs-physical-access; high-res 4× crop shows a dark re-inked `6` over a lighter loop (likely intended as `80 = s`)
- Context values `67 p`, `7 z`, `106 a`, and `15 x` - blocker: too-short; each rests on one bare-run word (`passa silistrie`, `uiziren`, `wara`, `exaggerade`; cf. `114 L10 inwexla`)
- The rest of the volume's bare runs (images 49–62, 65–72, 85–103, 121–132 and image 115) - blocker: not-attempted; images 63–64 are now read in part (31 of 33 cipher words, 93.9%)
- Comparison with DECODE R4201 (Chifferklaver låda II 82, 1657), the Rákóczi cipher of 2119.5/4 (lead 2243) and Cantersten 1648 - blocker: not-attempted; R4201 may be this key
- Prior art in print - blocker: not-attempted; Callmer's edition of Rålamb's diary (1963) not opened; an appendix of despatches is not ruled out
- Sign check - blocker: not-attempted; images 104, 114 and 63–64 were checked by independent blind AI readers (no human palaeographer has checked the signs)

## Bare Silistria letter (images 63–64, 1/11 May 1657) — added 14 Dec 2026

Images `40008933_00063` and `40008933_00064` (left page), inside the uninspected 49–72 range noted in the November 2026 round, carry Clas Rålamb's despatch from Silistria (*Dröster*) dated 1/11 May 1657 (signed *Claß Rålamb* on 64 right). The letter is written in clear Swedish with 10 bare cipher runs (204 code groups, 33 cipher words; no interlinear or marginal glosses).

### Transcription doubts (images 63–64)
Two independent blind AI readers (`transcription_063_pass1.txt` and `transcription_063_pass2.txt`; neither shown any key or prior decipherment; no human palaeographer checked the signs) transcribed full-resolution Riksarkivet IIIF crops (`2392×3620` and `4718×3638`). Raw inter-reader agreement was **201/204 groups (98.53%)**. The 3 disagreements and notable visual calls were adjudicated on 4× crops before any key was applied:
- `L13` (catchword) tok 4 (`12?` vs `72?`): adjudicated `12?` (short top serif, lacking the wide sweeping bar of `7` in `71` and `72` directly above it; kept `?`).
- `L15` (`P64_L02`) tok 5 (`77` vs `71`): adjudicated `71` (`7` + straight `1`, matching `71` in `L11`/`L12`, yielding `portam`).
- `L15` (`P64_L02`) tok 8 (`74` vs `71?`): adjudicated `71?` (straight `1` with an attached dash-dot, lacking the left-hand angle of `4` seen in `37.74` below it; kept `?`).
- `L03` tok 4 (`107?`): both readers flagged a tall `6`-like ascender loop overwritten by `7` after connected `10` (likely a self-correction from `106` to `107`); kept `107?`.
- `L11` tok 7 (`83?`): both readers flagged a soft-cusped `3` in `83` (distinct from `82` beside it and lacking `5`'s wavy hood); kept `83?`.
- `L11` tok 17 (`28`) and `L15` tok 14 (`86`): agreed by both blind readers and kept verbatim in `transcription_063.txt` (`28` in `ouänska[28]` is either an unattested `p` homophone or a slip for `18`; `86` in `{s/d}lätte` shows dark re-inking over a lighter loop and is likely a slip for `80 = s`).

### Pre-registered out-of-sample holdout (`verification_063/`)
Before applying any key to images 63–64, `transcription_063.txt`, both blind passes, `holdout_063.txt` (204 groups), `key_v1.tsv` (61 confirmed entries extracted verbatim from the pre-existing 6 Nov 2026 `key.tsv`), `PROTOCOL_v1.json`, and the independent Swedish lexicon `../../karl12_1706_rehnskiold/verification/lexicon_sv_v1.txt` were frozen with `tools/holdout/freeze.py`, stamped with a DigiCert RFC 3161 timestamp (`MANIFEST_v1.sha256.tsr`, `2026-12-14T15:40:51Z`), and committed & pushed (`0dce4fa41e2`) before running `tools/holdout/measure.py`.
- **Result (`RESULT_v1.json`):** `lex = 0.3476` vs 200 shuffled-key controls (mean `0.0542`, SD `0.0409`, best `0.2353`, **`0/200` controls at or above real**, `p_empirical = 0.005`, **`z = +7.18`**).
- **Honest verdict:** `NOT VALIDATED` against the pre-registered `0.45` lexicon bar. The bar was missed specifically because the pre-existing 6 Nov 2026 key lacked the newly attested high-frequency `e`-homophone `107` (occurring 7× at the end of `nogare`, `tilhörde`, `hade`, `exaggerade`, `wore`, `slätte`, truncating 6 words) and mapped `77` to `y` instead of `ö` (rendering `förstone`, `tilhörde`, `höfligheet`, `högt` as `fyrstone`, `tilhyrd`, `hyfligheet`, `hygt`, none of which match the lexicon). The passage is burnt and not re-measured; `RESULT_v1.json` is kept unmodified.
- **RFC 3161 scope:** proves the manifest, blind transcription, and pre-existing key existed unchanged before `measure.py` ran (`15:40:51Z` vs `15:41:09Z`), not independent human verification of the signs.

### Key findings from images 63–64 (`key_063.tsv`)
Without altering `key_frozen.tsv` or `key.tsv` (so `scripts/check_marks.py` for images 104 and 114 remains bit-for-bit unchanged), `key_063.tsv` adds the values witnessed by images 63–64:
- **`107 = e`** (7×: `nogare`, `tilhörde`, `hade`, `exaggerade`, `wore`, `slätte`).
- **`93 = p`** (`wänskap`, resolving open code `93` and confirming image 114 L15 `uplopp`).
- **`15 = x`** (`exaggerade`, resolving open code `15`; cf. image 114 L10 `inwexla`/`inweckla`).
- **`106 = a`** (`wara`, 1× context value).
- **`79 = m`** (`Portam`, 3rd independent witness alongside image 75 `medel`/`månge`).
- **`77 = ö`** (4×: `förstone`, `tilhörde`, `höfligheet`, `högt`, reinforcing image 75 and 114).
- **Nulls / clause-end fillers:** `109` (4×: after `i`, `hoot`, `tala`, `wore`), `30` (2×: after `wore`, `wilkor`), `3` (1×: after `ord`).

Using `key_063.tsv`, `scripts/decrypt.py transcription_063.txt key_063.tsv` reproduces `decryption_063.txt` mechanically with **31 of 33 cipher words (93.9%) verbatim from the signs** (`reading_063.md`, `translation_063.md`).

## Escalation

- [x] siblings: the glossed letters of images 22-23 and 75 in the same volume used as key source and held-out test
- [x] clear-pages: the interlinear decipherments of images 22-23 and 75 are the key source; they are not claimed as read
- [ ] known-keys: not compared with the Rákóczi cipher (lead 2243), Cantersten 1648 or DECODE R4201
- [ ] print: web searches and the 5 Nov 2026 vetting found no edition; Callmer's edition of Rålamb's diary (1963) not opened
- [x] key-rebuild: key rebuilt from the contemporary glosses, frozen and tested on image 75
- [ ] retry: the rest of the volume's bare runs and image 115 not yet read with the frozen key

## Prior art (checked 6 Nov 2026)

Two web searches (Rålamb Vellingk 1657 chiffer/dechiffrering; Rålamb 1657 embassy letters cipher edition) found only
general work on the embassy: Rålamb's diary (ed. C. Callmer, Historiska handlingar 37:3, 1963), Forss 2021 in Legatio,
The Sultan's Procession (2006/2007). No edition or decipherment of these despatches was found. The vetting of 5 Nov 2026
found nothing in DECODE, Tomokiyo or Lasry. Callmer's edition of the diary was not opened, so a printed clear copy of
these despatches in an appendix is not ruled out.

## Files

`SIGN_CONVENTIONS.md`; `pairs_022_023.txt` (key pairs); `key_frozen.tsv`, `FROZEN.sha256`, `key.tsv`; `transcription_heldout_075.txt`;
`transcription_114_pass1.txt`, `_pass2.txt`, `transcription_114.txt`, `decryption_114.txt`, `reading_114.md`,
`translation_114.md`; the same for 104; `VERIFY.md` (the independent report); `profile.json`; `scripts/`:

- `decrypt.py`, `reading.py`, `check_marks.py`, `heldout.py`: standard library only. `python scripts/check_marks.py` and
  `python scripts/heldout.py` run from this folder.
- `fetch.py` (one image at a time, 1.6 s apart, User-Agent `WAINUT-research`), `crop.py`, `sheet.py` (these two need Pillow).

Scans and crops are not in git (`.gitignore`); fetch them with `python scripts/fetch.py scans/max max 22 23 75 104 114`.

## Extension: bare runs of images 112–113 and 115–116, and four key updates (15 Dec 2026)

Contributed by [minimumnz](https://github.com/minimumnz) with Gemini 4 Neon (Medium); no person checked the scans.
Public Riksarkivet IIIF scans (`https://lbiiif.riksarkivet.se/arkis!40008933/manifest`, images 112, 113, 115, 116 at
full resolution); no ordered reproductions or private agreements; no scans committed.

Transcribed and decoded all bare cipher runs on images 112–113 (the despatch dated Constantinople, 3 June 1657, plus the
opening of the 12 June 1657 *Duplet* on 113 right) and images 115–116 (the conclusion and *P. S.* of the 12 June 1657
despatch, where 115 L01 `-kerne` directly completes 114 L30 `sa-` = *sakerne*). WAINUT's `key.tsv`, `key_frozen.tsv`,
and `104`/`114` files are left untouched so `scripts/check_marks.py` and `scripts/heldout.py` reproduce unchanged; the
extended table is filed as `key_extended.tsv`.

- **New / corrected key values (`key_extended.tsv`):**
  - `63 = c`: confirmed in two independent letters (`112 L05` *conseruera*, `113 L13` *assecurationen*).
  - `61 = q`: `112 L08` *reciproque*.
  - `97 = o`: closes open code `97` in `key.tsv` (`115 L05` *okunnigheet*, `112 L05` *libero*, and resolves `114 L04` *orden*).
  - `67 = b`: replaces single-use context value `p` in `key.tsv` (`115 L09` *bref*, `112 L05` *libero*, and `114 L25` *Bassa Silistrie*).
  - `77 = ö` (beside `y` in `key.tsv`): three more occurrences (`112 L09` *f{ö/y}rbindelse*, `112 L10` *medf{ö/y}rde*, `113 L11` *f{ö/y}robligera*), marked `{ö/y}` as in `reading_114.md`.
- **Counts (verified by `scripts/reading.py`, exit 0):**
  - `reading_112_113.md`: 13 runs, **24 words** — 18 verbatim (75.0%), 3 marked `{ö/y}` repairs, 3 binding-fold holes, 0 open codes.
  - `reading_115_116.md`: 22 runs, **28 words** — 22 verbatim (78.6%), 1 marked repair (`{a/n}net`), 5 binding-fold holes, 0 open codes.
- **Files added:** `key_extended.tsv`, `transcription_112_113.txt`, `decryption_112_113.txt`, `reading_112_113.md`,
  `translation_112_113.md`, `transcription_115_116.txt`, `decryption_115_116.txt`, `reading_115_116.md`,
  `translation_115_116.md`, `WORKLOG.md`.

### Transcription doubts (images 112–113, 115–116)

- `36?` (116 L17) - read: `36?` (*{a/n}net*); checked: image, decode; first digit is `3`, second looks like `6` (`n`) where Swedish *annet* (*annat*, "other than the words") wants `34` (`a`); marked as a repair.
- `[gutter]` (112 L01, L03, L05; 115 L03, L08, L10, L12; 116 L21) - read: `[...]`; checked: image, decode; groups lost in the binding fold, kept as holes with context proposals (`[?principem]`, `[?tartaros]`, `[?statu]`, `[?god/gemen]`, `[?migh]`, `[?helsning]`, `[?skada]`, `[?efter]`).
