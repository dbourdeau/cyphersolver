# Matignon's Cipher-1, 1584: BnF fr. 15568 ff. 151r-152r (catalogue 2840) and fr. 15567 f. 24 (catalogue 2838)

Status: read in part, open avenues

Four letters in one cipher. All four are in Vincent Johansson's transcription (assisted by Google Gemini), files in `johansson/`:

| Letter | Issue | Words exact | Share | State |
|---|---|---|---|---|
| fr. 15568 ff. 151r-152r, June 1584 (cat. 2840) | #4911 | 738 of 777 | 94.98% | read in part |
| fr. 15567 f. 24r, received 15 January 1584 (cat. 2838) | #4912 | 124 of 128 | 96.9% | read |
| fr. 15567 f. 54r-v, 29 January 1584 | #5191 | 237 of 256 (236 by the key alone) | 92.6% | read in part |
| fr. 3255 f. 85r, no date | #5192 | 99 of 102 | 97.1% | read, from the decipherment of the time |
| all | | 1198 of 1263 | 94.9% | |

The folder stays read in part because of f. 54 and ff. 151r-152r. Words with one u or v missing (pouoict, mauais, ouert, trouez, troue, trouer three times) are holes, like suire. The text of f. 54 is as sent; five doubted places are listed first under "Transcription doubts". **No person has checked this work.** Earlier states (Brice Dudout 373 of 689 words on ff. 151r-152r, Viktor Kvant 106 of 114 on f. 24, the tests E1 and E2) are told in the sections below, which keep the wording of their time.

## Two more letters: fr. 15567 f. 54 and fr. 3255 f. 85 (29 December 2026)

Vincent Johansson, assisted by Google Gemini, issues #5191 and #5192 (MIT licence for the transcription, key and text). An AI agent for the maintainers replayed both with its own script: the posted raw texts come out letter for letter.

**F. 54r-v**, Matignon to Henry III, Bordeaux, 29 January 1584. The letter begins and ends in clear; 24 lines are in cipher. A gentleman whom Matignon pays goes to La Rochefoucauld and to Brantome, La Morye, Preaulx and du Bourdet for the king of Navarre: an enterprise on Perigueux, which Brantome proposed. The churches are to meet at Montauban on 15 March. Segur has in hand no more than a hundred thousand ecus.
- Compared with the scans (Gallica views f60 and f61) sign by sign in the review: f. 54r lines 1-2 and f. 54v lines 1-3. The other lines were not. The facing letter, f. 55r, was not opened in the review.
- The 19 holes are fifteen slips of the clerk, one unknown sign, one abbreviation, one doubled article and one name code (`words_f54.tsv`).
- *a la cousture* is a place (La Cousture) or a slip for *a la coustume*. *le posse au mal* is doubtful in the translation.

**Fr. 3255 f. 85r**, no signature and no date; the cipher and Tomokiyo's list point to Matignon in 1584, so "probably". The enterprise on Perigueux again: the writer has been asked not to name the persons, and d'Aubeterre has let slip a word of serving the king of Navarre.
- A hand of the time wrote the decipherment between the lines. So the method is *read from existing decipherment*; the author claims no first reading. `johansson/gloss_f85.tsv` has that decipherment.
- Compared in the review (view f88): the signs of line 3, the glosses of lines 1, 3 and 9. The gloss is wrong in places (*me* for *de*, *monmyeur*). Lines 13-16 were not looked at.
- *nai deu aultrement* is not clear.

**Glosses against the holes, ff. 151r and 54r (30 December 2026).** An AI agent for Brice Dudout looked at every hole of the two pages on the scans, by a rule fixed before the count (`dudout/glosses_3012/`). A word of the gloss counts if it stands above the signs and gives the whole word.
- F. 151r: 18 holes, none filled. The gloss over *fesoin* repeats the slip and stops early (*fesoi*); over *pouoict* it has only *po*. The other 16 have no gloss. The letter stays at 738 of 777 (94.98%), by the key alone and with the gloss.
- F. 54r: 14 holes, one filled: *lequel* (l. 1). Over *uu* (l. 17) the gloss has *vu*, the same slip. The other 12 have no gloss. The letter goes from 236 to 237 of 256. F. 54v was not looked at.

**The plain oval is h.** It stands six times under a gloss *h* on f. 85r. So *c[?]eual* on f. 151v l. 9 is *cheual*, and ff. 151r-152r gain one word.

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
- Corrected: the letter of ff. 151-152 is **from** Matignon's side. The docket on f. 152v names him; the PR description
  had "to".

## Document
- BnF, Manuscrits, Français 15568 (Harlay 329 (8), 1584 April-December), ff. 151r, 151v, 152r; Gallica ark
  btv1b9063927n, view = folio + 8 (view 159 right = f. 151r, view 160 left = f. 151v, view 160 right = f. 152r,
  view 161 lower panel = f. 152v, endorsement). Source gallica.bnf.fr / BnF.
- Endorsement f. 152v: "M. le mar[esch]al de Matignon … 1584" (probably "en juing", see docket comparison below). Writer side:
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

## Open (state of November 2026)
- Second, independent reader for the reading_review (current: integration review of PR #709, an AI agent, grade B;
  no person has checked the work).
- 6 p/m, ſ with filled loop (Pr), □, 4 with stem (q or u), the group + # +.

## Transcription doubts

The first five are proposals of the review of issue #5191 (AI agent) for f. 54. None is applied. With all five, 240 of 255 words (94.1%) would be exact. A second person or session should look at the signs without knowing the words.

- `4` and `iT_x` (f. 54r l. 12 sign 30, l. 13 sign 10) - read: g and open; checked: image, decode; the two signs look the same, a 4 joined to a crossed foot with a double bar, and both stand where *quilz* wants z
- `a` (f. 54v l. 2 sign 5) - read: y (*may*); checked: image, decode; it looks like the l of *peult* on the same line, so *mal*
- missing sign (f. 54v l. 3 after sign 22) - read: *monferant*; checked: image, decode; a clear f (= r) stands there, so *monferrant*
- `dc` (f. 54v l. 3 sign 34) - read: a, doubled; checked: image, decode; the sign is struck through by the clerk, so it is no word
- `QUI` (f. 54r l. 1 sign 27) - read: *lequil*; checked: image, decode; the gloss of the time has *le*, the que sign, *l* = *lequel*, so the word counts by the gloss (30 December 2026). The sign itself has the shape of `QUE` (f. 54r l. 3 sign 5, l. 10 sign 8, l. 17 sign 6), not of `QUI` (l. 19 sign 17); if a second reader agrees, the key alone gives *lequel*. The transcription is not changed Blind check (30 December 2026): 27 crops of single signs of f. 54r, mixed, rule hashed before, read by a new model reader who grouped identical signs without being told the words. The series is valid (25 of 26 witnesses placed with their own kind; all 7 QUE and both QUI right). Sign 27 was put in the group of the seven QUE and in none other, so its shape is that of QUE, not of QUI. If the sign is filed as QUE, the key alone gives *lequel* and the f. 54 count by the key alone becomes 237 of 256, the same figure as with the gloss. One model reader, no person; the filed `QUI` is not changed here.

## Doubts of the first transcription (November 2026, kept as history)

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

