# martelli1496: 'Amicus noster' (Carlo Martelli, Rome) to Domenico Bonsi, 15 October 1496 (catalogue 11297)

Status: read in part, open avenues (21 Dec 2026). Key recovered from the ciphertext of c. 62r alone (20 Dec 2026) and
confirmed on the sibling leaves of the same file: the contemporary plaintext under the cipher of c. 64r, the short
runs of c. 49r and c. 60r, and the independent transcription of c. 62r from Brice Dudout's issue. 179 of 181 cipher
words of c. 62r read (`python docs/_replay.py martelli1496`: 166 as the key gives them, 13 with marked emendations,
2 unread, one of them holding a sign without a value; the replay counts 180 without that word; the count is line by
line, so three words split across a line end count twice: 176 of 178 with those joined). Under the read bar
only because signs are still open (one sign read as both b and d, two signs with no value, one unread) and two words
are unread. The reading is the model's, graded B by two separate AI readers; no person has read it.

The first attempt (Brice Dudout, issue #2794, 19 Dec 2026) is kept below unchanged in substance.

## The document

Florence, Biblioteca nazionale centrale, Ginori Conti 29.91.e (cc. 47-64), c. 62r-v (Manus record 612825; Teca book
BNCF0003832102, seq. 123). Dated and signed in clear, "Rome xv octobris 1496 / Amicus noster"; about 20 lines, nearly
all cipher, with clear words between ("alla supp.ne", "al piombo", "duo compartitori", "ordinarie", ".12. et .14.").
The public image is 1003 x 821 px, about 10 px per letter; Teca serves one size only (checked 20 Dec 2026). No page
image is committed in this folder.

Same file, same writer and correspondent (Ginori Conti paging sweep, `research/sweep_2026-12-19_ginori_conti_paging`,
19 Dec 2026): c. 49r (26 Jun 1496, catalogue 11350), c. 54r (8 Aug 1496, lead 11351, five cipher runs partly glossed in
a second hand), c. 60r (Sept-Oct 1496, catalogue 11352) and c. 64r (late Oct 1496, lead 11353, a cipher block with its
plaintext written below in a second hand). c. 49r, c. 60r and c. 64r use the sign set and key of c. 62r (below);
c. 54r was downloaded and not transcribed.

## Files

- `transcription_c62r.txt`: the project's transcription v6 of the cipher lines (sign codes in `signs.md`), numbered
  as pass B (L02-L21). `transcription_c49r_c60r.txt`: the short cipher runs of the two sibling leaves.
- `key.tsv`: the key (39 signs with a value, 2 with none seen, 1 unread).
- `decryption_c62r.txt` (raw key output), `reading_c62r.md` (divided into words, holes and emendations marked),
  `translation_c62r.md` (English).
- `c64r_plaintext_second_hand.txt` and `c64r_key_test.md`: the contemporary plaintext of c. 64r and the test of the
  key against it.
- `validation.tsv`, `replay.py`, `replay.tsv`, `replay.json`: statistical validation and key replay.
- `tools/`: the solver scripts as run (hill climbing with word segmentation; they read scratch paths and are kept as
  a record, not as runnable tools).
- `transcription_B.txt`: pass B, copied unchanged from issue #2794 (one character per sign, clear text in `{}`, codes in
  its header). Transcription by Claude Opus 5.5 agents, corrected by a blind shape sheet (MT1-1912, 39 questions, two
  of three controls right, the third badly placed) answered by Brice Dudout.
- `signs_training.txt`: the cipher signs of lines L02-L11 and L16-L21 of pass B (658 signs).
- `signs_heldout.txt`: lines L12-L15 of pass B (153 signs). **No longer a clean hold-out**: see "The held-out lines".

## How the key was recovered (Daniel Bourdeau's session with Claude, 20-21 Dec 2026)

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

Issue #2794 asked that nobody tune on L12-L15. This session solved from all lines before it knew of the issue, so
those lines are **not** a held-out test of this key and no frozen hold-out (`tools/holdout/`) exists for it. The
evidence from outside c. 62r is instead the c. 64r plaintext (step 9) and the c. 49r / c. 60r runs (step 7), neither
frozen in advance. The corrections of step 8 were made after step 7 and were chosen by sense.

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

## What was tried first (Brice Dudout with Claude agents, 19 Dec 2026; issue #2794)

- Homophonic annealing, about 80 + 36 restarts on two transcription variants: every run falls to the same gibberish
  score. Control: the same solver recovers 94% of letters of a Florentine 1513 plaintext enciphered homophonically at
  the same length.
