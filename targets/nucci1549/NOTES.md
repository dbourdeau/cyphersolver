# nucci1549: Medoro Nucci, Cosimo I's agent in Venice, figure cipher of 1549-1553 (lead 2325)

Status: read in part. Key recovered from adjacent plaintext: the figure table was rebuilt from the decipherments of
the time filed beside two cipher letters, and it passed two held-out tests, each frozen and stamped by FreeTSA
before it was run. The one bare page examined, 413 c. 625v, is decoded in part and not yet read as sentences.

AI agents did all of this work on Saturday 28 Nov 2026. No person has checked any of it: not the transcriptions,
the readings of the decipherments, the tables, the counts or the reading of 625v.
- 13:28-16:30 Eastern time (18:28-21:30 UTC): a lead agent (Claude Opus 5.5) and three helper agents (Claude
  Opus; the exact version was not recorded). The helpers transcribed and settled the figures without ever seeing
  a decipherment. The lead agent read the decipherments, built the tables, wrote the protocols, ran the two tests
  and read 625v.
- 14:42-15:07 EST: an independent AI reviewer of ours (Claude Opus 5.5, which did none of the work) read 1151r
  lines 1-16, 1153r lines 1-12 of 18 and 131r lines 1-13 of 27 from the images, and checked 20 randomly drawn
  figures of 413 c. 625v.
- Evening (its files are dated 18:06-18:17 EST by local file times): a further AI agent (Claude Opus 5.5)
  packaged the folder. It made the word counts, the slot count of 625v, `translation.md`, `validation.tsv`, the
  `ciphertext/` and `decryption/` files and the reviewed copies of the decipherments, and ran `docs/_validate.py`.
  It changed no frozen file.

## Registered results

