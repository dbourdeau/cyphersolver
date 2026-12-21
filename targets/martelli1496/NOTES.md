# martelli1496: Carlo Martelli to Domenico Bonsi, Rome, 1496 (catalogue 11297; leads 11350-11353)

Status: read in part, open avenues (21 Dec 2026). Two keys were recovered, neither side seeing the other's, and they largely agree. Brice Dudout's
(PR #2926) comes from the decipherment of the time on c. 64r and the glosses on c. 54r and passed one pre-registered
held-out test on lines L12-L15 of c. 62r. Daniel Bourdeau's session recovered one from the ciphertext of c. 62r alone
(20 Dec 2026, unpushed until merged), building no value from that plaintext, though the session had read it before its
later corrections. 27 of the 33 values of `key.tsv` are the values of
`key_ct.tsv`. The reading of c. 62r is from the second: 179 of 181 cipher words (`python docs/_replay.py martelli1496`:
166 as the key gives them, 13 with marked emendations, 2 unread; counted line by line, 176 of 178 with three line-split
words joined). Under the read bar because signs are still open, not for coverage. The reading is the model's, graded B
by two separate AI readers; no person has read it. Brice Dudout's own count on his transcription and key, "decoded,
not read" (80 of 160 words sure), stands beside it in `c62r/reading-draft.md`.

## The document

Florence, Biblioteca nazionale centrale, Ginori Conti 29.91.e (cc. 47-64), c. 62r-v (Manus record 612825; Teca book
BNCF0003832102, seq. 123). Dated and signed in clear, "Rome xv octobris 1496 / Amicus noster"; about 20 lines, nearly
all cipher, with clear words between ("alla supplica", "al piombo", "ordinario", ".12. et .14."). The public image is
1003 x 821 px, about 10 px per letter. No image is in this folder.

Same file, same writer and correspondent (Ginori Conti paging sweep, `research/sweep_2026-12-19_ginori_conti_paging`,
19 Dec 2026): c. 49r (26 Jun 1496, catalogue 11350), c. 54r (8 Aug 1496, lead 11351, five cipher runs partly glossed in
a second hand), c. 60r (Sept-Oct 1496, catalogue 11352) and c. 64r (late Oct 1496, lead 11353, a 4-line cipher block
with its plaintext written below in a second hand). Martelli's clear letters to Bonsi of 11 Sept, 13 Oct and 22 Oct
1496 are at cc. 60-63. The five leaves use the same sign set (checked by eye on 21 Dec 2026; see Key).

## Witnesses

Florence, Biblioteca nazionale centrale, Ginori Conti 29.91.e (cc. 47-64, Manus record 612825), letters of Carlo Martelli in Rome to Domenico Bonsi, 1496. Images: BNCF Teca, volume idr BNCF0003832102, one size only (about 840-1,000 px wide); no image is reproduced here.

| Leaf | Teca image idr | Date | Cipher | Lead |
|---|---|---|---|---|
| c. 49r | BNCF0003832199 | 26 June 1496 | 6 short runs, 80 signs | 11350 |
| c. 54r | BNCF0003832209 | 8 Aug 1496 | 5 runs, 49 signs; glosses of the time on two runs | 11351 |
| c. 60r | BNCF0003832221 | Sept-Oct 1496 | 2 lines, 51 signs | 11352 |
| c. 62r | BNCF0003832225 | 15 Oct 1496 | about 20 lines, 811 signs | 11297 |
| c. 64r | BNCF0003832229 | late Oct 1496 | 5-line block with the clear of the time below it (second hand) | 11353 |

## Files

- `transcription_B.txt`: pass B, copied unchanged from issue #2794 (one character per sign, clear text in `{}`, codes in
  its header). Transcription by Claude Opus 5.5 agents, corrected by a blind shape sheet (MT1-1912, 39 questions, two
  of three controls right, the third badly placed) answered by Brice Dudout. The byte-frozen copy used for the
  measurement is `frozen/transcription/c62r_passB.txt` (without the intake header).
