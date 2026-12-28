# birago1572: Lodovico Birago to the Duke of Nevers, Saluzzo, February-October 1572 (BnF fr. 3251, nine letters)

Status: read in part (30 Nov 2026). Nine cipher letters of 1572 read with S. Tomokiyo's published Nevers-Birago key, corrected here. By the README read bar (sure words only, 19 Nov 2026), measured with `research/reading_audit/v10_relabel.py`: no. 87 0.900 (it has a decipherment of the time, so this is the check of the key), no. 90 0.889, no. 86 0.834, no. 77 0.879, no. 71 0.780, no. 85 0.784; no. 82 and f. 166 read (no hole); no. 73 decoded, not read. Whole target 721 of 831 measured words (0.868). Figures after the blind shape plate 161 (30 Nov) and the inventory of forms (1 Dec 2026); before them, see the solution steps in profile.json.

Recount of 24 Dec 2026, after corrected passages were carried into `texts/*_reading.md` (last section): 758 of 836 measured words (0.907). The figures above and in the table below are those of 1 Dec 2026.

Recount of 27 Dec 2026 (last section): 774 of 835 measured words (0.927); no. 87 0.964, the other long letters still under 0.95.

Contributed by Brice Dudout (L'Europe chiffrée), with Claude Opus 5.5 agents. **The key is Tomokiyo's**, not ours: Satoshi Tomokiyo, Cryptiana, `nevers.htm`, "Nevers-Birago Cipher (1572)", reconstructed from the decipherment attached to no. 87. What is ours: the transcription, the corrections to the key listed below, and the readings of the letters no one had read.

## Documents

BnF français 3251 (Nevers papers), Gallica `ark:/12148/btv1b9060248g`; Gallica view = folio + 3 for these leaves. Letter numbers are Tomokiyo's.

| doc | date | folios | cipher words | state | read share |
|---|---|---|---|---|---|
| no. 71 | 7 Feb 1572 | f. 139v | 45 | read in part | 0.780 |
| no. 73 | 27 Mar 1572 | f. 144r-v | 35 | decoded, not read | - |
| no. 77 | 9 Jun 1572 | f. 152r-v | 24 | read in part (4 holes, over the floor of 2) | 0.879 |
| no. 82 | 27 Jun 1572 | f. 160r | 4 | read | 1.0 |
| f. 166 | 2 Jul 1572 | f. 166r | 6 | read | 1.0 |
| no. 85 | 29 Jul 1572 | f. 168r-v | 31 | read in part | 0.784 |
| no. 86 | 27 Aug 1572 | ff. 174r-175v | 208 | read in part | 0.834 |
| no. 87 | 8 Sep 1572 | ff. 178r-179r | 217 | read in part; existing decipherment of the time | 0.900 |
| no. 90 | 2 Oct 1572 | ff. 184r-185v | 233 | read in part | 0.889 |

f. 166 is not in Tomokiyo's list; it is probably his no. 84.

Before the 19 Nov 2026 rule, counting probable words as read ("by sense"), no. 86 came to 201/208 (96.6%), no. 87 to 213/217 (98.2%) and no. 90 to 220/233 (94.4%). Those figures are kept in each reading's Count section. They no longer decide the class.

## Earlier work (anteriority)

- **No. 87:** a decipherment of the time, letter by letter, is on a slip pasted on f. 179r (Gallica view 182). Tomokiyo built the key from it. Our reading of no. 87 is therefore a **verification**, not a new reading.
- **Nos. 77 and 82:** anonymous modern slips loose in the volume (squared paper, Gallica views 154 and 164) decipher these passages in part.
  - The no. 77 slip leaves dots for the signs it did not identify; our reading fills those gaps.
  - The no. 82 slip reads "S. Andrea" where the cipher spells Sanfrè.
- **Nos. 71, 73, 85, 86, 90 and f. 166:** no published reading found (checked 30 Nov 2026). They are **not** listed as unsolved by
  Tomokiyo: his unsolved list (cryptiana code/unsolved.htm, as quoted in lead 2724 of `research/leads.json`, fetched 15 Nov 2026) says
  'Some letters from Lodovico Birago to the Duke of Nevers from 1570-1572 preserved in BnF fr. 3251 can be deciphered by using keys reconstructed from already deciphered materials', and lists only the numeric paragraph of 13 Nov 1571 (`targets/birago`) as unsolved; his nevers.htm gives the
  key rebuilt from no. 87's decipherment for ff. 138-184. So the claim here is "no reading found", not "listed as unsolved".
  (Corrected 3 Dec 2026; the first version of this note said "Tomokiyo lists them as unsolved".)
- **Lead 2724** (`research/leads.json`, closed as key_lookup on 16 Nov 2026: the Birago letters of fr. 3251 and fr. 3252) is the lead
  this target answers for the 1572 letters.
- **Siblings in the repository:**
  - `targets/birago`: f. 119, 13 Nov 1571, numeric, a different system; read in part in December 2026 (issue #3692).
  - `targets/birago1571`: G. Lasry's reading of 5 Apr 1571, fr. 3252, with the Ceppo-Nevers key.
- The Ceppo-Nevers letters of 1570-71 in this volume (nos. 6, 11, 18, 45) were also worked and are **not** in this pull request: they are read in part, 40-81%, and need another pass. Tomokiyo's and Lasry's Ceppo keys agree on about 110 signs checked.

## System and key (`key.tsv`)

- **Writing:** Italian, symbol substitution, word division not kept.
- **Letters:** a few homophones (a, e) and signs for doubled letters (ll, ff, tt, bb).
- **Word signs:** che, per, quello, di, del, non, questo, questi, ancor, Sua Maestà.
- **Two-digit codes:**
  - from Tomokiyo: 85 Carmagnola, 86 Turino, 89 Ugonotti;
  - from the no. 87 slip: 8 Re, 47 M. di Bellegarde, 50 Francia, 88 cattolici;
  - no value: 53, 58, 67.
- **Marks:** signs at the edge of a passage are marks, not letters.
- **Source column:** `key.tsv` gives the source of every value: T = Tomokiyo; T* = Tomokiyo's sign with its value corrected here; 87s = the slip of no. 87; R = read here, with the number of occurrences.

Corrections and additions to Tomokiyo's table, each with its occurrences:
- The **o-sign (ɳ) is o, not i**: 10 cases in no. 87 (loro, tolto, sono, suo, può, comando, Ravello, di modo, esendo). The clerk who wrote the slip read i, and the key took that value from the slip.
- The **double cross has two forms** at full size on no. 87: thin with horizontal bars = e, thick with slanted bars = n (12 cases checked, no counter-example).
  - The transcriptions of the other letters do not separate the two forms. There every double cross is coded `#?` (e|n) and read by sense.
  - No. 90 was first coded with the split. The independent review found the reading taking the thick form as e, so no. 90 was recoded `#?`.
- **Barred b has two forms** (inventory of forms, 1 Dec 2026): the round bowl (б) is p (64 cases); the flat-headed form (Ƃ, code `Bf`, the same form as `Eb` = et) is the conjunction e or et (13 cases). The earlier rule "alone = e, in a word p" was this distinction seen through the transcription.
- **Dotted delta = questo** (the dot, not the bar, marks it); plain delta = g. **Fork (ψ) = si** (2 cases, from context, probable).
- The **= sign is f** (fratello, fastidio, Sanfrè; once s).
- The **4** is g or t (servigio / servitio): open.
- **Small o** = q/c; **looped cross** and **p with a loop** = a; **m with a tilde** = ll.

Signs the key gives two values (d|s, p|e, g|t, f|s, e|n) appear in the decryption as `(d|s)`. The reading picks one by sense, without a mark, since both values are the key's. Every letter the key does not give is marked in the reading, as `[x]` or `[?x]`.

## Files

- `texts/<doc>_signs.txt`: transcription codes, one manuscript line per line.
- `texts/<doc>_decryption.txt`: `python decode.py texts/<doc>_signs.txt`, the unedited output of `key.tsv`.
- `texts/<doc>_reading.md`: Italian reading, English translation, notes and counts.
  - Spelling of the cipher kept; clear text around the cipher in ⟨angle brackets⟩ (`clear_markup` in the profile).
  - `[?word]` = probable; `wor[d]` = letters supplied; `[...]` = unread word; `[47 = M. di Bellegarde]` = a code valued by `key.tsv`.

## Transcription doubts

Sign forms: a full inventory of the forms used in the nine letters (100 forms, each with 2-3 located examples on the Gallica views) was made on 1 Dec 2026, after the blind plate showed that some forms had no matching option. It is kept with the contributor's working files (images not included). What it changed is listed here.

- ◬ dotted delta (no. 86 f. 174v V16, before "nome") - read: [?questo]; checked: image, decode, blind plate 161 (Brice Dudout, q10: dotted delta). Probable by the plate's rule.
- Dotted delta (no. 90 B5, "che ‹Δ̇› del tutto") - read: [?questo]; checked: image, decode, blind plate 161 (q08). Probable.
- Delta before "particolar" (no. 85 f. 168r l2) - read: questo; checked: image (inventory: dotted), decode.
- Barred b, flat-headed (nos. 71 l2, l3 ×2; 77 l3; 86 V3, V11, V14; 90 V2, B3, B6, s3:L1; f. 166 ×2) - read: e/et; checked: image (inventory), decode. Before: coded P (p|e).
- "qual" of no. 71 ll. 3-4 - read: the cross-and-bar sign is di; checked: image (inventory), decode ("anima e corpo di 47").
- Cross with four dots (no. 71 l2 sign 14) - read: left as a hole, outside the key; checked: image, decode; no value in Tomokiyo's table or on the slip.
- z3 at no. 90 s2:L2 (the hooked h, G) - read: "Cenchio" (Cengio); checked: image (inventory), decode.
- Fork ψ (no. 90 B1b; no. 86 V21) - read: [?sì] / si; checked: image (inventory, two cases), decode. On plate 161 (q03) Brice Dudout answered "none of these forms: it is a fork"; the value comes from context.
- `y` open sign (no. 90 A11, "di lui ‹y› non anche buono") - read: [...]; checked: image, decode, plate 161 (q01: "none of these forms", remark "a y"), inventory: one case, outside the key.
- Rubbed sign (no. 86 V11 end, "po?uti") - read: left as a hole (the loop with a slanted stroke `ik` would be i, as in V22 "il", but "poiuti" gives no word); checked: image, decode, plate 161 (q09: none of the offered forms).
- Cross of the name "m?nin" (no. 86 V12) - read: a ("manin"), no place identified, left as a hole; checked: image, decode, blind plate 161 (q04: looped cross = a).
- First sign of `Pk il N8 n9 A` (no. 90 B7) - read: l ("li [Re] na"), no word, left unread; checked: image, decode, blind plate 161 (q05: ƚ = l).
- Double cross, thin or thick (all letters except no. 87, 196 cases) - read: e|n by sense; checked: image (no. 87 at 1:1, 8 of 8 on plate 162), decode; not separated in these transcriptions, the sort of the 196 on the images is the next check.
- `z3` (no. 90 A11 [?soggetto]) - read: as letters, probable; checked: image, decode; conflict with the key open.
- 4 (no. 90 A11 "so4etto", B4 "servitio") - read: g or t by sense; checked: image, decode; open.
- `t pi M~ L H` (no. 87 f. 178v l5) - read: "mollie" (*la moglie*); checked: image, decode, the slip of the time ("lamossi").
- Line ends of nos. 71 and 85 (in the gutter) - read: left as holes; checked: image, decode; hidden in the binding.

## Blind plates

**Blind plate 161** (Brice Dudout, answered 30 Nov 2026, 23:09 UTC). Seven doubtful signs of nos. 86 and 90 plus 3 hidden controls (π, ∞, θ); rule hashed before the thumbnails (sha256 `1f5fd409…afc31a`); options were forms of the same hand, nearby text blurred. Controls 3/3. Results: q08 and q10 dotted delta = questo (+2 probable words: the read share does not move, by the plate's own rule a single human call gives a probable word); q04 a, q05 l (no word); q01, q03, q09 "none of these forms" (remarks noted, nothing added). Fewer than 8 target signs: no `sign_check` record. Gallica images ("Source gallica.bnf.fr / BnF"); none included.

**Blind plate 162** (Brice Dudout, answered 1 Dec 2026, 07:38 UTC). Blind check of the inventory's new identifications before this branch was pushed further: 16 target signs plus 3 hidden controls (π, ∞, θ). Rule and full specification hashed before the thumbnails were built; question order and option order drawn from fixed seeds; options were forms of the same hand, nearby text blurred. Controls 3/3.
- Double cross, 8 cases drawn at random (seed 1122572; 4 in no. 86, 4 in no. 90), options thin double cross (e in no. 87), thick double cross (n in no. 87), double gallows (decoy). The shape chosen agreed with the value the sense asks for (fixed before the plate) in **8 of 8** cases, none "cannot tell". By the plate's rule the thin/thick split holds outside no. 87; a full sort of the 196 `#?` signs on the images is now justified (not done yet). Both values are in the key, so the read share does not move.
- Inventory identifications, all **confirmed** (the shape of the inventory was chosen each time): flat-headed Ƃ = e/et (no. 86 V14, no. 90 B3), round б = p (no. 86 V2 "pratica"), fork ψ = si (no. 86 V21), hooked h (no. 90 f. 184r "Cenchio"), double gallows = di under the two "qual" of no. 71 (l3, l4), dotted delta = questo (no. 85 f. 168r l2). The readings of commit 4408d68feb stand unchanged; figures above are unchanged.
- One measure only: no second plate on the same signs. Gallica images ("Source gallica.bnf.fr / BnF"); none included.

## Corrections to Tomokiyo's key (credited to Brice Dudout, with Claude)

Recorded as corrections to S. Tomokiyo's Nevers-Birago key (1572), each with its evidence above (`## System and key`):
- the o-sign ɳ is o, not i (10 cases in no. 87; the slip of the time read i, and the key took that value from the slip);
- the double cross has two forms: thin = e, thick = n (12 cases at full size in no. 87; blind plate 162: 8 of 8 outside no. 87);
- barred b has two forms: round б = p (64 cases), flat-headed Ƃ = e/et (13 cases; plate 162 confirmed);
- additions: dotted delta = questo, fork ψ = si (probable), = sign = f, looped cross and p with a loop = a, m with a tilde = ll.

## Remaining gaps
- no. 71 (0.860; 7 holes in 50 measured words): the ends of lines 1, 2, 3 and 5 in the gutter (tengh[...], fa[...], co[se] [...]) - blocker: illegible; hidden in the binding, a photograph of the opened volume or the leaf at the BnF would be needed
- no. 71: l. 2 sign 14, a cross with four dots, outside the key ([...] after "da 47") - blocker: no-key-material; one occurrence in the nine letters, no value in Tomokiyo's table or on the no. 87 slip
- no. 85 (0.892; 4 holes in 37 measured words): a struck or blotted sign after "sii", the sign before "osa", and "[?servigio]", written "reruigio" - blocker: illegible; looked at again on the image on 24 Dec 2026
- no. 86 (0.895; 23 holes in 219 measured words): probable words, and letters hidden in the gutter (res[ta], p[a]tire, gi[un]ta, capitan[i], co[se], mo[do], c[on]) - blocker: illegible; in the binding; the other groups were retried on 23-24 Dec 2026 (last section)
- no. 90 (0.913; 23 holes in 264 measured words): `y`, outside the key (section 6), and the groups after "se mai" (section 2) and "se si" (section 7) - blocker: no-key-material; looked at again, no word
- no. 90: the blot after "habbi" (section 7) and two signs in the gutter of f. 184v - blocker: illegible
- code 15 (no. 90 A11) and 3 of the 196 double crosses - blocker: open-codes; the other 193 were sorted on the images on 23 Dec 2026 (one bar = e, two bars = n; `verification_kubafracek/`)
- no. 73 - blocker: no-key-material; many signs outside the 1572 table
- codes 53, 58, 67 (no. 90) - blocker: open-codes; not in Tomokiyo's table nor on the no. 87 slip

## Escalation
- [x] siblings: no. 87 (decipherment of the time) used to check the key; the Ceppo-Nevers letters of 1570-71 of the same volume (nos. 6, 11, 18, 45) worked with Tomokiyo's and Lasry's key (read in part, not in this PR); `targets/birago1571` (Lasry) and `targets/birago` (numeric, other system) compared; lead 2724 linked
- [x] clear-pages: the clear text around each cipher passage read; "Conte da Coconato" in clear in the same volume
- [x] known-keys: Tomokiyo's Nevers-Birago key (1572) applied; Lasry's and Tomokiyo's Ceppo keys checked on the 1570-71 letters (a different cipher)
- [x] print: no edition of these letters found; Tomokiyo's and Lasry's lists checked (see Earlier work)
- [x] key-rebuild: key corrected (o-sign, double cross, barred b, new word signs; section above), each from occurrences in the letters
- [x] retry: nos. 71, 85, 86 re-read after the inventory of forms (1 Dec 2026) and blind plates 161 and 162; the readings above are the result
- [x] retry: 23 Dec 2026 (KubaFracek, last section): the 196 double crosses sorted on the images and the holes looked at again; f. 166 corrected in `texts/`, the other changed passages stand in `verification_kubafracek/readings_revised.md` and are not counted yet (carried over and counted on 24 Dec 2026, last section)

## Review

On 30 Nov 2026 an independent Claude agent, which had not written the readings, reviewed the texts against the decryptions (decode.py re-run, identical output).
- **Grades:** no. 87 A, no. 77 A, no. 82 A, f. 166 A; no. 86 B, no. 90 B, no. 71 B, no. 85 B; no. 73 confirmed "decoded, not read".
- **Corrected after the review:**
  - "la mollie" (his wife) in no. 87, where the reading had a hole;
  - spelling normalisations, now as ciphered (alteze, pasate, affetionatisimo, disimuli, baro[n]e);
  - o[?c]casione (no. 77) and contrapesarn[e] (no. 71);
  - the translation of no. 86 V4;
  - the double cross in no. 90 (see above).
- **Open:** z3 in no. 90, and "temeno" (perhaps "né meno") in no. 90 passage 5.

## Credits

- Key: Satoshi Tomokiyo, Cryptiana (https://cryptiana.web.fc2.com/code/nevers.htm).
- Decipherment of the time on no. 87 (BnF fr. 3251 f. 179r).
- George Lasry, for the 1571 sibling (fr. 3252, `targets/birago1571`).
- Transcription, key corrections, readings: Brice Dudout with Claude.

## Second transcription and sort of the double cross (23 Dec 2026, KubaFracek)

Work by Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz (KubaFracek), on the BnF images (`btv1b9060248g`). It takes up the open "retry" line of the Escalation list. All files are in `verification_kubafracek/`; no earlier file, reading, key or figure is changed.

**Blind transcription.** Nos. 71, 85 (f. 168r), 86, 87 (f. 178r-v) and 90 (ff. 184r-185r) were transcribed by shape before the sign files, decryptions and readings were opened (only the code column of `key.tsv` and folio numbers from these notes had been seen). SHA-256 of `blind_transcription.txt`, recorded at that point: `7ecda0f5a8115a7ec0d67ef656b564a2b97d09d160bf99f2d3e39a9769c822f3`. The order rests on our own record. ff. 168v and 185v and nos. 73, 77, 82 and f. 166 were looked at later, with the files open: not blind.
- `compare.py`: 2,625 signs paired, 2,585 the same (98.48%), 40 different; 24 only in the blind text, 10 only in the files.
- Of the 40, 19 are corrected in `corrections.tsv` after a second look at the image; the other 21 are errors or doubts of the blind text, or edge marks named differently, and change nothing. `corrections.tsv` has 42 lines: the rest are omitted or doubled signs, signs our first comparison counted as the same form, and signs from the leaves read with the files open. Most of these second looks were made knowing the reading; each line says what the shape is.

**Double cross.** The clearest description of the two forms is the number of bars: two uprights crossed by ONE bar = e, by TWO bars = n (the notes above say thin / thick, the same split). Of the 196 `#?`, 161 have a blind form, 32 a form read later; 3 are no double cross or cannot be told (no. 86 V3.27 is the word sign di; V13.14 does not exist; V8 end is in the gutter). `test_double_cross.py`:
- against the letter the older readings chose by sense: 147 of 150 blind forms agree (98.0%). Best constant guess 76; forms shuffled inside each letter: mean 75.3, best of 20,000 runs 99. This value is not independent of the text, but it was chosen without the form.
- the three exceptions: no. 86 V18.20 (the reading "ni" should be "ei"), no. 90 B1.1 (our blind form was wrong, the sign has two bars), no. 90 B9.9 (an unread word).
- no. 87, against the H / # coding of the file: 82 of 85.
- without the older readings, letter trigrams of no. 87 only: log-likelihood -5701.7 with the forms as found, -5990.2 (sd 30.2) shuffled, best of 2,000 runs -5865.7.
- forms read later: 27 of 28 agree; the exception, f. 166, is a misreading (below).

**Changes to the key** (`key_additions.tsv`, used only in that folder):
- theta crossed by TWO bars = **da** (3 cases: no. 86 V13, no. 90 A2 and B6); it had been coded as the theta with one bar, a;
- the **4 is g** in all 8 cases; t is impossible in agiutto, megio, sogetto. This closes "g or t: open";
- two small rings one above the other = c or cc (4 cases);
- 15 is one more open code (no. 90 A11, "sogetto del 15").

**Readings that change** (`readings_revised.md`, from `signs_v2/`, written by `build_v2.py`):
- no. 71: "f[a]vore et agiutto da [47]", "tutto", "facci del servitore";
- no. 86: "li huomini da beni et [cattolici]", "con Costanzo Cordero, di manie[ra] che" (no lordship after the name), "il servigio del [Re] io non aquisti la mala gratia" (not "di Dio ... acquistarsi"); the turned barred A of f. 175v is an opening mark;
- no. 90: "prattica" and "effetto" (the clerk made no slip), "sopraintendente, meno venutone" (not "temeno"), "né altri de soi habbi", "depende da la casa di Memoransi e favorise li [Ugonotti] a ogni suo potere", "sogetto del [15]" (the z3 conflict is gone: ring with an s-tail = tt);
- f. 166: "il castello non vale nulla" (not "e va annulla").

**Not solved:** codes 53, 58, 67, 15 (one case each, no evidence); the cross with four dots (no. 71); `y` (no. 90 A11); "sedisprgnasino" (no. 90 B9); "se mai e e n saranno" (no. 90 s2); "[?]ruigio" on f. 168v (the first sign is r where the sense wants s); all letters in the gutter. No read share was counted again and `fraction_read` is unchanged; the word classes of the new readings are for the review. No. 82 stands on the leaf with the modern number 162r, the notes say f. 160r; not settled here.

## Corrected passages carried into the main reading files (24 Dec 2026, KubaFracek)

Follows the comment on PR #3441. Work by Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz (KubaFracek); no human palaeographer has checked it. The sign and decryption files of 1 Dec 2026 in `texts/` are unchanged; the readings of nos. 71, 77, 85, 86, 87 and 90 now follow `verification_kubafracek/signs_v2/`, and `profile.json` points there, as it already did for f. 166.

**Second look.** Every sign behind a changed word was looked at again on the images (`btv1b9060248g`, views 141, 154, 171, 172, 178, 179, 181, 182, 188, 189), nos. 71 and 85 and f. 185r, which the review of PR #3441 had not checked, included. This look was made knowing the reading: it is not blind. No correction was refused by the image. Two words are carried over only as probable: no. 85 "servigio" and no. 86 "è" (below). F. 166 was already corrected; no. 82 does not change.

| letter, place | old | new | reason (what the image shows) |
|---|---|---|---|
| 71 f. 139v l. 1-2 | cercare [...] / [... 2] da [47] qual contrapesarn[e] | cercare f[a]vore / et agiutto da [47] [...] contrapesare | f at the gutter; 4 = g; ring with s-tail = tt; the cross with four dots has no value ("qual" was no reading of it); q with a foot = e |
| 71 f. 139v l. 4 | tu[?t]to | tutto | ring with s-tail = tt |
| 71 f. 139v l. 5 | fa[?ci] | facci | two small rings = c or cc, then D = i |
| 77 f. 152r l. 2 | sen[?z]a alcuna o[?c]casione | senza alcuna occasione | open cup = z; two small rings = c or cc |
| 85 f. 168r l. 1 | avan[z]ato | avanzato | the sign is filled with ink, but its outline is the open cup |
| 85 f. 168v l. 2-3 | si[...][?a] tanto fastidio da [... 2] da [?c]osa al re [...] loro | sii [...] tanto fastidio dà a me, ma da [?c]osa al [?servigio] loro | crosses sorted by bars; one struck or blotted sign after "sii"; "ma" clear; the last word is written "reruigio", r where the sense wants s |
| 86 f. 174v V3-V4 | E [...] già ... [?n'è restato] travagliati | et di già ... ne restano travagliati | two uprights with outer stubs and no bar = di; plain 9 = n |
| 86 f. 174v V10-V13 | lui [?res[o]] domestico loro [...]; Ugonotti sono [...] con [?Costanzo] [?Cordero] di [...], che li huomini [...] et [88] | lui res[ta] domestico loro; et deti Ugonotti sono poi u[ni]ti con Costanzo Cordero, di manie[ra] che li huomini da beni et [88] | ring with inner upright = d; crosses sorted; p with one bar = a; theta with two bars = da; one cross after "be", not two |
| 86 f. 174v V16 | nome di baron | nome del baron | box sign = del |
| 86 f. 174v V17-V18 | [8 = Re] [...] [?malvoluto], quanto a me ni si | [8 = Re] ne [?è] malvolsuto; quanto a me ei si | crosses sorted; the last cross of V17 runs into the gutter |
| 86 f. 174v V22, f. 175r | il servigio di [?Dio], non [?acquistarsi] / la mala gratia | il servigio del [8 = Re] io non / aquisti la mala gratia | box sign = del, figure 8 = Re, then i, o, non; "aquisti" is clear on f. 175r |
| 86 f. 175v | [...] pratica | pratica | the first sign is an opening mark (turned barred A) |
| 87 f. 178r l. 3 | [licentia] | licen[tia] | q with a foot = e, then n; the two last signs do not fit, still a hole |
| 87 f. 178v l. 12 | [?necessario] | necesario | three crosses: one, two, one bar |
| 87 f. 178v l. 19 | [?servitio] | servigio | the 4 with a slanted foot = g; the slip has "serviggio" |
| 87 f. 178v l. 20 | [?contenerne] | contenere | q with a foot = e |
| 90 § 1, f. 184r | pra[?t]ica; effe[tt]o | prattica; effetto | ring with s-tail = tt |
| 90 § 5, f. 185r | a di qua | da di qua | theta with two bars = da |
| 90 § 5, f. 185r | sopraintendeno; [?temeno] venutone scritto mi | sopraintendente, meno venutone, scrittomi | after t: e, m, e (one bar), n (two bars), o; one sign too many in the older file |
| 90 § 6, f. 185r | concentimento | consentimento | plain omega = s |
| 90 § 6, f. 185r | sendo [?soggetto] | sendo sogetto del [...15] | 4 = g; tt; box sign = del, then 15, left out before |
| 90 § 7, f. 185r | ha [...] acuna autto[rità in] | habbi [...] acuna auttorità in | crossed hatch = bb; a blot; the end of the added line is smudged but legible |
| 90 § 7, f. 185r | servitio | servigio | 4 = g |
| 90 § 7, f. 185r | a la casa; favorise [...] ogni | da la casa; favorise li [89 = Ugonotti] a ogni | theta with two bars = da; p with two bars = l; 8 and 9 are one code |

The two "servigio" (nos. 87 and 90) are not in the table of `readings_revised.md`; they follow from its correction 4 = g (`key_additions.tsv`). Translations were changed where the sense changes (all six letters except no. 77).

**Count.** `verification_kubafracek/count_words.py` calls the project's `v10_relabel.py`: a probable word, a word with a supplied letter, an unread word and an unvalued code are holes. On the files before this change (`--rev 6c195f5a5b`) it gives the published 721 of 831 and all the published shares. On the new files:

| letter | before (read / measured) | share | now | share |
|---|---|---|---|---|
| no. 71 | 39 / 50 | 0.780 | 43 / 50 | 0.860 |
| no. 77 | 29 / 33 | 0.879 | 31 / 33 | 0.939 |
| no. 85 | 29 / 37 | 0.784 | 33 / 37 | 0.892 |
| no. 86 | 181 / 217 | 0.834 | 196 / 219 | 0.895 |
| no. 87 | 199 / 221 | 0.900 | 202 / 221 | 0.914 |
| no. 90 | 232 / 261 | 0.889 | 241 / 264 | 0.913 |
| no. 82, f. 166 | 6 / 6 each | 1.000 | the same | 1.000 |
| all | 721 / 831 | 0.868 | 758 / 836 | 0.907 |

The measured total changes because some unread groups are now several words. `fraction_read` is set to 0.907. No. 77 (24 cipher words) now has two holes, which is within the floor for short texts, so it is "read" (decided at the review of PR #3515); the other five stay "read in part". The review grades of the six letters were renewed at that review.

**Still open:** codes 53, 58, 67 and 15; the cross with four dots (no. 71); the blotted sign after "sii", the sign before "osa" and the r of "reruigio" (no. 85); `y` (no. 90 § 6); "se mai ..." (§ 2) and "se si [...]" (§ 7) of no. 90; the blot after "habbi"; the letters in the gutter. The lines under Remaining gaps were rewritten to match on 24 Dec 2026.

## Probable words tested against the key (27 Dec 2026, Brice Dudout with Claude)

**Question.** Many words of nos. 86, 87 and 90 were marked `[?word]` although the key gives every sign (Sua Maestà, questo, non...). The README bar says "a word is read when the key gives it [...] with nothing supplied". We applied that sentence in both directions, by a rule written and hashed before the measure (`verification_p95_2712/RULE.md`, SHA-256 in `RULE.sha256`; the order rests on our own record). The readings, the key and the existing sign files were known: this is not a blind test of the reading.

**Rule, in short.** A probable word becomes sure only if every sign is written, every sign has a value from Tomokiyo, from the word signs the slip of no. 87 gives, or from at least two other sure words, the values spell the word unedited, the sign forms agree with KubaFracek's blind transcription, and no other word fits. Run the other way, a word counted sure that fails this becomes a hole.

**Slip of no. 87: control failed, not used.** A model reader that had seen no reading copied the slip again (`slip_copy_B.txt`). It agrees with 167 of the 192 sure words of no. 87 (87.0%); the rule asked for 90%. The differences are mostly the abbreviated "car^la", the clerk's i for o, and letters the cipher itself lacks, but the threshold was fixed, so [?Cardè], [?ciò], [assicurare] and [Il], which only the slip supports, stay holes. The five word signs (Sua Maestà, questo, questi, non, ancor) are given by the slip at every one of their places.

| letter | no longer marked | newly marked |
|---|---|---|
| 87 | openione, havere, Sua Maestà, questo (2), questi, non (2), fratello, ancor, male, effetto, laudarei | go[v]erni (written "goerni"), n[on]dimeno ("ndimeno"), qu[e]sta ("qufsta") |
| 86 | anzi, ei, sii, megio, Sua Maestà, Sanfrè | Lomb[a]rdia, dimo[s]tra, Nondim[e]no (letters in the gutter), [?sarà] (the = sign as s, once only), [?bene] (the sign for b in one other word only) |
| 90 | Sua Maestà, questo (section 1), se (section 2), difficultà | none |
| 77 | none | [?metermi] (R with a stroke = m, once only) |

Also corrected: no. 87 has "meco dimostrare", without the "di" the reading supplied; "ubedientisimo", "Genevra" and "voler fare" follow the spelling of the cipher.

**Kept as holes on purpose:** the dotted delta = questo (no. 86 V16, no. 90 B5: the slip shows only the slashed form), the barred 8 = come, the bracket alone = del, the fork = si, codes 53, 58, 67, 15, and every letter in the gutter.

**Count** (`verification_kubafracek/count_words.py`, unchanged; it gives 758 of 836 on the former files):

| letter | before | now | share |
|---|---|---|---|
| no. 87 | 202 / 221 | 212 / 220 | 0.964 |
| no. 86 | 196 / 219 | 198 / 219 | 0.904 |
| no. 90 | 241 / 264 | 246 / 264 | 0.932 |
| no. 77 | 31 / 33 | 30 / 33 | 0.909 |
| nos. 71, 85, 82, f. 166 | unchanged | unchanged | |
| all | 758 / 836 | 774 / 835 | 0.927 |

The class stays "read in part". No. 87 passes 0.95, and its passage already has a decipherment of the time; its state and grade are left to the reviewer. No. 77 now has three holes in 24 cipher words, over the short-text floor of two, so its state is set to "read in part"; the maintainers may judge that the stroked R is simply R (m), which would restore it. The remaining gap in nos. 71, 85, 86 and 90 is mostly letters in the binding and open codes: we see no honest way to 0.95 for the whole target without a photograph of the opened volume.