1. **Round 2, held-out test passed.** The table was built from 394 A c. 1150r against its decipherment c. 1151r
   and c. 1152r against c. 1153r. The manifest `nucci/MANIFEST_nucci_freeze.txt` (25 files; the work notes of the day said 26 in error; SHA-256
   4cab68a03f779c3560a6e6b94a77e15d29b806a7fbd1c9f8122e7526c78bd082) was stamped by FreeTSA at **19:34:01 UTC**
   (the stamp is over the manifest's SHA-512). The test was run once on 395 c. 130r figure lines 1-10, against
   the lead agent's reading of the first 11 lines of the decipherment c. 131r: **S = 0.865**, against a best of
   **0.308** for 1,000 shuffled tables (mean 0.254). Pass rule, fixed in advance: S at least 0.70 and above every
   control. Output: `nucci/step_test_395_130r.txt`.
2. **Round 3, held-out test passed.** The table was extended with 395 c. 130r (all 30 lines) against c. 131r up
   to "ci uole". The manifest `nucci_round3/MANIFEST_round3.txt` (42 files, SHA-256
   5f1425817ced8298c8161daa2a1d967b732cd07de876306e2da497857fc468a9) was stamped by FreeTSA at **21:24:44 UTC**.
   The test was run once on 395 c. 130v (11 figure lines), against the rest of c. 131r: **S = 0.773**, against a
   best of **0.314** for 1,000 shuffled tables (mean 0.261). Same pass rule. Reported only, not part of the rule:
   the round-2 table scores 0.747 on the same page. Output: `nucci_round3/step_test_395_130v.txt`.
   - The reference, 131r from line 19 to the end, rests on one reader: the lead agent read it alone. The
     reviewer read only lines 1-13 of 131r.
   - A departure, recorded in the protocol (`nucci_round3/PROTOCOL_round3.md`, line 19): before the freeze, while
     checking the split of 131r, the lead agent saw that 130v begins with figures that read "torna" under the
     round-2 table. It decoded nothing else of 130v. Those five letters match the start of the reference ("re
     tornare"), so before the freeze the agent knew that the opening of the test page agreed with it.

S is a letter measure: the share of decoded letters that fall in order on the reference reading (edit-distance
alignment, free end gaps on the reference side, `?` never matches). It is not a word count.

That the protocols were written before the runs rests on the FreeTSA stamps of the manifests, which hash the
protocols, tables, scripts and transcriptions. That each test ran once and after the stamp rests on local file
times only: the round-2 output file is dated 14:34:35 EST (stamp 14:34:01 EST), the round-3 output 16:25:10 EST
(stamp 16:24:44 EST). Both outputs were first opened by the lead agent at those times.

## The documents

Archivio di Stato di Firenze (ASF), Mediceo del Principato (MdP), Carteggio universale di Cosimo I. Letters of
Medoro Nucci d'Arezzo, Cosimo I's agent in Venice. The images are public on the ASF's digital archive and need no
sign-in. Every leaf named here, with its viewer link:

| Leaf | What it is | Used | Image |
|---|---|---|---|
| 394 A c. 1150r | cipher, to Cristiano Pagni, 23 Oct 1549, 22 figure lines | build (rounds 2 and 3) | https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=528480&ua=982 |
| 394 A c. 1150v | | not used | https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=528481&ua=982 |
| 394 A c. 1151r | decipherment of the time of c. 1150r | build | https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=528482&ua=982 |
| 394 A c. 1151v | | not used | https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=528483&ua=982 |
| 394 A c. 1152r | cipher, to Pagni, 23 Oct 1549, 27 figure lines | build (rounds 2 and 3) | https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=528484&ua=982 |
| 394 A c. 1152v | | not used | https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=528485&ua=982 |
| 394 A c. 1153r | decipherment of the time of c. 1152r | build | https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=528486&ua=982 |
| 394 A c. 1153v | | not used | https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=528487&ua=982 |
| 395 c. 130r | cipher, to Cosimo I, 8 Dec 1549, 30 figure lines | lines 1-10 held out (round 2); all build (round 3) | https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=528977&ua=983 |
| 395 c. 130v | cipher, 11 figure lines, then clear text | held out (round 3) | https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=528978&ua=983 |
| 395 c. 131r | decipherment of the time of c. 130r-v, 27 lines | reference of both tests; build in round 3 up to "ci uole" | https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=528979&ua=983 |
| 395 c. 131v | blank (show-through) | checked | https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=528980&ua=983 |
| 413 c. 624r-v | first part of the letter of 9 Feb 1552/3 | **not fetched** (server timed out) | https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=560558&ua=1005 and ?id=560559&ua=1005 |
| 413 c. 625r | no figures of its own (show-through of 625v) | checked | https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=560560&ua=1005 |
| 413 c. 625v | cipher, 9 Feb 1552 (Florentine style, = 1553), 8 figure lines, then clear; **bare** | decoded after both tests | https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=560561&ua=1005 |
| 413 cc. 626r-627v | "Lettera in cifra": a **different** figure cipher | transcribed in round 3, not part of this target | ?id=560562 to 560565&ua=1005 (same address pattern) |
| 413 c. 628r-v | clear "Summario" of a letter of Giulio Alvarotti, Ferrara's ambassador in France | looked at only | https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=560566&ua=1005 and ?id=560567&ua=1005 |
| 401 cc. 177-178 | cipher of 13 Jan 1551 and its decipherment ("Deciferato") | **not used** | https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=537484&ua=989 to ?id=537487&ua=989 |
| 427 cc. 37-38 | c. 38 figures, c. 37 its decipherment (attribution to Nucci is the lead's, not the inventory's) | **not used** | https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=579078&ua=427 to ?id=579081&ua=427 |

Unit pages: https://archiviodistatofirenze.cultura.gov.it/archividigitali/unita-archivistica/?id=982 (394 A), ?id=983
(395), ?id=989 (401), ?id=1005 (413). Each viewer page names a IIIF image under
`mdp_carteggio_universale/<filza>/`; the 2000 px images were fetched by curl on 28 Nov 2026 (13:28-13:35 EST),
5-6 s apart. They are not in this folder. Image source: Archivio di Stato di Firenze, public digital archive.

## The system

As found on the build pages (`nucci/PROTOCOL_nucci.md`, `nucci_round3/scripts/r3_table.py`):
- **Vowels are single figures:** 4 a, 9 e, 6 i, 7 o, 2 u (round 3 adds 19 e, 14 a, 16/36/86 i, 17/87 o, 84 a,
  89 e, 32 u as rarer forms).
- **Consonants are two-figure symbols that begin with 1, 3 or 8:** 10 b, 18 c, 13 d, 15 f, 81 g, 85 l, 88 m,
  80 n, 30 p, 33/37 q, 35 r, 38 s, 31/83/12 t. Lone 0 is p in the table (from the votes). The cutting rule "a
  figure 1, 3 or 8 opens a pair" was chosen because it was the only cut that aligned cleanly with the two build
  decipherments; it was never compared against a test page.
- **A dot above a figure makes a word sign:** 4^ che, 6^ the title (V.S., S. Ex., V. Ecc.a), and the pair "4^ 5"
  per (round 3: 14 of 16 cases in the build alignment). A lone 5 is per. Eighteen other dotted signs have no value: 5^ 7^ 2^ 9^ 14^ 18^
  34^ 80^ 81^ 82^, and 0^ 11^ 17^ 30^ 31^ 33^ 35^ 84^, once or twice each on the paired pages (most are in
  `nucci_round3/r3_dotsigns.txt`; counted in `ciphertext/` on 1 Dec 2026 after the claims review: 37 occurrences on the
  five pages, plus one unsettled 8?^); 5^ stands for q-words on 130r ("quando" once, "quella" twice) but was not put
  in the table. Round 2 had 7^ = o on weak evidence; round 3 dropped it.
- **h is not written**, and doubled consonants are mostly written once. The long stroke after many 4s is a pen
  habit, not a sign.
- There is no word division. The text is Italian.

The table files are `nucci/table_frozen.json` (round 2) and `nucci_round3/table_r3_frozen.json` (round 3, the one
used for every decode below; `key_file` in the profile).

## Freeze and tests: files

- Round 2, `nucci/`: `PROTOCOL_nucci.md`, `table_frozen.json`, `build_alignment.txt`, the three slip readings,
  `scripts/nucci_lib.py`, `nucci_em.py`, `nucci_build.py`, `nucci_test.py`, `nucci_decode.py`, the two briefs and
  all A, B and settled (S) transcriptions are listed in `MANIFEST_nucci_freeze.txt`; `freeze_nucci.tsq` and
  `.tsr` are the FreeTSA query and reply. `nucci_em2.py` (an exploratory alignment tried while building) is not in
  the manifest. `step_test_395_130r.txt`, `decode_413_625v_frozen.txt` and `reading_413_625v.txt` are outputs
  made after the test.
- Round 3, `nucci_round3/`: `PROTOCOL_round3.md`, both tables, the build alignment, `r3_dotsigns.txt`, the full
  131r reading, `peek_626r_L01.txt`, the briefs, the scripts and all transcriptions are listed in
  `MANIFEST_round3.txt`, which also hashes four round-2 files by `../nucci/` paths. `freeze_round3.tsq` and `.tsr`
  are the stamp. `step_test_395_130v.txt`, `decode_395_130v_round3_after_test.txt`, `decode_413_625v_round3.txt`
  and `reading_413_625v_round3.txt` are outputs made after the test.
- Round 4, `nucci_round4/` (added 2 Dec 2026): the files of the held-out test of 29 Nov 2026 on 401 c. 177 (section
  "Tests on 401 cc. 177-178 and 427 c. 38", part 2). `MANIFEST_round4.txt` hashes them and three earlier files by
  `../` paths; `freeze_round4.tsq` and `.tsr` are the stamp; the folder's `README.md` says who did what, what the
  order of work rests on, and how to check and rerun it.
  Checked at integration (PR #1194, 3 Dec 2026, an AI agent working for Daniel Bourdeau, with its own commands; the
  contributor's scripts were not run): all 22 manifest entries match their files by sha256 (the three earlier-round
  files included); the manifest hashes to `85ba043a...88a7a717`; `openssl ts -reply -text` on `freeze_round4.tsr`
  gives status Granted, that imprint and the time 29 Nov 2026 16:22:04 GMT (the signature chain against FreeTSA's
  certificates was not verified). The run was not repeated; the figures in `RESULT_round4_run1.txt` are the ones in
  the section below. Integrated by decision of Daniel Bourdeau, 3 Dec 2026.
- The manifest headers give paths relative to the original work folder (`output/florence_ciphers_2026-11-28/...`,
  on Andrew Beling's machine); the entries themselves are relative and check from the two folders here. The briefs
  quote local image paths on that machine. Neither was edited, because the manifests hash them.
- `.gitattributes` (`* -text`) keeps the hashed files byte-exact on any checkout.

Check and rerun, from the repository root:

```
cd targets/nucci1549/nucci && shasum -a 256 -c <(grep -v '^#' MANIFEST_nucci_freeze.txt); cd -
cd targets/nucci1549/nucci_round3 && shasum -a 256 -c <(grep -v '^#' MANIFEST_round3.txt); cd -
openssl ts -verify -in targets/nucci1549/nucci/freeze_nucci.tsr -data targets/nucci1549/nucci/MANIFEST_nucci_freeze.txt -CAfile cacert.pem -untrusted tsa.crt
openssl ts -verify -in targets/nucci1549/nucci_round3/freeze_round3.tsr -data targets/nucci1549/nucci_round3/MANIFEST_round3.txt -CAfile cacert.pem -untrusted tsa.crt
python3 targets/nucci1549/nucci/scripts/nucci_test.py            # = nucci/step_test_395_130r.txt
python3 targets/nucci1549/nucci_round3/scripts/r3_test.py        # = nucci_round3/step_test_395_130v.txt
python3 targets/nucci1549/nucci/scripts/nucci_decode.py S_413_625v x                # = nucci/decode_413_625v_frozen.txt
python3 targets/nucci1549/nucci_round3/scripts/r3_decode.py S_413_625v --lines      # = nucci_round3/decode_413_625v_round3.txt
python3 targets/nucci1549/nucci_round3/scripts/r3_decode.py S_395_130v              # = nucci_round3/decode_395_130v_round3_after_test.txt
python3 targets/nucci1549/nucci_round3/scripts/r3_peek.py 413_626r L01              # = nucci_round3/peek_626r_L01.txt
python3 targets/nucci1549/nucci_round3/scripts/r3_split.py                          # prints the 130r/131r split (unit 1017, 131r line 19)
(cd targets/nucci1549/nucci_round3 && for p in 395_130r_rest 395_130v 413_626r 413_626v 413_627r 413_627v; do python3 scripts/diff_ab.py $p > /dev/null; done)   # prints 84, 71, 123, 45, 145, 51 disagreements
python3 targets/nucci1549/scripts/make_texts.py                  # decryption/, ciphertext/, validation.tsv
python3 targets/nucci1549/scripts/word_counts.py                 # word_counts.tsv, word_counts.txt
```

`cacert.pem` and `tsa.crt` are FreeTSA's certificates (https://freetsa.org/files/). The build scripts
`nucci/scripts/nucci_build.py`, `nucci_round3/scripts/r3_build.py` and `r3_table.py` rewrite the frozen tables and
alignments in place; run them on a copy. On 28 Nov 2026 the packaging agent ran every script above on a copy of
this folder: every output, including the rebuilt tables and alignments, was byte-identical to the stored file, and
both FreeTSA replies verified with `openssl ts -verify` against both the query and the manifest. The frozen build
scripts write in text mode, so on Windows a rebuilt table would differ in line endings only.

## Decipherments of the time

Filed beside the cipher pages, in a secretary's hand, with no salutation: 394 A c. 1151r (of c. 1150r), c. 1153r
(of c. 1152r) and 395 c. 131r (of c. 130r-v). The lead agent read them from the images
(`nucci/slip_394A_1151r_reading.txt`, `nucci/slip_394A_1153r_reading.txt`, `nucci_round3/slip_395_131r_reading_full.txt`;
the round-2 test used the first 11 lines in `nucci/slip_395_131r_reading_top.txt`).

The independent AI reviewer (Claude Opus 5.5, an AI agent of ours that did none of the work, 28 Nov 2026
14:42-15:07 EST) read 1151r lines 1-16, 1153r lines 1-12 and 131r lines 1-13 from the images before opening our
readings. It found them sound in substance and suggested corrections. These are applied **only** in new, unfrozen
copies in `decipherments_reviewed/`, after both tests; the frozen files are unchanged:
- 1153r line 1: "ui sono l[ette]re delli", not "uisono che delli";
- 1153r line 5: "morti V m[ilia]", five thousand, not "u[ndici] m[ilia](?)";
- 1153r line 8: "pensateui", not "pensatelo";
- 1151r line 4: "non poso [= posso] di manco", not "non poco";
- 131r line 9: perhaps "all'Imb[asciado]re", not "all'Ill[ustrissi]mo re" (the reviewer rated it medium-low; it
  stays marked (?)).

The round-3 decode agrees with three of these, which the packaging agent noticed after the tests: 1150r line 5
decodes "ionoposodimanco" (posso), 1152r line 9 "...ticinquemila" (cinque mila) and line 13 "satuicome"
(pensateui come). For "lettere" on 1153r line 1 and the title on 131r line 9 the decode has unknown symbols
there and settles nothing. The reviewer's other low-confidence alternatives on 1151r ("a me[z]o", "d'accrescer la",
"me ne rimetto") are not applied.

**Readings that rest on one model reader:** 1153r lines 13-18 and 131r lines 14-27 were read by the lead agent
alone (so the whole round-3 test reference, 131r from line 19, has one reader) (the reviewer read all 16 lines of 1151r); so were the hand settling of the word
signs (`nucci_round3/r3_dotsigns.txt`), the split of 131r between the two cipher pages, and the reading of 625v.
Doubtful words on 131r: line 15 "motichinone", line 17 "uolti", line 23 "pero", line 26 "hora". On 131r line 23
the decode gives "perche" where the lead agent read "pero(?)".

Seen on 1 Dec 2026 by the write-up agent (Claude Opus 5.5) on the 2000 px image of 131r, after all the work above and not
checked by a person: line 1 looks like "Io ho uisto ... et trouo che fu mandato", not "Solo uisto ... et come che". The decode of
130r L01-L02 gives "io o uisto" and "et truouo che", so the slip and the cipher may agree there. The frozen and reviewed readings
are not changed; the reveal on the page marks those figures uncertain and says why.

## Word counts on the paired pages (made after the tests, not frozen)

`scripts/word_counts.py` aligns the round-3 decode of each paired page to its reviewed decipherment and marks
each word of the decipherment read (the key gives every letter, nothing wrong, missing or extra) or a hole
(anything else; a word with one supplied or unknown letter is a hole). A word is also a hole if any of its
letters rests on a figure the settling helper left open ([a/b] in the `S_` files): either the figure itself, or
later figures that the other alternative would cut differently, since a 1, 3 or 8 opens a pair. Spelling is normalised as the writer
spells (no h, doubled letters once). The unit is the word of the decipherment; numerals written as figures are
not counted. Output `word_counts.tsv`, `word_counts.txt`:

| Page | Role for the round-3 table | Words | Read | Holes | Share |
|---|---|---|---|---|---|
| 394 A c. 1150r | build | 233 | 154 | 79 | 0.661 |
| 394 A c. 1152r | build | 232 | 142 | 90 | 0.612 |
| 395 c. 130r | build (lines 1-10 held out in round 2) | 233 | 129 | 104 | 0.554 |
| 395 c. 130v | held out | 89 | 34 | 55 | 0.382 |

The open-figure rule took one word from the table: "come", 1150r word 230 (aside: before it, 1150r had 155
read, 0.665, and the four pages 460, 0.584). It marked 12 more words that were holes already.
`word_counts.tsv` marks all 13 in its `open_figure` column.

These counts are strict and lower than S suggests, because one wrong or unknown letter spoils a word. On the
build pages they are fitted, not tested. The sense of these four pages is in the decipherments of the time, not
in our decode.

`fraction_read` in the profile is **0.583**: 459 of 787 words of the four paired pages, from `word_counts.tsv`.
Three of the four pages are build pages, so most of that figure is fitted. 413 c. 625v is left out of it, because
its count (39 of 96 slots, below) is an estimate.

## 413 c. 625v, the bare page

No decipherment is filed with it. Decoded with the round-3 table after both tests (`decryption/413_625v.txt`,
symbol by symbol in `nucci_round3/decode_413_625v_round3.txt`) and read by the lead agent
(`nucci_round3/reading_413_625v_round3.txt`), with every departure from the key marked [ ]:

```
L01 di poi molte di[s]pute che anno fato {?} u {?} {?} {?} per uole[r]
L02 mandar uno loro segretario di costa a {?} t-
L03 e [c]osi(?) d {?} u a p {?} an fato niente perche diceuano che {?} p ?
L04 ndandc(?) per o che ? co e to d tuer ??? a a o ri {?} era
L05 necesita mandar a e un{?=o?} de nod(?) per oino(?) {?} {?} e
L06 [c]osi e rimasto la {?}osa i e(?) pendente per fino a
L07 {?} udie(?) pe per per {?} {?} io trouo ne an poca uoglia d[i]
L08 andarne ni[ss]uno
```

{?} is a dot-above sign with no value; ? an unsettled figure or unknown symbol.
- **Strict count** (round 3, with the open-figure rule of the word counts above): 21 words of three or more
  letters straight from the key, plus the word signs; 8 holes with a supplied or changed letter (di[s]pute,
  uole[r], [c]osi twice, [c]osa, un{?}, d[i], ni[ss]uno); 1 hole resting on an open figure ("necesita", on
  [3/7]);
  3 unread stretches (L03 end to L04; L05 "de nod per oino"; L07 "udie pe per per"); 16 places with unknown
  dot-above signs (5^ x4, 7^ x3, 80^ x2, 14^, 81^, 9^, 2^, 82^, 18^, 34^; 18^ is read as c in [c]osa; the count
  said 15 until the claims review of 1 Dec 2026). Aside: the lead agent's count in
  the frozen `nucci_round3/reading_413_625v_round3.txt` is 22 words, with "necesita" counted as read.
- **Slot count** (packaging agent, `reading_413_625v_words.tsv`, every word as the reading divides it, every
  fragment inside an unread stretch one slot, so an estimate): 96 slots, 39 read, 57 holes (0.406). Under the
  open-figure rule "necesita" (L05, on [3/7]) and "an" (L03, on [8/9]: with 9 the cut shifts and the a is lost)
  are holes. `scripts/word_counts.py` writes the 625v decode to `word_counts.txt` with the letters resting on
  open figures in capitals. Aside: before the rule, 41 read, 55 holes (0.427).
- **Departures from the key, all marked:** di[s]pute (key: d i o t p u t e), uole[r] (key t), [c]osi twice (the
  key gives "osi" after e), [c]osa (unknown sign 18^ read as c), d[i] (lone 8 has no value), ni[ss]uno (key r).
- **Sense, with every doubt:** after many disputes about wanting to send one of their secretaries "di costa"
  (from here, perhaps to Florence), they have done nothing, because they said it was necessary to send ...; the
  matter has stayed pending; "io trouo ne an poca uoglia d[i] andarne ni[ss]uno", I find little wish in anyone
  to go. Who "they" are is not in the decoded lines; most likely the Venetian government. Not settled.

This is a model reading with no witness: it rests on the key and on one model reader, and most of its sentences
have holes. It is shown as "decoded, not read".

## Statistical validation

`validation.tsv` (made by `scripts/make_texts.py`: every symbol of the five pages with its round-3 value) was run
once through `docs/_validate.py` on 28 Nov 2026 by the packaging agent, without `--write`, with the
it-cinquecento model (corpus copied from an earlier local fetch; Project Gutenberg answered 503 that evening).
Result: 3,148 read tokens, 35 types; reading -2.298 per letter, random keys at most -3.097 (z 3.5), shuffled refit
at most -2.697 (z 41.8), but the annealer from a random key on the real text reached -2.293, a shade better than
the reading: **underdetermined**.

Underdetermined means that an annealed key scored about as well as the reading: the Italian language model cannot
tell this table from one an annealer fits from a random start, so the statistics give no support of their own. The
two held-out tests are not affected. The 625v decode, which has no witness, rests only on the table that passed
them. Most of the tokens are on build pages.

In `profile.json` the run is entered only as a failed verification step in `solution`; there is no
`outcome.validation`, and "statistical test" is not claimed in `outcome.verification`. `--write` was not run: with
Python 3.9 on our machine it fails inside `write_text` (its `newline` argument needs Python 3.10).

On 1 January 2027 the maintainers ran it again with `--write`: the same figures (reading -2.298, annealer -2.293) and the same
verdict, **underdetermined**, now recorded in `outcome.validation`. "statistical test" is still not claimed.

## Tests on 401 cc. 177-178 and 427 c. 38 (29 Nov 2026)

Two comments on #1070, both of 29 Nov 2026 (https://github.com/dbourdeau/cyphersolver/issues/1070). [reports of the
contributors, not checked here: Dudout's files (protocols, manifests and stamps, transcriptions, readings, score
outputs) are not in the repository; Andrew Beling's were added in `nucci_round4/` on 2 Dec 2026; the frozen table files of this target are unchanged; 4^ 0 = non was added on 1 Dec
2026 as an addendum, see the next section.] AI agents (Claude Opus 5.5) did all of
it; no person checked any of it.

