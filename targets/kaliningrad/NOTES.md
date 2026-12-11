# The Kaliningrad bottle post — the blocker is transcription, not cryptanalysis

Status: in progress. Updated 8 Dec 2026 (issue #1402, Anton Zaytsev; PR #1464, Craig Vander Galien): a full transcription and a claimed plaintext (the GDR song "Einheitslied") are filed under `contributor_antalez/`, and a positional key for the six squares under `contributor_craigvg/`; neither is checked against the lyrics here (sections below). On 9 Dec 2026 (issue #1402) Vander Galien reported a run of the filed verifier on the published lyrics and a retrospective held-out test on S4-S6 (recorded below). On 11 Dec 2026 (PR #1790) his held-out scripts, frozen key and scores were filed under `contributor_craigvg/heldout/` and re-run in review (section below). The text under this line is the state of 15 Sep 2026.

Found in 2015 by roadworkers at Baltiysk, the former Pillau, in a brown Soviet-era bottle: two sheets
of lined notebook paper in blue ink, roughly a thousand characters in seven sections. It is number 19
on Schmeh's Top 50, and it is the only entry on that list with enough ciphertext for statistics.

## Why it was worth attacking

Two things put it near the top of the queue. It has more text than anything else still open there.
And it carries an unfinished lead: a commenter said in February 2021 that the plaintext comes from
the **1876 Russian Synodal Bible** and promised the method, then never posted it, and the blog closed
twenty-two months later. A named crib against a digitised text is a testable proposition.

## What stopped it

**There is no transcription.** The cryptogram exists only as two photographs. Everything published
about it — the index of coincidence of 0.054, the 37-character alphabet, the frequency count — was
derived by readers from those images, and none of them published the character string they worked
from.

Transcribing it here was attempted and abandoned on honest grounds. The ink is faint, the hand is
cursive, and the reverse side bleeds through badly enough that contrast enhancement makes some lines
worse rather than better. The fatal problem is that cursive `n`, `u`, `v` and `w` are barely
separable in this hand, and the published alphabet contains all four plus primed variants of several.
An error rate of even a few percent over a thousand characters would wreck any substitution analysis,
and would do so invisibly — producing a plausible-looking failure rather than an obvious one.

## What is observable, and one thing that seems unremarked

From the images at full resolution:

* The alphabet is **a b c d e f g h i k l m n o r s t u v w z** plus **d' f' h' l' m' n' n" r' s' t'
  z'**, plus **ö ü ê**, and an underlined e and n. **No j, p, q, x or y.**
* The primed consonants are worth noting: **d' l' n' s' t' z'** is exactly the set that carries the
  apostrophe when Russian palatalised consonants are transliterated into Latin. That is independent
  support for the Russian hypothesis, and it suggests the apostrophes are part of the plaintext
  transliteration scheme rather than cipher decoration.
* Running through the text are **dotted initialism groups**: `z.s.f.d.`, `c.f.`, `z.f.b.`, `s.n.c.`,
  `z.b.n.`, `n.t.d.` Short, full-stopped letter groups of two to four, scattered through running
  text. I did not find these discussed in any of the published commentary. In a Bible-derived text
  they would be a natural place for book-chapter-verse references, which would make them the best
  available crib — a Synodal Bible citation has a rigid shape.

## Status

Not attempted beyond this, because the input does not exist in a usable form. The productive first
step is not cryptanalysis but a careful transcription from the originals or from higher-resolution
photographs than the two published ones, ideally by someone who can handle the hand. Until that
exists, the 0.054 coincidence index and the 37-character alphabet are the only numbers anyone has,
and they are not enough to work with.

Images: `Kaliningrad-Cryptogram1.png`, `Kaliningrad-Cryptogram-2.png`, and a reader's frequency count
in `Kalinigrad-Frequencies.png`.


## A transcription and a claimed solution (issue #1402, Anton Zaytsev, GitHub antalez, 7 Dec 2026, round 20)

Anton Zaytsev (with AI tools for coding, transcription checks and tests, as he words it) published on 7 Oct 2026
(`github.com/antalez/baltiysk-bottle-note`, MIT for the code; Klaus Schmeh reported the result on 10 Oct 2026) a transcription of both
sheets (v3.4, 978 letters, made from the two blog photographs, the 2015 d3.ru transcription, Thomas Ernst's of 2017, the *Strana
Kaliningrad* print scans and scans from S. I. Aleshnikov, BFU, who holds the originals) and the claim that the note is not a
substitution: it is the GDR youth song **"Einheitslied"** (*Freundschaftskantate der Jugend*, words Herbert Keller, music Andre Asriel),
cut (probably with its title in front) into six consecutive pieces of about 169 letters, each written into a 13 x 13 square with its
letters jumbled; apostrophes mark word-final consonants, a circumflex a word-final e; "eimat" below the last square is the start of
"Heimat". Found by a letter-count sieve over about 1,700 GDR songs and other candidate texts, which the Synodal Bible claim of 2021
did not survive. His figures, per square (square size, letters of the song piece missing from the square): S1 166 (5 missing), S2 169
(**0**; 168 of 169 used, one extra l), S3 162 (10), S4 169 (3), S5 169 (4), S6 143 (8); against 8.9 million letters of German news the
best freely chosen window leaves 19-33 letters unaccounted for per square (S2: 21), the song leaves 1 for S2 and 8-13 for the others.
The song lyrics are copyrighted and are not reproduced anywhere in his repository or here. Dotted consonant groups (`r.s.f.d.`, `c.f.`,
`f.t.`, `r.l.b.`, `s.n.c.`, `r.l.n.`, `d.s.z.`, `n.t.d.`, `n.r.n.`) are open, probably numbers in a 10-consonant code. The letter order inside
a square is not recoverable (he measures consecutive song letters 2-3 cells apart more often than chance, z about +5, but repeated letters
allow many equal paths), so his own class is "read (text identified)".

Filed here as received: `contributor_antalez/transcript_v3.4.txt`, `NOTATION.md`, `partition_with_title.txt` and `null_test.txt` (his result
files, which carry no lyrics). Not filed: his code, README, dashboard and the per-letter results.

**Checked here** (`contributor_antalez/check_counts.py`, output `check_counts.out`): the transcript has 26 lines and 978 letters
(dotted groups included, `eimat` excluded), as he says. The six sections cut at the underlined letters his notation names (after lines
5, 9, 13, 17, 22 and 25) have 184, 165, 159, 165, 188 and 117 letters with the dotted groups (176, 159, 156, 162, 185 and 114 without),
**not** his 166, 169, 162, 169, 169 and 143: the totals agree and the cumulative cut points do not (his 166, 335, 497, 666, 835 against
184, 349, 508, 673, 861). So the section sizes cannot be reproduced from the filed transcript and notation alone; his boundaries must
rest on something not in the file (a cut inside a line, or letters left out). **Not checked, and blocking the claim:** whether the
pieces of the song fit the squares at all, because the lyrics host (lieder-aus-der-ddr.de) is blocked from the review environment and
the text is not in the repository; the transcript against the photographs (the two published images are in this folder, the cursive
n/u/v/w problem stated above is untouched by his notation); the null test (needs the news corpus); and the letter-count sieve. The
leftover pairs he reports (e/l, n/u) are read as copying slips from a handwritten copy.

**What stands:** a transcription now exists, which was the blocker recorded above; the statement that the cipher is a substitution
that needs a key is contested by him (a hand-made anagram of a known text), and the claim is open to a person with the lyrics: sort the
letters of each section and compare with the song's pieces. Class stays "not read" and the method "not solved" until that is done;
whether "read (text identified, order lost)" meets the read bar (README Conventions: every letter read) is the maintainer's decision.
Catalogue/Top 50: ledger rows for Schmeh no. 19 owe an update when decided; no page exists.

## A shared key for the six squares (PR #1464, Craig Vander Galien, GitHub CraigVG, 8 Dec 2026, round 22)

Anton Zaytsev's own verdict was that the order inside a square is not recoverable. Craig Vander Galien (directed the work; Claude planned
it, Gemini found the key and ran the null tests, Codex reproduced it and prepared the files, as he discloses) states that one key fits all six
squares, and files it under `contributor_craigvg/` (`NOTES.md`, `verify.py`, `alignment.tsv`, `LICENSE`: CC BY 4.0 for the text, MIT for
the code). Credit split: song, transcription v3.4, square layout and section sizes, mark interpretation: Zaytsev; the shared key and the
cell-level alignment: Vander Galien; block transposition (Norbert) and 13 x 13 blocks (Thomas) were proposed on Schmeh's blog in October
2017 (his statement; not checked here).