- `signs_training.txt`: the cipher signs of lines L02-L11 and L16-L21, one token per sign, clear and struck-out text
  removed (658 signs; `python docs/_check_profile.py --measure targets/martelli1496/signs_training.txt --drop-first`).
- `signs_heldout.txt`: lines L12-L15 (153 signs). **No longer held out:** decoded once on 21 Dec 2026 in the pre-registered
  test below (`frozen/cle64r/MESURE-H-2112.txt`). Do not use it as an untouched test again.
- The protocol was hashed by the contributor before any computation; the hashes are in `frozen/SHA256SUMS`.
- From Daniel Bourdeau's session (20-21 Dec 2026), in the folder root: `transcription_c62r.txt` (its own transcription
  of c. 62r, sign codes in `signs.md`; not the pass B / pass C codes), `key_ct.tsv` (the ciphertext-only key),
  `decryption_c62r.txt`, `reading_c62r.md`, `translation_c62r.md`, `transcription_c49r_c60r.txt`,
  `c64r_plaintext_second_hand.txt` and `c64r_key_test.md` (its reading of the clear of c. 64r and the test of its key
  against it), `validation.tsv`, `replay.py`, `replay.tsv`, `replay.json`, and `tools/` (solver scripts as run; they read
  scratch paths and are kept as a record).

## What was tried (Brice Dudout with Claude agents, 19 Dec 2026; issue #2794)

- Homophonic annealing, about 80 + 36 restarts on two transcription variants: every run falls to the same gibberish
  score. Control: the same solver recovers 94% of letters of a Florentine 1513 plaintext enciphered homophonically at
  the same length.
- Nulls and doubled-letter signs as in Florentine keys; the "Nihil importantes" signs of the key sheet Ginori Conti
  29.114.a c. 14r; the other key sheets of 29.114.a (none matches these signs): negative.
- Cribs from the clear sister letters c. 61r (13 Oct) and c. 63r (22 Oct): Ascanio, San Piero in Vincula, Pisa, Livorno
  ("allivorno"), Napoli, armata. Homophones leave 100-500 compatible positions per name, so none anchors.
- Follow-up (comment of 19 Dec 2026): Claude Fable 5.2 (via API) transcribed L02-L11 and L16-L21 again from 48 strips of
  the Teca image, without seeing pass B; it agrees with pass B at 0.942 (620 of 658 signs; differences o/a 8, x/v 3,
  F/v 2, H/J, K/x and single signs). That second transcription was not posted and is not in this folder. Its annealing
  was unstable (2 of 33 signs stable over 4 restarts).