**1. Brice Dudout's agent, before the merge (08:43 UTC).** The frozen round-3 table
(`nucci_round3/table_r3_frozen.json`, SHA-256 `9ea1976a…`) applied unchanged, with this target's cutting rule and
"4^ 5 = per", to the two untried siblings. One reader for figures and decipherments, no A/B transcription. Order: ASF
images by IIIF; 401 c. 177r lines 1-16 transcribed blind (178r not opened), 427 c. 38r lines 1-2 as a probe;
manifest stamped by FreeTSA 08:19:14 UTC; decode run once, hashed, not opened; decipherments read (401 c. 178r lines
1-16, 427 c. 37r lines 1-2), second stamp 08:20:47 UTC; score run once (`nucci_test.S`, 200 shuffles of the table's
values, seed 20261129). Rules fixed in advance: his (S ≥ 0.85 and best control + 0.30) and this target's (S ≥ 0.70,
above every control).

| piece | symbols | S | best control (mean) | his rule | target's rule |
|---|---|---|---|---|---|
| 401 c. 177r, lines 1-16 (13 Jan 1551) | 532 | 0.821 | 0.301 (0.252) | fail | pass |
| 427 c. 38r, lines 1-2 (2 Jun 1554), probe | 80 | 0.235 | 0.318 (0.235) | fail | fail |

