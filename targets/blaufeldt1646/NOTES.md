# blaufeldt1646: the writer who signs in cipher, to Ottavio Piccolomini, [February?] 1646 (catalogue 2355)

Contributed by WAINUT (lccompany), 12 Nov 2026. Work done by AI language-model agents; no human palaeographer
checked the text. A separate AI language-model agent that took no part in the solution reviewed it blind on 12 Nov
2026 (see "Independent review" below).

Status: read in part (written up: docs/blaufeldt1646.html). The [December collation](#four-letter-values-and-the-giessen-date-11-december-2026) gives 19 of 24 cipher words from attested values. The November tests below document the earlier reading.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Documents

- **inv. 24854** (SOA Zámrsk, Rodinný archiv Piccolominiů (Náchod), inv. č. 24854, microfilm frame "31/2"): one
  page to "Ecc.mo Sig.re" (Ottavio Piccolomini by the archive and the catalogue entry; the letter names no one).
  About five lines of two-figure cipher groups mixed with plain Italian, the close "Di V.E. Devotissimo Servidore"
  in plain script, the signature in cipher, and a cipher line at the foot. No gloss. This is the target.
- **inv. 24852** (frames 24852.jpg, 24852_1.jpg) and **inv. 24853** (24853.jpg, 24853_1.jpg, 24853_2.jpg): letters
  of the same writer, same cipher signature, dated "alli cinque del febraro 1646" (24852_1) and "a 9 di febraro"
  (24853_2, plain script at the foot); their cipher runs carry a contemporary interlinear decipherment. They give the
  key (24852) and the held-out test (24853). They are glossed, so they are not targets; their glosses are not
  transcribed in full here.

Images: Vlnas 2017 (theses.cz/id/p3p2kb), appendix zip P_lohy_A_a_B.zip, fetched once in Chrome on 12 Nov 2026 for
catalogue 2356; frames extracted to `../../2356/scans/` and rotated copies in `../scans/` (not for git). The frames are
photographs of a microfilm-reader screen, about 9 px per figure height: many figures are at the edge of legibility.

## System

Simple substitution in two-figure groups, one letter each, written in continuous runs inside plain Italian.
Main alphabet (from the glosses of 24852): a30 b31 c32 d33 e15 f16 g17 h18 i25 l27 m28 n29 o20 p21 r23 s24 t19
u/v10 z14; q22 from 24853. A bar over a group doubles the letter (24^ = ss in "assedio", "Gissen"; 44^ = nn in
"hanno"). Homophones in the 40-80 range, attested on 24853: 40 a, 44 n, 46 f, 52 c, 63 l, 64 m, 74 s. Code groups
written apart: 77 gente, 88 S.A. (Sua Altezza). The writer often writes one letter for a double without a bar
("tratando").

## Key and held-out test

`pairs.tsv`: 20 glossed words of 24852 (131 groups); `key_frozen.tsv` was built from them and frozen before the
held-out test and before 24854 was decrypted. Ten more rows (q, the seven homophones, two codes) were added from
24853 after the held-out test and before the mechanical decryption of 24854; `check_pairs.py` leaves them out of the
test. `key_frozen.tsv` holds 29 entries on 36 lines (19 letter groups from 24852; 10 rows from 24853: 1 letter, 7
homophones, 2 code groups); `key.tsv` holds the same 29 entries on 35 lines (no value changed after freezing).

Held-out (`heldout_24853.tsv`, 11 glossed words of 24853, read from separate crops): **72 of 72 groups that have a
value in the 24852 key give the gloss letter (100%), 0 wrong**; 7 groups (homophones 40 44 46 52 63 74) have no
value in that key; 6 of 11 words are letter for letter. Small test; the glosses were visible on the crops when the
signs were copied.

## Transcription of 24854

`SIGN_CONVENTIONS.md` written first. Pass 1 (deskewed frame, whole-line crops at 1.5x) and pass 2 (frame not
deskewed, half-line crops at 2.2x) were done by shape before the key was applied to this frame, and reconciled on
3x-4x crops (`transcription_24854.txt` header lists each settled disagreement). Unsettled groups are '?'.

Caveat on independence: the key values were being worked out from 24852 while 24854 was being copied, so pass 2 and
the reconciliation were not blind to the alphabet. The reading marks every place where the signs as copied differ
from what the sense needs.

## Reading

`decryption_24854.txt` is the mechanical output of `scripts/decrypt.py`; `reading_24854.md` marks every departure;
`scripts/check_marks.py` rebuilds the decryption and passes.

Running text: "Questa notte son [?partito] di Giessen et vengo con buona risolutione. Ho tardato tanto, parte per le
gran acque, parte per le gran difficoltà che ho havuto in resolver il negotio, non havendo mancato usare [?ogni]
[?fatica], quando spero vedere presto V.E. ... Devotissimo Servidore Blaufeldt. A [...] di [?febraro] in Giessen."

Word count of the cipher words (`scripts/reading.py check`): **24 cipher words: 15 verbatim from the signs with
glossed values (62.5%), 6 with a marked repair, 0 from a gloss only, 3 holes.** All six repairs give an unglossed
group (50, 70, 86, 73, 60, 80) the value the sense needs, one of them together with a 23 read where c is needed.
These groups may be more homophones of the 40-80 range, or misreadings of a soft photograph (for example 86 for
31 = b, 80 for 10 = u); the image does not settle which.

Dan's reading checker (`docs/_check_reading.py --file`, origin/main 65cdcd9d5, 13 Nov 2026) on the running text
only: Italian clean share **0.571** (4 of 7 sentences, 68 words, hole rate 0.118); English translation 0.571 (4 of 7,
77 words, hole rate 0.104). Before the plain words "ogni fatica" were marked doubtful after the review, it gave 0.714
(5 of 7) for both. Run on the whole files listed in profile.json (English notes included) it scores lower,
because of the notes, not the text (figures in the pull request text).

Proposed state: **read in part**. Most of the text is plain script; the cipher words build coherent sentences with
the plain text, with three holes and six repaired words.

**The signature.** The nine groups 31 27 30 10 16 15 27 33 19 (identical on 24852_1, 24853_2 and 24854) give
**"Blaufeldt"** with glossed values only (b from "buona", f from "fiand(ra)", the rest from many words). No gloss
spells the name, and on 24853_2 the signature is preceded by a 17 under a cross, not explained. Searches for a
Blaufeld(t) at Giessen, in Hessen-Darmstadt service or near Piccolomini in 1646 found nothing (12 Nov 2026), so the
person is not identified; the name could be a cover name.

Context (from the glossed siblings, as glossed): the loss of Marburg and the siege of a place glossed
"...nietstein" (probably Blankenstein), negotiations with S.A. and S.C., Melander, Saxony and Lüneburg, Cassel.
That is the Hessian war of early 1646, and the writer was at Giessen (Hessen-Darmstadt).

## Statistical validation

`validation.tsv` (built by `scripts/make_validation.py`): the 123 cipher tokens of 24854 in text order with the
value the reading gives each; 14 are left unread (the '?' groups, the guessed stretch of "[?partito]" and the date-line
hole); the six unglossed groups carry their values from sense and the 23 of "difficoltà" is read c, as in the reading.
`docs/_validate.py` (13 Nov 2026, model it-cinquecento, order 4): 109 read tokens, 30 types, 3.63 tokens per type;
reading -2.082 per letter; random keys -4.386 (sd 0.474, z 4.9, n 200); key annealed onto shuffled ciphertext best
-2.361 (mean -2.463, z 5.9, n 6); annealer on the real text -2.264. **Verdict: weak** (the random-key margin is 4.9
sd, under the 5 needed for a pass). The text is short. The key does not rest on this test: it comes from the
contemporary glosses of 24852 and was tested on held-out glossed words of 24853.

## Collision check

Dan's repo (local clone, origin/main 65445e3f8, 12 Nov 2026): no target or research file covers inv. 24852-24854 as
a solve (`frankenthal1646` only records that the frames were extracted). `gh pr list --state open`: no PR on
Piccolomini, 1646 or Zámrsk (open: #491 ercole1544, #490 klingenberg1675, #391 draft). `gh pr list --state all
--search "24854 OR 2355 OR Servidore"`: nothing. Rechecked before finishing (12 Nov 2026): no open PR on Piccolomini, 1646, Zámrsk or 2485x; PR and issue search on 24854, Blaufeldt, 2355, Piccolomini empty; targets/ on GitHub has only claudiamedici1646, frankenthal1646, piccolomini1646, ridolfi1646 for 1646 or Piccolomini.

Rechecked 13 Nov 2026 (origin/main 65cdcd9d5, the same commit as main on GitHub): targets/ has no blaufeldt or 2355 folder; open PRs
#500, #498, #497, #496, #495, #494, #391, none on this letter; PR search (all states) on Blaufeldt, 24854 and 2355
empty; the hits on Piccolomini and Giessen are the merged #302, #303, #310 and #462, which treat other letters.

## Prior art (checked 12 Nov 2026)

- Catalogue entry 2355 checks of 6 Nov 2026: Vlnas 2017 lists 24854 as B20 in appendix B (not deciphered); no
  DECODE, Cryptiana, Lasry or edition hit; HistoCrypt 2018 shows only inv. 25039.
- Web searches 12 Nov 2026: "Blaufeldt 1646 Piccolomini Giessen"; "Blaufeld OR Blauvelt 1646 Hessen Marburg Gießen";
  "Blaufeld Hessen-Darmstadt 1646 Landgraf Georg II Piccolomini": no edition, no decipherment, no person found.
- No printed decipherment of 24854 is known; the only crib is the writer's own glossed letters.

## Independent review (12 Nov 2026)

A separate AI language-model agent that took no part in the solution reviewed the folder blind (a model reading, not
a person). It cut its own crops from the frame and copied 68 groups on 7 cipher runs (L1 run 1, L2 start, L3 last
run, L4 runs 1 and 2, L5, the signature) before it opened the transcription: 63 agree, 1 differs and 4 it could not
settle. The one that differs is the last group of L4 run 1 (`30?` in the transcription, 80 to the reviewer), already
marked doubtful. Not settled by the reviewer: L1 50, L2 44 (a crossed pair) and 86, L3 73. It ran
`scripts/check_marks.py` (pass), wrote its own decryptor from `key_frozen.tsv` (same text line by line), reproduced
the held-out result (72 of 72 groups), and read the Italian against the translation. It agreed the state **read in
part** and gave grade **B**: three holes, six repairs from sense, one sign/sense clash (23 = r where "difficoltà"
needs c) and one doubtful plain phrase.

Change made after the review: in L5 the plain words "ogni fatica" are not certain on the photograph (at 6x the last
word looked to the reviewer more like "[d]ifficolta", and the word before it was unclear); they are now
`[?ogni] [?fatica]` in transcription, decryption, reading and translation. They are plain script, so the cipher-word
count is unchanged (24 words, 15 verbatim); the reading checker's clean share fell from 0.714 to 0.571.

## Remaining gaps

- L1 "[?partito]" - blocker: illegible; of seven groups only the 2nd, 3rd and last (a r ... o) are settled on the
  photograph; "partito" is a guess, counted as a hole.
- Unglossed groups 70 and 86 - blocker: too-short; i in the first spelling of Giessen and b in buona depend on sense. The shape of 86 has also been read as 56.
- L4 "difficoltà" - blocker: illegible; the 5th group reads 23 (r) on both passes and to the reviewer where the word
  needs c (32 or 52): a slip of the writer or a misread figure. Marked repair. The last group of the word is 30? (a)
  in the transcription and 80 to the reviewer; marked doubtful.
- L5 ordinary words before *et dificoltà grande* - blocker: illegible; the words before the conjunction remain uncertain.
- L8 day - blocker: illegible; the day under the blot is unreadable. A raised 15 appears above it, followed by the cipher for *di febraro in Giessen*.
- Key rows from 24853 - blocker: too-short; the 10 rows (q, seven homophones, two codes; three of them, 22, 44 and
  74, occur on 24854) were added after the held-out test, so the test does not cover them.
- The writer - blocker: no-key-material; the signature reads "Blaufeldt" with glossed values, but no gloss spells the
  name and quick searches (12 Nov 2026) found no Blaufeld(t) at Giessen or near Piccolomini in 1646; it may be a cover
  name.
- Human check - blocker: needs-physical-access; one blind AI reviewer compared 68 of the 123 groups; no human
  palaeographer has checked any sign. A clean scan of inv. 24852-24854 from SOA Zámrsk (not ordered) would settle
  most of the holes above.

## Escalation

- [x] siblings: the glossed letters 24852 and 24853 of the same writer, cipher signature and month gave the key and
  the held-out test
- [x] clear-pages: the contemporary interlinear decipherments on 24852 and 24853 used (pairs.tsv, heldout_24853.tsv);
  24854 itself has none
- [x] known-keys: Vlnas 2017 lists 24854 as B20, not deciphered, and gives no key for this cipher; the keys of
  claudiamedici1646, piccolomini1646 and frankenthal1646 are other tables
- [x] print: catalogue checks (6 Nov 2026), Vlnas 2017, three web searches (12 Nov 2026); no edition found
- [x] key-rebuild: every settled group of 24854 has a value; the six unglossed groups take values from sense, marked
  as repairs
- [x] retry: every doubtful group retried on 3x-4x crops by the solver and again blind by the reviewer (6x on L5);
  the groups listed above stay open and need a clean scan from SOA Zámrsk (not ordered)

## Integration check (13 Nov 2026)

Done by the integrating session after an independent verification (report R7_north). Contributed by WAINUT (PR #507).

- `scripts/check_marks.py` re-run (decryption rebuilt identical; 24 cipher words, 15 verbatim, 6 repaired, 3 holes) and
  `check_pairs.py` (72 of 72 held-out groups with a value). An own decoder written from `key_frozen.tsv` reproduces
  `decryption_24854.txt` line by line.
- **Strict share:** 15 of 24 cipher words (62.5%), already the contributor's own count (repairs from sense and holes are
  not counted). By groups: of 123 groups, 6 have no value in any gloss (50 60 70 73 80 86), 8 are unread `?`, one is
  doubtful (30?) and one clashes (23 where c is needed). Read in part. Key recorded as partial (six groups without a value).
- **Image check, first time.** The appendix zip of Vlnas 2017 (14.5 MB) can be fetched by a script: request the thesis page
  with a cookie jar (`curl -c jar -b jar https://theses.cz/id/p3p2kb/`), wait about 8 seconds, request it again (now the
  real page), then `.../P_lohy_A_a_B.zip` with the same jar. Frame 24854.jpg (2200 x 1650) is lying on its side; rotated
  clockwise by 90 degrees it reads. About 45 groups of lines 1-5 compared: all agree, except that the end of
  *difficoltà* (30? in the transcription, 80 to the blind reader, 15 or 19 + 80 to the integrator) is not settled by the
  image, and that the 86 of line 2 could as well be 56. The date line and the foot line were not compared again.
- The key is its own: of 23 group numbers shared with the table of `frankenthal1646`, one gives the same letter (15 = e);
  `piccolomini1646` shares no group number and `claudiamedici1646` one with a different value. One key, one entry holds; the
  glossed siblings 24852 and 24853 are the key's sources here, not separate targets.
- Order of events: the freezing of `key_frozen.tsv` before the held-out test and before 24854 was decrypted rests on the
  contributor's record (one commit, file times).
- Page `docs/blaufeldt1646.html` written from this file, cipher crop from frame 24854; no portrait yet: a portrait of the recipient was found
  (File:Piccolomini_5.jpg) but Wikimedia answered HTTP 429 (docs/_explore_skip.json); the writer is unidentified, so no portrait.

## Four letter values and the Giessen date, 11 December 2026

Blaufeldt reports that high water and difficulties settling his business had delayed him. Four numerical groups that had been supplied from sense in the November edition occur under contemporary Italian decipherments on the same writer’s other letter. Substituting those values in 24854 yields *questa notte*, *per le gran*, the *i* in the word for difficulties, and *havuto*. The cipher at the foot gives *di febraro in Giessen*. A raised 15 just above the overwritten beginning makes 15 February a plausible date. The year is inferred. [Vlnas, photographs B15–B20](https://theses.cz/id/p3p2kb/P_lohy_A_a_B.zip)

| Group | Contemporary decipherment in 24853 | Effect in 24854 |
| --- | --- | --- |
| 50 = e | *francesi* on 24853_1, immediately before *dal Reno* | L1 *notte*, after the doubled t |
| 60 = i | *Fiandra* on 24853, in the proposal to send troops to Flanders | L4 *diffirolt(a)*. Group 23 still gives r in place of the expected c. |
| 73 = r | *per* before *Fiandra*, then *francesi* and *Reno* on the next page | L3 *gran* |
| 80 = u/v | *qua* in the recruitment passage, and *la diversione* on 24853_1 | L4 *havuto* |

The same *per* gives 66 = p, unused on the target. The [alignment table](glosses-24853.tsv) gives each numerical sequence and its rectangle on the original photograph after rotation 90° clockwise (1650 × 2200). Run `python scripts/check_marks.py` to replay the target, the new glosses and WAINUT’s original held-out comparison. The working key gives **19 of 24 cipher words** without repair, against 15 previously. Two words still depend on unglossed groups 70 and 86. A third needs a consonant correction. The opening verb and overwritten day remain holes.

**The date.** On the 24854 photograph, inspect x0–880, y1620–1875. The figures after the blot separate as `33 25 | 16 15 31 23 40 23 20 | 25 29 | 17 25 15 24^ 15 29`. Even the frozen November key gives *di febraro in Giessen*. The older transcription inserted two extra groups within the month. The pen wrote 15 above the blot. Its position is consistent with a day annotation, but the underlying strokes cannot be read back from it. The figure 15 in the raised annotation is distinct from the cipher group 15 = e in the line itself.

There are two date locations on the neighboring manuscript. The ordinary closing of 24853_2 reads *alli 6 di febraro / 1645*, whereas the lower-left annotation gives 9 February with no year. On 24852_1 the corrected day is *cinque* and the year 1646 is clear. The distinction matters when dating 24854 from its neighbors. The letter of 5 February discusses the loss of Marburg castle. The university archive dates the city's capture to 1 November 1645 and the end of the castle siege to 15 January 1646. This independently supports the setting of the 5 February letter. It leaves the discrepancy on 24853_2 unexplained. [University of Marburg Archives, historical note](https://www.uni-marburg.de/de/uniarchiv/gewissensentscheidung-oder-kompromiss-1646)

**The business.** In 24852 the writer says he arrived empty-handed although pension money from Spain was expected. He hoped the next funds entering Flanders from Spain would supply it. In 24853_1 the gloss names Count Melander, referred to in the third person. Koch independently records that Melander asked Piccolomini to obtain Spanish financial help for Georg of Hesse-Darmstadt in 1646. This gives context for Blaufeldt’s *negotio*. The cipher letter itself names no payment and the evidence leaves the writer’s identity open. [Koch, *Geschichte des deutschen Reiches unter der Regierung Ferdinands III.*, printed p. 149](https://upload.wikimedia.org/wikipedia/commons/2/2b/Geschichte_des_deutschen_Reiches_unter_der_Regierung_Ferdinands_III._%28IA_geschichtedesde01kochgoog%29.pdf#page=171)

**A repeated ordinary word.** Blaufeldt uses the Italian word for difficulty twice near the end of 24854. In L4 the numbers give *diffirolt(a)*, with 23 = r where 32 = c would make sense. The reversal is a possible copying error. The word written in ordinary Italian at the end of L5 has the long single f, low middle strokes, rising l and joined ta of *dificoltà* in 24852 (x1310–1580, y1160–1270). The next line begins *grande*, matching *servitio grande* in 24853_1 (x1100–1400, y1240–1330). This puts the sentence break after *dificoltà grande*, before the writer says he hopes to see Piccolomini soon. The preceding words remain uncertain. The ordinary words do not affect the cipher count. The preceding letter also explains the high water: at the foot of 24853_1 the writer says the rivers and streams had risen so much that nobody could pass. [Vlnas, appendix photographs](https://theses.cz/id/p3p2kb/P_lohy_A_a_B.zip)

The project’s Italian language-model test still classifies this short sample as weak. The added values are supported by aligned words on the photographs. Five individual sign positions remain illegible; the statistical test also masks the three visible letters of the conjectural seven-letter departure verb.