- Statistics (contributor's, not rerun here): kappa at distance 2 is 0.019 against 0.049 +/- 0.008 for shuffled
  controls (z about -3.8), below chance at distances 1, 3, 4 and 6 and normal from 7: the writer seems to avoid
  repeating a sign at short distance (analysis, not fact). 30 repeated 4-grams against 1.3 +/- 1.2 in controls.
  Pairs in excess: dU 11 (0.9 expected), iM 8 (1.7), LD 7 (1.6), perhaps double signs or word signs. A two-class split
  {q o e L + H K 3 C} against the rest may separate vowels from consonants (no control).

Recounted by the round-18 review from the pass B block: 658 training signs, 153 held-out, 36 sign types, IC 0.0485;
`F+cJeoo3` three times (L05, L09, L16) and `8eaHJw` twice (L21). `aHiMq3` occurs once (L18); the second instance the
issue counts is L20 `oHiMq3`, which counts only if that o is read a.

## Prior work

The leaves were found by Daniel Bourdeau's page-by-page pass through Ginori Conti on 19 Dec 2026 (research/sweep_2026-12-19_ginori_conti_paging). The earlier attempts on c. 62r alone (issue #2794) are recorded under "What was tried" above. Searches of pull requests and issues for 11350-11353, 11356 and "martelli" found no other work on these leaves (21 Dec 2026). The cipher block of c. 64r was deciphered at the time: that reading is EXISTING, and here it is used only as key material.

## Key

The system is a letter cipher with homophones (Greek-like and Latin signs) and code words written as ordinary words (codewords.md). `key.tsv` gives each value with its source:

- c. 64r: the cipher block aligned with the clear of the time ("io so chosa", "vuole", "lo stato", "per", "animo", "prosperando", "fiero", "diavolo", "liva").
- c. 54r: the gloss "ha molto tentato" aligns sign for sign with its run (14 of 14).
- c. 62r training lines (L02-L11, L16-L21): values completed by sense (Liuorno twice, Fabritio three times, landare, honore, pareua, Napoli, beneficii, alla chiesa).

The key used for the measurement is frozen as `frozen/cle64r/KEY.tsv`. After the measurement two values were changed from new evidence: T = e (frozen: r), and Q = r (q with a crossed or hooked tail, separated from q = e in transcription pass C). Words that depend on them count as probable.

## Measurement

The protocol is in French and frozen byte for byte: `frozen/PREREG.md` (19 Dec 2026), `frozen/AVENANT-1-PREREG.md` (pass B) and `frozen/AVENANT-2-PREREG.md` (key and reductions, 21 Dec 2026). Hashes are in `frozen/SHA256SUMS`. Lines L12-L15 of c. 62r (153 signs) were held out from 19 Dec 2026. They were not decoded or counted before the single run; since then they are decoded and no longer held out.

- The criterion was lexical cover of the decoded held-out lines (lexmeasure.py: repository Italian lexicon, words of 4 letters or more), at 0.55 or more and at least 0.20 above the best of 200 keys with shuffled values.
- The result was a cover of **0.646**, against a best control of 0.322 (mean 0.145). It passed. The output is in `frozen/cle64r/MESURE-H-2112.txt`.
- The gate on the training lines before the run was 0.5577, just above 0.55.

Deviations from the protocol:

- The key was tuned on the training lines by sense.
- Reductions R3 (oo -> one sign) and R4 (q3 -> one sign) were chosen on the training lines.
- The freeze was local only: the manifest did not leave the machine before the run.

`frozen/scripts/lexmeasure.py` differs from the hashed file (SHA-256 b5a46cd7…) by one line only: the path of the repository clone (`CS`). With it, `python -I frozen/scripts/measure2.py measure` (run from `frozen/`) reproduces the published output on this repository: lexicon 20,620 words, SHA-256 prefix c24b3739, S_H 0.6463.

The lexicon is built by a glob over other folders of `targets/`, so the score reproduces only while those files do not change. The 20,620 words are therefore frozen in `frozen/lexicon/lexicon_20620.txt` (hash in `frozen/SHA256SUMS`, README beside it). `python3 -I frozen/scripts/replay_frozen_lexicon.py` replays the gate and the single measurement from that file alone (S_T 0.5577, S_H 0.6463, best witness 0.3224); `--compare-live` says whether the glob still gives the same set. `measure2.py`, `lexmeasure.py` and the key are unchanged.

## Readings with key.tsv (Brice Dudout; decoded, not read)

- c. 62r (`c62r/`): transcription pass C, decryption, and a reading draft. Of 160 cipher words, 80 are read, 35 probable, 2 restored and 43 unread: 50% strict, 73% with probable and restored words. The former held-out lines read best: 28 of 36 words are sure, 32 with the four probable ones. They tell of "ducati trentacinque mila et la chasa" given by the pope "di chontanti", of "cento milia", of a census that "se è scoperto", and of a brief that the pope "scriveva alla reina dove tutto questo si conteneva, che capitò alle mane del re". Elsewhere: Fabritio (three times), re Alfonso, del papa, alla chiesa, che la reina, chastello nuovo, e dispensato, devoluto alla, benefitii, stanno di male voglia, ha male animo, pareva alli amici vostri, tenere pratiche segrete, s'a Napoli, l'andare a Livorno … Livorno è perso (the siege of Livorno, Oct 1496).
- c. 64r: the clear of the time; see `frozen/cle64r/PAIRES-64r-54r.md`.
- c. 54r (`c54r/`): run 2 is glossed "ha molto tentato" (EXISTING) and decodes to it; run 5 decodes "del reame". The other runs are not read.
- c. 60r (`c60r/`): decodes in part ("e venuto…", "volentieri"). Not read.
- c. 49r (`c49r/`): decodes in part ("secreto", "molto"). Not read.
- The transcriptions of 60r, 49r and 54r are single passes by an AI agent on the public images, with doubtful signs marked `?` (French headers).

## The ciphertext-only key (Daniel Bourdeau's session with Claude, 20-21 Dec 2026)

The work started from the two page images alone, before issue #2794 and the sibling leaves were known to the
session; the models were Claude Fable 5.2, Sonnet 5.5 and Opus 5.5 in turn.

1. Transcription from the image into letter codes (three passes, v1-v3), 815 signs, 35 types, IC 0.0457; no periodic
   structure; repeats such as one 8-sign group three times. Taken as a homophonic substitution without word division.
2. Simulated annealing and hill climbing on the Italian 5-gram model `it-cinquecento` (lang/) collapsed to runs of
   "i" (a model artefact). A letter-frequency penalty and a penalty on triple letters stopped that; 320 hill-climb
   restarts gave partly Italian text.
3. A word-segmentation score (lexicon of 143,907 words from the `it-quattrocento-tuscan`, `it-renaissance` and
   `it-relazioni` corpora) added to the 5-gram score; twelve basins refined, ten reaching the same key. First
   phrases: "ducati trentacinque mila et la casa", "dispensato dar la reina per donna", "liuorno e perso".
4. Web search for a published reading: none found (DECODE itself was not searched for this letter). The session then found issue #2794 and the Ginori Conti sweep,
   and with them the sibling leaves. Images of c. 49r, 54r, 60r, 64r fetched from Teca (one size, 825-1,160 px).
5. The second-hand plaintext of c. 64r read (`c64r_plaintext_second_hand.txt`). The letter's clear "la supp.ne"
   stands where that plaintext has "el papa", and "duo compartitori" where it has "Ferrando": cover words.
6. c. 62r transcribed again from deskewed 7x colour strips with shape codes (v4) and solved again from random
   starts (240 hill climbs): the same key and the same phrases.
7. The short runs of c. 49r and c. 60r transcribed. The c. 62r key applied to them unchanged put 25% of their letters
   into lexicon words (mean 2.5%, maximum 12% for 200 keys with shuffled values): "secre..e molto", "de lo
   i..eradore", "e uenuto". With the final key (the m-like sign N = m, seen only on these two leaves, and the
   epsilon = t added in step 8) the runs give "secreta" and "deloimperadore".
