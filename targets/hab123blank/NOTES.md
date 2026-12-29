# hab123blank: notes

This is catalogue 3807: ciphered recipes on the last leaf of a recipe book in Wolfenbüttel.
- **Shelfmark:** Herzog August Bibliothek, Cod. Guelf. 123 Blank., f. 59v, scan 00120. The facing index of recipes is scan 00119.
Status: in progress (read in part: f. 59v 106 of 169 cipher words sure, 0.627, recounted 3 Dec 2026; ff. 48v–49v 179 of 227, 0.789, 23 Dec 2026). The held-out measure of 27 Nov on f. 59v failed (0.406 < 0.503; see prereg/RESULT.md); the extended key passes the statistical validation on ff. 48v–49v (23 Dec), on a transcription made with the key known. The 16 unresolved words and a new validation are still workable, and Butzmann puts the other cipher in ff. 23v–45r.

## Prior work and credits

- **Catalogue:** Hans Butzmann, *Die Blankenburger Handschriften* (catalogue of the Herzog August Bibliothek), p. 131, as quoted in the HAB online catalogue.
  - He reports the cipher on the last verso and in some earlier recipes, without a reading.
  - He is credited for the identification of the cipher.
- **Pointer:** the catalogue entry 3807 (Codex vetting, 23 Nov 2026) supplied it. No mapping had been tested there.
- **Images:** Herzog August Bibliothek Wolfenbüttel, http://diglib.hab.de/mss/123-blank/start.htm?image=00120.
  - The images were studied from the HAB's full-resolution files (max/00119, max/00120), fetched on 27 Nov 2026.
  - The scan bears a CC BY-SA badge in its footer, but the licence was **not confirmed** on a HAB web page.
  - So **no image or derivative is included in this folder**.
- **Earlier decipherments:** none found. The checks covered DECODE, Tomokiyo's list, Lasry's inventory, the catalogue, the leads, and the open pull requests and issues.

## System

K1 is a simple substitution:
- **Vowels** move one place: a→b, e→f, i→k, o→p, u→x.
- **Consonants b to m** are numbered: b=1 (written like j), c=2, d=3, f=4, g=5, h=6, k=7, l=8, m=9. The value k=7 is attested only in *schlacken* (L31).
- **Other letters:** n→o, p→+ (a cross-shaped t), r→t (a tau-shaped t) or r, s→d, t→c (also e), q→q.
- **Word division:** words are divided, and the cipher alternates with clear Latin and German.
- **Unresolved signs:** the big z (rare, with contradictory values) and the 4-shaped q (= f in *perfecte*, not separated from q in the transcription) are left open.

## How the work was done

1. Two blind transcription passes were made by AI agents, with no key hypothesis: blind/PASS-A.txt and blind/PASS-B.txt.
2. A third agent arbitrated their 38 discrepancies on enlargements. That agent had not seen the key.
3. The key was built on lines L01–L18 only. Line L18 was decoded while the key was being built; it lies outside the held-out portion, and this is declared in the PREREG.
4. The freeze was posted on #1023, and then the single measure was run: it failed.
5. The reading by sense of the whole page comes after the measure: reading.md and reading.tsv.

All work was done by Claude Opus 5.5 agents run by Brice Dudout.

## Count

`reading.md` and `reading.tsv`: 169 cipher words, **106 sure (0.627)**, 38 probable, 9 restored, 16 unresolved (recounted
3 Dec 2026 after the maintainer's review of PR #1027: sixteen words with a place the AI arbiter settled between look-alike
shapes are probable; *compositionis* and *capellarum* are one word each; *viginti* is probable. As first filed: 125 of 171).
Length unit: words. Weight sigils and clear cursive words are not counted.

## Remaining gaps

- validation of K1 - blocker: not-attempted; the held-out test of 27 Nov failed (0.406 < 0.503) and its portion is burnt. Next: a blind transcription of an unread portion with the same system (right column of scan 00098, recipes 55-67 on 00100), a new pre-registration with a corrected `groups.py` and a lexicon without key-portion words, then one measure.
- 16 unresolved cipher words (L08 dpecf9; L09 d+p8kbdbfe, bcfrff; L11 kxbf, tf_; L13 2pH; L16 6fe; L17 tf3xxk; L19 tkk; L31 d268k25c, qxt; L36 cf, +br, fer; margin 8+, 8kof) - blocker: illegible; probably single misread signs; a blind sign sheet (q / 4-shaped q / z / 2) could settle some.
- the other cipher of the volume (Butzmann: ff. 23v–45r; scans 00096 and 00098-00100) - blocker: not-attempted; the period table on 00096 was tested on 2 Dec 2026 against our frozen reading of f. 59v and failed (0.096, below random keys; reported on this PR, not in these files): the volume uses at least two systems.
- the big z and the 4-shaped q - blocker: ambiguous; contradictory values, not separated in the transcription.
- images - blocker: not-attempted; HAB licence not confirmed on a HAB page; none included.

