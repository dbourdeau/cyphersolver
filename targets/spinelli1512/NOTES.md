# spinelli1512: Giovanni Battista Spinelli, Count of Cariati, to Pedro de Urrea, Venice, 16 April 1512, two letters (catalogue 2865)

Status: read in part (letter A 65 of 83 cipher words sure, 0.783; letter B 71 of 81, 0.877, after the further reading of 2 Dec 2026 below; 62 of 83 and 70 of 81 in the cold check of 28 Nov). Key recovered from the period glosses of letter B; a held-out test on letter A's glossed lines, frozen and stamped by FreeTSA before it was run, passed.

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
   is "de contrario voto"; if the French took the state of Milan and did not restore it to the Emperor, they would come
   to terms with the King of France.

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

## Remaining gaps

- blocker: no-key-material; Sign o gives c in letter B (con, campo) and in most of letter A (fici, cose, como, che), but b is wanted in letter A at dubito, dubitando, delibera, where the glosses of the time write those words (read again blind on 2 Dec 2026). 3 holes.
- blocker: open-codes; Signs with no tested value: hbar (s in nostre, cossi), fbar (r in confortato; the decode gives confo_tata), Nplus (papa, under the gloss papa at all three places), q in B1.01; lamf (t in tutto) is a shape of its own. Values read off the glosses after the test, probable until tested on a new text.
- blocker: illegible; A2.04 one sign g (d) in "la [d] dare"; A2.07 milia (sign under an ink blot); A2.09 "se pagheno" (sign 3 gives f for e); A2.10 "la S." (one sign p); B3.02-04 contrario, "al ...", stato, restituire: decode garbled over a few signs.

## Values proposed after the test (not covered by it)

hbar = s, fbar = r, Nplus = (lo) papa, o = b in letter A. They need a new passage for a test (#1014, point 6).

Added at the integration of PR #1197 (3 Dec 2026, decision by Daniel Bourdeau): lamf = t (B2.01, "tutto", read off the
gloss after the test; listed under "Further reading, 2 Dec 2026" but missing here). The two signs behind the probable
words "se" (A2.09) and "che" (B1.04) are not new values: eps = h is in the tested key (`key.tsv`), and the dispute is
only over which sign the readers see; hxA is read as a looped form of hx, which the tested key gives as s, seen once
and disputed. Both words stay probable, so no count changes.

## Transcription doubts

- A2.07, B3.01 blots and B3.03 opening: read: unresolved; checked: image, independent transcription in the two reader logs and the resulting decode. The Milan clause remains fragmentary.
- Bars on q/p/d and the pf following clear text: read: uncertain; checked: image, independent transcription and decode in the two reader notes and reconciled word ledger.

In `transcription/reader1_NOTES.md` and `reader2_NOTES.md`: about 30 q/p/d bars that may belong to interlinear
words; the start of B3.03; A2.07 and B3.01 blots; pf (et) after clear text may be the clear abbreviation.

## Escalation

- [x] siblings: both letters dated 16 April were transcribed and compared.
- [x] clear-pages: the interlinear glosses in both letters and the text in clear are recorded in glosses.md.
- [n/a] known-keys: catalogue 1074 and 1075 describe further ciphertexts in RAH A-14. Neither supplies a sign-to-value table to apply. Comparing their signs remains a separate archival question.
- [x] print: the catalogue and the recorded name-and-date search found no prior reading.
- [x] key-rebuild: the proposals for hbar, fbar, Nplus and o are listed separately from the tested key.
- [x] retry: the cold check recounted both letters and retained the disputed shapes as holes.

The two Royal Academy of History Urrea letters (1074 and 1075) have yet to be compared.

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
`decrypt.py`, `decryption_reader1.txt`, `decryption_reader2.txt`, `reading_words.tsv`, `plan/`, `verification/`,
`scripts/`. Reproduce: `python3 decrypt.py key.tsv transcription/reader2_transcription.txt`. No images are in the
folder.