8. Corrections by sense (v5, v6): the joined o-o is one sign = c; the lambda-like capital = tt; the epsilon shape = t;
   k = d; tau = e; n = g; psi = f; several plain/barred q and alpha/circle readings changed on 9x strips. The
   recurring group of L05, L09, L16 is "Fabricio".
9. **Test against c. 64r** (`c64r_key_test.md`): 15 cipher runs of c. 64r decoded with the key and set beside the
   second-hand plaintext: 13 agree (pero sperando, fiero, io so, chosa, li ua, per, animo, uuole, ad uincula, lo
   stato, lo ducato, di Sora, in tanta fretta); "diauolo" and "disfare" differ in one sign, the d, read there as the
   sign that is b on c. 62r. Not blind: the plaintext had been read before those runs were transcribed. Four of the 13
   (pero sperando, li ua, ad uincula, lo ducato) rest on a reading of the second hand revised after the key's
   output was seen; eight agree with the first reading of it. No value in the key was taken from c. 64r, but the
   corrections of step 8 were made after its plaintext had been read.
10. **Pass B decoded with the key** (21 Dec 2026): the key, mapped to the pass B codes, applied to Brice Dudout's
   independent transcription gives the same text line by line ("realfonso", "sanza heeedi", "duebreai unoalla re",
   "ducati teentacinuue mila et lachasa", "scriueuaalla reina doue", "liuornoeperso"); the differences are the sign
   pairs pass B does not separate (plain and barred q, o and joined o-o, the two e-like signs).