## Escalation

- [x] siblings: the facing index (scan 00119) read; the other cipher pages of the volume located on 2 Dec 2026 (00096, 00098-00100), a period table on 00096 tested (failed)
- [x] clear-pages: the clear Latin and German around the cipher read and used as context
- [x] known-keys: the volume's own period table (00096) tested on 2 Dec 2026: not the key of f. 59v; no other key known
- [x] print: Butzmann's catalogue (p. 131) checked; no edition or decipherment found (DECODE, Tomokiyo, Lasry, the catalogue vetting)
- [x] key-rebuild: K1 rebuilt from the page (lines L01-L18); held-out test failed
- [ ] retry: a fresh blind transcription and freeze on 00098/00100; a blind sign sheet for the unresolved signs

## Transcription doubts

From the two blind passes and the arbiter (`prereg/frozen/transcription/ARBITREE.txt`, 38 discrepancies). The arbiter is an AI agent, so every word holding a place it settled between look-alikes is counted probable.
- tau-shaped t against cross + - read: two signs (r and p); checked: arbitration on enlargements; may be one letter
- d against b at the head of bcxt (saturnus) - read: d (bowl left of the stem); checked: arbitration; words probable where settled
- 9 against g against q / 4-shaped q - read: 9 = m in cipher groups, g only in clear; the 4-shaped q left with q
- b against 6 - read: by the stem (straight b, curved 6); often hard; checked: arbitration
- 2 against z against 3 against r rotunda - read: 2 small, z large with descender (rare, value open), 3 with two bowls
- e against c in fe (et) - read: e by sense; checked: arbitration
- x against barred t in fx (L10, L17, L18) - read: x (ex), the u not shifted; probable
- r against t after f; j against i against y - read: by shape where clear, else by sense (probable)
- grouped sigil fh / fk (weights) and isolated barred B - read: clear sigils, not counted

## Maintainer review, round 5 (3 Dec 2026, PR #1027)

The points of our 28 Nov review are answered: the sixteen arbiter-settled words are probable, *compositionis* and
*capellarum* are one word each and *viginti* is probable (recounted from `reading.tsv`: 106 sure, 38 probable,
9 restored, 16 unresolved of 169, 0.627); NOTES has `Status: in progress`, `## Remaining gaps` with blockers,
`## Escalation` and `## Transcription doubts`; the contributor's own reading_review is removed; steps are dated,
`outcome.key` is partial, the country is Austria (Salzburg?), and Butzmann is credited for the identification. Added
here: the reading_review (grade B, recorded by the maintainer review; the key failed its held-out measure, so the sense
of the post hoc reading is the only evidence), `holes` 63, the credit source. The 2 Dec test of the 00096 table is
reported on PR #1027 only, not in these files. Not checked: the transcription against scan 00120.

## Update (22 Dec 2026): scans 00098–00100 (ff. 48v–49v), key completion, and validation

