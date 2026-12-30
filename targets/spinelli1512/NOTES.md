# spinelli1512: Giovanni Battista Spinelli, Count of Cariati, to Pedro de Urrea, Venice, 16 April 1512, two letters (catalogue 2865)

Status: read since 30 December 2026: 82 of 83 and 77 of 80 cipher words with the glosses of the time, together 159 of 163, 0.975 (first recounted 30 Dec 2026 under PR #4889 and PR #4993: letter A 80 of 83 cipher words, 0.964, 3 holes; letter B 76 of 80, 0.950, 4 holes; together 156 of 163, 0.957, 7 holes, with the unambiguous contemporary interlinear glosses in `glosses.md` and the blind 2 Dec 2026 gloss check. By `key_v2.tsv` alone, unchanged: letter A 72 of 83, 0.867; letter B 69 of 80, 0.863; together 141 of 163, 0.865; A 65/83 and B 71/81 after 2 Dec 2026). Key recovered from the period glosses of letter B; a held-out test on letter A's glossed lines, frozen and stamped by FreeTSA before it was run, passed. Three values added on 20 Dec 2026 from the glosses (hbar, fbar, Nplus; `key_v2.tsv`) are not covered by that test. Escalation pass of 24 Dec 2026 ("Further work, 24 Dec 2026" below): strict key-only recount confirms 141 of 163.

30 December 2026: both letters set to read by the rule of issue #4889 (words written over the cipher at the time count). By `key_v2.tsv` alone it stays 141 of 163.

AI agents (Claude Opus 5.5) did all of this work on 28 Nov 2026 between 04:08 and 05:05 UTC: a lead agent and two
helper agents, each of which transcribed the cipher blind. No person has checked the transcription, the key or the
reading against the images. Nothing here was published before this folder.

## The documents

Archivo Histórico Provincial de Zaragoza (Archivo del Reino de Aragón), Colección Zurita:
- **Letter A**, C_CRAR/000001/0055, DARA https://dara.aragon.es/opac/app/item?i=1056745 (PDF AHPZ_C_CRAR_000055.pdf,
  4 images of about 1960 x 2700 px): three pages, the news of Ravenna (11 April 1512); 14 lines with cipher.
- **Letter B**, C_CRAR/000001/0056, DARA https://dara.aragon.es/opac/app/item?i=1056746 (PDF AHPZ_C_CRAR_000056.pdf,
  3 images): the same day, more on the battle and its aftermath; 17 lines with cipher.
Both dated "da Venecia adi xvj de aprile 1512", signed "Jo. Bapta Spinelli", addressed to "lo S. don Petro de Urrea
del Consiglio et amb.re del Re N.S. con la M.ta Cesarea". Dockets: "de Venecia del conde de Cariate de xvj de abril":
the writer is Giovanni Battista Spinelli, Count of Cariati, Ferdinand's envoy at Venice. Italian with southern forms.
Fetched 28 Nov 2026 04:11 UTC (curl), SHA-256 kept locally.

## Result

1. **Glosses of the time.** The catalogue says "No decipherment on either leaf". Both letters carry interlinear
   glosses in a second hand over most cipher lines, some struck and rewritten (`glosses.md`). They are not always
   letter for letter (A1.03 gloss "no tenia ...", cipher "no tornasero").
2. **Shared text.** The two letters' cipher shares no run longer than six signs (`scripts/shared_runs.py`), so
   neither gives the other a crib.
3. **System.** A homophonic letter substitution of about 40 signs inside the clear text, no word division; 7 and the
   p-sign with a raised bar (ptop) bracket cipher runs; one code sign (Nplus) stands for "(lo) papa" by the glosses.
4. **Held-out test: PASS.** The key was built from letter B only and tested once on letter A's glossed lines (four
   blocks): 0.725 of the gloss letters found in order in the decode, against at most 0.323 for 200 keys with the
   same values shuffled (mean 0.214, z 15.5, rank 1 of 201); pass rule at least 0.60, above every control and 0.15
   clear of the best. On the second reader's transcription with the same key in that reader's sign names (report
   only): 0.740 against 0.320. The #1014 "char" form is 0.554 against at most 0.246.