11. Statistical validation (`python docs/_validate.py martelli1496`, 21 Dec 2026): reading -2.305 per letter; random
   keys -4.726 (z 6.7); keys refitted to shuffled text -3.046 (z 28.3); verdict pass. Key replay: every difference
   between key output and reading is marked.

## Second pass (21 Dec 2026): the double-s sign and line 2

12. The first reader noted that the key's e stood where ss was wanted (doueei, aueie). On 6x-9x crops those places
   show a separate sign: a q- or e-like body with a small 3-shaped curl below. As double s (code Z) it gives
   "essendo" (L02), "auesse" (L08), "chalassi" (L16), "adosso" (L17) and "douessi" (L18): five places, five words.
   The y-like sign of L05 is taken as double n ("Cholonna"; once only). The key already had a double t.
13. Line 2 then reads: "sa[pp]iate chome essendo disfidapto [d]a medice el r[e] ferando". Changes to the
   transcription of L02: the second sign is the small circle (a), not the c shape; the curl sign; an H with a raised
   o before "ando" taken as the r sign. "[d]a" is the c shape as d again.
14. L19 has an e missed before ("segreta"); L17 one omega taken as the barred omega (d). With the second reader's
   "d'oppinione" for the clear words of L15 and "uedato" in L20, the replay gives 166 exact, 13 marked, 2 unread.
   Validation rerun: reading -2.253; random keys -4.730 (z 6.9); shuffled refit -3.054 (z 39.2); pass.
15. The two c. 64r runs that differed ("diauolo", "disfare") have the c shape where d is wanted, as "da medice" and
   "del papa" do here: the same sign stands for b and d in this transcription. The sibling runs with the final key:
   "de lo imperadore", "secreta molto", "e uenuto a ...", "del re".

## The two keys compared (21 Dec 2026)

Neither side saw the other's key. They are not fully independent in other ways: the ciphertext-only session had seen
the pass B transcription of issue #2794 (steps 4 and 10) and had read the clear of c. 64r before its sense
corrections (steps 5, 8, 9), and Brice Dudout's route to c. 64r came from this project's Ginori Conti sweep.

`key.tsv` (Dudout, pass B / pass C codes, 33 values) and `key_ct.tsv` (own codes) were matched by aligning the two
transcriptions of c. 62r line by line, first by this session and then by a separate review agent, whose count stands:
27 of the 33 values agree (U, d, K, H, 8, q, L, b, +, a, w, W, M, i, o, e, f, J, n, x, 3, D, C, c, F, T, Q of
`key.tsv`). T = e and Q = r, both among them, were set in `key.tsv` after the held-out measurement; against the frozen
32-value key (`frozen/cle64r/KEY.tsv`) the agreement is 25. Five values differ:

- the joined o-o (Z in `key.tsv`): t there (Fabritio, benefitii), c in `key_ct.tsv` (Fabricio, beneficii, credenca,
  ualenca, oficii). c fits all five words, t three.
- the p-like sign: n in `key.tsv` (marked weak), l in `key_ct.tsv` (cholonna, deuoluto, lo auesse, lo ritene).
- the square (N in `key.tsv`): d there (from "diavolo" on c. 64r), no value in `key_ct.tsv` (it stands before
  "centomilia" and "scriueua", where d does not fit); open.