On 401 the decode reads as Italian ("come el dito ? o daua da credere al conte otobuono ..."); part of the shortfall is
his reading of 178r ("dalla francia" where the slip probably has "dalla pratica"), kept in the registered score. Strict
count after the score over the 140 words the decode covers: 87 read, 24 one letter off (mostly doubled consonants), 29
holes. On 427 S equals the control mean: the 1549-51 table does not apply there as it is (another hand, dotted figures;
weak transcription). Seen after the score, untested: 4^ 0 = non (twice), 2^ = the title Imb.re, 16^ = franzesi, 82^ = i
(twice), 6^ 5 = S. M.ta C.; a lone 5 = per gives nonsense in L04 (another value, or 8/5 misread); "otobuono" decodes "oto
? puono" from his "7 1 1 0 2" for "7 1 0 2" (a transcription doubt). Lines 17 to the end of 177r and 177v left untouched.

**2. Andrew Beling, after the merge (19:40 UTC).** The untouched lines used as a held-out test of those five values:
401 c. 177r line 17 to the end and all of 177v (767 symbols). The five values added to the round-3 table as given,
nothing else changed. Two agents transcribed 177r-v blind and independently; a third read 178r-v and never saw 177;
the A/B differences were settled from the 177 images before 178 was opened. Protocol, transcriptions, reading, table
and scripts in one manifest, FreeTSA 16:22:04 UTC (SHA-256 `85ba043a…a717`), one run. The held-out reference was split
by script (round-3 decode of lines 1-16 aligned to the whole reading; the reference starts 60 letters before that
alignment ends). Rules fixed in advance: S ≥ 0.70 and above all 1,000 shuffled controls; a value is supported with at
least 2 hits that are more than half its occurrences.