**The key** (his words, restated): in each 13 x 13 grid list the cells in horizontal snake order; take the first, then advance 2, 3, ..., 12,
1, 2, ... places cyclically through that pass's list; remove the cells taken and start the next pass; the visited cells are numbered, the song
letters written into them in that order, the grid copied out row by row. One deviation: the third advance of pass 11 is 5, not 4.

**Section sizes, answered.** The question put to Zaytsev (our 184/165/159/165/188/117 at the underlines against his 166/169/162/169/169/143)
is explained by his counting rule, which the PR makes explicit: letters are counted across line breaks, marks stay with their letters, the
looped f2 counts once, and the squares end *inside* lines (the table in `alignment.tsv` gives the cuts: S1 ends line 5 letter 21, S2 line 9
letter 29, S3 line 13 letter 29, S4 line 17 letter 35, S5 line 22 letter 10, S6 line 25 letter 39). Cumulative cuts 166, 335, 497, 666, 835, 978
are reproduced from the file.

**Checked here (offline).** The pinned transcript's SHA-256 equals the filed `transcript_v3.4.txt`. A key written from the description above
(own code, not his) reproduces the `index_in_square` of all 1,014 cells of `alignment.tsv` with the pass-11 deviation, and misses 36 cells
without it; the match flags in `alignment.tsv` add to his table (published wording plus title 402, reconstructed wording 938 of 978; per
square 161/166, 168/169, 158/162, 163/169, 164/169, 124/143). `alignment.tsv` is his own output, so this checks the table against the
file, not the file against the lyrics.