- the epsilon (E in `key.tsv`): i there (c. 64r "animo"), t in `key_ct.tsv` ("in stato" at L10, where `key.tsv` gives
  "instaio"). `frozen/cle64r/PAIRES-64r-54r.md` already notes the same doubt (t on c. 54r, i on c. 64r, not settled).
- g of `key.tsv` (i, from "Medici"): it stands where the other transcription has the figure-eight sign (z, "sanza";
  `key.tsv` gives "sania") once and the plain q (e, "medice") once.

The 33rd entry, R = ri, is a two-sign group (q + 3) that reads r + i in both keys. The sign separated here as double
s (the q with a 3-shaped curl) is not separated in pass C: it is the hooked q (Q = r) there in four of its five places
("chomeerendo" against "essendo", "doueri" against "douessi", "anorr" against "adosso"). Pass B / C also write one
code where this transcription has two in two more pairs: the triangle and the double-t sign ("tuuo" against "tutto"),
the alpha u and the alpha q ("uuesto" against "questo").

Where those signs do not occur the two raw outputs for c. 62r (`c62r/decryption.txt`, `decryption_c62r.txt`) are the
same: "daua di chontanti", "scriueuaalla reina doue", "liuornoeperso". The clear words are read differently in places
(`codewords.md` has "la supplica", "probo", "compania", "comparitione", "irregularita"; the other reading "supp.ne",
"piombo", "compartitori", "irregulare"); neither reading of that small hand was checked by a person.

## Reader's review (21 Dec 2026)

A separate Claude agent, given only the decryption, the reading and the translation, read them as Tuscan of the period:
grade B. Connected, translatable sentences in L03-L15 and L18-L21 that join the clear words on both sides (strongest
L11-L13 and L18-L19); L02 does not read, L16-L17 are fragments. It corrected the parse of L04 (the cover word, not
Alfonso, dies without heirs), "mandorono per" (sent for) and "dubita" (fears), now in the translation, and listed
word-level points kept in `reading_c62r.md` (diedonli, aue[ss]i, ritenesi, lasciaua; p[oi] and a no[i] are guesses).
It noted that the key's e stands where ss, r or o is wanted in several words: the plain / barred q signs. No person
has read it.

A second separate agent read the revised text the same day: grade B, close to A. It confirmed "sfidato / disfidato
da' medici" (given up by the doctors) and "calarla a uno" (to play someone false) as idioms, from memory; proposed
"d'oppinione" for the clear "de copiste" and "uedato" (vietato) in L20, both adopted; and named as still weak L06
"io", L09 "p[oi]", L17-L18 "al presso / honore", and the garbled clear words. The note above describes the first
review, whose points on L02, L08 and L16-L18 the second pass answered.

## The held-out lines

Lines L12-L15 were held out by Brice Dudout from 19 Dec 2026 and decoded once, with his key, in the pre-registered
test above (Measurement): passed. The ciphertext-only solve used all lines before its session knew of the hold-out, so
that test does not apply to `key_ct.tsv`; its outside evidence is the agreement with `key.tsv` (above), the c. 64r
plaintext (step 9) and the c. 49r / c. 60r runs (step 7), none frozen in advance. Its corrections were chosen by sense.

## What the letter says

See `reading_c62r.md` and `translation_c62r.md`. In outline: know that, King Ferando being given up by the doctors
("essendo disfidapto da medice el re Ferando"), the pope gave "the kingdom" to someone named only by a cover word
(piombo), as a thing devolved to the Church under the articles of the pope and King Alfonso, "duo compartitori"
(Ferrando on c. 64r) dying without heirs; they sent for Fabricio Cholonna and two briefs went, one of credence to
the queen and one to Don Federigho promising him the kingdom and to make him king; the queen was to have someone in
"chastello nuouo" and keep him there; then, with troops, Fabricio and Ghandia were to put "piombo" in possession,
with a dispensation to give him the queen as wife; "piombo" left Valencia benefices and offices for 35,000 ducats
and the house, and gave the pope 100,000 ducats in cash and the census; this was discovered through another brief
to the queen that reached the king. Others think Fabricio played the pope and "piombo" false. Friends advise Bonsi
to keep a secret negotiation at Naples; "piombo" has said that at Pisa it is ordered to take two small castles by
which the way to Livorno is barred; "Liuorno e perso".