| table | S | best control (mean) | target's rule | Dudout's 0.85 rule |
|---|---|---|---|---|
| round 3 + the five values | 0.767 | 0.304 (0.262) | pass | fail |
| round 3 unchanged | 0.766 | 0.298 (0.252) | | |

- 4^ 0 = non: 2 occurrences, 2 hits, **supported**.
- 16^ = franzesi: 1 of 1, not settled by the rule; the dot on this 16 (177r line 20) was an A/B difference settled by
  the lead, who knew the proposals (helper B also saw the dot).
- 2^ = Imb.re: 1 occurrence, a miss (it stands opposite "di Ferrara" in "cardinali di Ghisa et di Ferrara").
- 6^ 5 and 82^: no occurrences. The values move S by +0.001 (three of the 767 symbols).
- Outside the rules: on lines 1-16, with their own transcription and reading, round 3 gives 0.873 (Dudout 0.821;
  their reader also has "dalla pratica(?)"). Seen after the run, untested: 11^ 13^ opposite "il duca di Fiorenza"; 6^
  mostly opposite "vostra eccellentia", once "signor" (a general title sign?); 30^ opposite "lettere".
- Limits: the decipherment had one reader (three lines of 178v marked doubtful); that 178 stayed closed until the
  freeze rests on their account and local file times.