**Not checked here, and blocking a reading claim.** (1) The lyrics host (lieder-aus-der-ddr.de) returns 403 through the proxy, so the match
against the song was not re-run; `verify.py` was not run (the review environment refused to execute it, and it fetches the song). (2) The
938 is scored against a *reconstructed* wording that carries seven edits made from these same sheets (unsrer to unserer, unserm to
"useem", dämmt to "dammt", two invocations tripled, alle omitted, one unknown letter inserted in a missing row of S6); against the published
lyrics plus title the key scores 391 (regular) and 402 (with the deviation) of 978. So the 95% figure is not an independent reading
measure, and the contributor asks for no grade. (3) The key was fitted to the text it is scored on: the schedule was searched against the
verse wording in S2, and S4 and S5 informed the pass-11 deviation, a single hand-set parameter. (4) Of the 1,014 cells 36 are absent
(S1 3, S3 7, S6 26), and the reconstructed column counts 40 observed signs as disagreeing. What does carry weight: S1 (title and opening of
verse 1) scores 155 of 166 on the unedited published text with the regular rule alone, a clean fit to a text that the search did not use;
chance is about 6%. That is strong evidence the key is real; whether the sheets are the song with copying changes is for a reader with
the lyrics, who should run `contributor_craigvg/verify.py`.

Outcome as recorded: method "key recovered based on plaintext from external sources" (Lasry), key partial, text class "not read" until the
check above is done and the read bar is measured on words (holes: probable, corrected and supplied tokens, the 36 absent cells and the
unknown sign count). No page is written; the maintainer's decision is whether "read in part" is reached once the lyrics are checked.

**Issue #1402, comment of 8 Dec 2026 (round 26).** Craig Vander Galien posted the same key on the issue, with his repository
github.com/CraigVG/baltiysk-bottle-post-key (commit 7bcfec7; Zenodo 10.5281/zenodo.24912058). Compared with what is filed in
`contributor_craigvg/`: the same key, figures and caveats (938/978 on the reconstructed wording, 391/402 on the published lyrics plus
title, the pass-11 deviation); the repository adds control and witness scripts (`code/controls.py`, `witnesses.py`, `synodal.py`),
not filed and not run (they fetch the lyrics). Nothing new to record; the lyrics host is still refused through the review proxy
(8 Dec 2026), so the check above stays open. Zaytsev has not answered on the issue; the section-size question put to him is
answered by the cuts in `alignment.tsv`.

**Issue #1402, comment of 9 Dec 2026, 07:07Z (round 28): the verifier run and a held-out test, by Craig Vander Galien.**
Answering our request of 8 Dec (run `verify.py`; fix the key on S1-S3 and score S4-S6 on the published lyrics with no
wording changes), he reports:

- `contributor_craigvg/verify.py`, run unchanged with the lyrics fetched: exit 0, verses SHA-256 `a2d6357e...d2373`
  (the digest the script pins), output identical to the filed `alignment.tsv`; 402/978 on the published text with the
  corrected key, 938/978 on the reconstructed wording. Since the script asserts the per-square figures, exit 0 means
  the published lyrics give exactly the filed table (published, corrected key: 161, 104, 49, 66, 17, 5).
