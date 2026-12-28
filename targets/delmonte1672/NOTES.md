# Queen Christina to the marquis del Monte and Texeira, Rome, 16 July - 8 October 1672 (Montpellier H 258 t. 9; catalogue 1172)

Status: read in part, open avenues (28 Dec 2026). Read with the period key found in the same collection. 70 cipher
words: **57 sure** (0.814) after a blind fourth copy of ff. 110, 113 and 130v and the rule of the maintainer decision of
28 Dec 2026, extended to four copies (below): 54 (0.771) after the third copy, 49 (0.700) by the two-copy rule after the
second, 61 (0.871) before the collations. By letter: f. 110 27/28 (read), f. 113 11/16, f. 130v 6/8 (read under the
short-text floor), f. 133 13/18 (one copy, not collated). 4 words rest on digits the four copies leave unsettled: 3 are
doubted by all four copies (blocked: the scan of the microfilm), 1 is split (*e*, f. 113 run 5: workable). Over 80%, no
letter under 60%, key evidence from outside the text (the period table) and the cheap escalation steps done: the
"read in part, open avenues" tier. The write-up (docs/delmonte1672.html and its ledger rows), withdrawn on 28 Dec 2026
when the count fell under 80%, was restored on 28 Dec 2026 with these figures, and catalogue entry 1172 removed again.
The pre-registered lexical test **failed** (0.505 against a bar of 0.567). Brice Dudout, with Claude agents; written
up 15 Dec 2026 as asked in issue #1135; escalation pass by this project, two rounds (27 and 28 Dec 2026), and the blind
second, third and fourth copies with their collations (28 Dec 2026) (below).

## Sources