So the round-3 table passed a third held-out portion (401 c. 177r line 17 - 177v) at the target's rule, and a fourth
portion (177r lines 1-16) at that rule by Dudout's run; neither reaches 0.85. 401 cc. 177-178 is a pair with a
decipherment of the time, so these are key tests, not new readings; only the files of the second are in the repository (`nucci_round4/`), and the
target's figures and class are unchanged.

## MdP 404 A, c. 893r, read with DECODE R6055 (Yassin En Naimi, issue #5839, 1 January 2027)

Medoro Nucci to Cristiano Pagni, Venice, 14 October 1551: six lines of figures at the head of [c. 893r](https://archiviodistatofirenze.cultura.gov.it/iipsrv/iipsrv.fcgi?IIIF=/data/iip-data/asfi/mdp_carteggio_universale/404%20A/0750_C_0893_R.ptif/full/2000,/0/default.jpg), 181 signs. Read: **40 of 45 cipher words (88.9%)**. Twenty thousand scudi have come for the French and Mirandola, and thirty more will come in three days. Files: `mdp404A_893r/`. Contributed with Claude, [issue #5839](https://github.com/dbourdeau/cyphersolver/issues/5839), CC BY 4.0.

The contributor used DECODE record R6055, a table that P. D. Gabbrielli drew up in 1865. Of the 20 signs that it shares with `nucci_round3/table_r3_frozen.json` 19 agree. The exception is a lone 5: PER in our table, *r* on this leaf, in the word *ttre* only. Our notes on 401 c. 177r already say that PER gives no sense there in line 4, so a second value is likely.

The holes: *infra*, *adoperare* and *satisfare* have signs left out or wrong; *ttre*, because 5 = *r* rests on this word alone; *sentira*, because the leaf has 37, which has no value. The contributor counts 42 of 45. Between "di" and "e Mirandola" a name seems to be missing.

R6055 also gives 1^6 = *Francesi*, the value that Brice Dudout had proposed for 401 c. 177 and that we could not settle, and word values for some of the dotted signs that are open here. They have not been tried on 413 c. 625v yet.

Not checked: the leaf, the DECODE record, the shuffle test, and whether c. 893v or c. 894 has figures: our sweep note says "about nine lines", he gives six.

## Table addendum of 1 Dec 2026: 4^ 0 = non (decision by Daniel Bourdeau, 1 Dec 2026)

- **What was added.** The pair 4^ 0 = non, proposed by Brice Dudout after his run on 401 c. 177r lines 1-16 and
  supported 2 of 2 on Andrew Beling's held-out portion (401 c. 177r line 17 - 177v, rule fixed before; previous
  section). It is in `table_addendum_2026-12-01.json`. The frozen round-3 table (`nucci_round3/table_r3_frozen.json`)
  and every hashed file are unchanged. The other four proposals (16^, 2^, 6^ 5, 82^) were not supported and are not
  added.
- **The table in force for the unfrozen outputs is now `table_r3_frozen.json` plus `table_addendum_2026-12-01.json`.**
  `scripts/make_texts.py` and `scripts/word_counts.py` load the addendum on top of the frozen table (the pair is tried
  before single symbols, as 4^ 5 = per is). The registered tests, `r3_decode.py` and the frozen decodes keep the
  round-3 table alone.
- **Regenerated and recounted.** The pair does not occur in the five pages transcribed here (4^ stands 58 times, never
  followed by 0), so `decryption/`, `ciphertext/`, `validation.tsv`, `word_counts.tsv` and `word_counts.txt` came out
  identical apart from the header line of the decryption files naming the addendum. Word counts before: 459 of 787
  (0.583; 154/233, 142/232, 129/233, 34/89); after: the same. 413 c. 625v: 39 of 96 slots, unchanged. Class unchanged
  (read in part). The pair matters for 401 cc. 177-178, whose round-4 files are in `nucci_round4/`.