- A fit of route, training gap places and a single stride deviation on S1-S3 alone, against the published text with no
  wording changes: training optimum 320/497, and the frozen permutation is the filed corrected key (pass-11 deviation
  included). Then S4-S6 at fixed positions: 66/169, 17/169, 11/143 (S6's 26 missing cells put at the end, his
  pre-stated convention; 5/143 with the filed two-row gap); S4-S6 94/481, against a maximum of 69 in 10,000 random
  shared permutations and 10,000 row/column shuffles, and 42/481 for a public-domain song (*Zwei Königskinder*).
- A local alignment (Smith-Waterman, affine gaps) of each held-out square, deciphered with the frozen key, against the
  whole published song, no new key parameters: S4 157 of 169 columns matched (92.9%), S5 163 of 169 (96.5%), both
  above every one of 10,000 random-key and row/column controls; S6 only with the filed damage placement (121 of 164
  columns, conditional). S4 and S5 are consecutive stretches of verse 2 into verse 3, shifted by an extra *Einheit*
  (seven letters) in S4 and a one-letter longer possessive in S5: the weak fixed-position scores come from these
  shifts, the same edits the reconstructed wording carries.
- His own caveats, kept: the route family, the segmentation and the earlier results were known before the S1-S3 fit,
  so this is retrospective corroboration, not a blind test; the original 938 is not blind either; no edition was found
  that prints the wording of the sheets.