- Nulls and doubled-letter signs as in Florentine keys; the "Nihil importantes" signs of the key sheet Ginori Conti
  29.114.a c. 14r; the other key sheets of 29.114.a (none matches these signs): negative.
- Cribs from the clear sister letters c. 61r (13 Oct) and c. 63r (22 Oct): Ascanio, San Piero in Vincula, Pisa, Livorno
  ("allivorno"), Napoli, armata. Homophones leave 100-500 compatible positions per name, so none anchors.
- Follow-up (comment of 19 Dec 2026): Claude Fable 5.2 (via API) transcribed L02-L11 and L16-L21 again from 48 strips of
  the Teca image, without seeing pass B; it agrees with pass B at 0.942 (620 of 658 signs). That second transcription
  was not posted and is not in this folder. Its annealing was unstable (2 of 33 signs stable over 4 restarts).
- Statistics (contributor's, not rerun here): kappa at distance 2 is 0.019 against 0.049 +/- 0.008 for shuffled
  controls; 30 repeated 4-grams against 1.3 +/- 1.2 in controls. Pairs in excess: dU 11, iM 8, LD 7. In the key these
  are ch (d O), st (i M) and eu / ue (L V): ordinary Italian digraphs, not double signs.

Recounted by the round-18 review from the pass B block: 658 training signs, 153 held-out, 36 sign types, IC 0.0485;
`F+cJeoo3` three times (L05, L09, L16; = "fabricio"), `8eaHJw` twice (L21; = "liuorn").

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

## Remaining gaps

- L05 one word ("dieodonli" in the key's output; most likely "diedonoli", they gave him) - blocker: workable; the letters as transcribed do not give it; re-read the nine signs on a better image.
- L14 one word before "breue" (2 signs, the second, an s-like shape, unread) - blocker: workable.
- sign C as b and d - blocker: workable; b in Fabricio, breui, dubita, beneficii; d in da medice, del papa and, on c. 64r, diauolo, disfare; one sign with two values or two shapes not told apart at 10 px a sign.
- signs S and u without value, and the s-like sign of L14 - blocker: workable; S and u stand at a break, before a word or after one with a point; settle on c. 64r and c. 54r.
- words right by sense with unproved signs - blocker: workable; L02 "sa[pp]iate" (the key gives "saaaiate"), the p of "disfidapto", L06 "io", L07 "p[ro]metteua" (blotted), L09 "p[oi]".
- doubtful clear words - blocker: workable; "et la mannon degli anno" (L07), "ordinarie questo sono" (L13), "al presso" (L17), "et le narra ma quello mezo" (L21), a small hand; they need a better image.
- the cover words "piombo", "irregulare", ".12. et .14." - blocker: workable; "compartitori" is Ferrando on c. 64r, yet L02 names "el re Ferando" in cipher and L17 has ill will against "li compartitori".
- c. 54r (lead 11351), not transcribed; c. 49r and c. 60r read only in short runs - blocker: workable.
- no review by a person; the plan the letter reports not found in any source - blocker: workable.

## Escalation

- [x] siblings: c. 49r, c. 60r and c. 64r of 29.91.e transcribed and decoded with the key (20 Dec 2026); c. 54r
  downloaded, not transcribed
- [x] clear-pages: the plaintext under the cipher of c. 64r read and used as the test of the key; the clear sister
  letters c. 61r and c. 63r were used for cribs by Brice Dudout (negative)
- [x] known-keys: the key sheets of Ginori Conti 29.114.a, including the c. 14r "Nihil importantes" signs (Dudout,
  negative); the Capponi 1486 key (Zenodo 24426768) looked at, its sign labels do not map to these signs
- [x] print: web searches for an edition or reading of the Martelli-Bonsi letters of 1496, 20 Dec 2026: none found;
  Marco Vito's HistoCrypt 2025 paper on a Florentine cipher could not be opened (dspace.ut.ee unreachable)
- [x] key-rebuild: hill climbing with word segmentation from random starts, then corrections by sense on 9x strips
- [x] retry: second pass on the image, 21 Dec 2026: the double-s sign found, L02, L16 and L17 read; L05 and L14 words and the C / S / u signs still open

## Credits

Brice Dudout (direction, review sheet), with Claude Opus 5.5 agents (transcription and attacks) and Claude Fable 5.2
(second transcription and statistics), issue #2794: the first attempt, pass B and the hold-out protocol. The lead
(catalogue 11297) and the sibling leads come from Daniel Bourdeau's sweeps of Internet Culturale (18 Dec 2026) and
Ginori Conti (19 Dec 2026). Key recovery and reading: Daniel Bourdeau's session with Claude, 20-21 Dec 2026.
