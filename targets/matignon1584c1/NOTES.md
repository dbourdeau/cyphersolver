# Matignon's Cipher-1, 1584: BnF fr. 15568 ff. 151r-152r (catalogue 2840) and fr. 15567 f. 24 (catalogue 2838)

Status: in progress. ff. 151r-152r are read in part (strict share 0.541, 373/689 whole words). f. 24 is read in part (Viktor Kvant: 106 of 114 words, 93.0%, after the alignment with its period decipherment of PR #1841; 93 of 114 decode as written). The
siblings fr. 15567 f. 54 (decoded, not read, 0.530) and fr. 3255 f. 85 (already deciphered interlinearly in the
period) were tested on 17 Nov 2026 and fail the bar (see Remaining gaps). **No person has checked this work.** The
transcriptions, arbitrations, readings and reviews were made by Claude Opus 5.5 (Claude Code) for Brice Dudout, and, for
`contributor_tydverk/` and `verification/`, by Viktor Kvant with AI agents (PR #1720, issue #1721, 10 Dec 2026).

**17 Nov 2026, after Daniel's review of PR #709:**
- **Interlinear glosses on f. 151r.** They are in letters, in a period hand, and were missed in the first pass. Over
  l. 1, "f∴soi" stands over Y s W 3h 7 (decoded *fesoi*, read {besoin}); the writer's f is confirmed. Over l. 3:
  - "…o[m]iacen" stands over c 3h 8 7 4 c e n (decoded *comiacen*);
  - a second gloss begins with the *que* sign "ꝗ", then r, c, …, a; it stands over Dp f c a 3 4 z M (decoded
    *que rcyuau t*);
  - "a ue" (Daniel reads "a ne") stands over 4 □.

  The glosses agree with the key wherever they can be compared. The one over □ suggests □ = *ue* or *ne*, giving
  "tient a[ue]c d'eux" (?) on f. 151r l. 3. This does not fit the other four occurrences of □ (f. 151r l. 17
  twice, f. 151v ll. 2, 13), so □ stays open in `key.tsv`. `plaintext.location` is now `interlinear`, partial.
- **read_share by the strict rule** (sure words only): 0.544 (377/693); corrected at integration (27 Nov) to 0.541
  (373/689, whole words; see "Integration review of PR #709" below). Sure + probable + restored: 0.668, given once.
  23 "sure" words that differed from the decode (*lailer* -> laisser, *siuand* -> si quand, *paieste* -> majesté …)
  are now marked {probable} in `texts/reading_marked.txt` (`reading.md`, Strict counts).
- **Frozen key and measure scripts committed**: `holdout/key_frozen.tsv` (sha256 913f766d…461b, as in PREREG-B),
  `holdout/run_measure.sh`, `retest_C/run_measure_C.sh` and the SHA files of the four PREREGs. The scripts keep the
  absolute paths of the working folder (an external disk) in which they were run.
- **One key, one entry.** Tomokiyo places fr. 15567 ff. 24 and 54 and fr. 3255 f. 85 in this cipher, so f. 24
  (catalogue 2838) joins this folder: `f24/`. A third pre-registered single test was run there, on a new document,
  with `key.tsv` unchanged. Ll. 2-10 gave 387 labels, from two blind passes arbitrated on the image without a key.
  **Result: 294/385 = 76.4%; shuffled keys max 27.8%. The 0.85 bar is NOT met** (max + 0.30 is met). The result is
  the same as test 2 (76.7%), so on fresh text this key reaches about three quarters of signs in sense runs. The
  shortfall is not chance: shuffled keys reach at most 35%. It comes from unvalued signs and from transcription noise
  on similar shapes.
- Corrected: the letter of ff. 151-152 is **from** Matignon's side. The docket on f. 153 names him; the PR description
  had "to".

## Document
- BnF, Manuscrits, Français 15568 (Harlay 329 (8), 1584 April-December), ff. 151r, 151v, 152r; Gallica ark
  btv1b9063927n, view = folio + 8 (view 159 right = f. 151r, view 160 left = f. 151v, view 160 right = f. 152r,
  view 161 = f. 153, address). Source gallica.bnf.fr / BnF.
- Address/endorsement f. 153: "M. le mar[esch]al de Matignon … 1584" (month word doubtful, "juing"?). Writer side:
  Matignon (with Omont and Tomokiyo). f. 151r 33 cipher lines (a few interlinear glosses); f. 151v 30 lines;
  f. 152r 7 lines: 70 lines, 2 998 signs. No clear text. A contemporary decipherer glossed a few words of f. 151r ll. 1 and 3 between the lines. There is no decipherment on the neighbouring leaves (views 157-164).

## Key
`key.tsv`: Tomokiyo's table plus values set on f. 151r: double long s (ſſ) = t, 6 with a cap = m/p, ρ-like sign = b,
g-with-tail (ℊʒ) = z (ilz), diamond with long tail = *que*, barred theta (⊖) = *le roy* (Tomokiyo's code sign),
4 with long stem = q (development guess; the held-out text suggests u/v instead), ≋ and // null.
Open: ſ with a filled loop (2 tokens in the portion), the group "+tt" after ⊖ (probably a code, *de Navarre*?).
Observed after the test (not in the frozen key): two shapes of 6 (p and m) and two of Y (f and a looped b-form).

## Test (pre-registered, single run, 16 Nov 2026)
- Held-out portion chosen and frozen (SHA-256) before any transcription; transcribed twice from differently cut
  crops, 4 disagreements settled on the image; key frozen (SHA-256) before decoding it.
- Statistic: Daniel's sense-run rule (`targets/matignon1586c3/f276/scripts/measure.py`, fr-1600-letters, mincount 20).
- **Result: 262 of 299 signs (87.6%) read in sense runs; 200 shuffled keys: median 3.3%, max 32.1%.**
  Thresholds fixed beforehand: ≥ 0.85 and ≥ max control + 0.30 (0.621): both met.

## Reading of the held-out portion (word level, after the test)
Sure 38, probable 13, restored 2, unresolved 19 of 72 words: 71% by sense → *read in part*. See
`reading_holdout.md`. Gist: the King of Navarre(?) said the King allowed him to build at the Boucau (mouth of the
Adour below Bayonne); the inhabitants of Bayonne; "soubz peine"; "faisant semblant"; "empeschement".

## Whole letter (second stage, 16 Nov 2026)
- Every line of ff. 151r-v transcribed in two independent passes (blind sub-agents for f. 151r both passes, f. 151v
  ll. 16-29 pass 1 and f. 151v pass 2; brief in `texts/BRIEF-transcripteurs.md`). Agreement before arbitration 88.6-88.8%.
- New held-out portion C = f. 151v ll. 1-9 (377 signs), chosen before transcription (`retest_C/PREREG-C-portion.md`),
  arbitrated on the image without a key (`retest_C/holdout_C_final.txt`). Development lines (rest of ff. 151r-v)
  arbitrated by sense (`scripts/arb_dev.py`, lexical coverage, ties to pass 1).
- Key corrected on development only, then frozen (`retest_C/PREREG-C2-gel.md`, `retest_C/key_C.tsv`):
  6^ = p, ω = l, λ = l, circled sign = o, # = a, small ð with crossed tail = s, A/✱ = a, Δ = b, ƶ = i, τ = d.
- **Single re-test: 287/374 = 76.7%; shuffled keys median 2.7%, max 34.5%. Bar 0.85 NOT met** (max + 0.30 met).
  Clerical slip: sign 6 lost its value in `key_C.tsv`; post-hoc non-probative rerun with 6 = p: 73.0%.
- `key.tsv` = key_C + 6 = p, used for the reading. Plain 6 reads p or m by context (prendre, province / me semble,
  mande, maison, Majesté): an unresolved homophone or two shapes we do not separate.
- Reading (`reading.md`, `texts/reading_marked.txt`): first count sure 395, probable 61, restored 3, unresolved 230 of 689 words, 66.6% by sense; recounted 17 Nov
  (strict rule): sure 377, probable 84, restored 2, unresolved 230 of 693, strict 0.544; by whole words (27 Nov): sure
  373 of 689, strict 0.541 → **read in part**. ⊖ + # + read as *le roy de Navarre* (probable).

## Open
- Second, independent reader for the reading_review (current: integration review of PR #709, an AI agent, grade B;
  no person has checked the work).
- 6 p/m, ſ with filled loop (Pr), □, 4 with stem (q or u), the group + # +.

## Transcription doubts

Listed at integration (27 Nov 2026) from the doubts this file already states (Key, Open, Remaining gaps). None of them
is recorded as checked sign by sign on the enlarged scans, so each stays open.

- 6 / 6^ (ff. 151r-v) - read: 6^ = p; plain 6 = p or m by context (prendre, province / me semble, mande, Majesté); checked: decode only, no enlarged-scan check recorded; open, a shape atlas of 6 / 6^ is needed
- ſt / ſ, and ſ with a filled loop "Pr" (ff. 151r-v) - read: ſſ = t; Pr not valued; checked: decode only, no enlarged-scan check recorded; open (2 tokens of Pr in portion A)
- ρ / ꝩ (ρ-like sign against looped f, ff. 151r-v) - read: ρ-like = b; checked: decode only, no enlarged-scan check recorded; listed as a confusable pair
- e / ʒ (e against the z-like 3, ff. 151r-v) - read: by the key; checked: decode only, no enlarged-scan check recorded; listed as a confusable pair
- □ (f. 151r ll. 3, 17 twice; f. 151v ll. 2, 13) - read: not valued; checked: decode and the period gloss over f. 151r l. 3 ("a ue" or "a ne"), no enlarged-scan check recorded; the gloss value does not fit the other four occurrences, open
- 4 with a long stem (ff. 151r-v) - read: q (development guess); checked: decode only, no enlarged-scan check recorded; the held-out text suggests u/v, open
- the group + # + after ⊖ (ff. 151r-v) - read: de Navarre (probable, never spelled out); checked: decode only, no enlarged-scan check recorded; open

## Remaining gaps

- f. 151r-v: sign 6 reads p or m by context. Either it is a homophone or there are two shapes that we do not
  separate. Blocker: transcription. A shape atlas of 6 / 6^ from the full-size images is needed.
- f. 151r-v: Pr (ſ with a filled loop), □, 4 with a stem (q or u), and the group + # + (read *de Navarre*, probable).
  Blocker: no key material. The gloss over □ (f. 151r l. 3) gives *ue/ne*, but this does not fit □'s other
  occurrences.
- f. 151r ll. 1-4, 10-22 and f. 151v ll. 1-6, 10-27: 230 unresolved words. Blocker: transcription. Confusable shapes
  are 6/6^, ſt/ſ, ρ/ꝩ, e/ʒ.
- f. 24: 8 of 114 words neither decode nor are given by the period decipherment (5 framing marks, the smudged span
  under the drawn box, two more); the glosses over ll. 3-8 and the facing address leaf are not transcribed. Blocker:
  workable.
- ff. 151v-152r: a reading by the read bar. Two decodes now exist, Dudout's (`reading.md`, inside 0.541 for ff.
  151r-152r) and Kvant's (PR #1841: f. 151v 170 of 270, f. 152r 45 of 65 strict), both with holes in most sentences;
  they disagree in places (f. 151v l. 1: "au roy de Navarre" against "belieure feict au le roy"). Compare them line by
  line at the image, and settle 6 / 6^ (m / p). Blocker: workable.
- fr. 15567 f. 54 (Tomokiyo: same cipher; last line all nulls) and fr. 3255 f. 85 ("la renprynse de Perigueux",
  d'Aubeterre): single pre-registered measures on 17 Nov 2026 with key_D unchanged. f. 54r ll. 3-12, 432 signs:
  0.743 (200 controls: max 0.347), decoded, not read (strict share 0.530, 44/83). Tomokiyo built his table partly
  from f. 54, so this test is not fully independent. fr. 3255 f. 85r ll. 1-16, 456 signs: 0.450 (max 0.425). The
  leaf carries a period interlinear decipherment (existing), and it is in another hand with sign forms absent from
  the key. No fresh portion is left for a key test. Blocker: not attempted (f. 85 can be read from its period
  decipherment, which is not transcribed; f. 54 has period glosses over two lines and some words). Files: `siblings/` (see "Sibling tests E1 and E2" below).

## Sibling tests E1 and E2 (17 Nov 2026)

Files in `siblings/`, in the layout of the working folder where they were frozen:
- `PREREG-E.md` (sha256 f5542ba2…93df, in `PREREG-E.sha256`): the two portions, chosen before any transcription.
- `transcription/E_pass1.txt`, `transcription/E_pass2.txt`: the two blind passes (both leaves in each file).
- `transcription/E1_portion_final.txt` (f. 54r ll. 3-12, 432 labels) and `transcription/E2_portion_final.txt`
  (f. 85r ll. 1-16, 456 labels): arbitrated on the image without a key; the rules are at the head of each file.
- `PREREG-E2.md` (sha256 dcc633d7…b8de, in `PREREG-E2.sha256`): freezes the key, the scripts, the two passes and the
  two arbitrated portions before any decoding. In it, `../key_D.tsv` is `key.tsv` here (same sha256 eb00fd85…3404,
  also `f24/test_D/key_D.tsv`), and `../scripts/decode.py` is `scripts/decode.py` (9206a6a0…).
- `scripts/run_measure_E.sh`: the single run (E1, then E2). It keeps the absolute paths of the working folder.
- `mesure/E1_decoded.txt`, `mesure/E2_decoded.txt`: decoder output. `mesure/RESULTAT_E1.txt`, `mesure/RESULTAT_E2.txt`:
  raw output of `measure.py` (321/432 = 74.3%, max shuffled 34.7%; 205/456 = 45.0%, max shuffled 42.5%).
- `lecture/E1_reading_marked.txt`: the word-level reading of E1, made after the test (strict 44/83 = 0.530).

To check: the sha256 of the two PREREG files against the hashes above; the hash lines of `PREREG-E2.md` against the
files, with the two renames above; `python3 scripts/decode.py key.tsv siblings/transcription/E1_portion_final.txt`
gives `siblings/mesure/E1_decoded.txt` byte for byte (the same for E2); `measure.py` on the decoded files gives the
RESULTAT figures. Freeze order on the working disk (file times, CET; they are not proof): PREREG-E 13:21; passes 13:36
and 13:46; arbitrated portions 13:59:11; PREREG-E2 13:59:26; decoded files and RESULTAT 13:59:34-39. The f. 85
interlinear decipherment is recorded as that leaf's plaintext in `profile.json`. It is not transcribed here.

## Integration review of PR #709 (27 Nov 2026)

- Strict share of ff. 151r-152r recounted by whole words on `texts/reading_marked.txt`: a space-separated word with
  any {}, [], ‹› or ? counts as a hole. Sure 373, probable 84, restored 2, unresolved 230 of 689 words: **373/689 =
  0.541** (sure + probable + restored 459/689 = 0.666). The filed 377/693 = 0.544 comes from `scripts/count_marked.py`,
  whose pattern splits a word with a restored letter (e.g. *compa[g]nies*) into pieces and counts the outer pieces as
  sure words. The same whole-word rule gives E1 44/83 = 0.530 and f. 24 38/93 = 0.409, as filed. The class does not
  change. `reading.md` keeps the contributor's table; `profile.json` carries 0.541.
- `outcome.provenance` set to `contributed`, with Brice Dudout's `solution` credit.
- The gap for fr. 15567 f. 54 and fr. 3255 f. 85 changed from no key material to not attempted: both leaves carry
  period glosses, f. 85 over almost every line.
- Document `f24` set to not read in `profile.json`, as its text entry says (decoded, not read).
- The reading_review signed by the contributor's side is replaced by one from this integration review (an AI agent,
  not a person).
- "## Transcription doubts" added from the doubts this file states; none is checked on the enlarged scans yet.

## Round 34 (10 Dec 2026): Viktor Kvant's f. 24 reading and held-out runs (PR #1720, issue #1721)

Viktor Kvant (GitHub Precatio, ORCID 0009-0005-3886-6007, Tydverk) sent the same two catalogue items (2838, 2840) as a
new folder `targets/matignon1584`, without reference to this one. One key, one folder: his commits were cherry-picked
with `-x` and the files moved in review, unchanged, to `contributor_tydverk/` (README, `key.tsv` of 55 entries,
`transcription.txt` of f. 24 ll. 1-12 and f. 151r ll. 1-8, `reading_words.tsv`, `f24_clear.txt`, `relabel_checks.md`,
`verify_replay.py`, whose results path now points to `../verification/`) and `verification/` (four `tools/holdout`
runs with RFC 3161 tokens; this folder had none). Generated in review from his word table and README:
`contributor_tydverk/decryption_f24.txt`, `reading_f24.txt`, `decryption_f151.txt`, `reading_f151.txt` (W as decoded,
W_typo in [ ], HOLE as [...]) and `translation_f24_en.txt`, `translation_f151_en.txt` (his translations).

- **f. 24's clear paragraph is the decipherment of its cipher.** Seen at the Gallica image in review (openapi.bnf.fr,
  view 29): the ten clear lines give the cipher's text ("Il court icy ung bruit dont beaucoup de gens de bien se sont
  scandalisez, qui est que l'on veult faire bailler le regiment d'Oraizon a la Marque ..."), with a drawn empty box
  after "bonne" where the cipher has a smudged span. It is not word for word in every line (the cipher reads "dans ces
  prouinces que gens", the clear "[d'assez, struck through] personnes que gens"). This settles the earlier gap "clear
  paragraph not transcribed" (`f24_clear.txt`, contributor's transcription, checked against the image only in outline).
  Brice Dudout's decode of 17 Nov agrees where it reads ("court ici un ... dont beaucoup").
- **Readings** (`verify_replay.py`: 0 mismatches). Strict count of the word table: **f. 24 89 of 114 words (78.1%)**,
  **f. 151r ll. 1-8 62 of 91 (68.1%)**; the contributor's 102/114 and 75/91 count 26 emended words as read. On f. 24 the
  period decipherment gives most of the emended and unread words, which then count as read (a word is read when the
  plain text beside it gives it); that recount is owed. Four of the emendations are a for g (ung, gens twice,
  regiment): `P4` (= a) seems to conflate a 4-shaped g sign with the plain 4, a point for the key or the transcription.
  The f. 24 text entry in `profile.json` is now his reading (read in part); Dudout's `f24/` files stay. f. 151r ll. 1-8
  are also inside Dudout's reading of ff. 151r-152r (0.541), which remains the text entry for that letter.
- **Held-out runs** (`tools/holdout/check.py matignon1584c1`: 4 results valid, order shown by the RFC 3161 tokens; the
  TSA chain not verified). H1 (f. 151r ll. 1-8, Tomokiyo's table as key_v1): 0.5360 vs best control 0.3551, not
  validated. key_v2 was then calibrated on Tomokiyo's table, f. 24 against its decipherment and the burnt H1 lines.
  H2 (f. 151r ll. 9-16): 0.3619 vs 0.2449, not validated. H3 (f. 151v ll. 1-6): 0.5813 vs 0.3415, margin 0.240 under
  0.25, not validated. H4 (about the middle 15 lines of f. 151v, key_v2 unchanged): 0.5151 vs 0.2432, margin 0.272,
  VALIDATED. H4's margin was lowered to 0.20 after H3 missed 0.25; H4 passes the old bar too. Four runs, one pass.
- **"Untouched" holds for the contributor only.** Dudout's whole transcription and partial decode of ff. 151r-v have
  been in this folder since 17-27 Nov (`texts/reading_marked.txt`), and H3's lines lie inside his measured portion C
  (f. 151v ll. 1-9). key_v2's header names its sources (Tomokiyo, f. 24, H1) and the contributor does not cite this
  folder, so H4 stands as a test of key_v2, with that caveat.
- **Correction:** the address is not established as Bellièvre's (catalogue 2838): the clear text names "M.r de
  Bellieure et moy" in the third person, and the facing address leaf is to Villeroy (attribution uncertain, Dudout).
  The endorsement on f. 24v ("Memoire en chifre de M. de Matignon / du X.e janvier 1584") is the contributor's reading,
  not seen in review.
- Method stays "read with known key" (Tomokiyo's table, already identified for these leaves); class stays in progress:
  f. 151v and f. 152r have no reading by the read bar yet beyond Dudout's 0.541 over ff. 151r-152r.

## Round 36 (11 Dec 2026): Viktor Kvant's follow-up (PR #1841)

Files in `contributor_tydverk/` only (key, transcription, readings, word tables, alignment, key comparison, `verify_replay.py`).

- **Two 4-shaped signs.** `key.tsv` now has `C4` (crossed 4, Tomokiyo a1) = a and `P4` (plain 4, Tomokiyo g1) = g, and
  `transcription.txt` relabels the 4s of f. 24 and f. 151r ll. 1-8 accordingly (most former `P4` become `C4`; P4 stays
  in ung, gens x2, regiment, besoing). `verification/key_v2.tsv` and the burnt holdout files are untouched. Checked in
  review at the Gallica image (openapi.bnf.fr, btv1b90639282 view 29, full size) on three signs of f. 24 l. 1: the 4 of
  *ung* is plain, the 4 of *beaucoup* is crossed, the 4 of *gens* is plain without the cross. The other relabels were
  not checked one by one.
- **f. 24 count.** Word table now 93 W, 9 W_typo, 12 HOLE: **93 of 114 decode as written (81.6%)**. Aligned word by word
  with the period decipherment (`f24_word_alignment.tsv`): 86 key and clear agree, 7 key only (the clear paraphrases),
  13 given by the clear text only, 8 holes: **106 of 114 read (93.0%)**, counted by the rule of round 34 (a word is
  read when the plain text beside it gives it). Recounted from the files in review. Still read in part.
- **f. 151v and f. 152r** (`transcription_f151v.txt` 30 lines, `transcription_f152r.txt` 7 lines, decryptions, word
  tables, readings, translations): strict **170 of 270 (63.0%)** and **45 of 65 (69.2%)**, recounted from the word
  tables. As sentences both have holes in most sentences (`_check_reading.py` clean share 0.0 on both): text entries in
  state "decoded, not read", beside Dudout's reading of ff. 151r-152r, which stays the letter's text. The contributor's
  6 = m against 6^ = p (seen side by side in *empeschement*, f. 152r l. 7) bears on the 6 / 6^ gap above; not checked
  here.
- `key_comparison.tsv` sets Tomokiyo's chart, Dudout's `key.tsv` and the contributor's key side by side, sign by sign.
- `verify_replay.py`: 0 mismatches over all four leaves and the f. 24 alignment; `tools/holdout/check.py`: 4 results
  valid. The README no longer names Bellièvre as addressee.
- The target stays in progress: f. 151v and f. 152r still have no reading by the read bar.

## Escalation

- [x] known-keys: Tomokiyo's Matignon's Cipher-1 table applied and extended. It is a different cipher from the
  Mayenne-Forget Cipher-1 (`matignon1586`), Matignon's Cipher-3 (`matignon1586c3`) and the tuple cipher
  (`matignon1586tuple`).
- [x] clear-pages: the clear paragraph of f. 24 is the period decipherment of its cipher (Viktor Kvant, round 34; seen at the image in review); interlinear glosses on f. 151r ll. 1, 3 and f. 24 l. 1 used as checks. There is no decipherment on
  the neighbouring leaves (fr. 15568 views 157-164).
- [x] print: no printed decipherment found; Tomokiyo gives no reading.
- [x] siblings: fr. 15567 f. 54 and fr. 3255 f. 85 transcribed (two blind passes, arbitrated) and measured on 17 Nov
  2026: 0.743 and 0.450, both below 0.85.
- [x] retry: five single pre-registered tests, with three key files. A (0.876, passed) used
  `holdout/key_frozen.tsv`. C (0.767) used `retest_C/key_C.tsv`, corrected on the development lines after A. D (0.764,
  f. 24), E1 (0.743, f. 54) and E2 (0.450, f. 85) used `key_D.tsv` = `key.tsv` (= key_C + 6 = p). C, D, E1 and E2
  are re-tests after development changes. All four are below 0.85; C and D are above max + 0.30.
- [ ] second reader: no independent person has checked the transcription or the reading.

## Credits
Key: Satoshi Tomokiyo (cryptiana, "French ciphers during the Reigns of Charles IX and Henry III", Matignon's
Cipher-1 table). Images: Source gallica.bnf.fr / BnF. Transcription, extension and test: Brice Dudout with
Claude Opus 5.5 (Claude Code), 16 Nov 2026.

## 13 December 2026 · Who is said to want the transfer? (f. 24r, catalogue 2838)

I read **que le Roy veult faire bailler le regiment** in the second
line of the period decipherment. The report attributes the intention
to the king. It reports a rumour and gives no confirmation of an order.
The corresponding English passage would read “that the king wishes to
have the regiment of Oraizon given to La Marque.”

This agrees with [Dudout’s cipher reading, L02](f24/reading.md).
It differs from [Kvant’s clear L02](contributor_tydverk/f24_clear.txt)
and [alignment item 19](contributor_tydverk/f24_word_alignment.tsv).
I first encountered the discrepancy while comparing royal titles for
Chasteauneuf (#1789). This is a check with both readings in hand.
The evidence below comes from Matignon’s page and key alone.

[Source gallica.bnf.fr / BnF, Français 15567, view 29, right leaf](https://gallica.bnf.fr/ark:/12148/btv1b90639282/f29.item).
Count each transcription separately from one. In the last column the
numbers refer to the clear lines below the cipher.

| Cipher line | Dudout, start and labels | Kvant, start and labels as filed | Clear text as I read it |
| --- | --- | --- | --- |
| 2 | 25 · Dp th | 23 · Q9 HSH C3 DOT3 | 2 · que le Roy |
| 6 | 30 · D z th | 29 · DIA WAV2 OVB | 5 · du Roy |
| 10 | 16 · D z th Dp tt 3h n | 15 · DIA WAV2 OVB Q9 HSH C3 DOT3 | 8 · du Roy que l’on |

The third pair supplies both comparisons. In clear line 8 the loop
above the R and the low right turn ending *Roy* match the same
features before *veult* on line 2 and after *service du* on line 5.
In *que l’on* later on line 8, the ascending stroke of the l crosses
the long horizontal coming from *que*. There is no descending y.

On cipher line 10 the barred oval follows the diamond and wavy sign.
A separate group follows it, with a curled sign, a hash, a hooked
stroke and three dots. On line 2 between the curl and the waves of
*veult* I see the barred oval, with no space occupied by the hook and
three dots seen on line 10. The vertical hairline crosses its edge.
Compare the barred oval at line 6 just after the waves.

I propose **Q9 OVB** for item 19, giving literal **que leroy** with
[Kvant’s existing key](contributor_tydverk/key.tsv). Retain the four
signs of item 92, *que l’on*. This changes the person named in the
rumour. It leaves the key, the eight gaps and the 106/114 tally on
the original span boundaries alone. The review copy has 497 signs
instead of 499. No earlier transcription or test file has been edited.

### Reproduce the comparison

Run `python f24/check_roy.py` in this directory. It checks that the
114 filed spans give the filed sign stream and literal values before
making the one proposed change in memory. To see all twelve lines of
the proposal and the three pairs above, use Pillow and a new output
directory. Each strip of cipher in `pairs.png` has its clear text below
it. The two text files use one field per sign, with `[null]` for an
empty output. They preserve Kvant’s other readings without assessing
them. The image files stay local.

~~~sh
work=$(mktemp -d)
base=https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f29
curl -fsSL "$base/4490,0,4200,2800/max/0/default.jpg" -o "$work/mat.jpg"
curl -fsSL "$base/4990,2510,3430,1810/max/0/default.jpg" -o "$work/plain.jpg"
python f24/check_roy.py "$work/review"
~~~

## 13 December 2026 · Where the blank ends on f. 24r

The box after *bonne* in clear line 6 cannot account for all thirteen
signs of [item 74](contributor_tydverk/f24_word_alignment.tsv). The
next clear line starts *Vo[us] en userez*. The long descending stroke
from *fault* above cuts through the beginning. Farther right I read
*prudence acoustumee* after a cancellation and abbreviated words.
This also puts a readable word inside item 75.

[Source gallica.bnf.fr / BnF, cipher](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f29/4490,0,4200,2800/max/0/default.jpg)
and [period decipherment](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f29/4990,2510,3430,1810/max/0/default.jpg).
I used [Dudout's line 8](f24/decryption.txt), which already gives
these letters, to check the later alignment. The two transcriptions
differ in their division of the cluster before *prudence*.

| Dudout L08 | Literal | Kvant L08 | Literal | Proposed reading |
| --- | --- | --- | --- | --- |
| 1–4 | nrmo | 1–4 | nomo | open |
| 5–12 | enuserez | 5–12 | enuserec | en userez |
| 13–15 | ??? | 13–16 | olci | open |
| 16–23 | prudence | 17–24 | drudence | prudence |
| 24–33 | acoustumee | 25–34 | acoustumee | acoustumee |

Both readings agree on the first seven letters at 5–11. Dudout’s
`g3` gives z at 12. Kvant’s `CG` gives c, as at the end of
*scandalisez* (item 16) and *bruictz* (86). I retain that literal c
in the comparison. At Kvant 17 the open 6 with a hooked head resembles
the p of *surprendre* in cipher line 5. There is another p at the
start of *pasant* later on line 8. I propose **D6** in place of
**SIG6** here only. This gives *prudence* using Kvant's existing key.

Run `python f24/check_prudence.py`. The scan uses each of the two
keys with its own transcription, one letter per position, without
crossing lines. Across twelve lines the first replay has just one match each
for `enuserez` and `prudenceacoustumee`. The second has one each for
`enuserec` and `drudenceacoustumee`.
The last scan changes only the initial of *prudence*. To inspect the
evidence run `python f24/check_prudence.py "$work"` after fetching
the same two JPEGs as for the royal sign. The bottom of `prudence.png`
compares the candidate p with those in *pasant* and *surprendre*.

The sense is “You will act in this matter … [with] your customary
prudence.” I tentatively expand the middle of clear line 7 as
*p[ar] v[ost]re*. I cannot assign those words to individual signs.
Compare Henri IV’s *user de votre prudence accoustumée* on 9 February
1591 ([Xivrey III, p. 337](https://archive.org/download/recueildeslettre03henr/page/337/mode/1up)).
The second half of clear line 7 also appears to include *passant*
before *ceste*, consistent with cipher *pasant*. I leave item 77 open.

The start of line 8 in Kvant’s transcription invites *nom*, as in
*bon nom et réputation* ([Xivrey I, p. 47](https://archive.org/download/recueildeslettre01henr/page/47/mode/1up)).
I checked both printed pages. The phrase is possible French, but
the other transcription gives r at the second sign, the n at the end
of cipher line 7 is disputed, and the clear text reads *bonne* before
the box. Neither transcript establishes *vous* at position 4. Leave
the box unresolved. These are partial recoveries inside two composite
spans. I have kept the published span count unchanged.

## 13 December 2026 · A possible word sign before en on f. 24r

I propose **[?vous]** at cipher 5.32 and 8.4. The first site has a
clear counterpart in item 52. The second would put the start of the
next clause at the fourth sign of item 74. The evidence is local.

1. The [first pass](f24/test_D/f24_pass1.txt) distinguished a large
   looped form `Sz` at 5.31 and 8.4. Its comment on line 5 also allows
   `3h`. The [arbitration](f24/test_D/f24_portion_final.txt) normalizes
   `Sz` to `3h`. In the filed transcription both forms give o. The
   change from 5.31 to 5.32 follows the extra n earlier in line 5.
2. In Kvant's transcription the corresponding signs have **different**
   labels, `CG` and `C3`. Each is followed by an epsilon and three
   dots. The clear lines 5 and 7 both begin with an abbreviated
   *Vo[us] en*. Compare the long downward return after the o in both
   places. In line 7 it meets the descender from *fault* above.
3. With the same proposed expansion at these two sites alone,
   Kvant's key gives `ie [uous] en ai` (5.30–36) and
   `nom [uous] en userec` (8.1–12). See the preceding check for the
   final c/z. Dudout’s transcription lacks the three dots after the
   epsilon at 5.33, so that version cannot give the entire first
   phrase without restoring n.

This leaves **8.1–3** between the line break and the proposed pronoun.
It strengthens the case for considering *nom* separately, but the
alternative *nrm*, the crossed last sign of line 7 and the clerk's
*bonne* all remain problems for *bon nom*. No spelling has been
supplied inside the box.

### Shape check and counterexample

Run `python f24/check_vous.py` for the context lists. To compare
[the signs](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f29/4490,0,4200,2800/max/0/default.jpg)
with [the clear lines](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f29/4990,2510,3430,1810/max/0/default.jpg)
use the JPEGs from the royal check and run
`uv run --no-project --with opencv-python-headless python f24/check_vous.py "$work"`.
The top row of `vous.png` shows the two proposed signs, the first
pass's 3.30, then the o in *voulu*, *acoustumee*, *contre* and *importe*.

Take the nearest connected component over 125 pixels by centroid.
For each of five ink thresholds, measure the mean horizontal pixel
position in its bottom fifth, relative to the component’s left edge
and divided by its width. The two candidates have a low return to
the left (0.176–0.192) and widths of 41–46 pixels. The four ordinary
o controls give 0.346–0.407 and widths of 22–27 pixels. These are
selected examples from the same image. The measure was chosen after
inspection. An exploratory whole-page comparison of resized components
at threshold 95 placed 8.4 at rank 29 from 5.32 and 5.32 at rank 3
from 8.4 among 453 other components.

The low return alone would also admit 3.30 (0.134–0.137), which has
a tall straight shaft beside the loops. The first pass also labels
8.34 and 9.1 as `Sz`. Even the pair `Sz e` occurs again at 8.34–35.
None of those three contexts independently supplies *vous*. I would
keep the two proposed expansions marked, without changing the key
for `Sz`, `3h`, `CG` or `C3` generally.