**Checked here (offline; the lyrics host still returns 403 through the review proxy, 9 Dec 2026).** The SHA-256 of
the corrected key as 169 zero-based cell indices (bytes, in visiting order, from `verify.py`'s `key(slip=(11, 3, 1))`)
is `34456ea2...c504`, the hash he gives for the permutation frozen after the S1-S3 fit; so the training fit did
select the filed key, deviation included. The fixed-position held-out figures for S4 (66), S5 (17) and S6 with the filed
gap (5) are the ones `verify.py` asserts for the published text, so they follow from the filed table and his run. Not
checked: the S1-S3 fit, the controls and the local alignments (scripts, pre-registration, frozen key and outputs are
not filed; he offers them), and the alignment figures themselves. The pre-registration has no timestamp on record
here (no issue comment or RFC 3161 token before the result), so it carries no weight beyond his statement, as he says.

**What it changes.** The match of the key against the song is now attested by a run of the filed verifier on the
published lyrics, by the contributor and not repeated here. The pass-11 deviation is no longer only a parameter set from
S4 and S5: a fit on S1-S3 alone selects it. S4 and S5 read as the song with the copying changes already in the
reconstructed wording; S6 depends on where its damage lies. Still open, and blocking a write-up: the read bar measured on
words (absent cells, the copying changes and the disputed signs as holes) against a text we cannot hold or show, the
scripts behind the new figures, and the dotted groups. Class stays "not read", status in progress.

**Issue #1402, comment of 10 Dec 2026, 18:26Z (round 34): a word audit and two checks on S6, by Youngwoo Yoon
(GitHub yyw0220-rgb, with OpenAI ChatGPT (GPT-6)).** He reproduced Vander Galien's verifier from Anton Zaytsev's
transcription and the song (his TSV byte-identical to the filed one) and posted a script that prints one line per
published word from the filed `contributor_craigvg/alignment.tsv` and a list of word lengths he took from the
verifier's normalised reference (no lyrics in the script). His figures and what was checked here:

- **Word count.** 122 of the 170 published tokens that the squares reach (title, the omitted word and the truncated
  last token included) are fully supported: every letter present and agreeing, no copying change; 121 if the first
  extra repeat is taken as a different one. P171-205 (35 tokens) lie outside the squares. Against the edited
  reference, 126 of 171. **Checked here:** the SHA-256 of the filed `alignment.tsv` is the one his script asserts
  (`d494faaa...8727`); his script, run in `contributor_craigvg/`, prints 207 lines, 122 marked fully supported, 13 with
  a missing cell, 23 with a disputed letter, 5 changed in the reference, 1 omitted, 35 outside. The 938 and 402 of 978
  figures recomputed from the TSV columns (reconstructed: 401 + 537 match; published: 402). **Not checked:** the 171
  word lengths (they come from the lyrics, which this session cannot fetch), so the word boundaries are his.
- **By the read bar** this is 122 of 205 published words of the song (59.5%), or 122 of 170 within the squares
  (71.8%): under 95% either way. The class stays "not read" (the reading is a song identification with absent cells,
  copying changes and disputed letters; no reading of the sheets' own wording is claimed).
- **Check 1, the 2015 witness.** The d3.ru transcription of 14 July 2015 (antalez/baltiysk-bottle-note,
  `transcript/earlier/d3ru_2015.txt`) ends "iwêrw wurieheu", v3.4 line 25 "iwêrw wrireheu". **Checked here:** both
  texts as he quotes them (the 2015 file fetched from GitHub). On the 688 px photograph filed here
  (`Kaliningrad-Cryptogram-2.png`, enlarged) the second letter of the last word has a u/n shape before the r-form,
  which looks more like 2015's "wur..." than "wri...", but the image is too small to settle it. His score change (S6
  cells 163-165, 13 of 13 on the row instead of 10) needs the lyrics and was not checked.
- **Check 2, a copying slip on line 24.** Of 11,494 single moves within a row (one letter set aside, an unknown
  inserted, key and gaps fixed), exactly two gain six matches, both on S6 row 8 (line 24, "aifredlnumfdr"): set aside
  the f at column 11 and insert at column 4 or 5. Retrospective, chosen after search; needs the lyrics; not checked here.
- He keeps the baseline for classification (witness alone 941, slip alone 944, both 947 of 978 on the edited
  reference; only the slip adds whole words, P141, 147, 168) and certifies neither. Recorded; the count above uses
  the baseline.

## Held-out scripts filed (PR #1790, 11 Dec 2026)

Craig Vander Galien filed `contributor_craigvg/heldout/` (fit on S1-S3, score S4-S6, controls; `PREREG.md`, `RESULTS.md`, `ALIGNMENT.md`). Review re-run, with the lyrics host reachable this time: the song text hash matched; `heldout.py train` rebuilt `frozen_key.json` byte for byte and `frozen_key.sha256` matches; `heldout.py score` gave identical `heldout_scores.json` (only the control web page hash differs, as his README says); the Python form of the scorer reproduced scores, matches and spans of all six cases in `alignment_scores.json`. Not re-run: the random-key and wrong-song controls (compiled scorer, no compiler here). No lyrics are committed. The test is retrospective and the pre-registration has no outside timestamp. The word count stays 122 of 205, so the class stays "not read".

## Remaining gaps

- Check of the claimed plaintext (lyrics of "Einheitslied" against the six sections) - blocker: not-attempted (lyrics host blocked from the review environment; text copyrighted)
- Section sizes: resolved by the cuts inside lines in `contributor_craigvg/alignment.tsv` (8 Dec 2026)
- Run of `contributor_craigvg/verify.py`: done by Vander Galien on the published lyrics (issue #1402, 9 Dec 2026; exit 0, 402 and 938 of 978); the lyrics host opened in the PR #1790 review (11 Dec 2026), where the held-out scripts were re-run, but `verify.py` itself was not re-run - blocker: none (workable)
- Held-out test (key fixed on S1-S3, S4-S6 on the published lyrics): run by Vander Galien, retrospective (S4 92.9%, S5 96.5% in local alignment; S6 conditional on the damage placement); scripts, frozen key and scores filed in PR #1790 (`contributor_craigvg/heldout/`, 11 Dec 2026): `heldout.py train` rebuilt `frozen_key.json` byte for byte (matches `frozen_key.sha256`), `score` gave identical scores, and the Python alignment reproduced the six cases in `alignment_scores.json`; the random-key and wrong-song controls need the compiled C++ scorer and were not re-run - blocker: none (needs a C++ compiler)
- Pass-11 deviation: selected by a fit on S1-S3 alone (frozen permutation hash checked here); its cause on the sheet unexplained - blocker: not-attempted
- Read bar measured on words, against the published lyrics with the copying changes as holes - blocker: none yet; a word audit by Youngwoo Yoon (issue #1402, 10 Dec 2026) gives 122 of 170 published tokens within the squares fully supported (122 of 205 for the whole song), reproduced here from the filed alignment; his word lengths were checked against the published song in the PR #1790 review (11 Dec 2026) and agree
- 36 absent cells (S1 3, S3 7, S6 26) and 40 disputed signs - blocker: needs-physical-access (originals, S. I. Aleshnikov, BFU)
- Letter order inside each square: a key is proposed (PR #1464), unverified here; see above
- Dotted consonant groups (nine) - blocker: no-key-material
- Transcript against the originals (Aleshnikov, BFU) - blocker: needs-physical-access

## Escalation

- [ ] siblings: none known
- [x] clear-pages: none on the sheets; the song text is the proposed plaintext
- [ ] known-keys: n/a
- [ ] print: lyrics of Einheitslied (Keller / Asriel) not seen here
- [x] key-rebuild: the order inside the squares, proposed by Vander Galien (PR #1464), not yet checked against the lyrics
- [ ] retry: after the check of the lyrics (contributor's verifier run and held-out test of 9 Dec 2026 recorded; scripts and a word count owed)