Against the events (web search 21 Dec 2026, result summaries of encyclopedia pages only, among them Wikipedia's
"Ferdinand II of Naples" and "Joanna of Naples (1478-1518)"; the pages themselves were not opened): Ferdinand II of Naples (Ferrandino) died in
autumn 1496 without children (the pages found give 7 September, one chronology October) and was succeeded by his
uncle Federico; his widow Giovanna was for a short time a candidate for the throne. That fits "el re Ferando"
given up by the doctors, "sanza heredi", "don Federigho ... fare re" and the plan around "la reina". The
identities of Fabricio Cholonna, Ghandia, Valencia and "piombo", and the plan itself, were not checked against any
source; no account of such a plan was found in that search.

## Transcription doubts

- joined o-o against two small circles (L05, L06, L09, L11, L16) - read: one sign, c; checked: image, decode, transcription; 9x strips show the joining stroke; "Fabricio", "credenca", "beneficii", "oficii" read only so; pass B writes "oo" in the same places.
- plain q against barred q (L03, L04, L05, L06, L11, L12, L18, L19, L20) - read: e and r as in `transcription_c62r.txt`; checked: image, decode, transcription; the bar is one or two pixels and several were set by sense; pass B does not separate the two.
- the two e-like signs (k = d, E = i) - read: as transcribed; checked: image, decode, transcription; "deuoluto", "morendo", "don" need d; pass B writes both as e.
- sign C (c shape) - read: b ("Fabricio", "breui", "dubita", "beneficii"); checked: image, decode, transcription; the d of "diauolo" and "disfare" on c. 64r was read as the same shape and L04 "[d]el papa" needs d; one sign with two values or two shapes not told apart at this size; pass B has one code here; unresolved.
- round alpha against small circle and lambda (L03, L08, L14) - read: as corrected in v6; checked: image, decode, transcription; set by sense where the image did not decide; not compared sign by sign with pass B.
- sign Y (L05, once) - read: double n ("Cholonna"); checked: image, decode, transcription; from sense, one occurrence.
- the curl sign Z (L02, L08, L16, L17, L18) - read: double s; checked: image, decode, transcription; a small 3-shaped curl under a q- or e-like body, seen on 6x-9x crops in all five places; pass B has no separate code for it.
- L02 second sign, and the H with a raised o before "ando" - read: a, and r; checked: image, decode, transcription; changed on the second pass by sense with the image; "sa[pp]iate" still has two signs against the key.
- sign s (L14, once, before "breue") - read: no value; checked: image, decode, transcription; a shape not matched to any other sign; unresolved.
- signs S (square) and u (ticked circle), word-initial (L04, L05, L13, L14) - read: no value; checked: image, decode, transcription; the decode reads without them; nulls or a mark; unresolved.
- the clear words (mannon, narra, mezo, presso, capitoli; "de copiste" of the first passes is now read "d oppinione") - read: as in the transcription; checked: image, decode, transcription; they are not cipher and the decode does not test them; small secretary hand, doubtful; pass B reads several differently.
- pass B / pass C doubts of issue #2794 and PR #2926 (ɑ against σ, ε against ξ on 54r and 64r, f against ϕ on 54r and 64r, λ against ω at L09, the capital D of 49r and 54r, the barred Λ of 60r and 54r, ϛ against c) - read: as in `c62r/transcription-passC.txt` and the sibling transcriptions; checked: image, decode, transcription; listed by the contributor for a review sheet that has not been built; open on the 1003 px image.

## Remaining gaps