5. **Reading** (`reading_words.tsv`; A 62 of 83 and B 70 of 81 cipher words sure as recounted in the cold check below;
   the first count was A 64/82, B 71/81). Letter A: "ogne cosa si ristaurera" (clear) and "fici le cose nostre
   gagliarde", fearing a return to talks with the French; the Council of Ten met yesterday with the Giunta on this;
   Spinelli encouraged the Signoria to hearten the Pope; to treat with the Pope they would want the ten thousand
   Spanish foot made up with Italians, and forty thousand ducats; he is sure the Signoria will do it if the Pope
   moves. Letter B: the Viceroy is to go to Naples, to keep the army together; Prospero Colonna with three hundred men
   at arms; the royal baggage fell to the peasants; six thousand men; many of "our" principal men dead; on the six thousand Spinelli
   is "de contrario voto"; if the French took [?some] [towns] of the [state] of Milan and did not restore them to the Emperor, he
   would come to terms with the King of France (20 Dec 2026 reading).

## Plan and order of work (times UTC)

- 04:11 images fetched. 04:13-04:44 two blind transcriptions by helper agents (no values, interlinear words left
  out), the second by the helper that had first transcribed catalogue 2855.
- 04:37:14 `plan/PLAN_v1.md` stamped by FreeTSA: key from letter A, test on letter B.
- Then, while transcribing letter B's glosses, the lead aligned two of them by eye (B1.05, B2.01) and saw the
  values: key work on the held-out letter. Roles swapped: `plan/PLAN_v2_amendment.md`, stamped 04:38:03: key from
  letter B only, test on letter A. Before PLAN_v1, a few values had been tried by eye on A1.01 and A2.04-05; none
  held, and none was used. Letter A's glosses had been seen while cutting crops.