- Credit: Brice Dudout (key corrected: proposed the value); Andrew Beling (held-out test that supported it).

## Remaining gaps

- dot-above signs 5^ 7^ 2^ 9^ 14^ 18^ 34^ 80^ 81^ 82^ and 0^ 11^ 17^ 30^ 31^ 33^ 35^ 84^ (18 signs; 37 occurrences on the five pages, 16 of them on 413 c. 625v) - blocker: open-codes; no settled value from the build pages (5^ looks like q-words on 130r, unproven); the 29 Nov 2026 tests on 401 c. 177 (section "Tests on 401 cc. 177-178 and 427 c. 38") support 4^ 0 = non (2 of 2; added to the table as an addendum on 1 Dec 2026, no occurrence on the pages here) and leave 16^, 2^, 6^ 5 and 82^ unsettled; none of these four is in the table
- 413 c. 625v L03 end to L04, L05 "de nod per oino", L07 "udie pe per per" - blocker: open-codes; unread stretches around unknown signs and unsettled figures
- 413 c. 625v unsettled figures [3/8] L02, [0/00][8/9] L03, [?2] L04, [3/7] and [7/3] L05, [4/15] L04 - blocker: illegible; both helpers and the settling helper left them open, the reviewer could not settle [4/15] either
- words of the paired pages the table does not give (328 of 787) - blocker: open-codes; rarer homophones and dotted signs without a value; the sense is in the decipherments of the time
- MdP 404 A c. 893r: five words (infra, ttre, adoperare, satisfare, sentira) - blocker: illegible; signs left out or wrong on the leaf.

## Escalation