- L05 one word ("dieodonli" in the key's output; most likely "diedonoli", they gave him) - blocker: workable; the letters as transcribed do not give it; re-read the nine signs on a better image.
- L14 one word before "breue" (2 signs, the second, an s-like shape, unread) - blocker: workable.
- sign C as b and d - blocker: workable; b in Fabricio, breui, dubita, beneficii; d in da medice, del papa and, on c. 64r, diauolo, disfare; one sign with two values or two shapes not told apart at 10 px a sign.
- signs S and u without value, and the s-like sign of L14 - blocker: workable; S and u stand at a break, before a word or after one with a point; settle on c. 64r and c. 54r.
- words right by sense with unproved signs - blocker: workable; L02 "sa[pp]iate" (the key gives "saaaiate"), the p of "disfidapto", L06 "io", L07 "p[ro]metteua" (blotted), L09 "p[oi]".
- doubtful clear words - blocker: workable; "et la mannon degli anno" (L07), "ordinarie questo sono" (L13), "al presso" (L17), "et le narra ma quello mezo" (L21), a small hand; they need a better image.
- the cover words "piombo", "irregulare", ".12. et .14." - blocker: workable; "compartitori" is Ferrando on c. 64r, yet L02 names "el re Ferando" in cipher and L17 has ill will against "li compartitori".
- no review by a person; the plan the letter reports not found in any source - blocker: workable.
- the five values on which the two keys differ (joined o-o, p-like sign, square, epsilon, the g of key.tsv) and the curled q that pass C does not separate - blocker: workable; see "The two keys compared".
- c. 49r, 54r, 60r: second transcription and reading (single AI passes in `c49r/`, `c54r/`, `c60r/`) - blocker: workable.
- image resolution: one size only on Teca (about 10 px per letter) - blocker: needs-physical-access; a reproduction from the BNCF was not ordered.

## Escalation

- [x] siblings: c. 49r, c. 60r and c. 64r of 29.91.e transcribed and decoded with the key (20 Dec 2026); c. 54r
  transcribed and decoded by Brice Dudout (`c54r/`, PR #2926), who also built his key from c. 64r and c. 54r
- [x] clear-pages: the plaintext under the cipher of c. 64r read and used as the test of the key; the clear sister
  letters c. 61r and c. 63r were used for cribs by Brice Dudout (negative)
- [x] known-keys: the key sheets of Ginori Conti 29.114.a, including the c. 14r "Nihil importantes" signs (Dudout,
  negative); the Capponi 1486 key (Zenodo 24426768) looked at, its sign labels do not map to these signs
- [x] print: web searches for an edition or reading of the Martelli-Bonsi letters of 1496, 20 Dec 2026: none found;
  Marco Vito's HistoCrypt 2025 paper on a Florentine cipher could not be opened (dspace.ut.ee unreachable)
- [x] key-rebuild: hill climbing with word segmentation from random starts, then corrections by sense on 9x strips
- [x] retry: second pass on the image, 21 Dec 2026: the double-s sign found, L02, L16 and L17 read; L05 and L14 words and the C / S / u signs still open

## Credits

Brice Dudout directed the first attempt (issue #2794) and the work of PR #2926: transcriptions (pass B, pass C, the
sibling leaves), the key from c. 64r and c. 54r, the pre-registered held-out measurement and the decoding of cc. 49r, 54r, 60r and 62r, by Claude Opus 5.5 agents (Anthropic) run by him, with one Claude Fable 5.2 API run (an independent
transcription of c. 62r). Daniel Bourdeau supplied the leads (11297 from the Internet Culturale sweep, 18 Dec 2026;
11350-11353 from the Ginori Conti paging sweep, 19 Dec 2026); his session with Claude (Fable 5.2, Sonnet 5.5,
Opus 5.5), 20-21 Dec 2026, recovered the ciphertext-only key, made the reading and translation of c. 62r and the
write-up. The decipherer of c. 64r and the glossator of c. 54r, of the time, are not identified.