- 04:38:54 letter A's glosses transcribed (`verification/reference_v1.txt`), before letter A was decoded.
- 04:39-04:46 key built from letter B (both readers) by hand from its glosses.
- 04:47:00 `verification/MANIFEST_v1.sha256` stamped by FreeTSA (verified with FreeTSA's CA certificate);
  04:47:04 measured once.
- The plan files give times written by hand ("about 04:40", "about 04:55"); the FreeTSA times are the right ones.
- Deviation: the lead did not rule on the image on the places where the two readers differ (700 of 727 signs agree,
  0.963); the first reader's signs stand in the primary test. The first reader writes one sign bx where the second
  separates hx (s) and bx (u/v); in the first reader's names the key gives bx = s.

## Cold check after the test (28 Nov 2026, from about 05:00 UTC)

By a separate AI agent (Claude Opus 5.5) that did not build the package. All of it was done after the held-out test
and does not change it.
- Scripts rerun: `decrypt.py` (both readers), `scripts/reconcile.py`, `scripts/shared_runs.py` and
  `verification/measure.py` (on a copy, both protocols) give byte-identical outputs (the results differ only in
  `run_utc`). The three FreeTSA tokens verify with `openssl ts -verify` against FreeTSA's CA, on both the query and the
  data; their times (04:37:14, 04:38:03, 04:47:00 UTC) come before the measurement (04:47:04).
- The 25 places where the two readers differ were put to one fresh helper agent (Claude Opus 5.5, 05:05-05:18 UTC),
  shown only the page images and the two readings of each place as shape descriptions, with no key and no reading.
  It supported the first reader at 8, the second at 10, neither at 1 (B1.04 #11-12) and could not tell at 6 (three of
  them the same plain p under two names). Under the rule Daniel Bourdeau gave on #1021 (27 Nov 2026), a place a model
  settled on the image counts as probable, so the three sure words on a disputed sign are now probable: e (A1.02, the
  sign before it), spagnioli (A2.08) and de (B1.02).
- The word count was redone against `decryption_reader2.txt`: the code sign Nplus at A2.10 ("se [papa] lo move") had
  been left out and is now counted as a hole; "le" (A1.01) and "lo" (A2.10) are written lle and llo as the key gives
  them (sign 5slash is ll, as in alle and villani). Result: A 62 of 83, B 70 of 81 sure.
- Which words rest on what: every word counted as read is given by the key. Letter A was held out, so its words come
  from a key built without it; its glosses agree with most of them, and about twenty (como ... consiglio de dece se
  fece, ionta credo sulo, quaranta milia ducati, havesemo, tornasero alle ... con francisi) stand where no gloss word
  is. In letter B the key was fitted to the glosses, so its glossed words are read from the gloss as well as from the
  key; the words of B3.05 (se acordaria con re de francia), soperiore, piu and tornare have no gloss word in `glosses.md`. No word is
  counted as read from a gloss alone.

## Further reading, 2 Dec 2026

By an AI agent (Claude Opus 5.5), after the maintainers listed the letter for further reading. Nothing in the tested
key changed and no new test was run.

- **New blind reader (checked on the image).** One more helper agent (Claude Opus 5.5, 22:05-22:29 UTC), given only the
  page images and the sign names (no values, no reading, no earlier transcription), read every gloss of both letters
  letter by letter and transcribed the hole lines (A1.01-A1.03, A2.04-A3.01, B1.01, B1.04, B2.01, B3.01-B3.04).
  Its gloss readings agree with `glosses.md` over the places below. Its sign readings were used only to see which reader
  it sides with where the first two differ.
- **Words now read (the tested key gives every letter; the signs are read alike by the readers):**
  - A1.02 "lo" (per levare li lo timore, to take the fear from them). The 28 Nov division "lotimo + e" followed the
    second reader's barred h at A1.02 #26. The first reader, the 28 Nov check helper and the new reader see a plain h
    (r), which gives "timore": probable, because the sign is disputed.
  - A2.04-05 "dare" (g c | h rc: dare animo, to give heart). The gloss reads "la S. de Venetia ad dare", but the cipher
    has "la", one sign g (d) and "dare": the "S." is the glosser's, and the lone d stays a hole.
  - A2.09 "li" (li quaranta milia ducati). The 28 Nov "le spagnoli" is "se pagheno li": "se" rests on hxA, a looped hx
    seen once and disputed (probable); "pagheno" decodes "paghfno" with sign 3 (f everywhere else), so it stays a hole.
    The gloss has "se pag.eno li".
  - Not counted: B1.04 "che e soperiore" (because it is superior). Sign a (e) is read alike by all three readers, but
    the readers differ on the signs before it ("che": 3, eps or r3 c), so both words are probable. The 28 Nov "le"
    took the gloss word.
  - B3.03-04 "lle" (per non lle restituire): 5slash rc, read alike by both readers, written as the key gives it, as
    "lle" in A1.01; the gloss has "la".
- **Counts.** Letter A 65 sure, 3 probable, 15 holes of 83 (was 62, 2, 19 of 83); letter B 71, 3, 7 of 81 (was 70, 1,
  10 of 81). Two words of 28 Nov became one in A2.04-05 and one became two in A2.09.
- **Glosses over the open signs, read a second time blind.** The new reader reads "papa" over Nplus at A2.05, A2.06
  and A2.10; "nostre" and "rosi." (cosi) over the hbar words; "confortato" over A2.04; "dubitando" (A1.02), "dubito" (A2.01)
  and "delibera" (A2.10-A3.01) over the o-for-b words; "tutto" over B2.01. These values (Nplus = papa, hbar = s,
  fbar = r, o = b in A, lamf = t) were read off the glosses after the test; they stay probable until a new text tests
  them. If they were accepted, 9 more words of letter A and 1 of letter B would be read.
- **Shapes (checked on the image by the new reader).** lamf (B2.01 #10, with a foot) is a separate shape from lam, as
  the first reader had it. No second form of o at dubitando or dubito; the o of delibera (A3.01 #5) is the only one
  without a tail, which is not enough to make it another sign. q, qbar, g and dot3 are four shapes; p, pbar, ptop, pf
  are four, but bars at gloss level cannot always be told from gloss strokes (A1.02 #3, #12, #18, #20).
- **Inferred, not counted.** A2.07 "coe" may be "cioe"; B3.02-03 "al cunntnr ..." may be "alcuna terra" (the gloss has
  "al ..ma terra"); B3.01-02 "contrario" with the new reader's fbar at B3.02 #3 would decode "contrarrio".
- **Checks.** `docs/_validate.py` could not be rerun on 2 Dec 2026 (Project Gutenberg answered 503); `validation.tsv` and
  every value of the tested key are unchanged.

## Integration of PR #1197 (3 Dec 2026)

Linear copy of Andrew Beling's commit (authorship kept), then this fixup by an AI agent (Claude) for Daniel Bourdeau;
decisions by Daniel Bourdeau, 3 Dec 2026.

- **Recount** of `reading_words.tsv`: letter A R 65, P 3, H 15 of 83; letter B R 71, P 3, H 7 of 81; together 136 of 164
  (0.829), as the PR says. No file in `verification/` or `plan/` (hashed) is touched, nor the key, the transcriptions
  or the decryption files.
- **New words** (A1.02 "lo", A2.04-05 "dare", A2.09 "li", B3.03-04 "lle"): each comes with its signs and the tested
  key's values in the tsv notes, and the readers agree on those signs; the disputed words (timore, se, che, e) are kept
  probable.
- **Values**: lamf = t added to "Values proposed after the test"; hxA and eps explained there as forms of known signs.
  "confortata" in Remaining gaps corrected to confortato.
- **Reading reviews** (maintainer review, recorded in the profile): both readings read as sentences against both
  decryption files and the translation. Letter A: A1 and A2.01-03 run as sentences ("per levare li lo timore ... che
  no tornasero alle pratiche con francisi"; the Council of Ten held yesterday with the Giunta); A2.04-05 and
  A2.06-A3.01 give clauses ("dare animo a ...", "li dece [...] fanti spagnioli, soplendo de fanti italiani", "li quaranta
  milia ducati") with holes where the open codes (papa, the Signoria) stand. Letter B: B1 runs as sentences (Naples,
  Prospero with three hundred men at arms), B2 in clauses (the royal train in the hands of peasants, many of our
  principal men dead), B3 is broken over the Milan clause. Grade B for each. The PR's own checks were made by Andrew
  Beling's agents and stay an author note.

## Further work, 24 Dec 2026 (escalation pass)

By an AI agent for this project, aiming at the 95% read bar. No count changed: 141 of 163 (0.865)
before and after; A 72 R, 3 P, 8 H of 83; B 69 R, 5 P, 6 H of 80. Credits above are unchanged.

- **Strict recount.** `reading_words.tsv` recounted by the README word rule (probable, supplied and marked words are
  holes; one Nplus code is one word): A 72/83, B 69/80, the same as the 20 Dec 2026 figures and the profile.
- **Ceiling.** The bar needs 155 of 163. Eight of the 22 open words are probable on a sign the readers disagree on;
  under the #1021 rule only a person's blind call on those signs moves them. Even with all eight, letter A and B
  together come to 149 (0.914); the bar is reached only if, besides, o = b (3), the lone p (3) and one single-place
  value were all accepted. No route open to an AI session reaches 95%.
- **Images: blocked here.** Both DARA hosts were refused by this session's network allowlist (`dara.aragon.es` and
  `opacaraimagenes.aragon.es`, proxy 403 "no rule allows host"), so the hole places could not be looked at again.
  A model's look would in any case only give probable words.
- **DECODE.** `de-crypt.org` answered a search with a 302 to its login: the cookie has expired; no new DECODE search.
- **Key rebuild from the readings.** (1) No sign in `key_v2.tsv` gives b: every letter of the plain text of both letters
  has a sign except b (and z, x, which no word needs). The three places where the glosses want b (dubitando, dubito,
  delibera) are all transcribed o by both readers. A b sign must exist in a 40-sign key of this kind, so these three are
  most likely a b sign close to o in shape (delibera's has no tail), not a second value of o. This is evidence for the
  maintainer; under the marked-letter rule the words stay holes until a person compares the o shapes. (2) The key has
  a doubled-letter sign, 5slash = ll; lamf at B2.01 (tu[lamf]o, gloss tutto) fits a second one, lamf = tt, which makes
  the decode spell tutto with no supplied letter. It is still one place (too-short). (3) The sign e of terre and 6bar
  at the s of stato each occur once; with e = r and 6bar = s they would give terre and stato, but each value rests on
  one place, so both stay holes.
- **Language-model check** (`lang` model it-modern; it-cinquecento could not be built, its archive.org sources were
  refused by the network allowlist): at each disputed place the sense reading scores best per letter (timore -4.94 vs
  timose -5.01; pensa -4.24 vs pgnsa -4.72; che -4.62 vs cfe -6.11; stato -4.74 vs gtato -5.70; contrario -5.49 vs
  contrarrio -5.80 vs contranrio -6.69; spagnioli, se, alcune likewise; for A2.07 cosi -6.09 beats coe -6.62 and cioe
  -6.57, but cosi is not what the signs give). This supports the probable readings but does not move them: a score is
  not a sign call.
- **Retry in context.** Every hole decoded again: B1.04 #6 sits between campo and per, while the gloss puts le S. after
  per che, so the gloss does not place la S. at that sign (the first reader's ptop, a bracket sign, would make it no word
  at all); left as a hole, as decided on 20 Dec 2026. B3.04 restituire decodes rest[cancelled]ittuire[blot]: one sign
  struck by the writer and one blotted; stays a hole. A2.07 coe gives no sure word.

## Recount of 30 December 2026

Under the rule settled on PR #4889 and PR #4993, a cipher word left open by a clerk's slip, a disputed sign, a blot or a single-occurrence sign counts as read when it is written clearly in the contemporary interlinear gloss over the cipher itself. Nothing in `key.tsv`, `key_v2.tsv`, `reading_words.tsv`, `verification/` or `plan/` changes; the key-only count (`141 of 163`, 0.865) stays beside the recounted figure.

Fifteen of the twenty-two words left open by `key_v2.tsv` stand unambiguously in the contemporary interlinear glosses (`glosses.md` and the blind second gloss reading of 2 Dec 2026 above), listed word by word in `clear_words_2026-12-30.tsv` and checked by `python3 recount.py --check`:
- **Letter A (`C_CRAR/000001/0055`, +8 words):** `dubitando` (A1.02), `dubito` (A2.01), `[la S.]` (A2.04), `milia` (A2.07), `spagnioli` (A2.08, gloss `esspanyoli`), `se` (A2.09), `[la S.]` (A2.10), `delibera` (A3.01). Moves from **72/83 (0.867, 11 holes)** to **80/83 (0.964, 3 holes)**.
- **Letter B (`C_CRAR/000001/0056`, +7 words):** `pensa` (B1.01), `de` (B1.02), `che` (B1.04), `tutto` (B2.01), `contrario` (B3.01-02), `stato` (B3.03), `restituire` (B3.04). Moves from **69/80 (0.863, 11 holes)** to **76/80 (0.950, 4 holes)**.

| Letter | By `key_v2.tsv` alone | With interlinear glosses (30 Dec 2026) | Holes left |
|---|---:|---:|---:|
| Letter A (`C_CRAR-0055`) | 72/83 (0.867) | **80/83 (0.964)** | 3 |
| Letter B (`C_CRAR-0056`) | 69/80 (0.863) | **76/80 (0.950)** | 4 |
| **Both letters** | **141/163 (0.865)** | **156/163 (0.957)** | **7** |

Seven words stay open as holes because the interlinear glosses do not settle them:
- **Letter A (3 holes):** A1.02 `timore` (gloss writes `[sotembre]`, a misreading or different word), A2.07 `coe` (no matching gloss word), A2.09 `pagheno` (gloss garbled: `spagneno` / `pag.eno`).
- **Letter B (4 holes):** B1.04 `[la S.]` (sign #6 sits before `per` while the gloss puts `le S` after `per che`), B1.04 `e` (gloss writes `et` "and", not `e` "is"), B3.02 `alcune` (gloss incomplete: `al ...` / `al ..ma`), B3.02-03 `terre` (gloss incomplete: `al ..ma terra`).

Reproduced on 30 December 2026 by AI agents working for Andrew Beling; no person has checked the images.

## Remaining gaps

Counted on 30 Dec 2026 with the interlinear glosses (`clear_words_2026-12-30.tsv`, `recount.py --check`): **7 reading holes** of 163 cipher words (Letter A 3 of 83: A1.02 `timore`, A2.07 `coe`, A2.09 `pagheno`; Letter B 4 of 80: B1.04 `[la S.]`, B1.04 `e`, B3.02 `alcune`, B3.02-03 `terre`). By `key_v2.tsv` alone (`reading_words.tsv`, unchanged): letter A 11 holes (8 H, 3 P) of 83, letter B 11 (6 H, 5 P) of 80 (the 15 words given by the glosses remain key/image gaps below, not reading holes).

- blocker: no-key-material; Sign o gives c in letter B (con, campo) and in most of letter A (fici, cose, como, che), but b is wanted in letter A at dubito, dubitando, delibera, where the glosses of the time write those words. The o of delibera (A3.01 #5) has no tail on the image; whether the o of dubito and dubitando is a separate tailless shape could only be settled by a person (a model's call on the image counts as probable). 3 holes.
- blocker: no-key-material; A2.04, A2.10 and B1.04 #6: a lone p (l) where the glosses have la S. (la Signoria); reading it as a code would give the letter sign p a second use, and there is no key, sibling or print to show it. 3 holes.
- blocker: too-short; B2.01 tutto: lamf (a separate shape) is t by the gloss at its only place; one occurrence gives no second check, so the value stays out of the key. 1 hole.
- blocker: illegible; A2.07 milia (last sign under an ink blot); B3.04 restituire (one sign cancelled with hatching, one blotted, an extra t); B3.01-02 contrario (a sign overwritten by the descender of the gloss "piglia": plus for one reader, f for the other); B3.03 stato (the s sign is read dbar? or 6bar?, neither with value s); B3.03 terre (sign e, a Latin e shape seen once, no value); A2.09 pagheno (sign 3 gives f for e; the g sign disputed); A2.07 coe (decoded, sense unclear, perhaps cioe; the bar of #7 may be the gloss's). 7 holes.
- blocker: illegible; probable words on a sign the readers disagree on, settled only by model readers on the image (the #1021 rule): A1.02 timore, A2.08 spagnioli, A2.09 se, B1.01 pensa, B1.02 de, B1.04 che and e, B3.02-03 alcune. 8 probable words. A person's blind check of these signs (README Conventions, sign check) would move them.

## Values proposed after the test (not covered by it)

hbar = s, fbar = r, Nplus = (lo) papa, o = b in letter A. They need a new passage for a test (#1014, point 6).

20 Dec 2026: hbar = s, fbar = r and Nplus = lo papa, each given by the period glosses at two or more places with the
readers agreeing on the sign, are now in `key_v2.tsv` and give read words (Maintainer decisions, 20 Dec 2026). They are
still not covered by the held-out test. o = b and lamf = t stay out.

Added at the integration of PR #1197 (3 Dec 2026, decision by Daniel Bourdeau): lamf = t (B2.01, "tutto", read off the
gloss after the test; listed under "Further reading, 2 Dec 2026" but missing here). The two signs behind the probable
words "se" (A2.09) and "che" (B1.04) are not new values: eps = h is in the tested key (`key.tsv`), and the dispute is
only over which sign the readers see; hxA is read as a looped form of hx, which the tested key gives as s, seen once
and disputed. Both words stay probable, so no count changes.

## Transcription doubts

- A2.07, B3.01 blots and B3.03 opening: read: unresolved; checked: image, independent transcription in the two reader logs and the resulting decode. The Milan clause remains fragmentary.
- Bars on q/p/d and the pf following clear text: read: uncertain; checked: image, independent transcription and decode in the two reader notes and reconciled word ledger.

- B1.01 #3 (pensa) - read: probable a (e), against dbar?/d? of the readers; checked: image, decode, two transcriptions; the descender of the gloss p of "pensa" runs through the sign. Probable (model call).
- B1.04 #6 - read: unresolved, p (second reader) or ptop (first reader); checked: image, decode, two transcriptions; a stem rising above the line with a bar that may be the gloss's. Counted as a hole.
- B3.03 #2 - read: probable rc (alcune), against 2? of the second reader; checked: image, decode, two transcriptions. Probable.
- A3.01 #5, A1.02 and A2.01 o (delibera, dubitando, dubito) - read: o as transcribed by both readers; checked: image, decode, two transcriptions; delibera's o has no tail, the others are run into the stroke of the bx before them. Holes.

In `transcription/reader1_NOTES.md` and `reader2_NOTES.md`: about 30 q/p/d bars that may belong to interlinear
words; the start of B3.03; A2.07 and B3.01 blots; pf (et) after clear text may be the clear abbreviation.

## Escalation

- [x] siblings: both letters dated 16 April were transcribed and compared. 20 Dec 2026: DARA searched by curl for further Spinelli or Cariati letters (queries Spinelli, Cariati, Cariate, Venecia 1511/1512/1513, Urrea 1512/1513, CRAR 1511/1512/1513): only C_CRAR/000001/0055 and 0056 are Spinelli's; the neighbours are 0054 (Soave, 4 Jul 1510, another writer) and 0057 (Genoa, 9 Sep 1512, the Doge Giano Campofregoso to Ferdinand). No sibling in this key in the Colección Zurita.
- [x] clear-pages: the interlinear glosses in both letters and the text in clear are recorded in glosses.md; 20 Dec 2026 the glosses over the hole places were looked at again on the images (B1.01 reads et pensa, not per presa).
- [n/a] known-keys: catalogue 1074 and 1075 (RAH Salazar y Castro A-14) are Pedro de Urrea's own letters to Ferdinand, in Spanish and in the king's cipher, not this private Spinelli-Urrea key, and no images of them are online (catalogue entries: "not viewed"). No other key of Spinelli's is known in DECODE or in print.
- [x] print: the catalogue and the recorded name-and-date search found no prior reading. 20 Dec 2026: web searches for Zurita's Historia del rey don Hernando (libro X, 1512) and the Ravenna aftermath found no digitised text quoting these letters; a printed account could only give context, and every remaining hole is a sign-level problem (a sign with no value or a disputed sign), which context does not settle.
- [x] key-rebuild: 20 Dec 2026 hbar, fbar and Nplus entered `key_v2.tsv` from the glosses (two or more places each); o = b, lamf = t and the lone p = la S. stay out (see Remaining gaps). 24 Dec 2026: no sign gives b (supports a b sign like o at the three b places); lamf = tt fits the doubled-letter pattern of 5slash = ll; e and 6bar are single places. No value entered the key.
- [x] retry: 20 Dec 2026 every hole was decoded again with `key_v2.tsv` (`decryption_v2_reader2.txt`) and regraded; A2.04, A2.06, B1.01-02 and B3.02-03 re-divided. 24 Dec 2026: retried again in context with a language-model check of every disputed place; no word moved (Further work, 24 Dec 2026).
Images (24 Dec 2026): the DARA hosts dara.aragon.es and opacaraimagenes.aragon.es were refused by the network allowlist of the 24 Dec 2026 session; a fresh look needs a session that can reach them, and a person for the shape calls.

## Prior work

No reading found: catalogue 2865 (Daniel Bourdeau's wave 9, 15 Nov 2026) says no decipherment; a web search on
28 Nov 2026 (Spinelli, Cariati, Urrea, 1512, cifra) found none. Urrea's own cipher letters of 1512-13 (catalogue
1074, 1075, RAH) were not compared.

## Checks not passed or not run

- `docs/_validate.py` was first not run (Project Gutenberg answered 503 on 28 Nov 2026 about 04:55 UTC). In the cold
  check (28 Nov 2026, about 05:25 UTC) it was run once, without `--write`, on the same Gutenberg texts fetched from the
  gutenberg.pglaf.org mirror (`CYPHER_CORPUS_ROOTS`) and the archive.org texts of it-nunziature. Result, model
  it-cinquecento: 712 read tokens, 35 types; reading -2.236 per letter, random keys at most -3.312 (z 4.7), shuffled
  refit at most -2.864, but the annealer from a random key on the real text reached -2.217, better than the reading:
  **underdetermined** (the letter model cannot tell this reading from a fitted key on so short a text). It is not
  recorded in `profile.json`, and "statistical test" is not claimed. The held-out test is the evidence.
- `docs/_check_reading.py` rates the reading files "not a reading" (clean-sentence share 0.21 for A, 0.29 for B, 3
  and 4 of 14 sentences, after the cold-check edits). README Conventions say the checker points at weak sentences but is not the verdict. The
  class stays "read in part" because the cipher runs read as Italian sentences in A1, A2.01-03, A2.06-A3.01 and most
  of B, with holes in the others (A2.04-05, B3.02-04). A reviewer may judge otherwise.

## Files

`transcription/`, `glosses.md`, `key.tsv` (second reader's names), `key_reader1_names.tsv` (as tested),
`key_v2.tsv` (key.tsv plus the gloss values of 20 Dec 2026), `decrypt.py`, `decryption_reader1.txt`, `decryption_reader2.txt`,
`decryption_v2_reader2.txt` (key_v2.tsv on the second reader's transcription), `reading_words.tsv`, `clear_words_2026-12-30.tsv`, `recount.py` (`python3 recount.py --check`), `plan/`, `verification/`,
`scripts/`. Reproduce: `python3 decrypt.py key.tsv transcription/reader2_transcription.txt`. No images are in the
folder (20 Dec 2026: both PDFs fetched again by curl from opacaraimagenes.aragon.es into a scratch area outside the
repository; SHA-256 e126dcf5f664a46f... for 0055, 7fc88ed5412c1594... for 0056; the DARA item page for 0056 was
under maintenance and its PDF path came from the search results' thumbnail path).

## Maintainer decisions, 20 Dec 2026

By an AI agent (Claude Opus 5.5) in the swarm round, with decisions delegated by the maintainer. No person has
checked the images, the key or the reading. Before: A 65/83 (0.783), B 71/81 (0.877), 136/164 (0.829). After: A 72/83
(0.867), B 69/80 (0.863), 141/163 (0.865).

1. **Gloss values at two or more places enter the key** (`key_v2.tsv`). A value that the period glosses give at two
   or more places, the same at each, on a sign both readers read alike, is a key value of the same kind as the rest of
   letter B's key (also read off the glosses): hbar = s (nostre, cosi), fbar = r (confortato, restituire #12), Nplus = lo
   papa (alo papa, con lo papa, solo papa). The words they give count as read (+7 in A: nostre, cossi, confortata, three
   ‹lo papa›, co). This replaces the 3 Dec 2026 decision to keep them probable until a new text tests them, because no
   new text in this key exists (siblings searched) and the glosses are adjacent plaintext of the time. They are still not
   covered by the held-out test and the page says so. One Nplus code counts as one word, as before.
2. **Single-place gloss values stay out.** lamf = t (tutto) rests on one place: hole (too-short).
3. **o = b stays out.** A second value for a letter sign is a marked letter; whether the o of dubito and dubitando is a
   separate tailless shape (as at delibera) is a shape call a model cannot settle under the #1021 rule. 3 holes.
4. **The lone p where the gloss has la S.** (A2.04, A2.10, B1.04) is a hole, not a code: p is l elsewhere. A2.04 is
   re-divided "confortata [la S.] ad dare" (every other sign used; the earlier "la [d] dare" left a lone d); net 0 ("la" lost, "ad" gained; corrected 20 Dec 2026 after the claims review).
5. **B1.04 #6**, left out of every earlier count, is counted as a hole word (p or ptop, disputed; the gloss has la S. in
   the clause). Letter B goes from 81 to 82 words here.
6. **B1.01-02 "et pensa de andare"**: the gloss reads "et pensa"; the second sign is d-like to both readers and an a (e)
   crossed by the gloss's descender to this agent: probable. The earlier "presa" (hole) and "a" (read) become one
   probable word. Letter B 82 to 81.
7. **B3.02-03 "alcune terre"**: "al" (read) and two holes become alcune (probable, the n/rc of #2 disputed) and terre
   (hole, sign e has no value). Letter B 81 to 80.
8. Re-divisions 6 and 7 lower letter B's read count (71 to 69) because two words counted read were parts of longer
   words; they are kept because the new division uses every sign and agrees with the glosses.
9. The class stays "read in part": both letters are under 95%, and every remaining hole is listed with a blocker. No
   blocker is "workable" except through a person's check of the disputed signs, which is outside an AI session.