- f. 54r-v: the five places of "Transcription doubts", and the lines not compared with the scan - blocker: workable; a second reader compares the signs with Gallica views f60 and f61
- f. 54r-v: twelve slips of the clerk, one abbreviation and one doubled article - blocker: illegible; the signs are clear and give no whole word
- f. 54r l. 18: one name code (OV2) after *Mr de* - blocker: no-key-material; it stands once in the four letters
- ff. 151r-152r: 39 of 777 words (clerk's slips, *le* doubled before the royal sign, one blot, one abbreviation) - blocker: illegible; the signs are clear and give no whole word; `johansson/words_f151.tsv`
- f. 24r: *nom* (l. 8, the clear text has an empty box there) and three words spoilt or doubled - blocker: illegible; no other copy known
- f. 85r: three words with a slip of the clerk - blocker: illegible; the gloss repeats or passes over the slips

## Gaps before 29 December 2026 (kept as history)

- f. 151r-v: sign 6 reads p or m by context. Either it is a homophone or there are two shapes that we do not
  separate. Blocker: transcription. A shape atlas of 6 / 6^ from the full-size images is needed.
- f. 151r-v: Pr (ſ with a filled loop), □, 4 with a stem (q or u), and the group + # + (read *de Navarre*, probable).
  Blocker: no key material. The gloss over □ (f. 151r l. 3) gives *ue/ne*, but this does not fit □'s other
  occurrences.
- f. 151r ll. 1-4, 10-22 and f. 151v ll. 1-6, 10-27: 230 unresolved words. Blocker: transcription. Confusable shapes
  are 6/6^, ſt/ſ, ρ/ꝩ, e/ʒ.
- f. 24: 7 of 119 items are holes in the second version (`f24_v2/`): the marks at the opening and at the end, *[nom?]*,
  *[votre?]*, and items 87 and 96, which are probably parts of the z sign; the glosses over ll. 3-8 and the facing address
  leaf are not transcribed. Blocker: workable.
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

## 13 December 2026 · Comiac en Quercy on both faces of f. 151 (#2840)

**R03.22–33 already spells Comiac en Quercy under the filed key.**
The word sign `Dp` contributes the first three letters of *Quercy*.
Reading it separately as the conjunction *que* had left the place
split in the [marked text](texts/reading_marked.txt). The same name
can be recovered on V23 using a distinction between two forms labelled
`y` and Kvant's existing observation about plain 6.

| Site | Filed signs | Literal | Reading proposed here |
| --- | --- | --- | --- |
| R03.22–33 | c 3h 8 7 4 c e n Dp f c a | comiacenquercy | Comiac en Quercy |
| V23.19–32 | c 3h 6 7 4 c e n y z e f c a | copiaceniuercy | Comiac en Quercy |

In context the recto names the castle. The verso says *se sont
saisiz de sa maison de Comiac en Quercy* (“have seized his house at
Comiac in Quercy”). Keep *maison* conditional on the same change
from p to m at V23.11 as at V23.21. I leave the extra e before
Comiac at R03.21 and the text immediately after Quercy unresolved.

### A long return for q

I examined every occurrence of lower-case `y` in the R and V rows
of [Dudout's transcription](texts/transcription.txt). Four have a
broad loop under the descending stroke, returning to the right before
sweeping left. The others end with a short stroke or dot. V23 itself
has both forms. Compare position 5 in *saisiz* with position 27.
The [first verso pass](texts/v_pass1_V16-29.txt) already remarks on
the unusual lower loop in this line.

| Long form | Filed output | With looped y = q |
| --- | --- | --- |
| R26.34–38 | iuand | quand |
| R33.40–45 | iuatre | quatre |
| V14.12–15 | iuoy | quoy |
| V23.27–32 | iuercy | Quercy |

All four are followed by u, twice written X and twice z. None of
the twelve short forms is followed by u. No other sign in these four
words needs changing. R26 had already been read as probable *quand*.
At V14 the larger span gives *à quoy il*. For the noun following
*quatre* see the page turn below. These are manual comparisons made with candidate
words in view. The sixteen images are a check on a proposed split,
not a held-out test.

### Checks on the identification

- [Kvant's V23 ledger](contributor_tydverk/reading_f151v_words.tsv)
  explicitly suggests Comiac en Quercy for a 14-sign gap. His
  [shape review](contributor_tydverk/relabel_checks.md) distinguishes
  the plain 6 used for m from the roofed p. The two plain forms in
  *maison* and *Comiac* on V23 have much the same open top. The
  script only tries m at those two positions. It leaves other 6
  signs alone.
- The [Occitanie heritage inventory, IA46100374](https://inventaire.patrimoines.laregion.fr/dossier/IA46100374)
  identifies the castle and seigneury of Comiac with the Hébrard
  de Saint-Sulpice family. V26.38–44 and V27.1–5 give literal
  *saintsuplice* across the line break. Kvant also identifies that
  name at V21. Dudout's R03.47–52 plus R04.1–6 gives *ssintsuplice*,
  so *[?saint Suplice]* is a plausible reading there. I cannot
  establish the preceding title or the individual's identity. The
  inventory supports the association and does not date the seizure.

### Replay and crops

Run `python comiac.py` here to compare the [key](key.tsv) and the
six proposed local changes. The script checks the list of y positions
against the transcription. Its shape calls are recorded explicitly.
It finds the continuous place name on R03 alone before the changes
and on R03 and V23 afterwards. To inspect the calls, use Pillow and
the following three details. The y sign is centered in each panel of
`ys.png`. Numbers start at one and count even the separator labels.

~~~sh
work=$(mktemp -d)
base=https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n
curl -fsSL "$base/f159/4824,0,4824,4400/max/0/default.jpg" -o "$work/r151.jpg"
curl -fsSL "$base/f159/4824,3900,4824,2800/max/0/default.jpg" -o "$work/rlow.jpg"
curl -fsSL "$base/f160/0,0,4800,6400/max/0/default.jpg" -o "$work/v151.jpg"
python comiac.py "$work"
~~~

Source gallica.bnf.fr / BnF, Français 15568,
[recto](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f159.item) and
[verso](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f160.item).
No changes to the original readings, their denominators or prior tests.

## 13 December 2026 · Four battles before surrender (R33–V01)

The proposed q at R33.40 lets us join two previously separated
readings. I read the end of the recto and start of the verso as

> il faudra donner quatre | batailes auant la rediction d’iceles

That is, “it will take four battles before they surrender.” The
vertical stroke here marks the turn of the leaf. The antecedent is
probably the towns mentioned on R31. This is a prediction reported
in the letter. I have not established who made it or whether the
number was meant literally.

### How the readings meet

[Dudout's marked text](texts/reading_marked.txt) already suggests
*faudra donner*. [Kvant's V01 ledger](contributor_tydverk/reading_f151v_words.tsv)
gives literal `batailes` but marks that first group as a gap. It
then accepts *auant la rediction diceles*. The following changes
reconcile the two readings without inserting or skipping any signs.

| Filed positions | Evidence | Result |
| --- | --- | --- |
| R33.26–33 | At 31 use D from the [second pass](texts/r_pass2.txt). The [first pass](texts/r_pass1.txt) and filed text have Dp. | il faudra |
| R33.34–39 | Count the two parallel strokes at 37 as n, as in Kvant’s SLH. | donner |
| R33.40–45 | Read the looped y as q. | quatre |
| V01.1–8 | The double-barred stem at 4 gives a under Kvant’s DBL. | batailes |
| V01.9–13 | The same form at 9 gives a again. | auant |
| V01.14–31 | No changes. | la rediction diceles |

Compare R33.31 to R33.8 in *a dict*. Both are compact diamonds.
The word sign at R33.6 has a long curved return. The distinction
changes `fauquera` to `faudra`. For the double strokes and barred
stem see the [two keys compared](contributor_tydverk/key_comparison.tsv).
The initial of V01 looks like a stem with a small open bowl, as
expected for Dudout’s rho and Kvant’s D9 here. I preserve the single
l in *batailes* and the i in *rediction*.

The same two readings help at the castle passage. Count both pairs
of slashes in R03.1–8 as n to get **tiennent**, as in Kvant's
[recto reading](contributor_tydverk/reading_words.tsv). Use a for
the barred stem at R03.48 and **saintsuplice** now agrees letter
for letter across R03–04 and V26–27. This increases my confidence
in the identification above without resolving the preceding title.
I have not changed all occurrences of either sign throughout the key.

### Independent context and replay

In [Navarre’s 10 May 1584 letter to Henri III (2)](https://fr.wikisource.org/wiki/Recueil_des_lettres_missives_de_Henri_IV%2F1584%2F10_mai_%E2%80%95_Au_Roy%2C_mon_souverain_seigneur_%282%29)
the discussion of Bellièvre leads to the proposed return of the
towns held as guarantees, pay owed to the garrisons, then calls for
justice after the violence near Puymirol. Compare R31, V02 and
V03–04. That convergence supports the historical setting. It supplies
neither the number of battles nor a date for this cipher.

Run `python page_turn.py` here. The script checks both passes by
counting back from the end of R33, since they divide earlier groups
differently. It replays the proposed readings against Dudout's labels
and verifies all 31 initial positions against Kvant's separately
labelled V01. The result for V01 matches under both systems after
the two changes from s to a. With the images downloaded for
`comiac.py`, run `python page_turn.py "$work"` for `page-turn.png`.
The top strip shows the start and end of R33, the next shows V01,
and the three details below are R33.6, 8 and 31 in that order.
This is a comparison after reading the material. Existing scores
and frozen files stay unchanged.

## 13 December 2026 · The title before Bellièvre on f. 151

I propose **□ = M.r (Monsieur)** at R17.7 and V02.4, and probably
at R03.43. Positions count every label in Dudout’s filed transcription.
The check comes from another letter in the same cipher.

### What the contemporary reader wrote

Compare fr. 15567 f. 24, cipher lines 10–11, with clear line 9
below them. [Kvant’s alignment](contributor_tydverk/f24_word_alignment.tsv)
has “M.r de” against two diamonds at span 98. In the image the first
outline is a large hollow box with a horizontal top. A smaller pointed
diamond and an epsilon follow. [Dudout’s line 10](f24/transcription.txt)
already distinguishes all three at 34–36 as `sq D e`. The last two
give *de*, leaving the box for *M.r*. The r and e of *Belieure*
are on the next line, before *et moy*. Kvant's spelling in the
[clear text](contributor_tydverk/f24_clear.txt) has two l’s.

### Transfer to fr. 15568

- R17.7–22 gives **M.r de Belieure et [m]oy**. The sequence after
  the box reads *debelieureetpoy* in the filed key. Read plain 6 at
  R17.20 locally as m, as proposed elsewhere by Kvant. The other
  letter has exactly this pair of speakers. The following verb is open.
- V02.4–19 gives **M.r de Belieure feict** with Kvant’s D9 for b at
  V02.7. His stream has UNK at the box and starts two signs later
  than Dudout's. The first b has a small bowl, unlike the fork of
  the f in *feict* on this same line.
- R03.43–R04.6 probably gives **M.r de Saint Suplice**. Both recto
  passes include a 3 at R03.46. I see epsilon followed directly by
  omega, just as in Kvant’s `DIA EPS CAPOM`. Dropping the extra u
  and using DBL for a gives the name checked above. The small writing
  above the box remains ambiguous. This does not identify which
  family member was meant.
- V13.18 after *maladye de* could stand for *Monsieur*. The next
  sign gives *le roy*. The clause boundary and identity are uncertain.
- R17.42 inside *fai?t* is much smaller and dark. The second pass
  records a question mark. Exclude it from the title proposal and
  leave its value open.

Run `python square.py` for the six contexts across both manuscripts.
The tests check the transcription and proposed substitutions. The
shape judgments require the images. In the same shell as the Comiac
crops above, add the following two details from Gallica / BnF and
inspect `$work/square.png`. Both keys and the published counts stand.

~~~sh
f24=https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f29
curl -fsSL "$f24/4490,0,4200,2800/max/0/default.jpg" -o "$work/mat.jpg"
curl -fsSL "$f24/4990,2510,3430,1810/max/0/default.jpg" -o "$work/plain.jpg"
python square.py "$work"
~~~

## 13 December 2026 · Three waves as a syllable on ff. 151–152

Try **≋ = par**. Both [keys](contributor_tydverk/key_comparison.tsv)
treat the triple wave as null. Dudout already supplies [par] in
*particulier* in the [marked text](texts/reading_marked.txt).
At R17 the same sign between *moy* and *lions* gives a verb.
Together with the box check above, this gives **M.r de Belieure et
moy parlions au roy** (“Monsieur de Bellièvre and I were speaking to
the king”). The proposed identification of this king as Navarre
still depends on the group after the royal sign.

### All ten filed zz sites in this letter

Run `python waves.py` here. The comparison varies only the waves
between the two columns. The last column names other assumptions
shared by both trials. The script uses the filed positions, counts
separators, and checks that the inventory matches. The sites were
read together and are exploratory. No independent test score follows.

| Site | Null | par | Other assumptions and limits |
| --- | --- | --- | --- |
| R12.36 | montleetdi | montparleetdi | plain 6 as m. With R13 opening c PP, *m’ont parlé et dict*. |
| R17.23 | moylionsau | moyparlionsau | plain 6 as m |
| R18.18 | laoleet | laparoleet | looped Pr as l, compare R17.12. The preceding verb is open. |
| R22.33 | plusticulier | plusparticulier | no change elsewhere |
| V13.22 | leplus?aultque | parleplus?aultque | probable *parle plus [h]ault que de coustume*. Ink damage at the initial. V14.1 needs m in *coustume*. |
| V16.38 | malceul | malparceul | plain 6 at 35 as m. Fragment only, ending unclear. |
| V17.23 | mescemis | mesparcemis | plain 6 twice as m. Possible *[mes]mes par ce mis[érable]*. Surrounding text uncertain. |
| V27.6 | ouilmemande | parouilmemande | plain 6 at 11 as m. After Saint Suplice, *par où il me mande*. The shorter reading is grammatical too. |
| V30.35 | sonti | sonparti | compare two waves in *du* at 27 with three before ti. Kvant has WAV2 at the latter and gets uti. The earlier verb remains open. |
| H1.16 | amisde | aparmisde | plain 6 as m. *A permis de* would require per. This is a possible extension or spelling problem. |

The new verb on V13 supports a boundary after the square. A
provisional sense is “since Monsieur’s illness, the king [of
Navarre] speaks louder than usual.” *Monsieur* as a standalone
title remains a hypothesis. No personal identification or date
is assumed.

### Comparison with the other manuscript

In fr. 15567 f. 24 L08–09, join Kvant’s items 78–80 across the
line break. His signs give *pasant par ceste uile* with this value.
Compare the end of clear line 7 and start of 8. I read *passant*
followed by a p with a long return for *par*, then *ceste ville*.
The [filed alignment](contributor_tydverk/f24_word_alignment.tsv)
instead gives *en ceste ville* in the clear and leaves *pasant*
unmatched. Compare also cipher L06 after *auertir*. Dudout has
`zz c e` where Kvant has a different segmentation. Clear line 5
looks like *pour ce* or an abbreviation before *ce*. I leave L06
open. Neither the opening marks nor every WAV3 label in f. 24
can safely be assigned this value.

For the image check, keep the five details from the Comiac and
square commands above and add the right leaf of view 160. The
small tick in each strip of `waves.png` marks the comparison site.
The ten strips from fr. 15568 come first, then two pairs from
fr. 15567. Source gallica.bnf.fr / BnF. No change to either key,
the original transcriptions or the reported scores.

~~~sh
base=https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n
curl -fsSL "$base/f160/4800,0,4800,3000/max/0/default.jpg" -o "$work/h152.jpg"
python waves.py "$work"
~~~

## 13 December 2026 · What follows the conversation at R17

The same four signs **c 4 tt e** occur exactly twice across the
filed text, including line joins. Both recto passes agree. They
give literal **Cale**. The second occurrence links the subject of
the conversation to a warning immediately before the writer replies.

| Positions | Reading | Limits |
| --- | --- | --- |
| R17 end and R18.1–6 | *su[r] le fai[?]t du Cale* | Second pass f for r in *sur*. The small dark sign remains open. |
| R23.17–44 and R24.1–2 | *ie n’entreprince rien contre le Cale* | SLH as n at R23.19. Retain c in *entreprince*, probably *entreprinse*. |
| R24.3–29 | *ou aultrement ie m’ataquerois a luy* | Plain 6 as m at 11 and 17 and DBL as a at 20. Dp at 21 supplies the whole syllable que. |
| R24.30–41 | *ie luy feis res…* | The next word is already supplied as *response* in the marked text. The p is problematic at the join. |

Provisional sense of the reported request and response, with the
uncertain intervening words left out and spelling normalized in English:

> … that I undertake nothing against Le Cale, or else I would be
> taking him on. I replied to him …

The switch to *ie luy feis* supports a change of voice. The first
*luy* might refer to the person making the request. I cannot settle
that pronoun, or the subject before *la parole* at R18. The word
*Cale* here names the apparent object of action.

### Historical candidate for Cale

Three pages of Berger de Xivrey’s edition of Henri IV’s *Recueil
des lettres missives*, vol. I, give a specific reason to test
**Le Casse**.

- [Printed p. 543](https://archive.org/details/recueildeslettre01henr/page/543/mode/1up)
  puts *le fait du Casse* and the return of the castle of Comiac
  belonging to the sieur de Saint-Sulpice in the same letter from
  Navarre to Matignon. The editor places it under 19 July 1583.
  This independently supports the association of place and title
  at R03–04. The report of restitution predates the cipher and
  cannot establish who held Comiac in 1584.
- [Printed p. 654](https://archive.org/details/recueildeslettre01henr/page/654/mode/1up)
  in the first letter under 10 May 1584 mentions Bellièvre and
  asks that Navarre himself be allowed to punish Le Casse.
- [Printed p. 659](https://archive.org/details/recueildeslettre01henr/page/659/mode/1up)
  in the second letter explains why having someone else undertake
  that task would diminish Navarre’s authority. Matignon is named.
  This fits the reported warning, though it does not date the
  conversation or establish its exact wording.

The difficulty is the repeated tt. Its crossed stems look much
like those of the l in *le* just before the second name. I have
no independent basis to assign ss to that sign. Preserve *Cale*
in the replay and keep the historical identification conjectural.

Run `python cale.py` here to compare the passes and the four local
changes. Use `python cale.py "$work"` with the Comiac downloads to
inspect R18 and R23–25 in `cale.png`. For the printed pages:

~~~sh
for page in 543 654 659; do
  curl -fsSL "https://archive.org/download/recueildeslettre01henr/page/$page/mode/1up" -o "$work/print-$page.jpg"
done
~~~

## 13 December 2026 · A long falling stroke for qui

The reply on R25 contains a long stroke falling from upper left
to a loop at lower right. Try **qui** as a single unit, distinct
from both the compact d diamond and the curled sign for que.
The next sign supplies l in *qu’il*. At R02, V03, V17 and V24
the same mark stands before other letters. Those four examples
help decide where the word sign ends.

### The reply

My trial for R25.6 through R26.3 is *que ie seroys tre[s] mary
qu’il eust ceste opinion | mais* (“that I would be very sorry if
he held that opinion, but …”). The bar marks the change of line.
Dudout already supplies *opinion, mais* in the marked text.

- At R25.18–19 I tentatively combine `6 o` as the linked pair
  `oo` for s. Compare the thin horizontal link at R25.9. Here
  the left end rises higher. This is the weakest part of *tres*.
  The following plain 6 at 20 has the longer rising stem and
  gives m in *mary*, under Kvant’s local plain-6 proposal.
- At R25.24 the long falling sign is followed by `tt e X oo M`,
  giving *qu’il eust* with no supplied letters.
- At 41 the two rising slashes run through a small oval. Read the
  strokes as SLH for n provisionally. At 42 the second pass calls
  the sign I. Its two horizontal bars fit the capital I for m in
  [the chart comparison](contributor_tydverk/key_comparison.tsv).
  The next line begins *ais*. At R28.20–25 DBL as a and 6 as m
  join the marked fragments *is mais* as *iamais*.

### Inventory in the four image details

Twelve of these marks are filed as D, one as o. The table gives
the string after the local changes in [qui.py](qui.py), with
spacing for readability. No blanket replacement of D is justified.
R26.38, also filed as D before tt, is compact and ends *quand*.

| Site | Reading | Check or limitation |
| --- | --- | --- |
| R02.53 | qui tiennent | joins R03 with both SLH signs as n |
| R25.24 | qu’il eust | see above |
| R32.1 | qu’ilz ont resolu | after *ains au contraire* |
| V03.6 | qui ont este faictz | filed o, followed separately by 3h for o |
| V09.21 | qu’il montera a | plain 6 as m, DBL as a. The next group resembles *cheual* but the h is uncertain. |
| V10.14 | qui lua | Kvant suggests *qui luy*. Final vowel unexplained. |
| V11.34 | qu’il le | next verb uncertain |
| V17.1 | qui sont | followed by *pres de luy* |
| V17.38 | qui le | short fragment only |
| V24.8 | qui m’a | plain 6 as m |
| V27.33 | qu’ilz estoient | joins V28.1–3 |
| H1.38 | qu’il pretends | joins H2. Kvant suggests *qu’il* for DIA HSH. The final s may belong to *s’estre*. |
| H4.31 | qui y | difficult. Kvant reads *d’y*. The image matches the long form, but the syntax needs review. |

### Reproduction

Run `python qui.py` here for the text checks. For the visual search,
use the three Comiac crops and the h152 detail from the waves test.
With the same temporary folder, run

~~~sh
uv run --no-project --with opencv-python-headless==5.1.0.95 python qui.py "$work"
~~~

The optional pass lists components by lower-right corner at three
grey thresholds. It filters by width, aspect and correlation of ink
coordinates. Two marks (R25 and V27) each produced two nearby
endpoints at different thresholds, leaving 13 distinct strokes in
the 15 reported hits. Inspect `qui.png` for the visual assignments
and four comparison strips. The thresholds were selected while
inspecting these pages. This can miss faint or joined marks. It
does not provide a blind validation or a count beyond these details.
Both contributors’ keys and scores are preserved.


## 13 December 2026 · The towns and the audience for the prediction

I propose the following partial joins immediately before *il faudra
donner quatre batailes*. A vertical bar indicates a line break. The
ellipsis between *le* and *a quelques ungs* keeps the speaker open.

> … nule uoulo | nte de rendre les uiles de seurete, ains au contraire
> | qu’ilz ont resolu de les […]
> et a ce que a dict le […] a quelques ungs, il faudra donner quatre
> | batailes auant la rediction d’iceles.

The writer reports **no willingness to hand back the towns held as
guarantees**. Then, according to what an unidentified speaker told
**a few people**, four battles would be needed before the towns
surrendered. This links the prediction to the towns more closely.
It does not establish whether the writer shared the prediction.

### Which signs support the joins

- R30.39, the parallel strokes, gives n in *nule*. Take R31’s initial
  three dots as n to finish *uoulonte*.
  The preceding `que ilz` still lacks a finite verb in this reading.
- R31.20–33 in the filed sequence is `D e e 6 w W s W X f e M e ±`.
  I see the diamond and epsilon, then one omega, the small e, X
  and the f-shaped r. Follow [pass two](texts/r_pass2.txt) exactly
  here, dropping filed positions 22–24 and 27. This gives *de seurete*.
  Use DBL at 33 for the beginning of *ains*. The discussion of the
  towns in the letter of 10 May cited above is a parallel. The scan supplies the
  sign count.
- On R32, transfer the long *qui* from the preceding test. The plain
  4 at 22 gives g under Kvant’s P4, as distinct from the crossed 4
  at 24. This gives literal *fien guader*. A sense like *bien garder*
  fits but would require a different initial at 18 and another r.
  Keep it open.
- At R33.3 and 17 try DBL for a. The second pass groups R18.9–11
  and R33.14–16 alike as `6 3 n`, both just after *le*. Compare
  their high joining strokes before the three dots with the
  separated forms at R25.1–3. This may connect the speaker before
  *la parole* to the one before *a quelques ungs*. It does not
  decode the group. The filed R33 even has the same labels as
  the start of *ponce* at R25.
- R33.17–25 gives **a que l que s u n g s** in the trial. Compare
  the curled descenders at 18 and 20 with *que* at 6. The second
  has an open head. The first pass calls 20 Y and the second 3h.
  I propose Q9 there, retaining the filed n at 23 and reading the
  plain 4 at 24 as P4. Three dots and a long horizontal
  touching the next s make the division worth checking. The second
  pass groups 23–24 as Q. The word *quelques* depends on the new
  Q9 call, so the audience remains provisional.

Run `python towns.py` for both passes and the local changes. With
the Comiac images run `python towns.py "$work"` for `towns.png`.
The lower strips compare R18, R33 and R25. For the prediction
itself run `python page_turn.py`. All positions refer to the filed
transcription. No change to the keys or counts.


## 13 December 2026 · Thirty to more than six score at Comiac

I propose two numbers in Saint-Sulpice’s report, **trente** and
**six vingtz**. The second is six twenties, or 120. Here is the
trial from V27.19 to V29.8, retaining cipher spellings and line
breaks. The letter reports what Saint-Sulpice wrote. The count
itself is unverified.

> au lien de trente qu’ilz estoi | ent ilz sont a present plus
> de six uingtz dans | sa maison

Taking *lien* as *lieu*, as in Kvant’s ledger, “Where there were
thirty of them, there are now more than a hundred and twenty in
his house.” The link to Comiac comes from *sa maison de Comiac en
Quercy* on V23 and the name across V26–27. No noun such as
“soldiers” appears in the count.

### How to obtain the numbers

1. The [second pass](retest_C/v_pass2.txt) gives `M R e n M e`
   immediately before the long stroke for *qui*. The large return
   with a loop at the left looks like R, compare R at V09.28
   in *montera*. Using this r instead of filed Dp at V27.28
   turns *tqueente* into *trente*. The next word is *qu’ilz*.
2. At V28.25 the filed 3 has no separate sign between epsilon
   and omega that I can see. Follow [Kvant’s independent sequence](contributor_tydverk/transcription_f151v.txt)
   here. His [ledger](contributor_tydverk/reading_f151v_words.tsv)
   leaves a nine-sign numeral open and suggests *cinquante*.
3. For those nine signs read `W 7 6 X 7 n 4 M g3` as
   `s i x u i n g t z`. The fourth sign is the hourglass u,
   the seventh the plain P4 for g. Compare the crossed 4 for a
   two signs into *dans*. Reading *six uingtz* explains the final
   t and z, and needs no insertion inside the numeral.
4. The [Académie’s entry for vingt](https://www.dictionnaire-academie.fr/article/A7V0606)
   records this older construction. [Xivrey I, printed p. 291](https://archive.org/details/recueildeslettre01henr/page/291/mode/1up)
   has *plus de six vingts prisonniers* in another context. This
   checks the phrasing only. The prisoners there are unrelated.

### A b-shaped sign with a possible value x

The proposed x is filed as 6. Look for a short lower bowl attached
to the side of the stem. On R22 the next sign, a capped 6 for p,
provides a comparison. At V28 compare the long open stem in *plus*
with the tighter form in *six*. The shape distinction is subtle,
especially on V16. These seven sites were selected with the help
of the text. Do not generalize to all 6 labels.

| Position | Trial | Additional evidence or limitation |
| --- | --- | --- |
| R04.21 | lieulx et fortz de Rouergue | also use plain P4 for g at R04.36. Preserve the second l. |
| R22.45 | expres | last two letters on R23, after *plus particulier et* |
| V08.26 | deux | follows *reuenche de* |
| V16.43 | ceulx qui sont | joins V17.1, a known long stroke |
| V22.30 | ceulx qui se sont | same ending and another long stroke at V22.31 |
| V28.28 | six | followed by *uingtz* |
| H6.33 | doulx | precedes crossed-out material. Kvant already suggests this word. |

V22.31 gives a **fourteenth** proposed *qui*. The original
13-site search above missed this steep stroke. Widening the upper
height/width ratio from 0.95 to 1.2 adds a hit near (1838, 2158)
on v151. The correlation cutoff stays at 0.91. The change follows
visual inspection and cannot independently confirm the reading.

### Replay

Run `python vingtz.py` here. With the four Gallica details used for
the *qui* test, these commands produce `vingtz.png` and print the
expanded component list. The left strips mark the proposed x sites.
At right compare V27–29, V22 and R04. The assignments are local
and leave the original scores and both keys intact.

~~~sh
python vingtz.py "$work"
uv run --no-project --with opencv-python-headless==5.1.0.95 python qui.py "$work" --wide
~~~


## 13 December 2026 · The assurance and the complaint at V24–26

Try **ss** for a diamond with a descending stem crossed well
below the diamond. The [second verso pass](retest_C/v_pass2.txt)
labels this shape Dx at V24.11 and V25.3. Both are Dp in the filed
stream. Reading them as ss gives *asseura* and *cesser*. These are
two parts of a single statement, followed by a complaint.

> qui m’asseura auoir escript [a] les faire | cesser. Toutefoys de
> cela il [n]a rien este faict car | presentement ie uiens de
> receuoir lres de Saint Suplice …

Provisional sense, taking *lres* as letters following Kvant and
supplying punctuation and accents in translation:

> … who assured me he had written to put a stop to it. Yet nothing
> had been done about it, for I have just received letters from
> Saint-Sulpice …

This follows the request to the king tentatively identified as
Navarre and introduces the reported change from thirty to over
six score. *Les* may refer to the actions complained of on V22.
I cannot tell whom the king wrote to. I have not recovered a
separate copy of the reported letters.

### Comparing the shapes

The new readings are local and were selected with the context
visible. The cross below the diamond is clearer at V25.3 than at
R14.12. Compare all nine strips before reusing a label.

| Site | Trial | Additional changes or reservations |
| --- | --- | --- |
| V24.11 | m’asseura | plain 6 as m. The preceding long stroke supplies *qui*. |
| V25.3 | cesser | follows *les faire* at the end of V24 |
| H7.21 | puisse | [Kvant](contributor_tydverk/reading_f152r_words.tsv) already suggests ss in this gap. Filed D. |
| V18.3 | possede | Kvant suggests the word. Filed ft, but the top is angular like the diamonds. Keep initial p here. |
| R30.33 | aussi | filed dx followed by short y. Dudout already supplies the word. |
| R09.25 | aussi mal ou pis | read 26 as inverted T for i, compare final V30. Read 28 as DBL for a and 29 as w for l, an alternative in pass two. |
| R14.12 | essient | possible spelling in *à bon escient*. Preceding group unclear. |
| R26.33 | open | filed dx has an open, forked head here. Exclude it. |
| R31.4 | de rendre | pass one calls it Dx. The diamond has no comparable long stem. Keep d. |

### What the other edits supply

- V23.33–V24.2 still gives *ien feiz insanze*. Kvant suggests
  *instance*. This leaves the t and the final consonant in doubt.
- V24.16 gives a with DBL. At 28 the form has an extra horizontal
  stroke. Try *[a]* locally after *escript*. The exact link is
  uncertain. No claim about other long 4 signs follows.
- V25.23 looks like three dots then a crossed 4 between the l
  and the long return of r. Both filed readings compress this to
  one label. Show the extra n as supplied. At 37–38 follow Kvant’s
  *car*, where the curly g reads c and DBL reads a.
- V26.9 is m in *presentement*. After *ie* I see one X, 7, epsilon
  and three dots, so omit the extra 3 and 7 at 15–16. The last
  linked pair before the diamond is compatible with oo for s,
  also considered by pass two. Take that pass’s D at 36. This
  joins *de* to *Saint Suplice* with no extra e.

Run `python cesser.py` here for the original and proposed spans.
With the Gallica details used in the *qui* test, run
`python cesser.py "$work"` and inspect `cesser.png`. It shows
V23–26, then the nine comparison strips in table order. The
bottom row shows the dots on V25, the inverted T at the end of
V30 and the V26 verb group. Both keys and scores are unchanged.


## 13 December 2026 · The Comiac report in sequence, V21.12–V30.37

The [alignment](texts/comiac_report.tsv) puts the proposals together
across ten lines, from the first *le sieur de Saint Suplice* here
through the separate notice of La Rochefoucault. Each filed position
appears once in the source column. The 386 labels include 36 local
changes, counting each omitted or expanded source label once. This
is a transcription audit. Neither number measures decipherment success.

### Provisional English reading

Brackets in the translation mark the least certain interpretations.
I have expanded abbreviations and supplied modern punctuation.

> The sieur de Saint-Sulpice sent me word of the raids and [abuses]
> committed by those who seized his house at Comiac in Quercy. I
> [pressed the matter] with the king [of Navarre], who assured me
> he had written to put a stop to it. Yet nothing has been done
> about it, for I have just received letters from Saint-Sulpice in
> which he tells me that where there were thirty of them, there
> are now more than a hundred and twenty in his house.
>
> The sieur de La Rochefoucault has arrived at the side of the king
> [of Navarre], resolved to [follow] his party in all things.

*Sa maison* at V29.1–8 completes the preceding count. The following
*le sieur* begins a new subject. I have no evidence here that La
Rochefoucault took part in the seizure. The reading gives neither a
first name nor independent confirmation of the numbers. Both royal
groups are retained as `leroy hl` in the table. The identification
of the king as Navarre is inherited from the earlier readings.

### New comparisons and remaining gaps

- V21.21–33. After omega and the double-barred stem I see a 7
  directly, consistent with [Kvant’s sequence](contributor_tydverk/transcription_f151v.txt).
  Drop the second filed omega. Keep the dark mark before M as
  conjectural n only by comparison with the clearer name on V26.
  The two open 6 signs that follow the name give *ma mande*.
- V22.9–16. There is a single small e between the omega and the
  underlined m. Follow Kvant’s sign count there. Compare the dark
  sign at 13 with the low bowl of the proposed x in *six*. This
  would give *a[x]ces*, possibly *excès*. The initial is a under
  both keys. The spelling and meaning are uncertain. I have kept
  the filed c for *courses*, where Kvant has a p.
- V23–24. The literal result is *ien feiz insanze*. The translation
  adopts the existing suggestion *instance*, leaving the missing t
  and the z/c problem open. See the crossed diamond and numeral
  checks above for V24–29. The table preserves *lien* for *lieu*
  and the visible uncertainty at the end of *escript*.
- V30.21. A horizontal link survives between two loops, with a blot
  over the left one. Compare the s in *plus* (V28.22) and *maison*
  (V29.6). The nearby r at V30.17 has a higher arch around the
  pair. I propose oo for s. With short y as i this gives *[s]uire*,
  compatible with Kvant’s suggested *suyure* in sense. The expected
  second u of *suiure* is absent. Keep the verb conjectural.

### Reproduction

Run `python comiac_report.py --check` from the target directory.
It checks each span against the filed tokens and key, including
the original token at every change, then compares the resulting
table with the saved version. Without arguments it prints the TSV.
The column of proposed readings retains cipher spelling. Brackets
there flag selected uncertain letters. All changes, including the
unbracketed ones, are listed in the last column. Earlier local
tests remain separate and both source streams are intact.

With the Gallica verso crop from the Comiac commands, run
`python comiac_report.py --sheet "$work"` for `report.png`.
The first two rows compare the names and the possible x. The
last two show the blotted sign and three loop comparisons.


## 13 December 2026 · En or ne in the reported threat, V06–11

I would retain the written order **en** at V07.14–15. Reversing
the signs to *ne* changes what would prompt retaliation. The
surrounding condition now has a possible positive reading.

> … il s’altera for | t et dist que si l’on en faisoit prendre ou mourir
> | un [?] il auroict reuenche de deux. Ce prince a tousiours
> | a ceste heure a la bouche qu’il montera a c[?]eual …

A possible sense is “He became very agitated and said that if
one of them were seized or put to death, he would take revenge
on two. This prince keeps saying these days that he will mount
his [horse] …” The French has no noun after *deux*. The apparent
one-for-two threat is reported speech. Its precise meaning, the
identity of the two and whether anything followed are open.
The preceding complaint about Puymirol is consistent with the
request for justice described by [Navarre on 10 May 1584](https://fr.wikisource.org/wiki/Recueil_des_lettres_missives_de_Henri_IV%2F1584%2F10_mai_%E2%80%95_Au_Roy%2C_mon_souverain_seigneur_%282%29).
That letter is background only. It does not verify the threat.

### Three order checks on one leaf

[Dudout’s reading](reading.md) has *ne* and supplies *le* before
*laissoit*. [Kvant’s ledger](contributor_tydverk/reading_f151v_words.tsv)
recovers *faisoyt* but treats the written *en* as a reversal.
Both verso passes and the filed stream agree on all three pairs
below. The image shows the same two strokes after an epsilon on
V07 and V09, and before one on V11.

| Filed signs | With SLH as n | Context |
| --- | --- | --- |
| V07.14–15 e // | en | si l’on en faisoit … un |
| V09.42–43 e // | en | en followed by V10 *treprent* |
| V11.1–2 // e | ne | *ie* at the end of V10, then *ne luy en uoy grand moyen* |

The last line gives a plausible reaction, “I see little means for
him to do so.” The same line then writes *en* again with an epsilon
and three dots at 6–7. Read V11.11 as the plain 4 for g, distinct
from the crossed 4 two positions later. Plain 6 at 16 gives m.
This is still a reading in context. The sign order alone cannot
exclude a mistake by the encipherer.

### Other local decisions

- V06.33–34. The second pass and Kvant have a single linked pair
  for s. Their reading gives *s’altera*. Compare the forked stems at
  V06.41 and V07.16. Kvant calls both CY. Reading f joins *fort*
  across the break and gives *faisoit* with the filed short y.
- Keep p in *prendre*. The f-shaped r immediately after it is
  visible. Compare the open 6 of *mourir* with the m in *impuny*.
  This leaves the earlier question of whether the act ought to
  remain unpunished unresolved.
- V08.3 is a crossed sign after *un*. It resembles the l two places
  later. I cannot establish a final g or a reason to omit it.
  Use epsilon at V08.22 as in pass two and Kvant. The b-shaped
  sign at 26 gives x as in the numeral comparison.
- V09.21–36 uses the long *qui*, plain 6 as m and DBL as a.
  The dark oval at 32 differs from the plus in *bouche*. Treat
  *cheual* as a guess. V10 still gives *qui lua desolaise* and
  the replay leaves the intervening condition unresolved.

Run `python reuenche.py` for the order checks, the alternative
transposition and the local readings. With the Gallica detail
used for Comiac run `python reuenche.py "$work"`. The upper area
of `reuenche.png` shows the passage. The lower rows compare the
three pairs, two f signs and the unknown after *un*. The prior
transcriptions, keys and scores remain unchanged.


## 13 December 2026 · The request for justice before the threat

The same small loop between two rising strokes occurs at V03.30
and V06.8. Try **n** in both places. The first finishes the
proposed *garnison*. The second gives *ne* before *deuoict
demeurer impuny*. This contrasts with the actual order *en* in
the following condition at V07.14–15.

### Proposed sense, V01.32–V06.30

> On the [request] Monsieur de Bellièvre made to the king [of
> Navarre] … the murders and burnings that took place … the
> garrison of Puymirol, for which the king wished justice to be
> done, something he himself ought to desire … an act … [that]
> should not go unpunished.

This is a fragment. I leave out the unclear links after the first
royal title and before *la garnison*. The latter sign, V03.20,
does not resemble the triple wave proposed for *par*. I cannot
attribute the acts to the garrison from that sign. The second
royal title on V04 lacks the modifier after the first one. The
referent of *luy mesmes* remains uncertain.

[Navarre’s account, Xivrey I, printed p. 657](https://archive.org/details/recueildeslettre01henr/page/657/mode/1up)
describes the demand for justice from La Sauvetat near Puymirol,
a soldier’s death, a fire and deaths in the house. He says the
incident deserves punishment. This is independent context for the
subject and the proposed negative. It neither resolves V03.20
nor establishes what words were spoken.

### Comparison of the slashes

| Filed position and token | Trial | Other readings used |
| --- | --- | --- |
| V06.8 A | ne deuoict demeurer impuny | plain 6 as m at 19 and 26. The preceding sign is uncertain. |
| V03.30 A | garnison | Kvant already gives SLH here. His other signs for the beginning of the word are discussed below. |
| R25.41 D | opinion | previously proposed at the line join before *mais* |
| R30.28 D | iay recongneu aussi | plain 4 at 27 gives g. Read crossed diamond at 33 as ss. |
| R14.10 4 | la main a bon essient | DBL for a, plain 6 for m and the low cross for ss. The strokes are faint. |

Compare the unfilled parallel strokes at V05.28 in *ung*.
These five sites were selected with the contexts visible and
do not establish a general substitution for A, D or 4.

### From the request to the negative

- V01.38–39. Compare the two connected bowls with the s ending
  *meurtres* at V02.39. The [second pass](retest_C/v_pass2.txt)
  explicitly allows oo. It yields *sur lin[s]tance* across the
  break, agreeing with Kvant’s contextual suggestion.
- V02.30–V03.19. The [first pass](retest_C/v_pass1.txt) gives
  one wave group after `6 e`. I see no separate `3 rho` before
  it. The filed r after the double stems completes *meurtres*.
  Join *brule* to *mentz*, then read the long stroke as *qui*.
- V03.23–30. The trial takes [Kvant’s sequence](contributor_tydverk/transcription_f151v.txt)
  for *garnison*. His first three signs P4 C4 IF conflict with
  the filed `4 X 4`. The middle hourglass is particularly clear,
  so this remains a contextual reading. The following *de Puymirol*
  only needs the second 6 as m.
- V04. Vary the overwritten 8 at position 10 to o as suggested
  in pass two and read in Kvant’s stream. Keep Dudout’s *laquele*
  after *faicte*. With Dp as que, `w 4 Dp tt e` gives this directly.
  The two initial articles in literal *le leroy* reflect expansion
  of the royal word sign and are rendered once.
- V05–06. With m for the initial 6, the line starts *mesmes
  deuoict desirer*. Later *ung [?] tres malais acte et [?] ne*
  is incomplete. The plain 4 makes g plausible. I see damage at
  V05.30, and V06.5 resembles the preceding epsilon. *Mauvais*
  is tempting but is not recovered letter by letter.

Run `python impuny.py` for the paired readings and
`python impuny.py "$work"` with the three Comiac crops to produce
`impuny.png`. Below the passage the first five strips follow
the table, then V05.28, the linked pairs and V04.35 in *laquele*.
This comparison leaves existing keys, readings and scores unchanged.


## A second form of qui before l

Run `python bowl.py` to enumerate all eight filed `3h tt` pairs and replay
local readings. With the four image details above (r151, rlow, v151,
h152), `python bowl.py "$work"` writes bowl.png there. The first two
rows follow file order. Compare the lower stroke with V18.2 in the third
row. Ordinary o sweeps left into an open foot. In the first seven examples
the lower stroke appears to return to the upright, forming a small bowl
on its right. R32 is particularly narrow. H6 has the open foot in
*[s]olic[i]ter* (Kvant includes the preceding s). Retain o there.

I propose **qui** for the bowl, alongside the long diagonal in qui.py.
Kvant already suggests *qu'il* in context at R01 and V20. The strongest
check outside the selected pairs is V06.7, filed simply as 3. Its bowl
before the looped n of impuny.py gives *qui ne deuoict demeurer impuny*
without any following l. The shape assignments are visual judgments.
The script checks the transcription and consequences of those choices.

- R01 *[besoin]g qu'il plaise*, with the previous sign taken as Kvant's
  P4. R13 *qu'il pleust a sa maieste*, R15 *et qu'il fault*, R20 *qu'il
  n'y fa…*. R22 *qu'il me prioit* follows the second pass, which omits
  first-pass positions 6–8. R32 *tant qu'ilz pouront* remains tentative.
- V18–20 *possede du tout que s'il n'est desuelope et hors des mains de
  teles gens il ne fault pas esperer qu'il face bien ny [r]ien de bon
  a le seruice du [le roy] et repos…*. The bracketed title represents
  the whole word sign. Roughly, unless he gets free of these people's
  grip, one cannot expect him to do any good in the king's service.
  The identity of the person exercising this influence remains open.

At V19.17 the s completes *gens*, leaving *il* at 18–19. This removes
a second conditional. Read V19.11 as looped l, .14 as P4 and V20.7 as
forked b. Compare V20.13 with the last r of *esperer* above it. Both
have a lower loop but the upper strokes differ, so keep [r] tentative.
The replay uses ss at V18.3, plain m at V19.2, SLH and DBL at V20.11
and .22, and skips the disputed 3 at V18.20 and V20.37. The latter
choice gives *repos*, with the middle vowel still uncertain. All changes
are local to this replay. Source streams and scores are unchanged.

## How much authority to let the prince take (V14.16–V17.40)

Run `python prince.py` to print each local intervention. With the v151.jpg
detail above, `python prince.py "$work"` makes prince.png for inspection.
The two rows of comparisons are centered on the signs indicated by ticks.
Both earlier contributors anticipate parts of this reading, including
*doibt*, *garde*, *autorité* and *laisser*. I propose the following join
to V18. Brackets mark especially uncertain letters or alternatives.

> il me semble que le roy do[i]bt bien prendre ga |
> rd[e] et quele a[u]ctorite il plaira a sa maieste luy laisser |
> prendre estant ce prince tant poulc[e] au mal par ceulx |
> qui sont pres de luy et mesmes par ce mis[e]rable [p|m]in qui le |
> possede du tout …

The sense appears to be that the king should take care how much authority
he lets the prince assume, since those around the prince are pushing him
toward wrongdoing, especially one person who has him entirely in his power.
The syntax around *garde et quele* is awkward. I retain the written *et*.
V14.30 lies under a blot. V14.23 follows pass one (rho, b). V15.42 has
the crossed diamond of V18.3, so ss completes *laisser*. V15.10 resembles
the 8 of *maieste* at .29, leaving literal *amctorite*. The u is an
editorial correction. The proposed e at V15.3 and V17.29 also depends
on context.

The image shows ce followed directly by the capped sign and r of
*prince*, agreeing with Kvant. Omit the doubtful V16.16–17 of both
passes here. After *tant* there are two tall strokes. The second pass
includes P before 3h, and Kvant has FF INT C3. The plus in the replay
marks this restored p. The next group gives *poulcc* or *poulce*
(the second pass allows c e), perhaps modern *poussé*. V17.17 follows
pass two. The two occurrences of *par*, the x in *ceulx* and the two
diagonals for *qui* use waves.py, vingtz.py and qui.py.

**Who is singled out?** Both the main key and Kvant give literal *pin*
at V17.35–37. Compare the small return on .35 with V16.18 (*prince*)
and the simpler V17.26 (*mis…*). Pass two even files .35 as 6^.
I favor p, allowing m given the faint ink. The next diagonal starts
*qui le*, leaving just three letters. The [1584 itinerary of Marguerite
de Valois](https://fr.wikisource.org/wiki/Itin%C3%A9raire_raisonn%C3%A9_de_Marguerite_de_Valois_en_Gascogne/Ann%C3%A9e_1584)
reports La Hugherie's contacts with the king's secretary, the sieur du
Pin, at Nérac. That makes him a candidate worth checking. There is no
*du* here, and the account establishes neither Matignon's usage of the
bare name nor the accusation. I leave the identity unresolved. No
expansion of the alternative *min* is established either.

## The looped stems in voleurs and la plus part

Run `python voleurs.py` for every filed Pr, with one-based positions
and the local readings. With the r151, v151 and h152 details above,
`python voleurs.py "$work"` makes voleurs.png. The ticks locate all
nine signs in file order. Below the two passages, the final four
details compare V11 with V18 and R14 with H4. The following visual
classification is provisional and uses context.

| Sites | Observation and proposal |
| --- | --- |
| R18.20, V12.23, H3.35 | Same position after 3h, a tall stem with a loop or dark thickening high up on the right. Try l in *parole*, *uoleurs*, *uolonte*. The last two begin with identical X 3h Pr. |
| V19.11, H4.37 | Similar high loop and following epsilon in *teles* and *ueuile*. Keep the single l. |
| R12.1, V03.20 | Long sweep to the left below the line. The small loop on the right sits below an open arch. Test par here, a second possible form alongside the three waves. |
| R01.3, R18.12 | R01 has an angular turn. At R18 a separate tall stroke seems to precede a dark curl. Leave both open. |

### What the l reading adds

V11.21–V12.44, with a gap from V11.38 to V12.6 inclusive,

> et m'ass[e]ur[e] ores qu'il le […] le suport de telz uoleurs il
> seroict mal suyuy

The end suggests he would have few followers. The preceding reference
to “the support of such thieves” does not identify the men. The missing
verb and connective matter for how the clauses fit together. At V11.25
pass two files ft. I see a diamond with a cross beneath as at V18.3
(ss). The two c signs still need e for *ass[e]ur[e]*. Pass one gives
c at V12.35, and plain 6 gives m at .37. Kvant already suggested
*voleurs* from context. The l comparison allows the filed sequence
to yield that word without changing any other value within it.

H3.12–H4.43 gives a second context for the loop,

> de Bayonne que i'ay tro[u]ez en uolonte de s'o | poser si ie uoy
> [q] ce soict a bon e[ss]ient qui y ueuile faire

The inhabitants of Bayonne appear willing to resist. Read the diamond
at H3.12 as d and take the r at H4.5 from Kvant's IF at the end of
his L03. Use SLH for n and DBL for a. H3.28 is an uncertain long
return, H4.13 an unresolved abbreviation, possibly *que*. Compare
the small cross below the diamond at H4.26 with R14.12 in the same
*bon essient* sequence. The single y after qui is written separately.
The construction following *s'oposer* remains uncertain.

### A possible second par

R11.41–R12.42 now gives *la plus | part des [g]ens ont tres mariz
dont aucuns m'ont parle et di…*. There is just one s at the boundary
in *gens ont*. The sense may require *gens [s]ont*. R12.6 is disputed,
.11 looks like the loop between slashes of impuny.py, .17 and .32
are plain m and .21 follows pass two. The last par is the wave form.

V03.14–22 would then give *faictz [par] la*. This would attribute
the acts in the previous lines to the garrison if the next word is
indeed *garnison*. The latter still requires the alternative stream
described above. Neither the preposition nor the attribution is secure.
These trials preserve the keys, transcriptions and coverage counts.

## Bayonne and the proposal to act soubz main (f. 152r)

Two changes affect the sense of the closing paragraph. I read Matignon
as saying he has spoken to inhabitants of Bayonne and will have them
urged discreetly to oppose the work if it goes ahead. The phrase at
H5 is crucial. The earlier *soubz peine* would imply a penalty.

Run `python bayonne.py` to compare the alternatives and print all seven
lines without spaces. With h152.jpg, r151.jpg and v151.jpg from the
image instructions above, `python bayonne.py "$work"` writes bayonne.png.
The top shows the whole passage. The lower three rows illustrate the
tests below. Visual judgments are supplied to the replay.

1. **H2.36** has three separate waves. Compare R12.36 in *m'ont parle*
   and the two waves of H1.32 inside *Boucault*. Both filed streams
   give the two-wave u at H2.36. Taking par instead gives *i'ay parle a*.
   This is an additional occurrence outside the filed zz list of waves.py.
   The start of H3 sits under the descender from H2. I tentatively see
   the left corner of a diamond, as at H3.12, giving *[d]es habitans*.
2. **H5.27** begins the only other exact occurrence of V19.2–5
   (`6 4 7 n`) in the filed text. Compare *des mains de teles gens*.
   Both have a plain arch at the top of the 6. Contrast the hooked p
   at H6.25 in *plus*. The range of forms makes this a preference.
3. **H5.31** looks like H5.5 in *trauailer*. Both are DBL in Kvant's
   stream. With a for DBL, the two competing readings give *paina*
   and *main a*. The latter supplies the preposition before *les en
   faire [s]olic[i]ter*. Reading *paine* requires e here. Compare the
   later [Académie entry for main, 1835](https://dictionnaire-academie.fr/article/A6M0111),
   which gives the adverbial sense of *sous main* as acting in secret.
   This is a lexical check only.

### Joined reading

> le roy hl m'a dict que le roy luy a parmis de bastir au Boucault qu'il |
> pretend s'estre oprert dans ses terres i'ay parle a |
> [d]es habitans de Bayonne que i'ay tro[u]ez en uolonte de s'o |
> poser si ie uoy [q] ce soict a bon e[ss]ient qui y ueuile faire |
> trauailer ie ne faudray soubz main a les en faire |
> [s]olic[i]ter me semblant que c'est le plus doulx |
> empeschement que l'on y puisse metre

The first king is probably Navarre. Keep the modifier as filed (hl,
Kvant ha). H1.22 and .30 follow Kvant's D9, H1.38 the long qui.
*Parmis* probably means *permis*. The division *pretend s'estre*
is tentative. Both streams give *oprert*. The reference to building
at the Boucault and the words *dans ses terres* are clearer than the
intervening claim. I cannot establish what was to be built.

For H3–4 see voleurs.py. The scope of *qui* in H4 remains difficult.
At H5 I follow Kvant's grouping of the crossed loop, epsilon and linked
r after *trauai*, omitting the extra filed 3 at H5.9. Kvant also supplies
both bracketed signs in H6, where the stamp obscures the start. Retain
the literal variant *olicter* as an alternative. The last 6 in H6
is x as in vingtz.py. Ignore the cancelled group after it. H7 has
plain m at 2, 9 and 23, and ss at 21 as in cesser.py. This makes
the final judgment approximately “it seems to me the gentlest way
to hinder it.” No changes to the underlying keys or scores.

## The pre comparison and the warning about payment (R05–08)

Run `python prendre.py` for all exact P f e groups in the filed
transcription, and `python prendre.py "$work"` for prendre.png with
the r151 and h152 details used above. The first row of small panels
compares all three hits. Each has a tall stroke followed by a crossed
descender and epsilon. Two are on the same line at H2.1 (*pretend*)
and H2.15 (inside *oprert*). Kvant files INT IF EPS twice. The third
is R06.30 in *prendre*. The second recto pass merges two strokes here.
The comparison favors the first pass.

The [Landes archives, section on the new mouth of the Adour](https://archives.landes.fr/loisirs-et-culture/expositions-et-publications-virtuelles/adour-deau-et-dhommes/ladour-suivre-le-fleuve)
date the opening to 28 October 1578. This makes *qu'il pretend s'estre
ouuert dans ses terres* an attractive interpretation for a river mouth
in 1584. But it needs two consecutive substitutions of u for the
well-supported p and r. Keep *oprert* unresolved. This source does
not identify the proposed building work.

### Recto context

> et a leur laisser prendre pied en cest[e] prouince de sorte que ie s |
> ay de certain que si l'on continue a les prendre [e]n payement et que |
> le roy ne se resolue d'i [a]ueoir promptement il n'y aura senechau |
> ce[?] ou ilz ne surpreignent des places zar ilz ne taschent …

The writer warns that if the practice of taking them in payment
continues and the king fails to act promptly, there will be no
jurisdiction in which they do not seize places by surprise. The
antecedent of *les* and the exact action sought from the king remain
open. The final *zar* may mean *car*. Keep the literal z for now.

- R05.11 has the crossed diamond (pass two dx). At .14 I see a
  capped 6 leading straight into the crossed f, as in R07.21–22.
  I omit the extra filed 3h at .15. At .32 the e is contextual.
  At .41 the diamond matches pass one's D before *e sorte*.
- R06.26 uses DBL for a. Both passes allow e before the slashes
  at .37–38. The hook differs from the epsilon just before it,
  so I bracket the vowel. Reading the slashes as n also supplies
  *continue* at .20, *il n'y aura* at R07.34 and *ne* at R08.9.
- R07.15 follows the second pass tentatively. The underlined 4
  leaves *di[a]ueoir*. I have no secure expansion for it. R08.3
  remains open at the end of the apparent jurisdiction name.
- R08.18 uses plain P4 as g and .21 the slashes as n. This gives
  *surpreignent* directly. At R08.23–26 the image shows diamond,
  epsilon and one omega before the 6. Pass two gives exactly
  *des places*. The earlier suggestion of **two** places depends
  on an extra 3 and an unexplained final W where x would be needed.
  Do not infer a number from this line. The replay leaves out the
  extra filed sign locally and preserves all source streams.

## The two forks in qu'enfin (R08.33–R11)

Run `python ozeront.py` to compare eight readings of R10.3–11 and
replay the continuation of the payment warning. With r151.jpg as
above, `python ozeront.py "$work"` writes ozeront.png. The central
finding is the contrast between two dark forks just three positions
apart in the second row of details. R10.35 has a crossed foot (QC,
que), R10.38 a plain stem (Y, f). Compare the two forms in
[Tomokiyo's Cipher-1 chart](https://cryptiana.web.fc2.com/code/henryiii.htm#Matignon1)
and Kvant's key. The chart comparison concerns shape. The readings
here are local to this passage.

> car ilz ne taschent |
> que a [s] metre ceste prouince aussi mal ou pis que le [?] et toute |
> [e]n praguerie et se sentent tant suportez qu'enfin ilz oze |
> ront entreprendre toutes choses ie recongnoy que la plus …

The most secure new clause is “they feel so well supported that in
the end they will dare to undertake anything.” The line break falls
inside *ozeront*. R11.3 has the filled pair of strokes of impuny.py.
Read the open slashes as n at R10.21 and R11.13 and .35. R10.24
is DBL for a. R11.36 looks like the plain 4 for g, yielding the
spelling *recongnoy*. The last two words join *part* in voleurs.py.
Nothing in this clause identifies the people denoted by *ilz*.

- R08.33–38 uses Kvant's split between c in *car* and z in *ilz*
  for the two CG signs, resolving the literal *zar* above. Kvant
  also reads *des places* immediately before this. R08.39 is the
  slash pair before e.
- R09.3 looks like a dark linked pair (pass two oo), but the s
  is awkward. At .7 the return stroke resembles R10.9. Use the
  second pass R and retain the following epsilon. Before *ceste*
  I see no separate 3 for u. This removes the extra first-pass
  sign at .9. For *aussi mal ou pis* see cesser.py. At .38 a
  long upper stroke with a small loop curls down on the right.
  I cannot identify what follows the article *le*. The next e M
  gives *et* and the other M begins *toute*.
- R10.3–11 is a possible **praguerie**. The first 4 has a sloping
  extension (C4, a), the second looks plain (P4, g). For .9 use
  the second pass R. The script varies both 4 values and both
  readings of .9, holding the other signs fixed. Only this choice
  yields *praguerie*. The initial e of *en* still needs a correction
  from c. [Larousse](https://www.larousse.fr/encyclopedie/divers/Praguerie/139478)
  attests the name of the 1440 revolt. I have no independent
  example of Matignon using the term figuratively. Treat the idea
  of the province in revolt as conjecture. The alternatives were
  compared after seeing the text and are no independent test of
  the word. Scores and source transcriptions are unchanged.

## What some of them told Matignon (R12–16)

Run `python ruyner.py` for the three matching frames and the line
joins. With r151.jpg and v151.jpg above, `python ruyner.py "$work"`
makes ruyner.png. Below R13–16 the first row of details compares
the middle stroke of *uoleurs*, the next the break before *ruyner*
and its parallel, and the last the end of R13 and the r's of *rentrer*.

> dont aucuns m'ont parle et di |
> ct que s'ilz uoyoient qu'il pleust a sa maieste y faire m[e]tre |
> la main a bon essient ilz s'i employeroient ensemble a les |
> ruyner et qu'il fault ne craindre que a ses uoleurs la ilz |
> ueul antreprendre les armes et rentrer a la guerre …

The first clause reports what some people told the writer. If they
saw His Majesty was willing to intervene in earnest, they would work
together to bring about the ruin of “them”. The two groups cannot
safely be named from this passage. The wording after *ruyner* is
especially difficult. The end refers to taking up arms and returning
to war. I leave open who would do so and whether the speakers are
dismissing or expressing a fear. There is no basis here to supply a
name for the *uoleurs*.

- R12 ends in *di* (voleurs.py). At R13.40–45 the 8 is followed
  by a small epsilon shape, double stems, a looped r and a final
  epsilon. Pass two allows final e. I count five signs and omit
  the last filed 3. Compare bowl.py for *qu'il* and impuny.py
  for the start of R14.
- R14.23 and .24 are adjacent plain and capped 6, giving mp.
  The slash pair at .36 completes *en* within *ensemble*. Pass
  two ends with four signs for *a les* where the filed stream
  has three. It also starts R15 with R. Compare the two long
  returns in R19.31–36, where both r's are filed R. The slash
  pair in R15.4 corresponds to three dots at R19.34. The later
  example has strokes on both sides and could be cancelled.
- The only seven-sign windows with X 3h at the start and e z f
  in slots 4–6 occur at R02.46, R15.31 and V12.21. The first
  is Dudout's proposed *voleurs*. At R15.33 the faint line and
  loop are less persuasive in isolation than the tall loops in
  the other two. All three yield *uoleurs* with l there and
  either W or oo for s. R02 continues *qui tiennent*. At R15 I
  follow pass two in counting one oo before *la*, skipping .38.
  Retain *ne* at .16–17 and literal *ses* at .28–30.
- R16.1–16 gives *ueulantreprendre*. A division after *ueul* is
  tentative. At .27–33 use pass two's R e n, then the filed PP f
  for the adjacent tall strokes and e R. At .36–37 distinguish
  DBL from plain P4 to read *a la guerre*. The three signs after
  *guerre* are excluded. These trials leave the original files
  and evaluation counts intact.

## A third name reading at the opening of f. 151r

I now read **du Casse et autres uoleurs qui tiennent le chasteau
de Comiac** across R02–03. This adds manuscript evidence to the
historical identification suggested above under Cale. The two
later spellings remain a real difficulty. The reading is a proposal.

Run `python casse.py` to replay R01.4–R04.54 and compare the name
groups. With r151.jpg, rlow.jpg and h152.jpg above, add this larger
detail of the [manuscript, view 159](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f159.item).
The server returns a 1500 by 561 image for this request.

~~~sh
base=https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n
curl -fsSL "$base/f159/7000,1150,1550,580/1550,/0/default.jpg" -o "$work/op-high.jpg"
python casse.py "$work"
~~~

In casse.png compare the second line of the enlargement with the
first three small panels. R02.36 has a hollow diamond with a cross
on its lower stem. The cross is visible above the interlinear gloss.
Compare R09.25 in *aussi*. The only other filed Q, H5.25 in *soubz*,
has a rounded top and lacks that cross. Keep b there. With the second
recto pass's single c after *du*, this gives the following comparison.

| Site | Signs | Local reading |
| --- | --- | --- |
| R02, pass two | T 3 c A Q e | du ca[ss]e |
| R18.1–6 | D X c 4 tt e | du cale |
| R23.43–R24.2 | c 4 tt e | cale |

The last two have paired stems in place of the diamond. There is
still no reason to assign ss generally to tt. The opening reinforces
the case for a reference to the same person without proving that all
three groups represent one name. In [Navarre's letter of 10 May
1584](https://fr.wikisource.org/wiki/Recueil_des_lettres_missives_de_Henri_IV/1584/10_mai_%E2%80%95_Au_Roy%2C_mon_souverain_seigneur_%282%29)
he asks to deal with Casse himself and mentions Matignon. The earlier
[letter printed on p. 543](https://archive.org/details/recueildeslettre01henr/page/543/mode/1up)
also associates the Casse affair and Comiac in one dispatch. Neither
independently verifies the allegation about who held the castle here.

### Proposed join to the payment warning

> … il est de fesoing qu'il plaise au [le roy] de considerer que les lo[ng]ueu |
> rs et remises que l'on faict a la ruyne du Casse et autres uoleurs qui |
> tiennent le chasteau de Comiac en Quercy [qui] apartient a [Mr] de Saint S |
> uplice et autres lieulx et fortz de Rouergue [n]e tendent que a mal …

The writer wants the king to consider the harm caused by delaying
action against Casse and others described as thieves. He appears to
distinguish who holds the castle from whom it belongs to. The scope
of the phrase about other places in Rouergue is less clear.

- R01 starts here at sign 4. Keep the literal f of *fesoing*
  (probably *besoing*). Use the two diamonds for d from pass two.
  The large loop at .42 has a return like R09.7 despite the oblique
  through it. The king sign contains the article. The slash group
  and crossed strokes after lo are uncertain. Reading n and g gives
  *longueurs* across the break, with the twin bowls of s before a
  separate oblique at R02.3. This is partly contextual.
- R02.13 follows Kvant's Q9. Count one barred sign for a after
  *faict* as in pass two. Read the diagonal pair at .29 as n,
  comparing the same sequence of vowels and slashes in R15 *ruyner*.
  The second pass also removes filed .33. See ruyner.py and qui.py
  for the last eight signs.
- R03.21 disappears in pass two. At .34 an apparent lower bowl
  lies under the gloss, so keep qui tentative. The next waves are
  zz in pass two. With par they supply *apartient* with one p.
  The square and the absence of a separate .46 follow square.py.
  Retain *Suplice* as written. The earlier Comiac and Rouergue
  comparisons still apply.
- R04.40 could be a filled slash group. Read .47 as n, and treat
  the stroke at .49 before the curled que as a separator, like
  the ones after *Suplice* and *Rouergue*. The proposed negative
  depends on those choices. All edits are local to the replay.

## Four or five peasants and a qualification to the request (R19–23)

Run `python paisans.py` to compare the two occurrences of *quatre*
and replay the text up to *contre le*. To make paisans.png, use
r151.jpg and rlow.jpg above plus these details of [view 159](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f159.item).

~~~sh
base=https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n
for x in 5730 7230; do
  curl -fsSL "$base/f159/$x,3480,1500,650/1500,/0/default.jpg" -o "$work/dit$x.jpg"
done
python paisans.py "$work"
~~~

> … ruyner que quatre ou c |
> in[q] paisans qu'il n'y failoict auoir tant d[e]sguart |
> au pris du g[e][n]aral de ce royaume et sur ce le roy hl me dis |
> t qu'il me prioit qu'encores que ie usse plus particulier et expr |
> es comand[e]ment du [le roy] ie n'entreprince rien contre le …

A speaker seems to dismiss the ruin of “four or five peasants”
as a small matter compared with the wider interests of the kingdom.
That is a proposed sense of reported speech. R18–19 is overwritten
and I cannot identify that speaker or establish a count of victims.
After *sur ce* the king with the hl modifier (probably Navarre)
asks the writer to do nothing against the man called Cale here,
even if the writer should have a more specific and express order
from the king. This is a conditional clause. It does not establish
that such an order had arrived. See cale.py for the rest.

### Checks on the sheet

1. Compare the long lower curves of R19.39 and R20.3 with R33.40
   in *quatre*. R19.39 is y in pass two. R20.3 could be y per the
   same pass. This would extend q to a word ending, outside the
   before-u cases in comiac.py. The loop is less complete here,
   so keep the q tentative.
2. Use the second pass ending 3h 3 c (ou c). The faint trace
   after c might be another 7, as filed. Keeping both gives
   *ciin[q]*. After the heavy vertical line I see the arch of
   P and a separate barred sign, as in pass one's P ±. Use that
   pair for *pa* in place of the filed / ft group. The rest of
   *isans* is unchanged. At R20.17 read the short 7 as i. For
   *d[e]sguart* the filed c needs e and the apparent plus looks
   like plain P4. R20.11 follows bowl.py.
3. At R21.9–15 the first pass gives e after the plain 4. The
   next sign resembles the slashed oval for n of impuny.py.
   Keep the following A as a. *Genaral* for *general* is still
   conjectural. Take the first pass *e M* after *royaume* and
   its *sur ce* without the extra 3. Use plain m at .25 and .38.
4. The crossed diamond on R22 supplies ss in *ie usse*. Pass
   two has one following epsilon and also supports the shorter
   *me prioit* in bowl.py. Read the waves as par and the low
   loop as x (vingtz.py). The first sign on R23 is partly under
   the stamp. The dark lambda at R23.5 fits m in [Tomokiyo's
   chart](https://cryptiana.web.fc2.com/code/henryiii.htm#Matignon1).
   The contributors disagree on lambda elsewhere. This trial is
   local and needs an e for the c at R23.9. Keep single m before
   a and the unusual c in *entreprince*. Original keys and scores
   are unchanged.

## Matignon's answer about royal service (R24.30–R30.34)

The preceding request asks Matignon to refrain from acting even
if he has an express order. I read the answer as a refusal to give
that assurance. The sense of the reply through R29.33 is approximately

> I answered him that I would be very sorry if he held this opinion,
> but that I owed service to the king alone and that, even if heaven
> and earth were to come crashing down on my shoulders, I would never
> fail to undertake and carry out His Majesty's orders.

This is reported speech. It does not say that an order had been
given or carried out. Dudout's marked reading already anticipates
the heaven and earth passage and the general sense of the orders.
The comparison here connects the reported answer to *qu'encores
que* in the request, particularly the two forms of *comandement*.

### Local replay

> ie luy feis resp |
> ponce que ie seroys tre[s] mary qu'il eust ceste opinion m |
> ais que ie ne debuoys seruice que au [le roy] seul et que quand le |
> ciel et la terre se deburoiet renuersar sur mes es |
> paules ie ne failirois iamais d'entreprendre et |
> e[x]acuter les comandemans de sa maieste ne zlant |
> failir a [J] dire que i'ay recongneu aussi …

Run `python service.py` for the local changes. Add the following
details from [view 159](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f159.item)
to r151.jpg and rlow.jpg to produce service.png.

~~~sh
base=https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n
for x in 5730 7230; do
  curl -fsSL "$base/f159/$x,4540,1500,900/1500,/0/default.jpg" -o "$work/rep$x.jpg"
done
python service.py "$work"
~~~

- The top row of details shows both filed lam signs. In both, lambda
  follows co and precedes the same 4 n D group. Tomokiyo's m value
  gives *comand-* twice with two different o signs. R29.19 uses a
  plain 6 for the second m. Compare the [key comparison](contributor_tydverk/key_comparison.tsv)
  and paisans.py. The proposed x in *e[x]acuter* is contextual. I see
  an alpha shape here, distinct from the low loop in *expres*.
- The middle row resolves a sign left open in cesser.py. R26.33 has
  the open top and crossed foot of R10.35 in *qu'enfin*. Reading QC
  as que gives *et que quand*. Compare the closed diamond of ss at
  R30.33. At R26.10 I read epsilon from the image. Take the title
  as a single reference to the king, retaining the duplicated article
  from the full word sign in the replay.
- At R27.16 I see a diamond, epsilon and a loop on a stem. The
  proposed alignment skips filed .18–19 before rho and .25 before e.
  The resulting *deburoiet* lacks n for a plural reading. The sense
  above interprets it as *deburoient* and *renuersar* as *renverser*.
  The pair of strokes at R28.35 gives n in *entreprendre*.
- Keep the two p readings across the first break visible. The final
  6 on R24 is faint. See qui.py for R25 and *iamais*. The last two
  panels show the unresolved R29.36 and R30.8. Pass two has a single
  J-like sign before T 7 f e (*dire*) where pass one has six signs.
  I follow pass two and leave J unexpanded. *Ne zlant* remains
  unexplained. Resume with *que i'ay recongneu aussi* as in impuny.py.
  Keys, source streams and scores are unchanged.

## Reading the whole dispatch

The [working reading](texts/working_reading.md) puts all 70 lines
in manuscript order. It is a way to inspect how the proposals fit
together. The historical and linguistic judgments above still apply.
I keep *Casse* and *Cale* distinct, leave the speaker of R18–19
unidentified, and preserve the damaged wording around the report of
the peasants. In particular I follow the second recto pass at R18
where it goes directly from *parole et* to *dist*. I see the diamond
for d immediately after the underlined t in the first enlarged detail
of the R19–23 comparison. The extra filed positions R18.24–27 are
omitted here. I leave the join *des est estat* on V21 unresolved.

| Passage | Main comparisons |
| --- | --- |
| R01–08 | casse.py, prendre.py, square.py |
| R08–16 | ozeront.py, voleurs.py, ruyner.py |
| R17–24 | waves.py, cale.py, paisans.py |
| R24–33 | service.py, towns.py, page_turn.py |
| V01–12 | impuny.py, reuenche.py, voleurs.py, bowl.py |
| V13–21 | comiac.py, prince.py, bowl.py |
| V21–30 | comiac_report.py |
| H1–7 | bayonne.py, voleurs.py |

Run `python working_reading.py` for the consistency check and
`python working_reading.py --audit` for a position-by-position TSV.
The script checks the source and key fingerprints, all line labels
and positions, every [local change](texts/working_changes.tsv), the
letters of each spaced line, and the separately aligned Comiac report.
Use one-based indices in texts/transcription.txt. A dash in the value
column means no output. A replacement may expand a group at one site
and leave the other sites empty, as at R30.8–13. The 369 changes
include 52 such empty values or omissions. A question mark includes
labels without a key entry. Spaces, apostrophes and angle quotes are
editorial and ignored for the letter check.

The totals describe editing decisions across 2,998 filed positions.
They cannot measure the proportion solved. Several proposals were
chosen with the French in view, and the checks do not validate
translations or identify speakers. Keep the existing evaluation and
the two earlier contributors' readings as the baselines.

## Docket location and month for catalogue 2840

The docket is on **f. 152v**. I read the last line as **en juing 1584**
(June 1584). The earlier note already proposed this month with a
question mark. I find no day in the date line. This is an endorsement,
so the exact composition and receipt dates remain open.

- [View 160](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f160.item)
  shows 152 beside the older 196 over the seven cipher lines.
- On [view 161](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f161.item)
  the docket is legible in the supplied orientation. Turn the view
  clockwise a quarter turn to read the foliation. The facing leaf
  on the right has 153 beside 197 and a dark seal impression. The
  docket is now sideways on the left leaf. Compare the [enlarged
  endorsement](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n/f161/3540,4690,1500,950/1300,/0/default.jpg).
- For the month compare the [nearby docket on view 162](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n/f162/5340,3800,900,1340/750,/0/default.jpg)
  after a clockwise quarter turn, especially the long initial loop
  and final descender. The preceding [letter on view 159](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n/f159/790,4520,3700,1310/1450,/0/default.jpg)
  ends with a date I read as 27 June 1584. The neighboring letters
  support the month only. I have no basis to transfer a day or a
  recipient from either of them.

### Checking that the docket side backs the cipher

With Pillow, run the following to make a local comparison. The second
crop is from the lower half of the unrotated view, on the same panel
as the docket.

~~~sh
work=$(mktemp -d)
base=https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n
curl -fsSL "$base/f160/4800,0,4800,3000/max/0/default.jpg" -o "$work/h152.jpg"
curl -fsSL "$base/f161/650,4680,2370,4160/max/0/default.jpg" -o "$work/ver.jpg"
python docket.py "$work"
~~~

The top of docket.png shows the cipher. The lower panel shows the
reflected verso with local contrast increased and inverted to display
the pale traces as dark. Its shape and spacing follow the writing
on the recto. The script uses a single affine map. It samples
brightness relative to the local background at the dark recto ink
positions and at six offsets along the lines (30, 60 and 90 pixels
each way). In all seven disjoint horizontal bands the central
position scored highest. For example the band starting at y=742 gave
3.67 versus at most 1.51 at the comparison positions. These are
grayscale differences. The map was fitted on the same sheet, so
this is a descriptive check on the physical pairing. An independent statistical
test would require fresh data. The comparison cannot date the text.

## The two readings of Y 7 e n

I now propose *de les [b]ien guader tant qu’ilz pouront* at R32,
probably “to hold them securely as long as they can.” The antecedent
is the towns held as guarantees. Both recto passes record Y and pass
two also suggests rho in its comment. The earlier *fien guader*
in towns.py remains the comparison with just P4 changed in this span.

Of 18 within-line occurrences of a sign followed by 7 e n, only
R32.18 and V20.7 start with filed Y. Viktor Kvant reads the latter
as D9 in *bien* and has a separate TRI spelling at V14.33.
His ledger even assigns D9 to V20.3 where I take the wider fork
as f in *face*. The disagreement matters for this comparison.

Compare the upper opening at three pairs of filed Y signs on
[151r](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f159.item)
and [151v](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f160.item).
At R32.18 the right tip curls back toward the left, as at V02.7
in *Belieure*. In each 64 by 16 pixel strip in bien.py, count the
longest run of blank columns between ink columns. Ink means at
least one grey value below 160. The numbers are pixels.

| Possible b | Gap | Nearby f | Gap |
| --- | ---: | --- | ---: |
| R32.18 | 18 | R33.28 *faudra* | 26 |
| V20.7 | 13 | V20.3 *face* | 33 |
| V02.7 | 12 | V02.15 *feict* | 23 |

The within-pair order holds at 145, 175 and 190 at this height.
The strips were chosen by eye. A shorter strip can miss one tip
and a taller one can reach the join. At height 20 and threshold
190 the V02 pair even reverses. These examples support trying b
locally. They give no general cutoff for Y. No sign for r appears
between the crossed 4 and the diamond in R32. Compare R20.35–39
*guart* where the r is visible. I leave *guader* literal.

~~~sh
base=https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n
curl -fsSL "$base/f159/6810,5350,1100,400/1100,/0/default.jpg" -o "$work/garde2.jpg"
curl -fsSL "$base/f160/1520,3890,1150,220/1150,/0/default.jpg" -o "$work/bien.jpg"
curl -fsSL "$base/f160/1580,1390,1350,220/1350,/0/default.jpg" -o "$work/bien2.jpg"
python bien.py "$work"
~~~

## A possible *peu de chose* across R18 and R19

I propose *c’estoict [p]eu de | de c[h][o]se*, possibly “it was a
small matter” if one *de* is repeated in error. Both remain in the
working text. This fits the later comparison of four or five peasants
with the wider interests of the kingdom. The intervening words are
damaged and I cannot tell who said it.

Run `python chose.py` to check all five-sign windows within each
filed line. Require c at the first site and se at the last two
under the original key. No changes from the working text enter
this search.

| Site | Filed | Key |
| --- | --- | --- |
| R11.23 | c + 3h W s | chose |
| R19.3 | c 3 ? W s | cu?se |
| V10.9 and V14.6 | c + 3h oo e | chose |

The verso pair repeats one spelling. The closest comparison is
R11 in *toutes choses*. The damaged group has a strong upright
and a crossing stroke after c, then a low curve before omega.
The upright could be part of a plus. The tall top of R11’s 3h
is missing here. Pass one saw just one sign in the middle,
pass two saw two. Even accepting two leaves *cause* or *cesse* possible on length alone.
The table describes the sample in this letter and cannot select
the missing letters by itself.

At the end of R18 I follow pass two’s 6 e and read two waves
as u with Kvant’s WAV2. Compare the three distinct waves earlier
on the same line for *par* in *parole*. The faint loop before
epsilon could be a circle, so p remains tentative. In the filed
numbering this replaces 42 with e and leaves 43 empty. It keeps
the u at 44. All three streams agree on diamond and epsilon
twice. Of the 69 adjacent line pairs in filed order only this
pair repeats two identical signs at the boundary. A repetition
is one explanation. The letters could also belong to a different
word division.

For the visual comparison use [Gallica view 159](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f159.item).
The strips in chose.png show the end of R18, start of R19, R11
and R19 again with grey values below 80 in black. The last strip
isolates dark ink without assigning a writing order.

~~~sh
base=https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n
for x in 5790 7230; do
  curl -fsSL "$base/f159/$x,3480,1500,400/1500,/0/default.jpg" -o "$work/mot$x.jpg"
done
curl -fsSL "$base/f159/6980,2510,900,200/900,/0/default.jpg" -o "$work/chose11.jpg"
python chose.py "$work"
~~~

## The negative before ruyner on R19

The narrow reading I get is **ne po[?]oict ruyner que quatre ou
cin[q] paisans**. A possible sense is “could ruin only four or five
peasants”. This is a limitation in the reported argument. It supplies
no evidence that anyone counted actual victims.

1. Both passes put two rising strokes before epsilon at filed
   R19.20–21. All 29 other filed // signs already give n in the
   working reading. Ten are followed by epsilon, including R08.9
   and .39 after *ilz*. This is consistency within a trial. The
   separate basis for n is Kvant’s SLH in the f.24 key. The single
   long strokes around the next two words remain unvoiced.
2. The two passes agree on six of the seven verb signs. The final
   four give *oict* directly in the original key. The identical
   four signs occur six other times. Compare especially V05.10 and
   V06.13 in *deuoict*, where two different u signs precede them,
   and V08.9 in *auroict*, with r before them.
3. At R19.25 the readings P and Q give *popoict* and *poboict*.
   Trying u gives *pouoict* (modern *pouvait*). Trying r gives
   *poroict*, a possible conditional by analogy with *auroict*.
   The long turn to the left below the line resembles the foot
   of f-shaped r in V19.34 *esperer*, but the horizontal is much
   higher and the head differs. I cannot match it to either u in
   *deuoict*. Neither expansion enters the letter count as a known
   value. The preceding damaged R19.19 is D in pass one and o in
   pass two. I leave it open along with the identity of the subject.

Run `python modal.py` for the counts and substitutions. To see the
comparison on [151r](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f159.item)
and [151v](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f160.item),
use v151.jpg above and this detail. The lower strip in modal.png
is enlarged by two.

~~~sh
base=https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n
curl -fsSL "$base/f159/6690,3630,1050,220/1050,/0/default.jpg" -o "$work/pou.jpg"
python modal.py "$work"
~~~

## Escalation

- [x] known-keys: Tomokiyo's Matignon's Cipher-1 table applied and extended. It is a different cipher from the
  Mayenne-Forget Cipher-1 (`matignon1586`), Matignon's Cipher-3 (`matignon1586c3`) and the tuple cipher
  (`matignon1586tuple`).
- [x] clear-pages: the clear paragraph of f. 24 is the period decipherment of its cipher (Viktor Kvant, round 34; seen at the image in review); interlinear glosses on f. 151r ll. 1, 3 and f. 24 l. 1 used as checks. There is no decipherment on
  the neighbouring leaves (fr. 15568 views 157-164).
- [x] print: no printed decipherment found; Tomokiyo gives no reading.
- [x] siblings: both are now transcribed in full (issues #5191, #5192). Before that, fr. 15567 f. 54 and fr. 3255 f. 85 transcribed (two blind passes, arbitrated) and measured on 17 Nov
  2026: 0.743 and 0.450, both below 0.85.
- [x] key-rebuild: one table for the four letters, `johansson/key.tsv` (29 Dec 2026).
- [x] retry: the key of `johansson/` tried on f. 54 and f. 85 on 29 Dec 2026. Before that, five single pre-registered tests, with three key files. A (0.876, passed) used
  `holdout/key_frozen.tsv`. C (0.767) used `retest_C/key_C.tsv`, corrected on the development lines after A. D (0.764,
  f. 24), E1 (0.743, f. 54) and E2 (0.450, f. 85) used `key_D.tsv` = `key.tsv` (= key_C + 6 = p). C, D, E1 and E2
  are re-tests after development changes. All four are below 0.85; C and D are above max + 0.30.
- second reader (open): no independent person has checked the transcription or the reading.

## Credits
Key: Satoshi Tomokiyo (cryptiana, "French ciphers during the Reigns of Charles IX and Henry III", Matignon's
Cipher-1 table). Images: Source gallica.bnf.fr / BnF. Transcription, extension and test: Brice Dudout with
Claude Opus 5.5 (Claude Code), 16 Nov 2026. The four letters as they stand now: Vincent Johansson, assisted by Google Gemini, 29 Dec 2026
(issues #4911, #4912, #5191, #5192). Further readings and checks: Viktor Kvant, minimumnz, alis-wq.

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

## F. 24r read again with its clear text (29 December 2026)

Brice Dudout, with Claude agents, on the native Gallica scan (view 29). This builds on Viktor Kvant's alignment and on the notes of
minimumnz above (*prudence*, *vous*, the royal sign). The eight holes were listed and the list hashed before the native scan was opened.
A second reader (AI agent) saw crops only, without key or reading. Files: [f24_v2](f24_v2/README.md). The filed tables are not changed.

- **Jollet** (item 77). Small letters of the time over the signs give *i o ll e t*, and clear line 7 has *Jollet passant par ceste ville*.
  The second reader read *-ollet* there ("sure"; the first letter undecided). So the letter names the man who spread the rumours. He is not identified here.
- **vous en userez** and **prudence** (items 74, 75). Clear line 7 is *Vous en userez par [v...] prudence accoustumee*. The second reader confirms *Vo[us] en userez* and *p[ar]*,
  and could not read the group after it. *Prudence* rests on the signs. The abbreviated word before it, probably *vostre*, stays a hole.
- **bon [nom?]** (item 74, signs 1-3). The clear text has an empty box here. Sign 2 may be the *o* of *d'Oraison*; the second reader was undecided. It stays a hole.
- **The z sign.** Items 87 and 96 are the second half, or the whole, of one joined sign that ends *bruitz* and *raportez*; it also ends *scandalisez*, *qu'ilz* and *userez*.
- **Clear lines corrected.** `f24_clear.txt` has, in line 5, "de quoy ie vous en ay ... veu qu'il importe au seruice" for *Vous en ay bien voulu advertir, pour ce* (or *par ce*) *qu'il importe pour le service*;
  in line 6, "d'assez personnes et gens" for *en ces* (over a struck word) *provinces que gens*; in line 7, "Vous sçauez auec quel ordre s'acoustume, quelles passions en ceste" for the sentence above;
  in lines 9-10, "premier chose que" for *premier qu'il fust parti*. So the sense of the end is: had Matignon been told before Jollet left, he would have had him arrested.
- **Still open:** the opening marks (items 1, 3), *nom*, *vostre*, and the marks after the last word (item 114).
- **Count:** 112 of 119 items (94.1 %), 7 holes, by the rule already used here (key or clear text). 17 of the 112 are given by the clear text only.
  Strict count, key only: 95 of 119 (79.8 %); it was 93 of 114 (81.6 %). Items 87 and 96 are kept as holes although they are probably not words. `fraction_read` for the whole target still uses the earlier 106 of 114.
- **Checked at review** (AI agent, Gallica image, view 29): the corrected clear lines 5, 6, 7 and 9-10 stand on the leaf as given here, and so do the letters over *Jollet pasant*. The abbreviated word before *prudence* looks like *v[ost]re*; it stays a hole. Clear line 4 has *faire* before *volleries*, so *faire* (item 40) is given by the clear text too.

## An independent second transcription (23 December 2026)

alis-wq transcribed the 70 lines from the Gallica images and Tomokiyo's
table, by their own statement without having seen this folder, issue
#1721 or PR #2033 (issue #2982, PR #3406, `alis_wq_independent/`):
2,902 tokens. Their key applied to their signs gives their decode on all
70 lines. They reach z, the diagonal *qui* and the 6-like x separately.

An AI agent for the maintainers compared their signs with our bracketed
words on views 159 and 160. Six brackets are taken out of
`texts/working_reading.md`, because their sign and the image agree with
the letter: *gens* (R12.6), *metre* (R13.41), *tres mary* (R25.18),
*n'a rien* (V25.23), *suire* (V30.21, blotted) and *des* (H3.1).

These stay as they were. *[p|m]in* (V17.35): the image favours p, but
their sign 6 stands for p and for m alike. *a[x]ces* (V22): the same
sign, so it does not decide. *[s]olic[i]ter* (H6): their signs give the
word, but the s is at the library stamp. *tro[u]ez* (H3): they read y
there, not u. The words were not counted again, and the shares above are
unchanged.

## Third transcription: ff. 151r-152r and f. 24r read (29 December 2026)

Vincent Johansson, assisted by Google Gemini, issues #4911 and #4912; files in [johansson](johansson/README.md). The issues do not mention this folder.
An AI agent for the maintainers replayed both and compared samples with the Gallica images. No person has checked the reading.

- 2,794 of the 2,934 signs of ff. 151r-152r stand against the same sign in `texts/transcription.txt`, after aligning the two label sets.
- Hooked 6 = p, plain 6 = m; a straight b-like 6 = x; the square = *Mr* (the gloss over f. 151r l. 3 is *a mr*); the group after the royal sign = *de Navarre*;
  three waves = *par*. Several of these were already proposed above by Brice Dudout, Viktor Kvant, minimumnz and alis-wq.
- Found in review: 4 with a double bar = *pour* at all nine places. It gives *ne se resolue di pourueoir promptement* (f. 151r l. 7) and *pour le seruice* on f. 24r, as in the clear text.
- F. 24r l. 8: *par vostre prudence*. The sign before *vostre* is the *par* of ff. 151-152, and the clear text has *p[ar] v[ost]re*.
- Endorsement on f. 24v: *Memoire en chiffre de Mr de Matignon, R[ecu]e le xve Janvier 1584*, so received on 15 January, not 10 January.
- Vincent Johansson proposes Pierre de Malras, baron d'Yolet, for *Jollet*, after the *Lettres de Catherine de Medicis*, vol. VIII, pp. 163-165. We did not check the book.
