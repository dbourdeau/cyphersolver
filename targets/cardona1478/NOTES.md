# cardona1478: the Count of Cardona to John II of Aragon, Trapani, 16 July 1478 (catalogue 2855)

Status: read in part (70 of 99 cipher words sure, 0.707; 94 with the probable words, 0.949; after the further reading of 20 Dec 2026 below; was 71 of 99 and 89 on 2 Dec 2026; 67 of 103 in the cold check of 28 Nov). Key recovered from the period glosses on the same page and the clear Catalan around them; a held-out test frozen and stamped by FreeTSA before it was run passed. Every unread or probable word now waits on a sign call by a person or on a second text in the same key (none found).

AI agents (Claude Opus 5.5) did all of this work on 28 Nov 2026 between 04:08 and 05:05 UTC: a lead agent and two
helper agents, each of which transcribed the cipher blind. No person has checked the transcription, the key or the
reading against the image. Nothing here was published before this folder.

## The document

Archivo Histórico Provincial de Zaragoza (Archivo del Reino de Aragón), Colección Zurita, C_CRAR/000001/0026, DARA
record https://dara.aragon.es/opac/app/item?i=1055722 (PDF AHPZ_C_CRAR_000026.pdf, 3 page images of about
1704 x 2368 px plus three details; fetched 28 Nov 2026 04:11 UTC, SHA-256 kept locally). One leaf: the recto mixes
clear Catalan and runs of cipher signs (17 lines with cipher, about 405 signs); the verso has the address and the
docket "de Cardona". Dated "de Trapena a xvj de juliol any m cccc lxxviij"; signed as the king's "humill e
devotissimo vassall e servidor". The writer is the Count of Cardona, then in Sicily (Ferdinand's letter of 9 June
1478, catalogue 2854, discusses moving him from Sardinia to Sicily).

## Result