- Montpellier, BU historique de médecine (Université de Montpellier), **H 258** (papers of Queen Christina), t. 9
  ("Negoziati"), letters no. 87 (f. 110, 6 Aug 1672), 90 (f. 113, copy of 16 Jul 1672), 100 (ff. 130-131, Oct 1672)
  and 102 (f. 133, 8 Oct 1672). Foli@ 3647 (https://folia.scdi-montpellier.fr/recherche-folia/3647), views 128, 131,
  149, 151. Calames: https://calames.abes.fr/pub/ms/Calames-201912315123998119.
- The key: **H 258 t. 10** ("Cifre", nos. 354-358), Foli@ 3634, f. 261r (view 263): a small Italian table; f. 259r
  (view 260): an alphabetical Italian nomenclator 101-552.
- The scans are of a microfilm. The IIIF manifests say "Domaine public", but Calames says reproduction needs
  permission, so no image or crop is committed here.

## System (table f. 261r, nomenclator f. 259r)

- Two-digit codes: letters with homophones (a 21/24, e 91/14, … z 67) and syllables or short words (al 00, che 01,
  … to 25). Nulls 3, 80-82 and 84-88; full stop 38; start of chapter 83.
- Three-digit nomenclator in alphabetical order (106 Amb.re di Francia, 111 Amici, 200 Fiandra, 202 Francia, 257
  Ministri, 405 Prencipe, 419 Re, 420 Religione Cattolica, 429 Roma, 452 Texeira …).
- Every nomenclator code in these letters is followed by a null (3, 80-82 or 84-88), with one exception: f. 133 run 7,
  111 07 88 (`tools/null_rule.py`; the uncorrected 691 of f. 113 run 9 is the other token it lists, which the {mele}
  correction removes). See "Escalation pass", second round.
- The name list f. 259r is sparse (only some numbers are used: nothing between 106 and 111, 206 and 210, 406 and 409),
  as seen on the image (view 260) on 28 Dec 2026, second round.
- Key file: `key.tsv` (155 entries, the two tables as transcribed; last column = uses in the four letters).
  `dudout/nomenclator_f259.json`: `[..]` = letters lost in the binding, `?` = doubtful.

## What was done (1 Dec 2026)

1. The four letters were transcribed digit by digit by a Claude sub-agent that did not have the table
   (`dudout/test/RELEVE-AVEUGLE-delmonte.tsv`, column headers in French: view, folio, letter, run, clear word
   before, digits, separators seen, clear word after, doubts). 29 runs, 467 digits.
2. Pre-registration before any decoding of that transcription (`dudout/test/PREREG-delmonte-v1.md`, a French working
   note kept as frozen). Declared in it: the main agent had seen, while surveying the volume, that the first run of
   f. 110 gives "alle gioie" with the table; no other run was decoded.
   - Metric: Italian lexical coverage of words of 4 letters or more, frozen lexicon `dudout/test/LEX-it.txt`
     (6 130 words). Calibration on clear Italian fragments: 0.667; shuffled letters: 0.091.
   - Bar: coverage >= 0.85 x 0.667 = 0.567 **and** >= best of 200 permuted tables + 0.30.
   - Frozen files: `dudout/test/MANIFEST-v1.sha256` (note, table, transcription, lexicon, scripts), RFC 3161
     token from freetsa, **1 Dec 2026 17:46:43 GMT** (`MANIFEST-v1.tsq`, `.tsr`). All six hashes still match.
3. One measurement (`dudout/test/RESULTAT-v1.json`): **coverage 0.505**, best of 200 permuted tables 0.197 (mean
   0.088). The margin holds (+0.31), the level does not: **fail**, reported as it is.
   Our reading of the failure, after the fact: the runs are short fragments, many words are names, and the
   nomenclator (18 three-digit tokens) was not in the measured key. This is an explanation, not a new test; no
   second measurement was made.
4. Decoding with the table and the nomenclator (`dudout/scripts/lire.py`, output `dudout/decryption.txt`, unedited)
   and reading by sense (`dudout/reading_1672.md`, translation `dudout/translation_1672_en.md`).

Reproduce (from `targets/delmonte1672/dudout/test`):

    shasum -a 256 -c MANIFEST-v1.sha256
    python3 -I tools/cov.py KEY-f261.json LEX-it.txt RELEVE-AVEUGLE-delmonte.tsv --mesure
    # from dudout/scripts:
    python3 -I lire.py ../test/KEY-f261.json ../nomenclator_f259.json ../test/RELEVE-AVEUGLE-delmonte.tsv

## The two digit corrections made after the measurement

Both were made by the main agent (Claude Opus 5.5, session of 1 Dec 2026), who was **not** blind: it knew the table
and the expected sense. The transcription file is left as frozen; the corrections live only in the reading, where
the words they give are marked probable.

1. f. 113, run 9: transcribed 9142691, the first sign taken as the i of a clear "portari". The transcriber itself
   noted the alternative 19142691. Read 19 14 26 91 = "mele" (portarmele).
2. f. 130v, run 1: transcribed ... 11 59 11 91 45 ...; re-read on the image as 11 15 91 19 14 5[9] ("et temer"),
   the last digit in the binding.

## Transcription doubts

- 9142691 (f. 113, run 9) - read: 19 14 26 91 = mele; checked: image (by the main agent, not blind), decode; the blind transcriber had noted 19142691 as the alternative. Counted probable.
- 11 59 11 91 45 (f. 130v, run 1) - read: 11 15 91 19 14 5[9] = et temer; checked: image (by the main agent, not blind), decode; last digit in the binding. "temer" counted probable.
- 55 47 (f. 113, run 4) - read: as transcribed ("Brunesles"), Bruxelles by sense; checked: decode, f. 110 run 2 (71 91 = xe, but f. 110 is another letter, no. 87 of 6 August, which uses the same formula, not the original of this copy), and the image of f. 113 (19 Dec 2026, PR #2787: Brice Dudout, blind sheet DM1-1912, one digit per question with shape options, control digit right; he read 5 5 4 7, as transcribed). The copy really has 55 47: a copyist's slip, so the hole stays and xe is restored from f. 110. Counted probable.
- 420 (t. 10 f. 259r, nomenclator) - read: 420 Religione Cattolica; checked: image of the table (third digit under a blot), decode (f. 133 runs 1 and 4, "contro la nostra"), alphabetical place; 424 possible. Counted probable (f. 133 runs 1 and 4).
- 221 (t. 10 f. 259r, nomenclator) - read: [Ho]llanda, probable; checked: image of the table (view 260, second round of 28 Dec 2026, by an agent that knew the reading: "[..]landa", the first letters in the gutter, the stroke before "landa" perhaps an l), alphabetical place (220 Hamburgo < 221 < 225 Imperio), decode (f. 113 run 3) and the clear text now read on view 131 ("alle quali si è ridotta l'[221]", in a letter that says the jewels would have been safer "in Amsterdam"). 212 reads "[.]olanda" on the same image, out of order. Counted probable.
- 04202811110788 (f. 133, run 7) - read: 04 202 81 111 07 88 = con Francia amici ‹de›; checked: image (view 151, second round of 28 Dec 2026, by an agent that knew the reading: the digits are as transcribed), decode, the null-after-name rule (the only rule-keeping parse, 04 202 81 11 107 88, needs a name 107 that the table does not have), the clear text (followed by "per impedire tutti li pregiuditij"). "de" unresolved; likeliest a slip of the writer, 07 for the null 87 that follows 111 in run 5.
- Struck-out run (f. 130v, run 1) - read: struck "agli nemici" replaced by 111 82 written above the line; checked: image, decode; the final form is transcribed.

- the 27 digits of ff. 110, 113 and 130v that the blind second copy of 28 Dec 2026 reads differently (3) or that either copy doubts (24) (`verification/blind_copy_2026-12-28/COLLATION.md`), and the 2 digits the third copy has more - read: as the first copy, with the blind readings recorded; checked: image (four copies, made blind to the key), decode, independent transcription, three-way and four-way collations (`verification/blind_copy3_2026-12-28/COLLATION3.md`, `verification/blind_copy4_2026-12-28/COLLATION4.md`); not settled by a look made with the decode in view; 20 are settled (at least two copies agree undoubted, no rival as many; 8 words become sure: f. 110 consegnate, visita, lui, mano, Bruxelles, la; f. 113 Anversa, di), 8 places stay unsettled: 5 under 4 words that are holes (f. 110 di; f. 113 all'Internunzio, e; f. 130v et) and 3 under words that were holes before (Bru{xe}lles, {temer}).
## Remaining gaps

- Nomenclator 221 (f. 113, run 3), now probable {Hollanda}: on the table image (Foli@ 3634 view 260, looked at in the second round of 28 Dec 2026) the first letters are in the gutter of the microfilm; place in the list and the clear text ("alle quali si è ridotta l'[221]", Amsterdam named in the same letter, July 1672) point to Hollanda. Why 212 also ends "-olanda" is not explained (out of order, a struck entry under it). Stays probable - blocker: needs-physical-access (the original volume at Montpellier, BU historique de médecine, H 258 t. 10 f. 259r, where the gutter of the microfilm may show the first letters). The blind second copy of 28 Dec 2026 reads the entry "[..]rlanda" (r before -landa), which does not support the l; the third copy reads "[..]rlanda (or [..]landa)" and the fourth "[..]?landa" (r or i before -landa); unsettled, stays probable at most. The third and fourth copies read 220 "[..]ambio", undoubted, against the first copy's Hamburgo, so the alphabetical bracket below 221 is 217 Guerra, which still fits.
- "de" (07 88) at the end of f. 133 ("aiutateci anche con Francia amici de per impedire tutti li pregiuditij"). Tried in the second round of 28 Dec 2026: the image (view 151) confirms the digits; the clear text, now transcribed in full (`dudout/reading_1672.md`), does not take it; the one parse that keeps the null-after-name rule (11 107) needs a name 107 that the table image does not have. Likeliest a writer's slip, 07 for the null 87 (as in run 5, 111 87); not counted as read - blocker: no-key-material (only a decipherment of the time, or del Monte's reply quoting the passage, could settle a slip in the original; none is in H 258 t. 9).
- The two digit corrections made after the measurement by the main agent, who was not blind ({mele}, {temer}). {mele}: the second, third and fourth blind copies all write 9142691 after the clear word with no 1 before it, so three of four copies are against the correction; the run as written (91 42 691) does not decode - blocker: no-key-material (the copy has no 1 there; only another copy of the 16 July letter could give the intended digits, and none is in H 258 t. 9). {temer}: the third and fourth copies write the third 1 before 1159 that the correction needs (11159119145), but all four copies doubt that stroke, so it is unsettled; the 9 it needs is in the binding in all four - blocker: needs-physical-access (the original at Montpellier, H 258 t. 9 f. 130v, for the stroke and the gutter). Both stay probable.
- 1 word where the four blind copies split and no reading has two undoubted copies (`verification/blind_copy4_2026-12-28/COLLATION4.md`): f. 113 *e* (run 5: the 1 after the 9 is settled against the first copy, B, C and D read a colon; whether the 9 before it is a digit or the q of "q:" is split, A 9 undoubted, C q undoubted, B and D doubting "9 or q") - blocker: workable; a fifth blind copy of this place, made without the key, the decodes or the readings, or a person reading it on the Foli@ image (t. 9 view 131), could settle it; not to be settled by a look made with the decode in view. Settling it cannot make *e* sure (the 1 of 91 is settled against the first copy, and a lone 9 is no code group); if the sign is the q of a clear "q:", *e* is not a cipher word and leaves the count (57 of 69, 0.826). The fourth copy settled the other 3 split words of the three-way collation (f. 110 *Bruxelles*, *la*; f. 113 *di*).
- 3 words whose digits all four blind copies doubt: f. 110 *di* (run 2, the 1 of "10", a hook, "lo", "io", "1o/io"), f. 113 *all'Internunzio* (run 4, the blotted 4 after 629, "4 or 9", "a 4 written into/over a 9"), f. 130v *et* (run 1, the 1 at the end of the strike, and the third 1 that the third and fourth copies write and doubt) - blocker: needs-physical-access (the scan of the microfilm does not resolve them for four independent readers; the original volume at Montpellier, H 258 t. 9, ff. 110r, 113r, 130v).
- f. 133 (18 words, 13 sure) has one copy of the digits only - blocker: workable; a blind second copy of view 151 was not asked for on 28 Dec 2026. Not a hole: README Conventions have no two-copy rule, and as on trevino1878 and seggerde1540 the rule is applied only where a second copy exists (a disclosed limitation).
- Nomenclator 420 Religione Cattolica, third digit under a blot (424 possible). Tried 27 Dec 2026: no other entry between 419 Re and 425 Regno is transcribed, and the letters use 420 twice and 424 never, which favours 420. Second round: the table image (view 260) was looked at; the third digit is covered by an opaque ink blot, and the letter itself (view 151) clearly writes 420 both times. The blot is not read - blocker: illegible.
- The clear text of ff. 110r, 113r and 130v is transcribed in full only in the blind second, third and fourth copies of 28 Dec 2026 (`verification/blind_copy_2026-12-28/t9_v*.txt`, `verification/blind_copy3_2026-12-28/t9_v*.txt`, `verification/blind_copy4_2026-12-28/t9_v*.txt`), not yet carried into `dudout/reading_1672.md`; f. 133 is, since the second round, read on the image by an agent that knew the reading. Four blind transcriptions of the digits of ff. 110, 113 and 130v (1 Dec and three times on 28 Dec 2026), one of f. 133 (with the review agent's comparison of f. 110 runs 1-8 on view 128 and Brice Dudout's check of f. 113 run 4); no person has read the reading - blocker: workable.
- No decipherment of the time and no clear copy of these letters was found, and no other letter in this key, so there is no fresh material for a held-out test. Second round of 28 Dec 2026: views 118-194 of t. 9 (ff. 101-176, the letters to del Monte from July 1672 to May 1677) were looked through on the images; only the four known letters (views 128, 131, 149, 151) carry figures - blocker: no-key-material.

## Escalation

- [x] siblings: the other cipher letters of H 258 (Hacki 1668-69, the nuncio, Terlon 1670-71, Christina to Rosenbach 1668) were tried with this table: none is in it.
- [x] clear-pages: no period decipherment or clear copy of these four letters found in H 258 t. 9 (the clear copies there are of 1668 Hacki and nuncio letters).
- [x] known-keys: the five period tables of t. 10 (ff. 257-261) were tried; only f. 261 with f. 259 fits.
- [x] print: Arckenholtz t. III-IV (catalogue 1172 vetting): the four letters are not printed.
- [x] key-rebuild: the key is the period table; on 27 Dec 2026 the two doubtful name-list entries (221, 420) were rebuilt from the alphabetical order of the list as far as it goes (see Remaining gaps); neither is settled.
- [x] siblings (second round, 28 Dec 2026): t. 9 views 118-194 looked through on the images; no fifth letter with figures. Views 195-251 (from May 1677) not looked at.
- [x] clear-pages (second round): the clear text of f. 133 transcribed from view 151; the clear context of f. 113 run 3 read on view 131.
- [x] retry: unread runs retried with the nomenclator f. 259r added after the measurement; all three-digit groups but 221 now have a value. On 27 Dec 2026 the 9 holes were retried in context (221, de, mele, temer, Bru{xe}lles, 420 twice): no value changes without the images.
- [x] second copy, 28 Dec 2026: a blind copy of ff. 110r, 113r, 130v and of name-list entries 101-111, 204-225 by an AI agent without the key, collated digit by digit (see "Blind second copy"; 61 -> 49 of 70)
- [x] third copy, 28 Dec 2026: a blind copy of ff. 110r, 113r, 130v and of name-list entries 101-111, 206-225 by a third AI agent without the key or the other copies, collated three ways (see "Blind third copy"; 49 -> 54 of 70)
- [x] fourth copy, 28 Dec 2026: a blind copy of ff. 110r, 113r, 130v and of name-list entries 101-111, 206-225 by a fourth AI agent without the key or the other copies, collated four ways (see "Blind fourth copy"; 54 -> 57 of 70)
- [ ] a fifth blind copy or a person on the images for the one split place left (f. 113 run 5, 9 or q), and a blind second copy of f. 133 (view 151). Not done (open avenues)

## Escalation pass, 27-28 Dec 2026 (this project)

### First round (27 Dec 2026)

1. **Strict recount** by the README word rule (19 Nov 2026: probable and unresolved words are holes): 61 of 70 stands
   (0.871). By letter, f. 110 is 28 of 28 and f. 130v 7 of 8 (one hole, within the short-text floor of 2 holes for a
   text under 40 words): both now have state `read` in `profile.json` (`floor_used` on f. 130v). f. 113 (3 holes of 16)
   and f. 133 (5 of 18) stay read in part. The class of the target does not change.
2. **Blindness of the transcription.** There is one blind transcription of the digits (sub-agent, 1 Dec 2026). Checks
   since: the review agent of PR #2479 compared f. 110 runs 1-8 with view 128 (match), Brice Dudout read f. 113 run 4
   on the image (DM1-1912). The two post-measurement corrections ({mele}, {temer}) have no blind second reading. A blind
   second copy of the 29 runs by an agent with no repository access is asked of the coordinator; it was not made here.
3. **Images.** `folia.scdi-montpellier.fr` (Foli@) is refused by this session's network allowlist, so no view could be
   read (t. 9 views 128, 131, 149, 151; t. 10 view 260). Every image-dependent gap stays as it was.
4. **Language-model check** (descriptive, not pre-registered, not a held-out test; `tools/lm_check.py`): the unedited
   table decode (20 runs of 4 letters or more, 238 letters, names and nulls removed) scores -2.054 per letter with
   `it-modern`, against -4.761 for the best of 50 letter-shuffled controls (mean -5.718). The period model
   `it-cinquecento` could not be built (archive.org download hosts refused).
5. **Key rebuild from the name list's order** for 221 and 420: see Remaining gaps. Neither moves to read.
6. **Retest.** Not run. The failed test of 1 Dec 2026 is not shown to be mis-specified in a way that a new measurement
   on the same four letters could fairly repair (its three-digit tokens were already cut out of the denominator), and
   there is no fresh material in this key for a held-out test. The failure stands as reported.

### Second round (28 Dec 2026)

1. **Images.** Foli@ (`folia.scdi-montpellier.fr`) serves only the record pages; the manifests and views come from
   `mirador.scdi-montpellier.fr` and `ged.scdi-montpellier.fr`, first refused and then allowed in this session. Manifest
   URLs: `https://ged.scdi-montpellier.fr/florabium45/rest/bium/iiif/presentation/3647/manifest.json` (t. 9) and
   `.../3634/manifest.json` (t. 10); a view is `.../presentation/ark:/85504/<id>/doc/first/original` (2944 x 2352 px).
   Ids: t. 9 view 128 = 013288343, 131 = 013288346, 149 = 013288364, 151 = 013288366; t. 10 view 260 = 013284571,
   263 = 013284574. The images were looked at by the agent of this pass, who knew the key and the reading: what follows
   is not blind and gives "probable" at most. No image or crop is committed (Calames asks for permission).
2. **Name 221** (table image, view 260, and f. 113 on view 131): "[..]landa", the first letters in the gutter; place in
   the list and the clear text ("come è da temere che la Fiandra ancora possa ridursi alle istesse estremità alle quali
   si è ridotta l'[221]", in a letter that says the jewels would have been safer "in Amsterdam") point to Hollanda, the
   Dutch Republic overrun by France in June-July 1672. Moved from unresolved to **probable**. 212 also reads "[.]olanda",
   out of order, with a struck entry below it; not explained.
3. **The stray de.** `tools/null_rule.py`: of the 18 three-digit tokens, f. 133 run 7 (04 202 81 111 07 88) is the one
   place where a name is not followed by a null (the uncorrected 691 of f. 113 run 9 is the other, removed by the
   {mele} correction). The only rule-keeping parse of these digits, 04 202 81 11 107 88, needs a name 107; the table
   image has nothing between 106 Amb.re di Francia and 111 Amici, so it is **rejected**. The image of f. 133 shows the
   digits as transcribed, and the clear text read in full gives "... con Francia amici de per impedire tutti li
   pregiuditij ...". De stays unresolved; likeliest a slip, 07 for the null 87 (run 5 has 111 87).
4. **420.** The blot on the table covers the third digit entirely; not read. The letter writes 420 both times.
5. **Clear text of f. 133** transcribed in full (`dudout/reading_1672.md`, translation updated).
6. **Siblings and a held-out test.** Views 118-194 of t. 9 (to May 1677) were looked through: only the four known letters
   carry figures, so there is no fresh material in this key; nothing frozen, nothing run.
7. **Count.** 61 sure of 70 (0.871), unchanged: 8 probable (name 221 added), 1 unresolved (de). With the probable words
   69 of 70. By letter unchanged in sure words: f. 110 28/28, f. 113 13/16, f. 130v 7/8, f. 133 13/18.
8. **For a blind copyist** (not made here, on purpose; the coordinator arranges it). Views as above.
   (a) t. 9 view 131 (f. 113r), run 9, about three quarters down the page, after the clear "portar(s)i" and before
   "con ogni sicurezza": is the sign before 9142691 a 1 or the i of the word?
   (b) t. 9 view 149 (f. 130v, the left page), run 1, lines 3-5 of the page, after "di farla sperare": the struck
   segment, the interlinear 11182, the stroke before 1159, and the last digit of the line at the gutter (5 or 9, and
   whether a further digit is lost there), then the next line's 0026...
   (c) t. 10 view 260 (f. 259r), first column: entries 101-111 and 206-225, especially the first letters of 212 and 221
   at the gutter.
   (d) t. 9 views 128 and 131 (ff. 110r and 113r) whole: a second blind copy of the digits of the 20 runs on these two
   pages, and the clear text of ff. 110, 113 and 130v, which is not yet transcribed in full.

## Blind second copy, 28 December 2026

**Who made the first copy.** The digits in `dudout/test/RELEVE-AVEUGLE-delmonte.tsv` were copied on 1 Dec 2026 by an
AI sub-agent run by Brice Dudout (issue #1135) that did not have the table, and frozen before the measurement; the
agent that ran it had decoded run 1 of f. 110 while surveying the volume (declared in the pre-registration). So the
first copy was not made by anyone who knew the key; the two corrections made after the measurement ({mele}, {temer})
were, by the main agent.

**The second copy.** On 28 Dec 2026 an AI agent with no repository access, no key and no reading copied f. 110r, f. 113r
and f. 130v whole (digits as written, without grouping, and the clear text) and entries 101-111 and 204-225 of the
name list f. 259r, from the Foli@ IIIF images (`verification/blind_copy_2026-12-28/`, not edited; its notes in
`README.txt`). f. 133 was not asked for. `collate.py` compares the digit strings of each run and maps differences and
doubts onto the groups of the first parse (`COLLATION.md`, `result_collation.txt`): 22 runs, 388 digits; 361 the same
and undoubted, 3 differ, 24 the same but doubted in one copy or both; the blind copy has no extra digit. Rule (as
servin1923 and trevino1878): a word is sure only if both copies agree on every digit of its groups and neither doubts
one. Doubts are the first copy's `incertitudes` (unless the entry calls the sign clear) and the blind copy's remarks
that put a digit or the number of digits in question.

**Result.** 12 words became holes: f. 110 *consegnate*, *di*, *Bruxelles* (run 2), *visita* (run 9), *lui*, *la*, *mano*
(run 11): 28 -> 21 of 28; f. 113 *Anversa* (run 1), *all'Internunzio*, *di* (run 4), *e* (run 5): 13 -> 9 of 16; f. 130v
*et* (run 1): 7 -> 6 of 8. f. 133 stays 13 of 18. All four: 61 -> 49 of 70 (0.700). The three differences: f. 110 run 2,
the 1 with a dot between 7 and 9 (71 91 = xe), which the blind copy does not have; f. 113 run 4, 55 47 / 56 47 (already
a hole); f. 113 run 5, the sign after the first 9, 1 in the first copy, a colon in the blind copy. If the first copy's
shape remarks with no alternative named were not counted as doubts, 51 of 70 (0.729); the tier result is the same.

**The two corrections.** Neither is supported. f. 113 run 9: the blind copy reads the clear word *portarli* and the
digits 9142691, with no 1 before them, so {mele} (19 14 26 91) needs a 1 neither copy writes. f. 130v run 1: the blind
copy reads 2120 [struck] [11182 above] 11591191 45 / 0026695550 4654, the same final digits as the first copy, so
{temer} (11 15 91 19 14 5[9]) needs a third 1 and a 9 that neither copy writes. Both stay probable (holes).

**The name list.** 106 and 111, the codes the reading uses on this stretch, agree; both copies have nothing between 106
and 111 (no name 107). The blind copy reads 221 "[..]rlanda" (r before -landa), against the "perhaps an l" of the
second round, which knew the reading; 221 stays probable at most (a hole either way). It also reads 220 "[..]ambio?" and
225 "[..]rpe?o", where the first transcription has Hamburgo and Imperio, and an entry 216 "[..]rantia" the first does not
list; none of these is used by the letters.

**One copy for f. 133.** README Conventions carry no rule that a word needs two copies; the two-copy rule is applied,
as on trevino1878 (its first four telegrams) and seggerde1540 (R01-R10), only where a second copy exists. f. 133 (18
words, 13 sure) rests on the first copy only: a disclosed limitation, not a hole.

**Tier.** 49 of 70 (0.700) is under 80%, and f. 113 (0.563) is under the 60% floor of the "read in part, open avenues"
tier (left out, the other three give 40 of 54, 0.741). The new holes are workable, not blocked from outside. So the
target is in progress and its write-up was withdrawn (28 Dec 2026).

## Maintainer decisions, 28 Dec 2026

Daniel Bourdeau delegated these decisions to the session on 20 Dec 2026 and asked that no one be contacted.

- **Two of three.** A place (a digit, or a digit one copy has and another lacks) where the first two blind copies of
  the digits differ, or where one of them doubts, is settled when a third independent blind copy reads it undoubted
  and agrees with one of the two copies' undoubted readings, so that two of three copies agree undoubted; otherwise it
  stays a hole. A word is sure when every one of its groups is settled this way or agreed by both first copies. A new
  disagreement or doubt brought only by the third copy where the first two agreed undoubted does not unsettle that
  place (two of three still agree). This rule is disclosed on any page that reports these figures.
- **Four copies (extension of the two-of-three rule, 28 Dec 2026).** With a fourth independent blind copy, a place
  where the first two copies differ, or where one of them doubts, is settled when at least two copies read it
  undoubted and agree, and no other reading has as many undoubted copies; otherwise it stays a hole. A word is sure
  when every one of its groups is settled this way or agreed by both first copies. A disagreement or doubt brought
  only by the third or fourth copy where the first two agreed undoubted does not unsettle that place. Disclosed on
  any page that reports these figures.

## Blind third copy, 28 December 2026

**The third copy.** On 28 Dec 2026 a third AI agent, with no repository access, no key and no sight of the first two
copies, copied f. 110r (t. 9 view 128), f. 113r (view 131), f. 130v (view 149, left page) and entries 101-111 and
206-225 of the name list f. 259r (t. 10 view 260) from the Foli@ IIIF images: digits as written, without grouping, and
the clear text (`verification/blind_copy3_2026-12-28/`, not edited; its notes in `README.txt`). f. 133 was not asked
for and keeps one copy.

**Collation.** `collate3.py` (output `result_collation3.txt`, summary `COLLATION3.md`) aligns the three digit strings
on the first copy's and maps every place onto its groups: 390 places (388 digits of the first copy and 2 digits the
third copy has more); 361 agree3, 1 where the first two agree undoubted and the third alone differs (f. 110 run 2, a 1
more in 401591,159, inside *all'Internunzio*: still settled), 17 settled two of three, 11 unsettled.

**Result.** 5 of the 12 holes of the two-copy collation become sure: f. 110 *consegnate*, *visita*, *lui*, *mano*;
f. 113 *Anversa*. By letter: f. 110 21 -> 25 of 28 (0.893), f. 113 9 -> 10 of 16 (0.625), f. 130v 6 of 8 (0.750, read
under the short-text floor), f. 133 13 of 18 (0.722, one copy). All four: **49 -> 54 of 70 (0.771)**. If the third
copy's remark on a dotted 1 in f. 113 run 4 is not counted as a doubt (it does not list it among its doubtful
readings), f. 113 *di* is settled too: 55 of 70 (0.786). On f. 113 run 5 the second and third copies both read a colon
where the first read a 1, so the *e* (91) of the reading is settled against the first copy; the word stays a hole.

**The corrections.** {mele}: the third copy, like the second, writes 9142691 after the clear word with no 1 before it.
{temer}: the third copy writes 11159119145, the third 1 that the correction 11 15 91 19 14 5[9] needs, and nothing at
the gutter after the final 5; the first copy noted a stroke there and did not count it, the second doubts the 1 after
the strike, so the place is unsettled. Both stay probable.

**Name list.** 106 and 111 agree in all three copies (106 as in the first two, the third doubting only the first
visible letter); none of them has a name 107-110. 221: the third copy reads "[..]rlanda (or [..]landa)"; unsettled,
{Hollanda} stays probable. 212 reads "-olanda" in all three.

**Tier.** 54 of 70 (0.771, or 0.786) is under 80%. Of the 7 holes left by the collations, 3 are doubted by all three
copies (an outside blocker: the scan of the microfilm; the original would settle them) and 4 are split between the
copies (workable: a fourth blind copy or a person on the images). So the target meets neither "read in part" (not every
gap is blocked from outside) nor "read in part, open avenues" (under 80%), and stays in progress, its write-up withdrawn.

## Blind fourth copy, 28 December 2026

**The fourth copy.** On 28 Dec 2026 a fourth AI agent, with no repository access, no key and no sight of the other
three copies, copied f. 110r (t. 9 view 128), f. 113r (view 131), f. 130v (view 149, left page) and entries 101-111 and
206-225 of the name list f. 259r (t. 10 view 260) from the Foli@ IIIF images: digits as written, without grouping, and
the clear text (`verification/blind_copy4_2026-12-28/`, not edited; its notes in `README.txt`). f. 133 was not asked
for and keeps one copy.

**Collation.** `collate4.py` (output `result_collation4.txt`, summary `COLLATION4.md`) aligns the four digit strings on
the first copy's: 390 places; 361 agree4, 1 where the first two agree undoubted and another copy alone differs (the
third copy's extra 1 in f. 110 run 2: still settled), 0 where the third and fourth agree undoubted against the first
two, 20 settled (at least two copies agree undoubted, no rival as many), 8 unsettled. The fourth copy brings no new
disagreement where the first two agreed undoubted. All 17 places settled two of three stay settled.

**Result.** 3 of the 7 holes of the three-way collation become sure: f. 110 *Bruxelles* (the dotted 1 between 7 and 9:
the third and fourth copies read it undoubted) and *la* (the fourth 4 of 454454: the same), f. 113 *di* (the second 1
of 4411: the second and fourth copies undoubted). By letter: f. 110 25 -> 27 of 28 (0.964, read), f. 113 10 -> 11 of 16
(0.688), f. 130v 6 of 8 (0.750, read under the short-text floor), f. 133 13 of 18 (0.722, one copy). All four: **54 ->
57 of 70 (0.814)**. Holes left by the collations: f. 110 *di*, f. 113 *all'Internunzio* and *e*, f. 130v *et*; three
are doubted by all four copies, one (*e*) is split.

**The corrections.** {mele}: the fourth copy also writes 9142691 with no 1 before it (three of four against the
correction). {temer}: the fourth copy, like the third, writes the third 1 before 1159, doubting it, and nothing after
the final 5 at the gutter: unsettled. Both stay probable.

**Name list.** 106 and 111 agree in all four copies; none has a name 107-110. 221 "[..]?landa" (r or i before -landa):
unsettled, {Hollanda} stays probable. 220 reads "[..]ambio" in the third and fourth copies, undoubted, against the
first copy's Hamburgo (not used by the letters).

**Tier.** 57 of 70 (0.814): at least 80%, no letter under 60% (lowest f. 113, 0.688), key evidence from outside the
text (the period table and name list of t. 10, transcribed from the table alone; every name code followed by a null
from the table's own set), and siblings, clear pages, known keys and print done. Not every gap is blocked from outside
(*e* is split between the copies; f. 133 has one copy), so the class is "read in part, open avenues": written up
again on 28 Dec 2026, the target stays open.

## Open avenues

- f. 113 run 5, *e*: a fifth blind copy of the sign before the colon (9 or q), or a person on Foli@ t. 9 view 131.
- f. 133: a blind second copy of the digits of view 151, collated as above.
- The clear text of ff. 110r, 113r and 130v from the blind copies carried into `dudout/reading_1672.md`, and a person
  to read the reading.

## Prior art

- Catalogue 1172 (Daniel Bourdeau, prior-art check of 28 Oct 2026 and vetting of 2 Dec 2026): not on DECODE, nothing on Cryptiana or in Lasry's
  papers; Arckenholtz, *Mémoires concernant Christine*, t. III prints Christina's instruction for del Monte for the
  Diet of 1672 but not these four letters (OCR search of t. III and IV).
- Checked 15 Dec 2026 on dbourdeau/cyphersolver main (a63efde): no target on H 258 t. 9; `targets/texeira1670` is
  another letter (Riksarkivet K 419, 1670, a two-digit simple substitution); `targets/hacki1668` is catalogue 1169.
  No open pull request on del Monte 1672 or Montpellier.

## Credits

Images found online on Foli@, the table of t. 10 matched to these letters, transcription, pre-registered test,
reading and translation: Claude agents (Anthropic, Opus 5.5) run by Brice Dudout (`dudout`), issue #1135 and PR #2479.
Check of f. 113 run 4 on the image: Brice Dudout (19 Dec 2026, PR #2787).
Catalogue entry and its prior-art checks: Daniel Bourdeau's catalogue (1172).
Escalation pass of 27-28 Dec 2026 by this project (an AI agent); on 28 Dec 2026 a blind second copy of ff. 110r, 113r,
130v and of part of the name list by another AI agent without the key, and the collation; on 28 Dec 2026 a blind
third copy of the same pages by a third AI agent without the key or the other copies, and the three-way collation;
on 28 Dec 2026 a blind fourth copy by a fourth AI agent likewise, and the four-way collation.