**Contributor:** Jakub Frąckiewicz (`kubafracek`), using AI models **Gemini Helium High** (Google; image inspection, transcription, key extension, matched control test) and **Gemini Neon** (Google; strict read-bar audit, deterministic decoding check, statistical validation). No human palaeographer check was performed. All earlier files and credits from Brice Dudout (27 Nov / 3 Dec 2026, PR #1027) are preserved untouched.

### Sources and licence

- **HAB digital library viewer:**
  - `http://diglib.hab.de/mss/123-blank/start.htm?image=00098` (f. 48v, cipher ingredient lists and procedural block)
  - `http://diglib.hab.de/mss/123-blank/start.htm?image=00099` (f. 49r, recipes 45, 47–48, 54)
  - `http://diglib.hab.de/mss/123-blank/start.htm?image=00100` (f. 49v, recipes 55, 58, 62)
  - `http://diglib.hab.de/mss/123-blank/start.htm?image=00120` (f. 59v, metallurgical assay recipe)
  - Spot-checked headings/names: scans `00096` (f. ~47v, reciprocal table), `00101`, `00103`, `00104`, `00117`.
- **Licence:** HAB digital scans display a CC BY-SA 3.0 DE footer badge. Following the folder's existing policy, scans were studied online only and **no manuscript image or crop is committed**.

### Extended System 2 key (`key_extended.tsv`)

Brice Dudout's original `key.tsv` (K1, 27 Nov 2026) is kept untouched. The earlier cipher passages on scans 00098–00100 (ff. 48v–49v) and spot-checked headings on scans 00101–00117 use the same System 2 substitution and settle the signs that were open or unattested in K1 (`key_extended.tsv`, applied deterministically by `python -I decode.py`):

- **`4 = f`** (rank 4 of consonants `b..m`): attested in *cristoffero* (00099), *fundo* (00099), *flamberger* (00100), *hofmenen* (00103), and *critoffero* (00104). This completes the `1..9 = b..m` consonant series.
- **`7 = k`** (rank 7): confirmed in *alkali* (twice on 00098) and *khrolo* (00101, matching index *aquae Caroli*), alongside *schlacken* on f. 59v.
- **`z`**: open. The word read as *zinobrii* (00100, recipe 55) on 22 Dec is `2kop1tkk`, *cinobrii*; the value `z = z` is kept in the table only for the rare `z` of f. 59v.
- **`y = y`**: attested in *rostayscherin* (00103, recipe 81).
- **Allographs:** `j = b` (kept from K1), `s = g` (cursive variant of `5`), `T = r` (tall tau variant of `t`/`r`), `e = t` (open-top `c`).
- **`q`, `4` and `9`:** on scans 00098–00100 these are three signs. `q` is plain q (*quinta*, *quintam*, *aqua* twice, *que*) and `9` is always `m`: it stands for `q` in no word there. On f. 59v the question was not checked again. `x` stands for `u`/`v` and also for `x` (*ex*, *borax*, *extractum*, *fixum*); every word with `x` read as x is bracketed and counted as a hole.

Cross-folio spot checks reproduced by `control_test.py`:
- Scan 00101 r. 72: `b 76tp8p` → `a khrolo` (index: *aquae Caroli*)
- Scan 00103 r. 81: `6p49fofo rpdcbyd26frko` → `hofmenen rostayscherin`
- Scan 00104 r. 88: `b2tkcp44ftp` → `a critoffero` (*Cristoffero*)
- Scan 00117 (under f. 58r alphabet): `9btsbtfc` → `margaret`

### Statistical validation and control tests

**The pre-registered held-out test of 27 Nov 2026 on f. 59v failed** (0.406 against a bar of 0.503, `prereg/RESULT.md`). The later tests below do not undo that result.

1. **First statistical validation, 22 Dec 2026, on the first transcription (replaced, see the update of 23 Dec):**
   - Tested `transcription_98_100.txt` decoded deterministically with `key_extended.tsv` (`1,167` read signs, `7` unmapped signs, `24` types, `48.62` tokens/type, `1,146` letters, Latin order-4 character model `la`, polyphony `0.0`).
   - Reading score: **`-2.733`** per letter.
   - Null 1 (200 random keys): mean `-5.836`, SD `0.511`, max `-4.190`, **`z = 6.1`**, `p = 0.005`.
   - Null 2 (6 annealed shuffled-ciphertext refits): mean `-3.572`, SD `0.041`, max `-3.525`, **`z = 20.7`**, `p = 0.1429`.
   - Annealer power on real ciphertext: `-2.680`.
   - **Verdict: `pass`.**

2. **Cross-folio matched control & negative control (`control_test.py`):**
   - Frozen pre-key artifacts in `verification/` (LF SHA-256 hashes recorded in `verification/SHA256SUMS` and protected with `-text` in `.gitattributes`):
     - `verification/transcription_98_100_frozen.txt`: `265d2951e04254093634408bef37bba28e3141d7e33c0563fda09aa54ba6a0e2`
     - `verification/transcription_59v_frozen.txt`: `d2d7f18a29028658168a0291bd6daf773ac3362cbaa183c1c9bcc321a682a007`
     - `verification/key_from_98_100.tsv`: `b549ab9126d8f948938fc2dcbae0418aa21a624a8c49997a8928003213562cd4`
   - **Order caveat:** All three frozen files and the `control_test.py` result are submitted together in this pull request (not pre-published in an earlier pushed commit or `#1023` comment, and K1 for f. 59v was already on `main` from PR #1027). The internal blind/held-out ordering therefore rests on our own record.
   - Scoring `verification/key_from_98_100.tsv` (22 entries) on `verification/transcription_59v_frozen.txt` (161 tokens, 852 chars) under a combined Latin/German trigram model gives **`-8.1686`** per trigram vs 200 shuffled random keys (mean `-13.0789`, SD `0.8788`, max `-10.9826`, **`z = +5.59`**, beats **200/200**).
   - **Negative control (scan 00096 reciprocal table):** Scoring the reciprocal table on scan 00096 (`f. ~47v`) on `verification/transcription_59v_frozen.txt` gives **`-16.2418`** (`z = -3.60`), reproducing Brice Dudout's 2 Dec 2026 finding that the volume uses at least two cipher systems.

### Strict read-bar counts (22 Dec 2026; the ff. 48v–49v count is replaced on 23 Dec)

Every letter supplied or altered against the unedited deterministic `decryption_*.txt` (including secondary values of polyphonic `9 -> q` and `x -> x`) and every doubtful or unreadable word is marked in `[...]` / `[?word]` and counted as a hole:

- **`ff. 48v–49v` (`scans 00098–00100`, `reading_98_100.md` / `translation_en_98_100.md`):** **211 cipher words, 115 sure, 96 holes (`read_share = 0.545`)**. Marked **`decoded, not read`** in `profile.json` (mostly ingredient lists and short recipe headings/notes, below the 60% per-document floor because of single-letter transcription slips and polyphonic `9`/`x`; no contributor self-assigned `reading_review`).
- **`f. 59v` independent cross-check (`reading_59v.md` / `translation_en_59v.md`):** **152 cipher words, 104 sure, 48 holes (`read_share = 0.684`)**. Provided alongside Brice Dudout's primary `reading.md` (`106` of `169` = `0.627`, `63` holes, maintainer review grade B), which remains the counted `read in part` entry in `profile.json`.

### Updated transcription doubts (22 Dec 2026, scans 00098–00100 and f. 59v cross-check)

- `4` vs `q` (00099–00100 *cristoffero*, *fundo*, *flamberger*; 00103 *hofmenen*) - read: `4 = f`; checked: image, decode; completes consonant numbering `1..9 = b..m`
- `7` (00098 *alkali* twice; 00101 *khrolo*; f. 59v *schlacken*) - read: `7 = k`; checked: image, decode; matches facing index *aquae Caroli*
- `9` vs `q` (00098–00099 *quinta*, *aqua*; f. 59v *quia*, *quodlibet*, *quatuor*, *quantitate*) - read: polyphonic `9 = m` (primary) and `q` (secondary); checked: image, decode, transcription; every `9 -> q` word marked as a hole in `reading_*.md`
- `x` for `u`/`v` vs `x` (00098 *borax*, *extractum*, *ex*; f. 59v *ex*, *reduxi*) - read: `x = u/v` (primary) and `x` (secondary); checked: image, decode, transcription; every `x -> x` word marked as a hole in `reading_*.md`
- `r`/`t`/`k` confusion in small cursive lists on 00098–00100 (*urttrioli*, *uirrdis*, *solurtur*, *sauguis*, *humasus*) - read: left as transcribed in `decryption_98_100.txt` and bracketed as holes in `reading_98_100.md`; checked: image, decode; awaits high-zoom re-pass
- `z` (00100 *zinobrii* vs f. 59v cursive `2`/`3` slips) - read: `z = z` in *zinobrii*; checked: image, decode, transcription; f. 59v *abizere*/*conposizronis* left marked as holes

### Updated remaining gaps (22 Dec 2026)

- scans 00098–00100 single-letter slips and unresolved recipe words (96 of 211 words marked as holes in `reading_98_100.md`) - blocker: workable; enlarged ink re-audit of 00098–00100 (especially `r`/`t`/`k` and `9`/`q`) can move `ff. 48v–49v` above the 60% floor
- f. 59v unresolved cipher words (Brice Dudout's 16 unresolved words in `reading.md`; 48 strict holes in cross-check `reading_59v.md`) - blocker: illegible; partly cursive ambiguity and polyphony (`9`/`q`, `x`)
- other cipher system in the volume (reciprocal period table on scan 00096 / f. ~47v and any remaining cipher passages in ff. 23v–45r) - blocker: not-attempted; negative control confirms 00096 table is distinct from System 2 (`z = -3.60` on f. 59v)
- manuscript images - blocker: not-attempted; HAB scans show a CC BY-SA 3.0 DE badge, kept linked only and not committed in this folder

## Update (23 Dec 2026): second transcription of scans 00098–00100

The maintainers' review of PR #3191 found many misread signs. All cipher on the three scans was transcribed again from enlargements of the full-size HAB files (`max/00098`–`max/00100`, 2997 × 4178 px), by Claude (Anthropic) run by Jakub Frąckiewicz. The reader knew the key and the first version, so this is not a blind transcription, and no human palaeographer has checked it.

- **Count:** 227 cipher words, **179 sure (0.789), 48 holes** (178 of 225 before the blind reading below). The count of 22 Dec was 115 of 211 (0.545). The state is now "read in part" (maintainer review of PR #3191, grade B).
- **Signs settled:** *fex aceti* (`4fx`), *fel uitri* (`4f8 xkctk`), *uittri* (`xkcctk`), *alumen plumosum* (`+8x9pdx9`), *capitis* (`2b+kckd`), *uiridis* (`xktk3kd`), *cum fermento* (`4ft9focp`), *alembicum* (`b8f91k2x9`), *donec nichil solis* (`3pof2 ok26k8 dp8kd`), *cinobrii* (`2kop1tkk`), *spiritus alummi et salnitri*, *facit residenciam*.
- **Added passages:** names in recipes 57–61, 63 and 67 on 00100 (*iohannes mockner*, *mock*, *mocken*, *ueuer*), one word in recipe 67, and a line in the right margin of 00098. Whether *ueuer* is the "Jorg weber" named in clear on 00099 is open.
- **Recipe 45:** `d26f3f8d 2po f+k8fo2kb9` reads *schedels con[tra] epilenciam*.
- **Validation again (`docs/_validate.py`, 1,274 signs, 21 types):** reading −2.457 per letter; 200 random keys mean −5.815, max −4.664 (z = 6.1); 6 refits on shuffled text mean −3.624, max −3.593 (z = 37.9); annealer on the real text −2.457. Verdict: pass. Because the key was known during transcription, this shows that text and key fit each other, not an independent confirmation.
- **Blind second reading (23 Dec 2026).** A separate Claude run was given only the three scans and a list of sign shapes, without key, transcription or notes. Compared sign by sign (T with t, j with 1 and z with 2 taken as one sign), it agrees with 1,257 of the 1,267 signs of the second transcription. It also found two words missing here, both confirmed on the scan and added: `+ft` (*per*) before *alembicum*, and `xf1ft` in recipe 53 on 00099 (perhaps the name *Ueber*, kept as a hole because the third sign is unclear). Both readings are by AI and may share errors; no human palaeographer has checked the page.
- **Frozen files:** `verification/` is unchanged; `control_test.py` still uses it.

### Transcription doubts (23 Dec 2026)

- 00098 *xkcctk* after *quinta essencia*: the third sign is closed like an a. *sal alkuli*: `x` where *alkali* needs `b`.
- 00098 `d8x9fo` (*alumen*): first sign a blot between d and b. `2f+f`: *cepe* or, with t, *cere*. `4xdx9`: first sign faint.
- 00098 `dp8kd` after *fermento*: d or b. `df+ft b2kp`: *seper acio* as written, sense open. The end of the last line (`d+xd p kpxkd`) is partly blotted.
- Signs the blind reading saw differently, kept as they were: 00098 `6x9boxd` (the o is a ring with a dot above, perhaps 8), `8b+kb` (first sign overwritten, perhaps d), `db8kctk` (the t is a cross like +), and the word after `6kftpo` in the margin. The cedilla-like tail on the c of *acetum* (`b2fex9`, 00099) was read there as plain c. `xf1ft` (00099, recipe 53): third sign 1, 7 or x.
- 00100 `xfxtd k5t db8ok` (recipe 55): signs clear, sense open. `dkof 8bcftf` (*sine latere*): d or b, and c or t. `2tkdp4`: the first sign is a large z-shaped 2.

## Test of `x` read as the letter x (29 Dec 2026): not validated

Brice Dudout, with Claude (issue #4882). The rule: `x` is the letter x in five contexts (sign before, sign after; # is the end of the word), and u elsewhere: (b,#), (f,#), (f,c), (k,k), (k,x). It was taken from ff. 48v-49v and applied to f. 59v. The criterion was hashed before the measure (SHA-256 beginning ebf2d1bdcb47).

- Result: 2 of 2 words right, but the best control also has 2 of 2. Only one form changes (`fx`, *ex*), and the criterion asked for at least 3. The rule is neither validated nor refuted. The portion was not blind; one model reader.
- The count does not change: 179 of 227 on ff. 48v-49v, 285 of 396 with f. 59v. If the rule were validated, 13 words would be read, 192 of 227 (0.846) and 298 of 396 (0.753). At review the five contexts were found 13 times in `transcription_98_100.txt`, which agrees. The measure itself was not run again: its files are not here.
- Next: a new portion with at least 3 different words that have `x` (scans 00101 to 00116).
- Scan 00098, to be checked by a second reading: a stroke of abbreviation may be missing in the transcription over `2x` (*cu[m]*) and over `d+xd` (*sp[irit]us*). That would be two more words, 181 of 227. Not counted.