1. **There are glosses of the time.** The catalogue says "No decipherment on the sheet"; Gemini 4 Carbon (via @tttzqw) (PR #1021) says
   "partial contemporary Catalan glosses". The image bears this out: a second, browner hand wrote short words over
   or under cipher runs in the middle and lower part of the page (don Gismundo, de son offici, lo senyor de
   Camarasa [2 Dec 2026: written Ramacara], la gran justicia que ...), and two lines at the head of the page that give the sense of the first four
   cipher lines (`glosses.md`). Not every run is glossed; the glosses are not letter by letter.
2. **System.** A homophonic letter substitution of about 45 signs, written inside the clear text, with no word
   division; one sign (`Rp`) is g and the two-dot sign is i. Catalan. No code sign was found.
3. **No upstream key fits by shape** (plan step 2): of the 15 commonest signs, at most 4 have a counterpart in the
   1473 table of targets/ferdinand1473, fewer in its 1474 table; ferdinand1478 (PR #1021) is a numeric syllabary;
   juanmanuel1497, claver1497, garcilaso1498 and toledo1479 use other sign families. So no upstream key was decoded,
   as the plan allowed.
4. **Held-out test: PASS.** The key was built from lines L10-L17 only and tested once on lines L01-L09 against the
   glosses there: 0.859 of the gloss letters found in order in the decode (61 of 71), against at most 0.479 for
   200 keys with the same values shuffled (mean 0.284, z 7.6, rank 1 of 201). Pass rule: at least 0.60, above every
   control and 0.15 clear of the best. On the second reader's transcription (report only): 0.831 against 0.437.
   The #1014 "char" form (over the longer string) is 0.341 against at most 0.184.
5. **Reading.** 103 cipher words: 67 sure, 15 probable, 21 holes (`reading_words.tsv`, as recounted in the cold check below;
   the first count was 78 sure, 7 probable, 19 holes of 104). Contents: someone, the son
   of the baron of Castellví(?), was tortured, and named others; Don Gismundo's office; the lord of Camarasa (once
   with three thousand florins); "en açò té lo senyor de Camarasa"; Cardona recalls to the king's excellence "la gran
   justicia" and says Don Gismundo "es pobre"; the charge and the shame; "la justicia del dit senyor de Camarasa".
   (2 Dec 2026: the name is Camarata as the key gives it, and Castellví is probably Castelvetrano; see "Further
   reading, 2 Dec 2026".)

## Plan and order of work (times UTC)

- 04:11 images fetched (curl; `sources/raw` locally). 04:13-04:44 two blind transcriptions by helper agents (no
  values, interlinear words left out), the second by the helper that had first transcribed catalogue 2865.
- 04:37:14 `plan/PLAN_v1.md` stamped by FreeTSA (`plan/MANIFEST_plan.sha256.tsr`): held-out lines L10-L17.
- About 04:40 the lead, while comparing sign shapes for plan step 2, saw that the run "ae t v m c g h t 3 p gbar xo
  g p s xo" in L12, L14 and L17 fits the gloss "senyor de Camarasa": key work on the held-out lines. The roles were
  swapped: `plan/PLAN_v3_amendment_2855.md`, stamped 04:41:32. Key from L10-L17, test on L01-L09.
- 04:42 glosses over L05-L09 transcribed (`verification/reference_v1.txt`) before any decoding of L01-L09.
- 04:43-04:45 key built from L10-L17 by hand (manual reconstruction from the glosses and Catalan context).
- 04:45:50 `verification/MANIFEST_v1.sha256` stamped by FreeTSA (`.tsq`, `.tsr`; verified with FreeTSA's CA
  certificate). 04:45:55 measured once (`verification/RESULT_v1.json`).
- The plan files give times written by hand ("about 04:40"); the FreeTSA times are the right ones.
- Deviation from the plan: the plan said the lead would rule on the image on every place where the two readers
  differ. To avoid ruling with knowledge of the key, the lead did not; the first reader's signs stand
  (387 of 406 signs agree, 0.953; `transcription/r.flags.tsv`).

## Cold check after the test (28 Nov 2026, from about 05:00 UTC)

By a separate AI agent (Claude Opus 5.5) that did not build the package. All of it was done after the held-out test
and does not change it.
- Scripts rerun: `decrypt.py`, `scripts/reconcile.py`, `scripts/translate.py` and `verification/measure.py` (on a copy,
  both protocols) give byte-identical outputs (the results differ only in `run_utc`). The three FreeTSA tokens verify
  with `openssl ts -verify` against FreeTSA's CA, on both the query and the data; their times (04:37:14, 04:41:32,
  04:45:50 UTC) come before the measurement (04:45:55).
- The 15 places where the two readers differ were put to one fresh helper agent (Claude Opus 5.5, 05:05-05:18 UTC),
  shown only the page image and the two readings of each place as shape descriptions, with no key and no reading. It
  supported the first reader at 9, the second at 5, and could not tell at 1 (L15 #1). Under the rule Daniel Bourdeau
  gave on #1021 (27 Nov 2026), a place a model settled on the image counts as probable, so the four sure words on a
  disputed sign (el twice in L03, dels in L04, e in L16) are now probable. At L01 #4 the helper saw the second
  reader's barred g, which would give turmentat; at L09 #2 it saw a barred g, which makes "aure" unread.
- The word count was redone against `decryption_reader1.txt`: ferli, stat, fet, fer, ha (L03) and hauer (L07) carry
  a letter the tested key does not give, so they are probable or holes; the L07 "a" in "per a auer" used the same
  sign as auer and was removed; "ell" is written "el" as the key gives it. Result: 67 of 103 sure, 15 probable, 21 holes.
- Which words rest on what: every word counted as read is given by the key. Of the 67, 31 also stand under a gloss of
  the time (4 only under the head gloss, read after the test) and 36 are given by the key where no gloss word
  stands; by the notes column of `reading_words.tsv`. No word is counted as read from a gloss alone.

## Further reading, 2 Dec 2026

By an AI agent (Claude Opus 5.5), after the maintainers listed the letter for further reading. Nothing in the tested
key changed and no new test was run. No new source was found; the Zurita and Urrea searches of 28 Nov were not
repeated.

- **New blind reader (checked on the image).** One more helper agent (Claude Opus 5.5, 22:05-22:21 UTC), given only the
  page images and the sign names (no values, no reading, no earlier transcription), read the glosses letter by letter
  (the two head lines and 15 interlinear glosses), transcribed L01-L09 and compared the shapes of the sign families.
- **Camarata, not Camarasa.** The tested key gives "camarata" at L12, L14 and L17 with nothing supplied (sign s is t,
  as in dit, iusticia, reportaria). The 28 Nov reading changed it to Camarasa after the glosses. The new reader reads
  those glosses as "rama[c]ara", "rama[x]ara", "ramaza.." and "ramacara", as the first reading had them ("Ramacara");
  no gloss writes Camarasa, and the round s is one shape (new reader). The three words are now read as the key gives
  them. At L08 the writer struck through an m (mx, L08 #5: the first reader described it as overwritten, the second left
  it out, the new reader saw it deliberately overwritten); without it the word is camarata again, probable because the
  readers differ. Inferred, not checked: Camarata is probably Cammarata in Sicily, a county of the Abbatelli family
  (Federico Abbatelli, count from 1451; his son invested in 1478), which fits a letter from Trapani.
- **Other words now read (every letter from the tested key; signs read alike):** "pactat" at L07 (dot3 p 3 s xo s:
  per hauer yo pactat ab lo senyor de Camarata a tres mil florins, for my having agreed with the lord of Camarata at
  three thousand florins); the 28 Nov count took the gloss word "pagar" and called it a hole. "e" at L04 (torgar e a
  nomenar): the 28 Nov division "torg_re" hid it.
- **Words joined or removed (inferred from the decode, the head gloss and Catalan of the period).** L01-L02
  "castel_itran?o" is one word across the line end, probably Castelvetrano (Sicily, near Trapani; the head gloss has
  "castel..trano"); one sign is blotted (L02 #5), so it stays a hole. L03-L04 "co m _ n | s a t" is one word,
  "comensat" (has begun; head gloss "comensar"); the second and the new reader see gbar (m) at L03 #30, and the new
  reader sees 8 pdd as one pen figure. L03 "e stat a sab el" was a slip: the signs give "stat ab el" (head gloss "star
  ab ell"). L16 #7 (z): the new reader likens it to the clear-hand y before "vergonya", and the second reader has no
  sign there; it stays the cipher sign z (= e in the tested key, built from this one place), probable.
- **gx.** The new reader sees L03 #1 and L04 #25 as one shape and L07 #1 as ae-like plus damage, as the second reader
  read it. gx = s fits both places (stat, alguns; head gloss "star", "alguns"); it replaces gx = e of 28 Nov, which
  left the s of stat supplied. Not tested.
- **turmentat.** The new reader also sees the barred g at L01 #4 (high confidence), as the second reader and the 28 Nov
  check helper did; the tested key then gives turmentat. Probable (a disputed sign settled by models).
- **Counts.** 71 sure, 18 probable, 10 holes of 99 cipher words (was 67, 15, 21 of 103). Four fewer words: two pairs
  joined across line ends and the L03 slip (two words). Ten of the probable words rest only on
  values read off the glosses after the test (m_ = f at six places, 2 = h at four, gx = s at two, qbar = b at one: fil,
  ferli, fet, fer, ha twice, hauer, stat, ab, florins); they stay probable until a new text tests the values.
  (Checked at integration, 3 Dec 2026: the tally counts sign places in `transcription/reader1_transcription.txt`,
  not words. m_ occurs six times: the five words fil, ferli, fet, fer, florins and the unread L06 "o_ici"; 2 occurs
  four times: ha twice, hauer, and the end of the unread L07 "_rrec_" (carrech). The ten words listed are the
  probable ones among them. torgar and comensat rest on dl = a and 8 pdd = e, listed under "Values proposed after the
  test".)
- **Tried, not settled.** L06 "de so l ofici" (gloss "de son offi.."): sign b gives l three times elsewhere (al, mil,
  alguns); L06-L07 "gra_ ca_rrech" (b6, L07 #1); tloop at L10 and L15 (a shape of its own, new reader); the end of L15;
  L09 "ame" (new reader also sees gbar at L09 #2).
- **Checks.** `docs/_validate.py` could not be rerun on 2 Dec 2026 (Project Gutenberg answered 503); `validation.tsv` and
  every value of the tested key are unchanged.

## Integration of PR #1196 (3 Dec 2026)

Linear copy of Andrew Beling's commit (authorship kept), then this fixup by an AI agent (Claude) for Daniel Bourdeau;
decisions by Daniel Bourdeau, 3 Dec 2026.

- **Recount** of `reading_words.tsv`: R 71, P 18, H 10 of 99 cipher words (0.717), as the PR says. No file in
  `verification/` or `plan/` is touched (hashed), nor the key, the transcriptions or the two decryption files.
- **Camarata** (decision by Daniel Bourdeau, 3 Dec 2026): the reading and the page give the name as the tested key
  gives it; both unchanged decryption files have "camarata" at L12, L14 and L17 and "pactat" at L07. The glosses write
  Ramacara, never Camarasa. The identification with Cammarata in Sicily stays marked as inferred.
- **Values** dl = a and 8 pdd = e added to "Values proposed after the test"; line 2 of `reading_words.tsv` now names
  gx = s and those two values. The "six places / four" tally checks as sign places (note under "Counts" above).
- **Reading review** (maintainer review, recorded in the profile): the reading was read as sentences against both
  decryption files and the translation. L01-L04 now give one connected report (the baron's son tortured to make him
  say who was with him; he has begun to confess and name some), with probable words marked; L05, L07-L08 and L11-L17
  are coherent clauses (Don Gismundo's provision; the agreement with the lord of Camarata at three thousand florins;
  the great justice of the lord of Camarata; Don Gismundo poor; the charge and shame). L06, L09-L10 and the end of
  L15 keep unread words. Grade B. The PR's own checks were made by Andrew Beling's agents and stay an author note.
- Not changed here: the blocker "no-key-material" on L06 (son, offici, gran, carrec), where the signs "do not fit
  here" (perhaps merged signs), is a reading problem rather than missing key material; it predates the PR.

## Further reading, 20 Dec 2026

By an AI agent (Claude Opus 5.5), one of a swarm pushing read-in-part targets toward the read bar. No person checked
anything. The tested key (`key.tsv`, `verification/key_v1.json`) and every hashed file are unchanged; no new test was run.

- **Images.** The DARA PDF (AHPZ_C_CRAR_000026.pdf, 6 pages: two shots of the recto, the verso, three details whose
  colour space MuPDF cannot read) fetched again by curl on 20 Dec 2026 into `img/` (git-ignored); every doubtful place
  was looked at on crops enlarged 2.5-5x, with no overlay.
- **Values after the test in a key file.** The values proposed after the test were only in NOTES and the word ledger;
  they are now in `key_after_test.tsv` (README Conventions: a value the reading uses must be in a key file), with
  `decryption_reader1_after_test.txt` = `python decrypt.py key.tsv,key_after_test.tsv transcription/reader1_transcription.txt`
  (decrypt.py now takes comma-separated key files; `decryption_reader1.txt` is still the tested key alone, byte-identical).
  Two values added: **o = a** (L04, alguns; context and head gloss) and **tloop = m** (L10 #1 and L15 #1; glosses "ame molt"
  and "e altrament").
- **molt al (L10).** The 28 Nov division "[?]olta al" read the xo sign twice: tloop r a s | xo b is ? o l t | a l.
  With tloop = m: "yo ame molt al don Gismundo" (I loved Don Gismundo much). The gloss over L09-L10 writes "ame molt".
- **ame (L09).** On a 5x crop L09 #2 has a stem rising above the bowl with a hook at the top, unlike the plain 9:
  gbar = m (tested), ame, as the second reader and two later model readers saw. Probable (disputed sign, models only).
- **altrament (L14-L15).** One word across the line end: "e altra | ment que del don Gismundo, qui es pobre". The gloss over
  the end of L14 writes "e altrament" (read on the crop). L15 #1 is tloop (reader 1) or gbar = m (reader 2); either way
  m. It replaces "altra" (R) and "[?]ent" (H) by one probable word, so the sure count drops by one.
- **l'ofici (L06).** Re-divided: h t | ae r b | c m_ dot2 3 b6 = de | so l | o f i c i: "de so l'ofici"; the gloss "de son
  offici". L06 #5 is a tall closed b (compared side by side with the open v of L05 on one crop), so b = l stands and
  "son" is not given: so(n) stays a hole, l'ofici is probable (m_ = f after the test).
- **gran carrech (L06-L07).** L06 #13 is the 6-shaped b6 (= i, tested): grai; L07 #1 is s whether it is gx or ae:
  ca | srrech. The gloss writes "gran carrech". Two signs of the writer disagree with the gloss; both words stay holes.
- **p(er) (L08).** dot3 (= p, tested) after florins, before the clear "q" with its bar: the cipher half of an abbreviated
  "perque". It was not counted before; it is now one probable word (the expansion is supplied).
- **End of L15.** dots3row pbar pw: three raised dots and two p-like signs, each once in the letter; the gloss above also
  ends in dots after "pobre". No value; a hole of unknown extent, counted as one word.
- **turmentat (L01).** On a 3x crop L01 #4 has a stem above the bowl with a crossbar (gbar), unlike L01 #3. A fourth model
  reading; still probable under the #1021 rule.
- **Siblings (DARA).** The DARA search (`/opac/app/results`) answered with its maintenance page on 20 Dec 2026, by curl and in
  Chrome; item pages answered intermittently (C_CRAR/000001/0021, 0023, 0027, 0028, 0029 read). The 15 Nov 2026 wave-8
  sweep had looked at all 43 letters of C_CRAR/000001 before 1500 on their thumbnails: 0026 is the only Cardona letter;
  the other cipher letters are Ferdinand's (0020, 0022, 0024, 0029) and of 1497 (0039, 0040). No sibling in this key.
  The search for "Cardona" across the rest of DARA is still to be run when the search returns.
- **Print (Zurita).** Zurita, Anales, book XX (IFC electronic edition, file ebook2473_8.pdf, fetched 20 Dec 2026):
  in 1478 the Count of Cardona, viceroy of Sicily, called the Sicilian parliament to send help to Sardinia against the
  marquis of Oristano; it voted up to 25,000 florins for men-at-arms, with "el conde don Sigismundo de Luna" as their
  captain; the count sailed from Trapani in April and was back in May. This fits Don Gismundo, the parliament (DARA
  description) and the florins of L07-L08 (inferred, not checked: that the letter's Don Gismundo is Sigismondo de Luna).
  Zurita names neither Camarata nor Castelvetrano; no crib for an unread word.
- **Counts.** 70 sure, 24 probable, 5 holes of 99 cipher words (0.707; 0.949 with the probable words). Was 71, 18, 10.

## Maintainer decisions, 20 Dec 2026

Taken by the AI agent under the delegation of the 20 Dec 2026 swarm brief.
- The values set after the test stay probable (decision of Daniel Bourdeau, 3 Dec 2026, "until a new text tests the
  values"); not overturned, although several are attested by the period glosses at more than one place (m_ = f at five
  words). No new text exists to test them.
- Disputed signs settled only by models stay probable (#1021 rule), including L01 #4 where every model reader now sees gbar.
- altra + [?]ent are counted as one word, altrament (the gloss writes it as one): the conservative count (R drops by one).
- The L08 dot3 p(er) is counted as a cipher word (probable), so that every cipher sign belongs to a counted word.
- so(n) is a hole: the image shows b (= l), so the key does not give son.
- o = a and tloop = m are added as values after the test, with the same status as the others.
- Class kept "read in part": strict 0.707 is under the 80% of the open-avenues tier, and the probable words wait on a
  person's sign call or a second text in this key, both outside an AI session.

## Remaining gaps

- blocker: no-key-material; probable words resting on values set after the test (`key_after_test.tsv`): fil, ferli, stat, ab, ha (x2), fet, fer, torgar, alguns (L01-L04), hauer, florins, l'ofici (L06-L08), molt (L10); they need a second text in this key to test the values, and none was found (C_CRAR/000001 swept 15 Nov 2026; DARA search under maintenance 20 Dec 2026).
- blocker: no-key-material; holes: castelvitran?o (L01-L02, fbar once and the blotted L02 #5), so(n) and gran (L06: the key gives so and grai), carrec (L06-L07: ca | srrech), the end of L15 (three signs with no value, each once).
- blocker: illegible; probable words on signs the readers dispute, settled only by models (#1021 rule): turmentat (L01 #4), el twice (L03 #8, #25), comensat (L03 #30 and the 8 pdd figure), dels (L04 #28), camarata (L08, the struck m), ame (L09 #2), altrament (L15 #1, tloop or gbar), e (L16, z or a clear y); the online image does not settle them for the project's rule; a person's blind call on each would.
- blocker: no-key-material; p(er) (L08): the key gives p, the expansion of the abbreviation is supplied.
## Values proposed after the test (not covered by it)

m_ = f (fill), fbar = v (Castellví), gx = e, qbar = b (ab), 2 = h (ha). (2 Dec 2026: gx = s in place of gx = e; see
"Further reading, 2 Dec 2026".) They make the head gloss and the decode
agree, but they were set after the measurement and need a new passage to be tested (#1014, point 6).

20 Dec 2026: all of them are now in `key_after_test.tsv`, with o = a (alguns) and tloop = m (molt, altrament) added.

Added at the integration of PR #1196 (3 Dec 2026, decision by Daniel Bourdeau): the further reading of 2 Dec 2026 also
rests on two more values proposed after the test, both from one place each: **dl = a** (L04 #8, "torgar", proposed
from context) and **8 pdd read as one pen figure = e** (L03 #31-32, "comensat", proposed from the head gloss
"comensar"). Both words are probable and stay so until a new text tests the values.

## Transcription doubts

- L06 #5 (b) - read: b (= l); checked: image (enlarged beside the v of L05), decode (so + l'ofici), transcription (both readers b); not v, so son is not given.
- L06 #13 (b6) and L07 #1 (gx/ae) - read: b6, and s either way; checked: image, decode (grai | ca-srrech), transcription; the gloss gran carrech disagrees with the signs: holes.
- L09 #2, L15 #1, L01 #4 - read: gbar (L15 #1 tloop or gbar); checked: image at 3-5x, decode (ame, altrament, turmentat), transcription (readers differ); model calls only: probable.
- L02 #5 and L03 #31–32: read: uncertain; checked: image and independent transcription in the two reader logs, decode in reading_words.tsv. The sign underlying the hole has no tested value.
- L07–L17 dipping marks, the hatched L08 #5 and L15 tail: read: probable or open; checked: image, independent transcription and decode as documented by the two readers and the cold check. The alternative readings remain in the sign notes.

The readers' own notes are in `transcription/reader1_NOTES.md` and `reader2_NOTES.md`. Main points: the dipping
starts of L07, L10, L11, L12, L14, L15 and L17; L02 #5 illegible; L08 #5 a hatched m; L03 #31-32 and L15 #32-34;
b/b6 and 7/7bar may be one sign each; L12 u against v in the same run elsewhere.

## Escalation

- [x] siblings: no second letter using this key was found in C_CRAR/000001 (15 Nov 2026 thumbnails of all 43 letters before 1500; 20 Dec 2026: DARA search under maintenance, item pages 0021-0029 re-read; a DARA-wide "Cardona" search is still to run).
- [x] clear-pages: the recto carries the glosses and the verso the address and docket.
- [x] known-keys: the comparable 0024 letter uses a different system, as documented below.
- [x] print: the prior-work search and the distinction from the published 0024 reading are recorded below; 20 Dec 2026: Zurita, Anales book XX (1478 Sicilian parliament, Sigismondo de Luna, the florins for Sardinia) gives context but no crib for an unread word.
- [x] key-rebuild: nine values proposed after the test, now in `key_after_test.tsv` (five of 28 Nov, gx changed on 2 Dec; dl and 8 pdd at the integration of PR #1196; o and tloop on 20 Dec 2026).
- [x] retry: the cold check traced supplied letters and disputed signs back to the decode and revised the word ledger; 20 Dec 2026: every hole and doubtful sign re-read on enlarged crops and re-run with the extended key (molt, ame, altrament, l'ofici, alguns now probable; so(n), gran, carrec, the L15 end stay holes).

The values after the test, and the holes in L01-L08, would be settled by a better image or by another letter of
Cardona's in the same cipher (none found in C_CRAR/000001).

## Prior work

**Published first by Mark Vladimir Prizmic**, *A Ciphered Letter of the Count of Prades, Viceroy of Sicily, to John II of Aragon*, Zenodo,
16 November 2026 (https://doi.org/10.5281/zenodo.24276851). He rebuilds the key from the same glosses, reads the opening without glosses, and
names the writer as Joan Ramon Folc de Cardona, Count of Prades. Our work is of 28 November 2026, as far as our notes show
without sight of his paper. We found it only on 2 January 2027: our search had not covered Zenodo. García Larragan's post of 16 July 2026 covers 0024 (catalogue 2854) only; a web
search on 28 Nov 2026 (Cardona 1478, Juan II, cifra) found nothing. The sweep by Gemini 4 Carbon (via @tttzqw) (PR #1021) noted the glosses and
the Catalan; it did not transcribe or read the letter.

## Checks not passed or not run

- `docs/_validate.py` was first not run (Project Gutenberg answered 503 on 28 Nov 2026 about 04:55 UTC). In the cold
  check (28 Nov 2026, about 05:25 UTC) it was run once, without `--write`, on the same Gutenberg texts fetched from the
  gutenberg.pglaf.org mirror (`CYPHER_CORPUS_ROOTS`; `tirant.txt`, a local-only part of the ca-gutenberg corpus, was
  missing, so the model is not exactly the repository's). Result, model ca-modern: 380 read tokens, 31 types; reading
  -2.301 per letter, random keys at most -4.332 (z 5.8), shuffled refit at most -3.046, annealer power -2.498:
  **pass**. It scores the whole text, training lines included, so it is not a held-out figure. It is not recorded in
  `profile.json`, and "statistical test" is not claimed in `outcome.verification`.
- `docs/_check_reading.py` rates the reading file "not a reading" (clean-sentence share 0.33, 9 of 27
  sentences, after the cold-check edits). README Conventions say the checker points at weak
  sentences but is not the verdict. The class stays "read in part" because lines L10-L17 and L05 read as Catalan
  sentences; L01-L04 and L06-L09 have holes in most sentences and do not yet read. A reviewer may judge otherwise.

## Files

`WORKLOG.md` (2 Dec 2026), `transcription/` (both readers, sign lists, notes, reconciliation), `glosses.md`, `key.tsv`, `key_after_test.tsv` (values set after the test, 20 Dec 2026), `decrypt.py`, `decryption_reader1_after_test.txt`,
`decryption_reader1.txt`, `decryption_reader2.txt`, `reading_words.tsv`, `plan/`, `verification/` (protocol,
manifest, FreeTSA query and reply, key, transcriptions and reference as frozen, `measure.py`, results).
Reproduce: `python3 decrypt.py key.tsv transcription/reader1_transcription.txt`; the test refuses to run twice.
No images are tracked; `img/` (git-ignored) holds the DARA PDF and crops fetched on 20 Dec 2026.