- [x] siblings: 394 A cc. 1150-1153, 395 cc. 130-131 and 413 cc. 625-628 opened; 401 cc. 177-178 and 427 cc. 37-38 were not used by the build; both were tried on 29 Nov 2026 after the merge of #1070 (section "Tests on 401 cc. 177-178 and 427 c. 38"); 413 c. 624 could not be fetched
- [x] clear-pages: 394 A c. 1151r, c. 1153r and 395 c. 131r are the decipherments of their cipher pages (already noted in the lead's vetting of 6 Nov 2026); 413 c. 625r carries only show-through; 413 c. 628 is a clear summary of an Alvarotti letter, perhaps of the different cipher on cc. 626-627
- [n/a] known-keys: the ASF chancery keys (Cifrari II serie, Chiavi delle cifre del Carteggio di Cosimo I 1536-1573) are not online; the lead's vetting found no DECODE key of this period for the series; not searched again
- [x] print: the lead's vetting of 6 Nov 2026 found no edition of Nucci's letters and no study of the cipher; web searches on 1 Dec 2026 ("Medoro Nucci" with Venezia, Cosimo, cifra, Mediceo del Principato, Medici Archive Project) found nothing on him or his cipher; the MAP database itself was not searched
- [x] key-rebuild: round 3 extended the table from 395 c. 130r against c. 131r (frozen, tested on 130v, passed); 4^ 5 = per settled by hand from the build alignment
- [x] retry: 413 c. 625v re-decoded with the round-3 table and re-read; round 2's three "che + per" groups now read per

## Untried

Material of the same series that was not compared, so the gaps above are not "no key material":
- 401 cc. 177-178 (13 Jan 1551, cipher and decipherment headed "Deciferato"): images on disk; tested on 29 Nov 2026 (section "Tests on 401 cc. 177-178 and 427 c. 38"), the transcriptions and reading of the second test are in `nucci_round4/`;
- 427 cc. 37-38 (c. 38 figures, c. 37 decipherment): images on disk; lines 1-2 of c. 38 probed on 29 Nov 2026, the table does not fit (another hand, dotted figures);
- 413 c. 624 (first leaf of the letter of 9 Feb 1552/3): not fetched; ten attempts on 28 Nov 2026 14:43-15:44 EST
  all timed out;
- 413 cc. 626-627: a different figure cipher (figure 1 is 23% and 2 is 15% of all figures there, against 12% and
  6% on 395 c. 130; a peek decode of 626r line 1 gave nonsense, `nucci_round3/peek_626r_L01.txt`). Their
  transcriptions are in `nucci_round3/transcripts/` only because the round-3 manifest hashes them. They are not
  part of this target and have no entry in the profile. On 2 January 2027 they became the target
  [alvarotti1547](../alvarotti1547/NOTES.md) (Andrew Beling, PR #6183): two encipherments of one text, a summary of letters of the
  Ferrarese ambassador Alvarotti, in a key of their own. 413 c. 628 has the same text in clear.
- the inventory's other Nucci letter to Pagni, 413 cc. 614-615 (9 Feb 1553), named in the lead's vetting: not opened.
- other bare figure pieces of the same years whose catalogue entries ask for a comparison with the Nucci table,
  none compared: lead 2330 (Mediceo 426 cc. 159-160, 427 c. 48, 427 c. 237, May-June 1554), catalogue 2328
  (Mediceo 407 cc. 86-87, 1552), catalogue 2342 (Mediceo 427 c. 521) and catalogue 2344 (Mediceo 436 c. 900,
  whose vetting likens its dotted figures to 427 c. 38).

## Transcription doubts

The decoding scripts take the first figure of an open pair [a/b] and give ? for an unread figure; so each doubt
below was checked against the decode for what that choice yields.
- [4/15] (413 c. 625v L04, token 36) - read: open (decoded as 4 = a); checked: image, decode, transcription; both helpers, the settling helper and the reviewer could not choose; it lies in the unread stretch of L03-L04, so no word rests on it
- [3/8] (413 c. 625v L02) - read: open (decoded as 3, inside the {?} t- end of the line); checked: image, decode, transcription; a bold figure over another; the word there is a hole
- [3/8] (394 A c. 1152r L25; 395 c. 130v L07) - read: open (decoded as 3); checked: image, decode, transcription; a figure written over another or smeared; build or test page, the decipherment gives the sense
- [0/00], [8/9] (413 c. 625v L03) - read: open (decoded as 0 = p and 8, which has no value); checked: image, decode, transcription; in the fragments "a p {?}", counted as holes; with 9 the following figures are cut differently and the a of "an" is lost, so "an" is a hole too
- [3/7] (413 c. 625v L05, after "809189386") - read: open (decoded as 3, which with the next 1 gives the t of "necesita"); checked: image, decode, transcription; 3 and 7 differ only by the belly; "necesita" rests on taking 3 (with 7 the word breaks), so it is counted as a hole
- [7/3] (413 c. 625v L05, after "13980") - read: open (decoded as 7 = o, inside "de nod(?)"); checked: image, decode, transcription; in an unread stretch, so no word rests on it
- [?2], [?3] (413 c. 625v L03-L04) - read: unread figures (decoded as ?); checked: image, decode, transcription; show-through and a blot; in the unread stretch
- [1/4] and [6/8] (394 A c. 1150r L18), [7/1] (L22) - read: open (first alternative decoded; the settling helper counts only [1/4] as still open); checked: image, decode, transcription; build page; under the open-figure rule "come" (word 230) is a hole
- [9/?] (395 c. 130v L06, last figure) and [3/8] (L07) - read: open; checked: image, decode, transcription; the two places the settling helper left open on the held-out page; the other bracketed marks there ([5/?], [8/?]) are figures cut at the gutter
- [4/?], [8/5], [7/3] (395 c. 130r lines 11-30) - read: open (first alternative decoded); checked: image, decode, transcription; four places left open; build page in round 3
- "Solo", "come" (395 c. 131r L01, the decipherment of the time) - read: frozen and reviewed readings keep "Solo uisto" and "et come che"; checked: image, decode; on the 2000 px image (write-up agent, 1 Dec 2026) the words look like "Io ho" and "trouo", which the decode of 130r L01-L02 gives ("io o uisto", "et truouo che"); unresolved, no person has looked; the word counts use the reviewed reading
- random sample of 20 figures on 413 c. 625v, seed 1552 - read: as settled in 19 of 20; checked: image (independent AI reviewer, 2.4x-5x), decode, transcription; the 20th is the [4/15] above; three agreements medium sure: L01 tokens 12 and 44 (whether a dot is over the 1 or the 4), L03 token 51 (gutter)

The figures were read by two helper agents blind; a third settled the disagreements on the image, leaving open
the places listed above (rules of shape at the top of each `S_` file). Disagreements before settling, by `nucci_round3/scripts/diff_ab.py`: 84
(130r lines 11-30), 71 (130v), 123, 45, 145 and 51 (626r-627v). On the round-2 pages the settling helper reports
42 (1150r), 41 (1152r) and 45 (625v) settled.

## Write-up (1 Dec 2026)

Page `docs/nucci1549.html`, written from this file and `profile.json` by an AI agent (Claude Opus 5.5) on 1 Dec 2026. The
crops `docs/nucci1549_lead.jpg` (395 c. 130r), `nucci1549_131r.jpg` and `nucci1549_625v.jpg` were cut from the ASF IIIF images
(2000 px, fetched 1 Dec 2026). Class kept at read in part: 459 of 787 words (0.583) is far under the 95% read bar, and 625v is
decoded, not read. Portrait: not yet added. The chosen file for Cosimo I (recipient of 395 c. 130 and 413 c. 625v) is
"File:Agnolo Bronzino - Cosimo I de' Medici in armour - Google Art Project.jpg" (public domain on Commons), but Wikimedia
rate-limited this environment (HTTP 429) and `docs/_add_portrait.py` could not fetch it; run it from another machine. No
portrait of Medoro Nucci was found. `docs/_validate.py --write` could not be rerun on 1 Dec 2026: Project Gutenberg answered 503 (Retry-After 6 h)
to this environment, as it did on 28 Nov, so the it-cinquecento corpus could not be built; the 28 Nov result above stands.

## Prior work

The lead (2325, ASF Florence sweep of 6 Nov 2026 by Daniel Bourdeau's agents; vetted partly_read the same day)
already noted that decipherments of the time are filed beside five of the seven pieces and that only 413 c. 625v
stands bare. No modern reading or study was found then. This folder adds the table, the two tests and the partial
decode of 625v. Upstream checks (read-only): at 12:00-12:10 EST (main cb927a74), 14:37 EST (43e3b1bc), 16:27 EST
(ff183e6d) and at packaging (55d942c9, 22:38 UTC): lead 2325 unclaimed; no open pull request or issue names Nucci,
Medoro or 2325; issue 542 does not mention them.

## Files

- `nucci/`, `nucci_round3/`: the two frozen rounds, as described above (records of work as well as the tests).
- `ciphertext/<page>.txt`: the settled figures cut into symbols (for counting).
- `decryption/<page>.txt`: the round-3 decode of the five pages.
- `decipherments_reviewed/`: the decipherments of the time with the reviewer's corrections (unfrozen).
- `translation.md`: rough English of the three decipherments and the sense of 625v.
- `word_counts.tsv`, `word_counts.txt`, `reading_413_625v_words.tsv`: the strict counts.
- `validation.tsv`: input for `docs/_validate.py`.
- `scripts/make_texts.py`, `scripts/word_counts.py`: the packaging scripts (unfrozen).

No images or crops are in the folder.
