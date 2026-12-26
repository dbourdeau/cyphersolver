# flemming1716: Flemming-Manteuffel cipher letters of 1716 (HStA Dresden 10026 Geheimes Kabinett Loc. 00695/03-04)

Status: in progress. Nine cipher letters and enclosures of 1716 from the correspondence of Jacob Heinrich von
Flemming with Ernst Christoph von Manteuffel, Saxon envoy in Berlin, and with Count Loss in Copenhagen, are read in part
with the key slip of 1925 filed in the volume ("erschlossen durch Dr. Feldman in Krakau, 1925"), a second alphabet completed
here, and the later corrections of key v2 and key v3. **Current figures (26 Dec 2026):** every counted reading (fourteen)
re-made with key v3 gives **1,996 of 2,236 cipher words (0.893) from the image alone**; with 45 more words whose doubtful
sign the sentence settles, 2,041 (0.913), a second figure that is not counted (section Doubtful signs).
Without the letter of 11 Sept 1716, on which the key v3 corrections were tested: 1,464 of 1,667 (0.878), and 1,495 (0.897). **Tests:** the frozen held-out test of 5 Dec 2026 (key v1 on a copy of Loss's
letter of 15 Aug 1716: 0.915 against a bar of 0.85, 1,000 shuffled keys at most 0.733) and five further passages under a
written protocol (four clear the bar, one misses it, 0.849); and the frozen held-out test of key v2 on 26 Dec 2026 on a
letter transcribed after the freeze (copy of a letter of "170", Wusterhausen, 10 Sept 1716): 0.715 against 0.65, best of
200 shuffled keys 0.121. Three corrections of the 1925 table (11 null, 19 b, 92 w) were frozen before the letter of 11 Sept
1716 was decoded (11 while its first blind transcriptions were under way) and passed their test on it (`key/key_v3.tsv`). Earlier figures (769 of 983 on 5-11 Dec, 1,064 of
1,260 on 19 Dec) took the measure's read words as the total and are superseded. Further cipher items of 695/03-04 are
held locally and await transcription. No printed reading of these letters was found.

## Parallel manuscripts, 27 and 28 May 1716

The parallel texts of dispatches 12 and 13 survive in the same volume. Their diplomatic wording was already on record. The project identified their relation to the cipher duplicates and uses repeated passages to document code values, including the Russians (288) and Courland (160). The 28 May cipher preserves the name Rottembourg, abbreviated to R. in the contemporaneous plaintext. The numerical label for Holstein remains uncertain. [Manuscript and code comparisons](may/28/WITNESSES.md) · [28 May cipher and replay](may/28/README.md).

## Berlin dispatch, 27 May 1716

The [reading of ff.47r–50v](may/README.md) follows 511 groups through the signed duplicate and postscript. Six doubtful continuation groups remain open after a second image check. The adjacent enclosures are separate papers.

## July 1716 additions

[Four Berlin papers, 10–19 July](july/README.md) extend the original seven-document series. The 18 July heading corrects the earlier catalogue date of 16 July. This follow-up uses the same key for partial readings of Manteuffel’s dispatches 27 and 28 and two postscripts. The reported strict share and registered test above concern the original eight reading files.

## Document

Sächsisches Staatsarchiv, Hauptstaatsarchiv Dresden, 10026 Geheimes Kabinett:
- **Loc. 00695/03** ("Bd. 149", Flemming's correspondence with Manteuffel, May-Aug 1716; 402 files; digital copy
  https://www.archiv.sachsen.de/digitalisate/9a79de97-e419-496c-94a0-bb5acb6b61f3/fullsize/NNNN.jpg). The finding aid:
  "Enthält auch: Schlüssel zur Korrespondenz Flemmings mit Manteuffel". The key slip is file 0004 (the film label in the
  image says "Aufnahme Einheit 0005", which the round-1 notes and the frozen files cite).
- **Loc. 00695/04** (Sept 1716 onward; digital copy guid 3901282c-346e-4da2-a061-077483dbfe1f).

File numbers below are those of the digital copy (`fullsize/NNNN.jpg`); L and R are the left and right pages of an
opening. French; the cipher is in runs inside clear French letters, with no decipherment of the time on any page read.

| Document | Writer to recipient, date | Files | Groups | Read share (holes) | Test |
|---|---|---|---|---|---|
| 03-0390 | Manteuffel to Flemming, Berlin, 29 Aug 1716 (Duplicat), pp. 307-308 | 0390-0391 | 365 | 0.848 (15 of 99) | training letter |
| 03-0313 | Loss (Copenhagen) to Manteuffel, 15 Aug 1716, copy, p. 248 | 0313R | 208 | 0.796 (11 of 54) | **frozen held-out, 0.915, pass** |
| 03-0331 | the same letter, second copy, sent with Manteuffel's letter of 20 Aug 1716, pp. 263-264 | 0331R-0332L | 365 | 0.699 (28 of 93) | 0.909 |
| 03-0137 | Manteuffel to Flemming, Berlin, 7 June 1716 (Duplicat), pp. 100-105v | 0137R-0138 and 0139-0143 | 220 + 1,565 | 0.905 (8 of 84) and 0.819 (73 of 403) | 0.937 and 0.914 |
| 03-0147 | "Projet secret de 198" [Ilgen], enclosure of 7 June 1716, pp. 108-109 | 0147 | 313 | 0.823 (14 of 79) | 0.960 |
| 04-0096 | Loss (Copenhagen) to Count Wackerbarth, 5 Sept 1716, copy sent with Manteuffel's letter of 12 Sept, p. 74 | 0096R | 371 | 0.642 (29 of 81) | **0.849, a miss** |
| 04-0248 | Manteuffel to Loss (Copenhagen), Berlin, 13 Oct 1716, copy, p. 204 | 0248R | 410 | 0.600 (36 of 90) | 0.920 |

Groups are counted in the settled transcriptions; the profile's lengths are measured on `transcription/groups/`
(a doubtful group with two readings of different length can count twice there).

**Images.** The scans are served free at archiv.sachsen.de. No image, crop or derivative is included here. The
archive's imprint reserves copyright on the texts and images of its website unless stated otherwise; the record pages
state no licence; the Archivportal-D record of the sister volume Loc. 00694/09 carries the rights statement "In
Copyright" (rightsstatements.org InC 1.0). The Saxon archive use regulation (SächsArchivBenVO of 8 Sept 2022, § 1 (4)
and § 6 (3)) asks that reuse of online digital copies cite the Sächsisches Staatsarchiv, the fonds number and name, and
the item reference, as above. Credit: Sächsisches Staatsarchiv, Hauptstaatsarchiv Dresden.

## The cipher and the key (`key/key_v1.tsv`)

A homophonic substitution: nulls 1-10; letters in alphabetical blocks, a 11-15, b 16-18, c 19-23, d 24-27, e 28-31,
f 32-35, g 36-39, h 40-43, i 44-48, k 49-51, l 52-55, m 56-59, n 60-63, o 64-67, p 68-71, q 72-75, r 76-79, s 80-83,
t 84-87, u 88-92, v 93-95, x 97-100; a second alphabet a-u (no j) at 107-126; name codes of three digits. No word
division.

`key/key_v1.tsv` marks each value by its source:
- **slip**: the key slip of 1925 in Loc. 00695/03, file 0004 (checked on the image, 6 Dec 2026): 1-10 nulls ("nichts"),
  the letter table 11-100, "107 a, 108 b, 109 c, 110 d, u.s.w.", and five codes: 154 les confédérés, 158 Pologne,
  196 le Roi de Prusse, 197 la Reine, 198 Ilgen.
- **ours**: 111-126 = e-u, continued alphabetically without j and fixed on the training letter (29 Aug 1716), where
  70.126.108.117.115.122.126.111 gives "publique" (115 i, 117 l, 122 q, 126 u). The slip's own small pencil
  continuation reads "117 m" and "118 n ... 124 t", one place off from this and without i; it does not fit the cipher
  and was not used.

The key as frozen on 5 Dec 2026 (`verification/r1_2026-12-05/scripts/key_v1.py`) labels the King of Prussia's code
156; the slip writes 196, and 196 is the number the letters use (18 times). Codes are not scored, so no test result
changes; `key/key_v1.tsv` follows the slip.

Not in key v1 (key v2, below, now gives the letters and the null rule), and so marked as holes in the v1 readings: 96 and 101-106 (they stand where x, y or z is
wanted: "deu[96]", "lu[101]", "importunité[103]", "[106]u" = zu), 103/104/130 (s or z), the slip's 97-100 "x", which
stands for y in every place read (icy, luy, moy, seyn), and the name codes 131 (King Augustus), 177 (the Emperor),
214 (Sweden), 279 (the Czar), initially proposed from context. The May parallel manuscripts give the tsar for 279, Russiens for 288 and a partly abbreviated expression for 131. Codes 135, 175, 176, 207, 215, 226, 280, 287, 488, 543,
713, 719 and 722 remain unidentified. Four-digit groups and groups of 500-915 stand inside words where no letter is missing and
look like nulls (inferred).

## Key v2 (19 Dec 2026, `key/key_v2.tsv`)

Key v1 unchanged, plus values for the groups key v1 leaves out, each from the distribution of the group in the 21
decrypted papers of this folder (the eight readings and the five, three, three and two papers of `manteuffel-aug1716b/`,
`loss-aug1716/`, `manteuffel-aug1716/` and `loss-25aug1716/`) and, where one exists, a contemporary clear copy:

- **x 96-99, y 100-102, z 103-106.** The slip's "x 97-100" is one place off, as its pencil continuation of the second
  alphabet is: 96 stands for x in deux, aux, exhortatoire, exécuter, extrêmement and la Saxe (the clear copy of Loss to
  Manteuffel, 25 Aug 1716, ff. 26r-27r, writes "la Saxe"; 13 places in all); 97-99 for x in paix, exclusion, mieux,
  existant, nouveaux, avantageux, prétexte, ceux, Saxe, expressions (20 places, none wanting y); 100 for y in all 34
  places (luy, icy, celuy, envoyer, yeux, Dolgoruky, where the clear copy has "Dolgorucky"); 101-102 for y in 19 places
  (luy, icy, croyant, ceux-cy, appuy, "qui y règnent"); 103, 104 and 106 for z in 6 places (importunitez, repoussez,
  armez, Czar spelled c-103-a-r, German zu twice). 105 is not attested.
- **127-130 v, x, y, z**: the second alphabet 107-126 (a-u without j) continued; 128 is x in "aux" (3 places), 129 y in
  luy, celuy and y (4), 130 z in traitez, alliez, assez, chez, confédérez and German Zustand (9). 127 is not attested.
- **Groups of 500 and above are nulls.** 92 occurrences of 60 such groups (four-digit groups included) stand
  inside words, at the start of a run or beside a code, and read as nulls they leave nothing missing
  (fai·501·sant, conuena·620·bles, fauo·630·rite, legouu·711·erneur, dep·786·echer, prendre la·861·dessus). In
  "conj-888-onctures" the contemporary clear copy of 25 Aug 1716 reads "conjonctures". At three places a letter is
  also missing beside the null (d·911·fendre for défendre, la·802·es, conquea·814·tes), and in "[543]s Danois" the le
  of les is missing; those words stay holes. 713, 719 and 722, listed before among the unidentified codes, start the
  numbered articles of 04-0248 where the clear text continues without a gap ("Personne au monde, [713] ny les
  Danois"), so they fall under the rule.
- **Codes with a contemporary clear witness**: 279 le Czar and 288 Russiens (the clear copies of the May dispatches,
  `may/28/WITNESSES.md`), 131 the King my master (27 May clear copy "le Roi m.m."; the expansion is ours), 160
  Courlande (27 May), 195 la cour de Prusse, 203 Kniphausen and 137 V.E. (the glossed letter and clear copy of 25 Aug
  1716, `loss-25aug1716/`).

Conventions added to the readings: German w, which the table lacks, is enciphered with u/v and written w
(`scripts/check_reading.py` reads w as u); -ez endings are written as the cipher spells them (traitez). Key v1 stays the
frozen key of the tests (`verification/`) and `python scripts/decode.py --all --v1` still reproduces the v1
decryptions; `decryption/` held the v2 output until 26 Dec 2026 and holds the v3 output since. Key v2 was built after
the tests of 5 Dec 2026, from the very papers it reads; its own held-out test, on a letter transcribed after the freeze,
passed on 26 Dec 2026 (section Held-out test of key v2). A
validation run on v2 (`validation_v2.tsv`, `scripts/mk_validation.py --v2`) could not be made: the corpus host of the
French model is not reachable from this session.

**DECODE 7854-7856 compared (19 Dec 2026).** The three Flemming keys of Loc. 03233/02 that Anne-Simone Rous entered
were opened through de-crypt.org and read on the images: 7854 (with Daniel Ludolff in Copenhagen, 1715-16: A 30/28,
B 29/19, C 28/18 ..., codes 100 le Roy, 102 la Reine, 122 Manteuffel ...), 7855 ("Chiffre banal": names 194
Loewenhaupt, 198 Stanislas, 254 Ilgen ...) and 7856 ("Chiffre de l'Envoyé de Loos et du Comte de Nostitz": 11 a, 12 b,
13 a, 14 b ... and a German syllabary) are three tables different from key v1 (11-15 a, 198 Ilgen). None is the period
key of this correspondence, and none gives a value for the open codes.

## Held-out test and readings, in `verification/`

1. **Registered: the frozen held-out test (round 1, 5 Dec 2026), passed.** Protocol, manifest and FreeTSA receipt:
   `verification/r1_2026-12-05/freeze/` (PROTOCOL.md, MANIFEST.sha256, manifest.tsq, manifest.tsr; manifest sha256
   5d1691eec853970fdb631375def8dcb5ac06243594c96427039d020d244c7f67, stamped 5 Dec 2026 16:42:29 GMT; FreeTSA
   certificates in `verification/certs/`). Held-out page 0313R, a letter of another writer (Loss) than the training
   letter, transcribed twice blind and settled on the image before any decoding. Measure: share of decoded letters
   covered by a dynamic-programming split into French words (`scripts/score.py`, lexicon an-array-of-french-words 2.0.0
   plus a fixed archaic list); null: 1,000 keys made by shuffling the key's letter values over its numbers (seed
   1716). Pass mark set before the run: 0.85 and above every shuffled key. **Result 0.915 (183/200); shuffled maximum
   0.733.** This is a test of a known key with our continuation, not an independent break: series 1 is Feldman's.
   The freeze was stamped by FreeTSA only, not posted to the registry issue (#1023).
2. **Round 2 (5 Dec 2026), the key unchanged on five more passages** under `verification/r2_2026-12-05/PROTOCOL_r2.md`
   (written before any of them was decoded; local file times only). Same measure and bar:
   04-0096 **0.849, a miss** (shuffled maximum 0.636; 20 unsettled disagreements left as unscored gaps; 18 of them were
   settled on the image afterwards, 6 Dec 2026, and the test was not re-scored: a figure on the settled data would be
   post hoc and is not reported as a pass); 03-0137 part
   1 0.937 (0.698); 03-0331 0.909 (0.687); 03-0147 0.960 (0.701); 04-0248 0.920 (0.632). The miss does not rule the
   key out: the same key reads the passage as continuous French (`reading/04-0096.md`).
3. **Round 3 (5 Dec 2026)**: 03-0137 part 2 (files 0139-0143, 1,565 groups), same protocol: 0.914 (shuffled maximum
   0.713). Settling rules written before decoding: `verification/r3_2026-12-05/RULES.md`. Post hoc, not a result: with
   the hooked digit read 67 instead of 61 (`settled_67.tsv`) the score is 0.913; the recorded file
   `RESULT_hook67.txt` used 200 shuffled keys (maximum 0.655), and with 1,000 the maximum is 0.704.
4. **Control: two copies of one letter.** Loss's letter of 15 Aug 1716 exists twice in Loc. 00695/03 (0313 and
   0331-0332), enciphered separately with other homophones ("cependant" is 22.28.70.29.60.27.13.61.84 in one copy and
   20.28.68.15.63.27.14.62.87 in the other). Decoded with the same key they give the same French: about 184 of the
   200 letters of the first copy's decryption recur in order in the second (`verification/r2_2026-12-05/T2/collation.txt`
   says 185 of 207, counting code and doubt markers). This does not depend on the word scorer.
5. **Statistical validation** (`docs/_validate.py`, recorded in `profile.json`): 3,402 read tokens of the French
   passages, model fr-1600-letters: reading -2.126 per letter; random keys -5.889 (z 13.0); key annealed onto shuffled
   ciphertext -3.589 (z 70.3); verdict pass (rerun on the settled transcriptions, 6 Dec 2026). `validation.tsv` holds the unedited key values (`scripts/mk_validation.py`).

`python verification/rerun.py` rebuilds the frozen layout in a temporary folder, fetches the lexicon and checks its
hash, checks the round-1 manifest, and reruns all seven tests: every figure above is reproduced exactly.

## Held-out test of key v2 and the letter of 10 Sept 1716 (26 Dec 2026, Andrew Beling with AI agents)

- **Freeze first.** Key v2, a written plan and the pass mark were frozen and stamped by FreeTSA (26 Dec 2026 05:22:39 GMT)
  before any group of the chosen letter was transcribed: `verification/holdout_v2/PLAN_v2.md`, `PRE_MANIFEST_v2.sha256`
  and its `.tsr`. The passage was chosen by frames only: the longest bare French letter of files 0103-0142, the copy of a
  letter of "Monsr 170" dated at [Wust] 10 Sept 1716 (Loc. 00695/04 files 0109R-0111L, pp. 84-86).
- **Transcription.** Two AI readers transcribed it blind (1,099 and 1,098 tokens, 1,043 alike); a third settled every
  difference and doubt on the image from an exemplar sheet of the copyist's hand, before any decoding (in this hand a 7
  goes below the line and a 1 does not; the hooked "6r" form is 62). 31 groups stay doubtful, most under later pen lines.
  The heading's four groups were looked up by the session in its head after the freeze; nothing else was decoded first.
- **Measurement, once** (`tools/holdout/measure.py`, manifest stamped 06:12:54 GMT, `RESULT_v2.json`): share of decoded
  letters covered by lexicon words, 0.7146; 200 keys with the passage's values shuffled: best 0.1206, mean 0.0606
  (z 34.0); pass mark 0.65 and best control + 0.30: **passed**. The score uses the tool's default cap of 8 groups per
  word, which the plan and protocol do not name; without the cap it is 0.7178 (independent recount); the verdict is the same. On the eight training readings the same measure gave
  0.70-0.84 (calibration on training data only, `verification/holdout_v2/calibrate.py`; the key file for the tool is made by `mk_holdout_key.py`), so the letter reads as well as the training letters.
- **Reading** (`reading/04-0109.md`, made after the measurement; key v3 since): 200 of 243 cipher words from the image
  alone (0.823). Holes: 8 codes with no value (170, 199, 424, 479, 480, 481, 497, 498), words at doubtful groups, and
  slips. With 19 more words whose doubtful group has one shape that makes sense (section Doubtful signs) the second figure is
  219 of 243 (0.901). The table is in `reading/04-0109.md`. Three further words fit only a shape that one reader gave,
  and t[o]ur and [l]uy are one-stroke readings with no frozen shortlist: they stay holes.
- **What it says.** The writer hunts with Frederick William I at Königs Wusterhausen and presses him about the raids of the
  Polish confederates on Prussian land. The king has ordered the Dörffling dragoons to double their posts, will not
  "write to that rabble", has had Lölhöffel write to Gniazdowski, and threatens reprisals; he wants the feeding of horses and
  men for any troops he sends, and mentions peace proposals that would give him Stettin for ever. Ilgen "had lost all
  appetite" for the last campaign. That 170 is Manteuffel is a guess (filing note "au journal de Mant. du 9e 7bre").

## Key v3 proposals, frozen before testing (26 Dec 2026)

The marked departures of the old readings (`brackets`) and every occurrence of each group in all settled transcriptions
were listed. Four boundaries of the 1925 letter table look wrong; with them every letter from b to w has four numbers:

| group | key v2 | proposed | evidence (old letters, used to find it) | new letters (the test) |
|---|---|---|---|---|
| 19 | c | b | 5 of 5 want b (Meklenburg, hergeben, troubles, approbation, beaucoup) | not met in 10 Sept |
| 48 | i | k | 2 of 2 (Gollofkin, Gedancken) | not met in 10 Sept |
| 92-95 | u, v | w | 10 of 11 German or Russian w (92: 6 of 6; 93: 3 of 3; 94: 1 of 2, the other place wants "a fait"; 95 not seen) | 92: 2 of 2 w (Wust[erhausen], Gniazdowsky) |
| 11 | a | null | found in 10 Sept (meil-11-leure, de-11-vroit, du to-11-ut), then most of 47 old places | to be judged in the next letter |

The first three were frozen and stamped (05:24:45 GMT) before the held-out letter was decoded; 11 = null after it
(06:14:41 GMT). The blind transcribers of the letter of 11 Sept had begun work at about 05:44 GMT and finished at 06:34-06:35
GMT (local file times), so 11 was frozen while they worked, before either transcription was finished, settled or decoded; the
session that wrote the freeze records that it had seen neither. Freezes and stamps: `verification/key_v3/`. The test on that letter (next section) accepted 11, 19 and 92;
48 and 93-95 were not met and stay proposals.

## The letter of 11 Sept 1716 and the test of the key corrections (26 Dec 2026)

- **The letter** (Loc. 00695/04 files 0117R-0119R, pp. 91-93, "Lettre à [struck word] de 170, ce 11. Sept."): transcribed
  twice blind (2,333 and 2,335 tokens), settled on the image by a third reader who wrote a shortlist for each of the 19
  groups left doubtful, before decoding. Read first with key v2 unchanged (`reading/04-0117.md`): **526 of 569 cipher words from
  the image alone (0.924)**, with key v3 **532 of 569 (0.935)**. With 14 more words whose doubtful group has one shape that
  makes sense (section Doubtful signs): 540 (0.949) and 546 (0.960).
- **What it says.** Ilgen comes with a letter of Frederick William I: the Saxon side has asked for three Prussian regiments
  to cover its frontiers against the Polish confederates. Ilgen asks why Prussia should do it and what it would gain,
  suspects a design to draw Prussia into the war, says the King will not offend the confederates or meddle in Poland
  (he cannot even get the recognition settled), and that the Czar wants the Saxon troops out of Poland on the terms of the
  preliminaries. The writer offers the regiments as a mere mark of friendship; Ilgen answers that the King my master
  cannot give what belongs to the Republic, unless "some piece of Saxony" were ceded. The writer resolves to say no
  more of the regiments. Like the letter of 10 Sept it reads as Manteuffel's (inferred).
- **The test written in the freeze, done on this letter:** group 11 stands 4 times where no letter is wanted
  ("vuider seulement [.]les affaires", "le danger [.]devenoit plu[.]s grand", "cherchions [.]d'engager") and never where a is
  needed; 19 stands twice where b is wanted (b[a]ucoup, république); 92 once for w (Duchowsky). By the rule fixed before,
  **11 = null, 19 = b and 92 = w are accepted** (`key/key_v3.tsv`). 48 = k and 93-95 = w were not met and stay proposals.
- **Recount with key v3** (`scripts/v3recount.py`, every bracket of a word explained by the v3 values of its groups): 14 more words
  of the readings in `reading/` read: 5 of the older eight (herge[b]en, [?Stralsund], l[.]es, conqu[ê]tes, Meklen[b]urg),
  3 of 10 Sept, 6 of 11 Sept. The papers in the sub-folders (`may/`, `loss-aug1716/` ...) were not recounted. The
  readings were then re-made with v3 (next section).

## Key v3 in every counted reading (26 Dec 2026)

- **Re-made with key v3.** `scripts/decode.py` now applies `key/key_v3.tsv` (`--v2`, `--v1` for the older keys);
  `decryption/` holds the v3 output. `scripts/unbracket_v3.py` removed only the brackets that key v3 explains (a stretch of
  plain letters equal to the bracket, an empty stretch for a `[.]`, a code the key names); `scripts/check_reading.py`
  passes on all ten readings. In 04-0096 run 5 key v3 gives "celuy de Riga aux ordres du [287]", and in 04-0109 run 26
  the last group gives nothing where nothing is wanted; neither needs 11 to be a (independent recount). The four counted
  papers of `manteuffel-aug1716b/` were on key v1; they now have `decryption_v3/` beside the frozen v1 output and were
  re-made the same way (`manteuffel-aug1716b/unbracket_v3.py`, `count_strict.py`), so they gain key v2's codes and
  x/y/z as well as the v3 values.
## Doubtful signs and the two figures (26 Dec 2026)

- **Two figures.** The first figure, and the only one `profile.json` counts, is from the image alone: a word
  with a sign the image leaves open is a hole. The second adds the words where three conditions hold: (1) both readers
  wrote down the shapes the image allows before any decoding, and the shape that fits is in both lists; (2) the key was fixed
  independently of the passage; (3) only one of the shapes makes sense in the sentence. These words stay in the readings and
  translations, marked in brackets, and every competing shape with what it gives is under Transcription doubts. There are 45:
  12 in manteuffel-aug1716b (03-0321: d'aparences, dont, est; 03-0356: contre, nos, au moins, m'eût, comme, tremblant;
  03-0363: nous, pas; 03-0368: nous), 19 in 04-0109 and 14 in 04-0117 (`context_words.tsv`; raw transcriptions in
  `transcription/raw/` and `manteuffel-aug1716b/transcription/raw/`). Not among them: "?" shapes, struck or illegible
  groups, places where the fitting shape is in one reader's transcription only, and 03-0390 run 3 (800, a null, gives "de la
  part"), because 03-0390 is the training letter of the second alphabet and fails condition 2.
- **What the repository's rules say.** They point both ways. "Doubtful signs are checked, not carried" (README, 20 Nov 2026)
  settles a doubt against the image and against the decoded text, "whether the reading makes sense in context". "Only sure
  words count as read" (19 Nov 2026) makes a probable word a hole, the rule of 16 Nov 2026 marks "a second value chosen for a
  sign", and the sign-check rule of 25 Nov 2026 lets the read share move only where a blind human call on the shape removes a
  mark. The plan frozen for the held-out test (`verification/holdout_v2/PLAN_v2.md`) also counts a doubtful group as a hole.
  So the image figure leads, and the 45 words are not counted as read (maintainers' answer on #4155, 26 Dec 2026). No state here depends on
  it except that of 04-0117, which stays "read in part" at 0.935 and would pass 0.95 only with them.
- **A limit of the image column.** In the older eight it includes 19 groups that were settled on the decode on 19 Dec 2026
  (key v2, #2838) and the 12 hook forms of 03-0139 read 67 on the decode; they are listed below and were not re-opened.

| texts | image alone | with the words above |
|---|---|---|
| the older eight (03-0137 to 04-0248) | 890 of 993 (0.896) | 890 of 993 (0.896) |
| manteuffel-aug1716b, four papers | 374 of 431 (0.868) | 386 of 431 (0.896) |
| 10 Sept 1716 (04-0109, held-out letter of key v2) | 200 of 243 (0.823) | 219 of 243 (0.901) |
| 11 Sept 1716 (04-0117, test letter of the v3 corrections) | 532 of 569 (0.935) | 546 of 569 (0.960) |
| **all fourteen** | **1,996 of 2,236 (0.893)** | 2,041 of 2,236 (0.913) |

  The letter of 11 Sept tested the corrections, so it is also given under key v2: 526 of 569 image alone (0.924), 540
  with the words above (0.949). `python scripts/totals.py` prints the table. A code written as its name counts as several words
  in this measure; with each code as one word the image figure is 1,809 of 2,049 (0.883). Repository measure (`research/reading_audit/v10_relabel.py`): its `words` are the words read, and a text has
  words + holes cipher words. **Correction:** the figures given before 26 Dec 2026, and for a few hours on that day, took
  `words` as the total and so subtracted each hole twice (an independent recount found it); the four papers of
  manteuffel-aug1716b were counted by whitespace tokens and their readings now declare the cipher markup.


## The reading

`decryption/<doc>.txt` is the key applied to `transcription/<doc>_settled.tsv`, unedited (`scripts/decode.py --all`).
`reading/<doc>.md` makes it into words; every letter or word the key does not give is in square brackets, and
`python scripts/check_reading.py` confirms that nothing else departs from the decryption. English translations of every
passage: `translation/<doc>.md` (made by AI agents, not checked by a person). The readings replace the round-3 working
reading of files 0139-0143, which departed from the key without marks in about twenty places, among them "zu thun",
which is not in the cipher.

What the letters say, in brief:
- **7 June 1716, Manteuffel to Flemming** (03-0137, 03-0147). Ilgen, the Prussian minister, asks for a private letter of
  exhortation from Augustus to Frederick William I, in his own hand or from his private chancery and drafted secretly
  in Berlin. Manteuffel reports the King of Prussia's answer to his council, who had urged him to pay something
  towards the Emperor's Römermonate, quoted in German in the cipher: "Das müssen [w]ohl Schelme se[y]n, die m[i]r das
  rathen ... Ich bin König und [w]il mich von keinem [177] scheren lassen. [W]ann es umb den [177] [z]u dethr[o]nisiren
  se[y]n solte, so [w]olte ich [wo]hl [488] mahl so viel herge[b]en; aber ihm [z]u helfen, nicht einen Thaler ... Das
  solt ihr dem Gr. Virmond sagen". The Prussian ministers had "pris aucunes mesures" and could only "se préparer à
  périr". Ilgen's secret project (enclosure, 0147): whether the Danish-Russian landing in Scania succeeds or not,
  Denmark and the Czar will make their own peace at Prussia's expense. Manteuffel: it would give Saxony "la paix avec
  [214] sans l'avoir faite".
- **15 Aug 1716, Loss to Manteuffel** (03-0313, 03-0331). The Czar would not engage the King of Prussia for the congress
  of Lublin, fearing he would sell his help too dearly, "en se stipulant un morceau de ce royaume", and once in Poland
  with troops go too far.
- **29 Aug 1716, Manteuffel to Flemming** (03-0390): a stormy interview; Prussia has changed its old maxims since
  Frederick William came to the throne; Manteuffel kept his "grand sang-froid" though left "froid comme de la glace et
  tremblant des pieds [e]t des [m]ains".
- **5 Sept 1716, Loss to Wackerbarth** (04-0096): the Czar approves his ambassador's work with the confederates and
  orders troops from Petersburg, Smolensk and Riga at the ambassador's request.
- **13 Oct 1716, Manteuffel to Loss** (04-0248): numbered arguments on Rügen and Stralsund, the Czar as ally, the Danes
  leaving the league; the Czar wants to keep an army corps in Germany.

## Who read what before us

- **Flemming's and Manteuffel's offices** (1716) enciphered and copied this correspondence. Contemporary clear versions of both May dispatches survive on separate folios in the same volume.
- **Dr. Feldman, Kraków, 1925** worked out the key (the slip, file 0004): its letter table and five codes are the
  core of `key/key_v1.tsv`. Probably the Polish historian Józef Feldman (1899-1946), who worked in the Dresden archive in
  the mid-1920s and published on Augustus II and the Tarnogród confederation (inferred; the slip gives only "Dr.
  Feldman"). Whether he read these letters is not known: his study that uses Loc. 695 ("Geneza konfederacji
  tarnogrodzkiej", Kwartalnik Historyczny 42, 1928) cites Manteuffel's memorial of May 1715 and Flemming to Werthern,
  1 Oct 1716, and no cipher.
- **The project (Daniel Bourdeau), 19 Dec 2026, PR #2838** built key v2 and re-made the eight older readings with it. The
  test, the two September letters and key v3 of 26 Dec 2026 (Andrew Beling, with AI agents) start from that key.
- **Printed and online prior art searched, nothing found** (3-5 Dec 2026): Feldman's works of 1925-1935, the Poznań 1925
  congress volumes (vol. 1 via Polona, vol. 2 via the Wielkopolska Digital Library), Gierowski 1953, Kosińska 1999 and
  2012, Perłakowski, HathiTrust full-text phrase searches, Polish digital libraries; Anne-Simone Rous, "The Keys of
  Diplomacy" (HistoCrypt 2024, DOI 10.58009/aere-perennius0111), read in full: it treats the Flemming-Wackerbarth
  volumes, not Loc. 695, Manteuffel, Loss or 1716. Not searched: Feldman's papers (Jagiellonian University Archive),
  Hinrichs 1971, Biliński's 2025 book on Feldman.
- **DECODE** holds Flemming keys of Loc. 03233/02 transcribed by Anne-Simone Rous and George Lasry, among them one "of
  Flemming with Count of Loss and Count of Nostitz" (record 7856), a Copenhagen key of 1715-1716 "with Daniel Ludolff"
  (7854) and a "Chiffre banal" (7855). Compared with key v1 on their images on 19 Dec 2026 (section Key v2): three
  different tables, none of them this correspondence's key.
- **Upstream, related and different:**
  - lead 2658 (Loc. 00694/10): Dr. Krauske's 1893 table for Manteuffel's reports of 1712-13. Its seven frames were
    seen on 6 Dec 2026: a different table (1 f, 2 e, 3 w, 11 k, 13 m, 20 b, 25 a, 28 t, against key v1's 1-10 nulls,
    11 a, 13 a, 20 c, 25 d, 28 e).
  - `targets/wackerbarth1717` (Brice Dudout) and lead 1663: the Flemming-Wackerbarth key of 1715-1717 and Flemming's
    letters of 1717 to London; other tables. Brice Dudout's note on issue #357 identified the period table
    Loc. 00675/10 file 0080 ("Chiffre banal"), used in 1717. Our round 4 found that the 1717-1718 cipher items of
    Loc. 00695/05-07 (a Manteuffel letter of 19 Oct 1717 and Poniatowski to Kirchmann, 24 Sept 1718) are in that table,
    not in key v1: a pointer only, not part of this target.

## Escalation

- [x] siblings: every frame of Loc. 00695/01-07 (2,605 files) screened with text recognition for lines of figures and grouped into about 91 items (round 2); 695/01-02 (1714-15) have no cipher, 695/03-04 hold about 64 items in key v1 where tested, 695/05-07 are in other keys. DECODE record names 7530-7900 scanned: Flemming keys 7854-7856 found and opened on 19 Dec 2026 (other tables, section Key v2).
- [x] clear-pages: no clear copy or decipherment of any of the eight letters read here found in 695/03-04; the two copies of Loss's letter of 15 Aug 1716 compared with each other (control 4 above); found since: the contemporary clear copy and interlinear glosses of Loss to Manteuffel, 25 Aug 1716 (695/04 ff. 25-27, PR #1666), which give 203, 195, 137, 96 and 100, and the clear copies of the May dispatches (279, 288, 131, 160); all now in key v2.
- [x] known-keys: the 1925 slip (used); Krauske's 1893 table, Loc. 00694/10 (seen 6 Dec 2026, a different table); the period table Loc. 00675/10 file 0080 (the 1717-18 key, not this one); the other tables of Loc. 00675/10 fetched but not screened by eye; DECODE 7854, 7855 and 7856 opened through de-crypt.org and read on their images, 19 Dec 2026: three different tables.
- [x] print: Feldman 1925-1935, the Poznań 1925 congress volumes, Gierowski, Kosińska, Perłakowski, HathiTrust phrase searches, Polish digital libraries, Rous 2024: no reading of these letters; Tomokiyo and Lasry's lists have no Manteuffel or Flemming entry (upstream lead 2658 vetting, 16 Nov 2026).
- [x] key-rebuild: the second alphabet completed from the training letter (111-126) and frozen (5 Dec 2026); key v2 (19 Dec 2026): x 96-99, y 100-102, z 103-106, 127-130 v x y z, the null rule for 500 and above, and seven codes from contemporary clear copies (section Key v2; held-out test passed 26 Dec 2026); key v3 (26 Dec 2026): 11 null, 19 b, 92 w, tested on seven places of the letter of 11 Sept 1716. The other codes have no value in any key or clear copy found.
- [x] retry: every passage decoded with the frozen key; the 32 doubtful groups of 03-0147, 04-0096 and 04-0248 retried on the image by a blind reading (6 Dec 2026): 25 settled, 7 left unsettled. 19 Dec 2026: all eight readings regraded with key v2 and 36 doubtful groups settled on the decode (24 doubts and 12 hook forms) (Transcription doubts); the remaining groups need the images, which this session could not reach.

## Remaining gaps

- Other cipher items of Loc. 00695/03-04 (695/04 files 0103-0108, 0111R-0116 and 0120-0142, Sept 1716; the German papers of 695/03 files 0365-0367, 0370-0376 and 0378R-0379) - blocker: workable; key v3 reads every item tried and the images are held locally; transcription is the only cost. The letters of 10 and 11 Sept (0109R-0111L, 0117R-0119R) are read (04-0109, 04-0117).
- The letters of 10 and 11 Sept 1716: 8 and 3 codes with no value; 31 and 19 doubtful groups (all under Transcription doubts), 19 and 14 of them with one shape that makes sense - blocker: no-key-material for the codes; illegible for the groups; a better image would settle them.
- The rest of the 7 June 1716 enclosures (files 0146, 0148-0149) and files 0392-0396 after the 29 Aug Duplicat - blocker: workable; same key, same image block (19 Dec 2026). The Duplicat's files 0387-0389 hold the body of the 29 Aug letter read from the original in `manteuffel-aug1716b/` (03-0356); they were not transcribed.
- 48 = k and 93-95 = w, proposed with key v3, not met in a newly transcribed letter - blocker: workable; test them on the next letters of 695/04.
- Name codes with no value: in the eight readings 135, 159, 175, 176, 177, 207, 214, 215, 226, 280, 287 and 488 (12 codes, 18 occurrences; 177 the Emperor and 214 Sweden are contextual guesses); in the other papers of this folder also 143, 150, 162, 167, 168, 169, 194, 200, 283, 284, 365, 424, 445, 449, 474, 480, 481 and 485 - blocker: no-key-material; the 1925 slip names five codes, DECODE 7854-7856 are other tables, and no clear copy of the passages that use them has been found.
- About 60 words of the older readings where the key gives a wrong or missing letter for a group read with certainty (app[r]ouve for q, the clerk's omissions in ma[l]gré, Vi[r]mond) - blocker: open-codes; the pattern that a wrong key value would explain was found and corrected (key v3: 11 null, 19 b, 92 w; 48 k and 93-95 w proposed); the rest are scattered and look like clerk's slips (each could still be looked at on the image).
- 9 doubtful groups of the older readings left after the image checks (03-0139 run 3 {31|?} and run 4 {46-struck}, 03-0147 runs 9 and 12 {?}, 03-0331 runs 8 and 10 {?}, 04-0096 run 5 {120|129}, 04-0248 run 13 {68|66|60}, where only one reader gave 66, and 03-0390 run 3 {80|800}, where 800 makes sense) - blocker: illegible; blots or overwriting, or the shape that fits is in only one reader's transcription.
- The readings in `may/`, `july/`, `september/`, `loss-aug1716/`, `manteuffel-aug1716/` and `loss-25aug1716/` are not re-read with key v3 and not counted on the read bar (the four counted papers of `manteuffel-aug1716b/` were re-made with key v3 on 26 Dec 2026; 03-0377 stays decoded, not read) - blocker: workable; their frozen decryptions are kept as they are; a v3 decryption beside each and a count are the next step.
- Two groups of the 20 Aug Duplicat left open in `manteuffel-aug1716b/` (run 4 {107|102}, run 8 {87|82}) that its first copy (files 0295-0302, transcribed once, blind) gives as 107 and 87 - blocker: illegible; listed, not applied, because the settled file was frozen before the collation.
- 26 groups of the five papers of `manteuffel-aug1716b/` left open after settlement on the image (23 where the two readers disagreed, 3 that both marked doubtful), and 2 illegible under later strokes (`manteuffel-aug1716b/transcription/settlement/decisions.tsv`) - blocker: illegible; most lie under the later pen strokes and bars or are overwritten. (12 of the words they affect in the four counted papers have one shape that makes sense; section Doubtful signs)

Not a gap of this target: the Loc. 00695/05 (Dec 1716-Jan 1717) items of "131" are not in key v1. Andrew Beling (PR
#1618) found them in DECODE key R5075 with its struck-number cancel rule; split at review into `targets/kirchmann1717`.

## Transcription doubts

Every passage was transcribed twice: A by the lead agent before decoding, B by an AI helper that never saw the key or
A (`transcription/raw/`). Groups the two did not agree on, and that were not settled on the image, are kept as
`{a|b}` in the settled files and left unread by the decoder; the reading marks any value it takes for them. One line
per doubtful group:

25 of the 32 doubtful groups of 03-0147, 04-0096 and 04-0248 were settled on 6 Dec 2026 by a blind reading of image
crops (the AI reader saw no key, decryption, transcription or earlier call), under a rule written and hashed before any
crop was made: a group is settled when the blind reading is sure or likely and matches A or B. Rule, crops index,
blind readings and the frozen settled list (sha256 c457099e9a06a42d42ec9afb1e47b757a90bc703ed7310aede4d962a6b8912ef)
are kept in the project's working folder; the crops derive from the archive's images and are not included. This came
after the round-2 tests, which are not re-scored. Four settled groups give a letter the reading did not want and stay
marked corrections: 03-0147 run 4 group 1 (120 = o before code 215), 04-0096 run 1 group 45 (94 = v where "a fait" is
read; probably the clerk's slip, inferred), 04-0096 run 4 group 72 (62 = n after "Smolesk"), 04-0248 run 12 group 24
(67 = o in "Suédos", no i). 04-0248 run 13 group 12 is now {68|66|60}: the blind reading gave 60.

On 19 Dec 2026 (key v2) 24 doubtful groups were settled on the decode where the transcribers' own alternatives include a value that gives the letter the word wants and the others give none, or where every alternative gives the same letter or value; and the 12 hook forms of 03-0139 that the round-3 rule had settled as 61 were read as 67 (lines below; the round-3 rule took 61 from one hook form in 0138L where n is wanted, in "Virmond"). The images could not be reached from this session, so no group was looked at again; a group where a blind reading gave a third value (04-0248 run 13 group 12, 60) was left. These settlements come after every test and change no test figure.

- 03-0139 run 1 group 97: hook form "6r", {67|61} in both transcriptions, settled as 61 by the round-3 rule; read: 67 (o), settled 19 Dec 2026; checked: image (both readers saw the hook form), decode (every one of the 12 hook forms in this letter stands where o is wanted; with 61 none gives a word)
- 03-0139 run 2 group 45: hook form "6r", {67|61} in both transcriptions, settled as 61 by the round-3 rule; read: 67 (o), settled 19 Dec 2026; checked: image (both readers saw the hook form), decode (every one of the 12 hook forms in this letter stands where o is wanted; with 61 none gives a word)
- 03-0139 run 3 group 116: hook form "6r", {67|61} in both transcriptions, settled as 61 by the round-3 rule; read: 67 (o), settled 19 Dec 2026; checked: image (both readers saw the hook form), decode (every one of the 12 hook forms in this letter stands where o is wanted; with 61 none gives a word)
- 03-0139 run 3 group 24: hook form "6r", {67|61} in both transcriptions, settled as 61 by the round-3 rule; read: 67 (o), settled 19 Dec 2026; checked: image (both readers saw the hook form), decode (every one of the 12 hook forms in this letter stands where o is wanted; with 61 none gives a word)
- 03-0139 run 3 group 113: hook form "6r", {67|61} in both transcriptions, settled as 61 by the round-3 rule; read: 67 (o), settled 19 Dec 2026; checked: image (both readers saw the hook form), decode (every one of the 12 hook forms in this letter stands where o is wanted; with 61 none gives a word)
- 03-0139 run 4 group 35: hook form "6r", {67|61} in both transcriptions, settled as 61 by the round-3 rule; read: 67 (o), settled 19 Dec 2026; checked: image (both readers saw the hook form), decode (every one of the 12 hook forms in this letter stands where o is wanted; with 61 none gives a word)
- 03-0139 run 4 group 63: hook form "6r", {67|61} in both transcriptions, settled as 61 by the round-3 rule; read: 67 (o), settled 19 Dec 2026; checked: image (both readers saw the hook form), decode (every one of the 12 hook forms in this letter stands where o is wanted; with 61 none gives a word)
- 03-0139 run 5 group 48: hook form "6r", {67|61} in both transcriptions, settled as 61 by the round-3 rule; read: 67 (o), settled 19 Dec 2026; checked: image (both readers saw the hook form), decode (every one of the 12 hook forms in this letter stands where o is wanted; with 61 none gives a word)
- 03-0139 run 10 group 25: hook form "6r", {67|61} in both transcriptions, settled as 61 by the round-3 rule; read: 67 (o), settled 19 Dec 2026; checked: image (both readers saw the hook form), decode (every one of the 12 hook forms in this letter stands where o is wanted; with 61 none gives a word)
- 03-0139 run 10 group 34: hook form "6r", {67|61} in both transcriptions, settled as 61 by the round-3 rule; read: 67 (o), settled 19 Dec 2026; checked: image (both readers saw the hook form), decode (every one of the 12 hook forms in this letter stands where o is wanted; with 61 none gives a word)
- 03-0139 run 12 group 83: hook form "6r", {67|61} in both transcriptions, settled as 61 by the round-3 rule; read: 67 (o), settled 19 Dec 2026; checked: image (both readers saw the hook form), decode (every one of the 12 hook forms in this letter stands where o is wanted; with 61 none gives a word)
- 03-0139 run 12 group 52: hook form "6r", {67|61} in both transcriptions, settled as 61 by the round-3 rule; read: 67 (o), settled 19 Dec 2026; checked: image (both readers saw the hook form), decode (every one of the 12 hook forms in this letter stands where o is wanted; with 61 none gives a word)
- 03-0139 run 3 group 28 (file 0140L): {76|46}; read: 76 (r), settled 19 Dec 2026 on the decode; checked: image (settle rules written before decoding), decode (76 gives r, which the word wants; 46 gives i)
- 03-0139 run 3 group 34 (file 0140L): {87|77}; read: 77 (r), settled 19 Dec 2026 on the decode; checked: image (settle rules written before decoding), decode (77 gives r, which the word wants; 87 gives t)
- 03-0139 run 3 group 73 (file 0140L): {54|?}; read: 54 (l), settled 19 Dec 2026 on the decode; checked: image (settle rules written before decoding), decode (54 gives l, which the word wants; ? gives nothing (unread by one transcriber))
- 03-0139 run 3 group 107 (file 0140L): {31|?}; read: unread (a hole in the reading); checked: image (settle rules written before decoding), decode (left unread)
- 03-0139 run 3 group 25 (file 0140R): {49|46}; read: 46 (i), settled 19 Dec 2026 on the decode; checked: image (settle rules written before decoding), decode (46 gives i, which the word wants; 49 gives k)
- 03-0139 run 4 group 29 (file 0140R): {46-struck}; read: unread (a hole in the reading); checked: image (settle rules written before decoding), decode (left unread)
- 03-0139 run 4 group 117 (file 0141L): {22|?}; read: 22 (c), settled 19 Dec 2026 on the decode; checked: image (settle rules written before decoding), decode (22 gives c, which the word wants; ? gives nothing (unread by one transcriber))
- 03-0139 run 5 group 36 (file 0141R): {84|64}; read: 64 (o), settled 19 Dec 2026 on the decode; checked: image (settle rules written before decoding), decode (64 gives o, which the word wants; 84 gives t)
- 03-0147 run 9 group 5 (file 0147R): {?}; read: unread (a hole in the reading); checked: image (blind reading 6 Dec 2026, left unsettled), decode (left unread)
- 03-0147 run 12 group 2 (file 0147R): {?}; read: unread (a hole in the reading); checked: image (blind reading 6 Dec 2026, left unsettled), decode (left unread)
- 03-0313 run 2 group 21 (file 0313R): {123|122}; read: 123 (r), settled 19 Dec 2026 on the decode; checked: image (left doubtful after settling), decode (123 gives r, which the word wants; 122 gives q)
- 03-0313 run 5 group 22 (file 0313R): {158|156}; read: 158 (code "Pologne"), settled 19 Dec 2026 on the decode; checked: image (left doubtful after settling), decode (158 gives code "Pologne", which the word wants; 156 gives a number with no value)
- 03-0313 run 6 group 28 (file 0313R): {101|102}; read: 101 (y), settled 19 Dec 2026 on the decode; checked: image (left doubtful after settling), decode (every reading of the group gives y)
- 03-0313 run 6 group 34 (file 0313R): {67|61}; read: 67 (o), settled 19 Dec 2026 on the decode; checked: image (left doubtful after settling), decode (67 gives o, which the word wants; 61 gives n)
- 03-0313 run 6 group 38 (file 0313R): {67|61}; read: 67 (o), settled 19 Dec 2026 on the decode; checked: image (left doubtful after settling), decode (67 gives o, which the word wants; 61 gives n)
- 03-0331 run 1 group 21 (file 0331R): {38|58|30}; read: 38 (g), settled 19 Dec 2026 on the decode; checked: image (zoomed crops), decode (38 gives g, which the word wants; 58 gives m; 30 gives e)
- 03-0331 run 1 group 22 (file 0331R): {88|48}; read: 88 (u), settled 19 Dec 2026 on the decode; checked: image (zoomed crops), decode (88 gives u, which the word wants; 48 gives i)
- 03-0331 run 2 group 6 (file 0331R): {64|68}; read: 68 (p), settled 19 Dec 2026 on the decode; checked: image (zoomed crops), decode (68 gives p, which the word wants; 64 gives o)
- 03-0331 run 4 group 32 (file 0331R): {70|30}; read: 30 (e), settled 19 Dec 2026 on the decode; checked: image (zoomed crops), decode (30 gives e, which the word wants; 70 gives p)
- 03-0331 run 4 group 42 (file 0331R): {54|57}; read: 57 (m), settled 19 Dec 2026 on the decode; checked: image (zoomed crops), decode (57 gives m, which the word wants; 54 gives l)
- 03-0331 run 5 group 22 (file 0332L): {64|68}; read: 68 (p), settled 19 Dec 2026 on the decode; checked: image (zoomed crops), decode (68 gives p, which the word wants; 64 gives o)
- 03-0331 run 8 group 20 (file 0332L): {?}; read: unread (a hole in the reading); checked: image (zoomed crops), decode (left unread)
- 03-0331 run 9 group 3 (file 0332L): {64|67}; read: 64 (o), settled 19 Dec 2026 on the decode; checked: image (zoomed crops), decode (every reading of the group gives o)
- 03-0331 run 10 group 20 (file 0332L): {?}; read: unread (a hole in the reading); checked: image (zoomed crops), decode (left unread)
- 03-0331 run 10 group 42 (file 0332L): {23|28|25}; read: 25 (d), settled 19 Dec 2026 on the decode; checked: image (zoomed crops), decode (25 gives d, which the word wants; 23 gives c; 28 gives e)
- 03-0390 run 3 group 14 (file 0390R): {80|800}; read: 800 (a null), marked as doubtful and a hole in the count; checked: image (left doubtful after settling), decode (800 gives nothing and leaves *de la part*; 80 gives s, no word)
- 03-0390 run 10 group 5 (file 0391L): {5 5|55}; read: 55 (l), settled 19 Dec 2026 on the decode; checked: image (left doubtful after settling), decode (55 gives l, which the word wants; 5 5 gives two groups (a null, a null))
- 03-0390 run 18 group 44 (file 0391R): {5 6|56}; read: 56 (m), settled 19 Dec 2026 on the decode; checked: image (left doubtful after settling), decode (56 gives m, which the word wants; 5 6 gives two groups (a null, a null))
- 04-0096 run 2 group 19 (file 0096R): {7|3}; read: 7 (a null), settled 19 Dec 2026 on the decode; checked: image (blind reading 6 Dec 2026, left unsettled), decode (every reading of the group gives a null)
- 04-0096 run 5 group 86 (file 0096R): {120|129}; read: unread (a hole in the reading); checked: image (blind reading 6 Dec 2026, left unsettled), decode (left unread)
- 04-0248 run 5 group 37 (file 0248R): {47|45}; read: 47 (i), settled 19 Dec 2026 on the decode; checked: image (blind reading 6 Dec 2026, left unsettled), decode (every reading of the group gives i)
- 04-0248 run 13 group 12 (file 0248R): {68|66|60}; read: unread (a hole in the reading); checked: image (blind reading 6 Dec 2026, left unsettled), decode (left unread)
- 04-0248 run 15 group 21 (file 0248R): {62|61}; read: 62 (n), settled 19 Dec 2026 on the decode; checked: image (blind reading 6 Dec 2026, left unsettled), decode (every reading of the group gives n)

**The letters of 10 and 11 September and the five papers of `manteuffel-aug1716b/` (26 Dec 2026).** At each of these places
the writing is unclear. The braces hold the shapes the image leaves open; A and B are the two transcriptions, both
made before decoding (`transcription/raw/`, `manteuffel-aug1716b/transcription/raw/`; for `manteuffel-aug1716b/` reader A knew
key v1, reader B did not); the settlements are in
`transcription/settlement/` and `manteuffel-aug1716b/transcription/settlement/`. Values are those of key v3. One further group of
04-0109 (run 16 group 18) and the blots of 03-0356 are struck out and illegible.

- {77|17} (04-0109 run 3 group 75, file 0109R) - read: 77 in *o[r]dres*, marked as doubtful; checked: image, decode; blind reader A 77 or 17, B 77 or 17; 77 gives r; 17 gives b; no other shape gives a word; counted with context only
- {36|26} (04-0109 run 3 group 104, file 0109R) - read: 36 in *Dorflin[g]*, marked as doubtful; checked: image, decode; blind reader A 26 or 36, B 36; 36 gives g; 26 gives d; no other shape gives a word; counted with context only
- {89|80} (04-0109 run 5 group 5, file 0109R) - read: 80 in *tre[s]*, marked as doubtful; checked: image, decode; blind reader A 89 or 80, B 89 or 80; 89 gives u; 80 gives s; no other shape gives a word; counted with context only
- {61|67} (04-0109 run 6 group 49, file 0109R) - read: 61 in *informatio[n]*, marked as doubtful; checked: image, decode; blind reader A 61 or 67, B 61 or 67; 61 gives n; 67 gives o; no other shape gives a word; counted with context only
- {123|128} (04-0109 run 8 group 6, file 0109R) - read: open in *qu'[o]n*; checked: image, decode; blind reader A 123 or 128, B 123 or 120; 123 gives r; 128 gives x; 120 gives o; the word wants o, which only B's 120 gives, and the third reader excluded a 0 on the image; a hole in both counts
- {?} (04-0109 run 8 group 42, file 0109R) - read: open in *qu[?]erelle*; checked: image, decode; blind reader A 2 or 3, B not legible; 2 gives a null; 3 gives a null; under a pencil line; a null, as A's shapes give, would leave *querelle*; a hole in both counts
- {61|67} (04-0109 run 8 group 60, file 0109R) - read: 61 in *conditio[n]*, marked as doubtful; checked: image, decode; blind reader A 61 or 67, B 61; 61 gives n; 67 gives o; no other shape gives a word; counted with context only
- {61|64|67} (04-0109 run 8 group 68, file 0109R) - read: 61 in *me[n]ageassent*, marked as doubtful; checked: image, decode; blind reader A 61 or 67, B 64, 61 or 67; 61 gives n; 64 gives o; 67 gives o; no other shape gives a word; counted with context only
- {31|51} (04-0109 run 9 group 31, file 0109R) - read: 31 in *d'[é]crire*, marked as doubtful; checked: image, decode; blind reader A 31 or 51, B 31; 31 gives e; 51 gives k; no other shape gives a word; counted with context only
- {101|107} (04-0109 run 11 group 21, file 0110L) - read: 101 in *Gniasdowsk[y]*, marked as doubtful; checked: image, decode; blind reader A 101 or 107, B 101 or 107; 101 gives y; 107 gives a; no other shape gives a word, but this is a name; counted with context only
- {28|78} (04-0109 run 12 group 6, file 0110L) - read: 28 in *r[e]pressailles*, marked as doubtful; checked: image, decode; blind reader A 28 or 78, B 28 or 78; 28 gives e; 78 gives r; no other shape gives a word; counted with context only
- {61|67} (04-0109 run 13 group 10, file 0110L) - read: 67 in *pouv[o]it*, marked as doubtful; checked: image, decode; blind reader A 67 or 61, B 61 or 67; 61 gives n; 67 gives o; no other shape gives a word; counted with context only
- {95|15|55|65} (04-0109 run 14 group 35, file 0110L) - read: 55 in *ce[l]a*, marked as doubtful; checked: image, decode; blind reader A 95 or 15, B 55 or 65; 95 gives v; 15 gives a; 55 gives l; 65 gives o; the shape that fits is only B's; a hole in both counts
- {12|72} (04-0109 run 16 group 23, file 0110L) - read: 12 in *p[a]rler*, marked as doubtful; checked: image, decode; blind reader A 12, B 12 or 72; 12 gives a; 72 gives q; no other shape gives a word; counted with context only
- {122|22} (04-0109 run 19 group 2, file 0110L) - read: 122 in *[q]ue*, marked as doubtful; checked: image, decode; blind reader A 122 or 22, B 122; 122 gives q; 22 gives c; no other shape gives a word; counted with context only
- {120|20} (04-0109 run 22 group 2, file 0110R) - read: 120 in *p[o]ur*, marked as doubtful; checked: image, decode; blind reader A 120 or 20, B 120; 120 gives o; 20 gives c; no other shape gives a word; counted with context only
- {79|77|71} (04-0109 run 23 group 26, file 0110R) - read: open in *m[e]ttent*; checked: image, decode; blind reader A 79 or 71, B 77 or 79; 79 gives r; 77 gives r; 71 gives p; the word wants e, which no shape gives; a hole in both counts
- {90|70} (04-0109 run 24 group 14, file 0110R) - read: 90 in *nourrit[u]re*, marked as doubtful; checked: image, decode; blind reader A 10 or 70, B 90 or 80; 90 gives u; 70 gives p; 10 gives a null; 80 gives s; the shape that fits is only B's; a hole in both counts
- {67|64} (04-0109 run 25 group 9, file 0111L) - read: 67 or 64 in *av[o]it*, marked as doubtful; checked: image, decode; blind reader A 64 or 67, B 67; 67 gives o; 64 gives o; both shapes give the same letter; counted with context only
- {22|27} (04-0109 run 25 group 16, file 0111L) - read: 27 in *[d]es*, marked as doubtful; checked: image, decode; blind reader A 22, B 27; 22 gives c; 27 gives d; the shape that fits is only B's; a hole in both counts
- {61|67} (04-0109 run 25 group 31, file 0111L) - read: 67 in *propositi[o]ns*, marked as doubtful; checked: image, decode; blind reader A 61 or 67, B 67 or 61; 61 gives n; 67 gives o; no other shape gives a word; counted with context only
- {09|69} (04-0109 run 25 group 36, file 0111L) - read: 69 in *[p]aix*, marked as doubtful; checked: image, decode; blind reader A 69 or 09, B 09 or 69; 09 gives a null; 69 gives p; no other shape gives a word; counted with context only
- {126|26} (04-0109 run 25 group 61, file 0111L) - read: open in *au[...]*; checked: image, decode; blind reader A 26 or not legible, B 126; 126 gives u; 26 gives d; the word is not recovered with either; a hole in both counts
- {82|42} (04-0109 run 25 group 76, file 0111L) - read: open in *Stet[ti]n*; checked: image, decode; blind reader A 82 or 42, B 82 or 42; 82 gives s; 42 gives h; the name wants t or i, which no shape gives; a hole in both counts
- {61|67} (04-0109 run 25 group 88, file 0111L) - read: open in *[p]ais*; checked: image, decode; blind reader A 61 or 67, B 61 or 67; 61 gives n; 67 gives o; the word wants p, which no shape gives; a hole in both counts
- {5|15} (04-0109 run 25 group 119, file 0111L) - read: 15 in *[après]*, marked as doubtful; checked: image, decode; blind reader A 5 or 15, B 5; 5 gives a null; 15 gives a; the shape that fits is only A's, and the next groups still give no r; a hole in both counts
- {53|57} (04-0109 run 25 group 139, file 0111L) - read: 53 in *fami[l]le*, marked as doubtful; checked: image, decode; blind reader A 53 or 57, B 53 or 57; 53 gives l; 57 gives m; no other shape gives a word; counted with context only
- {28|68|78} (04-0109 run 25 group 147, file 0111L) - read: 28 in *royal[e]*, marked as doubtful; checked: image, decode; blind reader A 28 or 68, B 28 or 78; 28 gives e; 68 gives p; 78 gives r; no other shape gives a word; counted with context only
- {113|112} (04-0109 run 29 group 4, file 0111L) - read: 113 in *re[g]iment*, marked as doubtful; checked: image, decode; blind reader A 112 or 113, B 113; 113 gives g; 112 gives f; no other shape gives a word; counted with context only
- {480|400} (04-0109 run 31 group 1, file 0111L) - read: open in *[?] ou [481]*; checked: image, decode; blind reader A 480 or 400, B 480 or 400; 480 gives no value; 400 gives no value; a code either way, not in the key; a hole in both counts
- {61|64|67} (04-0109 run 33 group 20, file 0111L) - read: 81 in *homme[s]*, marked as doubtful; checked: image, decode; blind reader A 61 or 81, B 61 or 64; 61 gives n; 64 gives o; 67 gives o; 81 gives s; the shape that fits is only A's, and the third reader excluded an 8 on the image; a hole in both counts
- {60|62} (04-0117 run 14 group 46, file 0117R) - read: 60 or 62 in *puisse[n]t*, marked as doubtful; checked: image, decode; blind reader A 60 or 62, B 60; 60 gives n; 62 gives n; both shapes give the same letter; counted with context only
- {77|177} (04-0117 run 20 group 7, file 0118L) - read: 77 in *nourri[r]*, marked as doubtful; checked: image, decode; blind reader A 77, B 177 or 77; 77 gives r; 177 gives no value; no other shape gives a word; counted with context only
- {79|74} (04-0117 run 22 group 47, file 0118L) - read: 74 in *des[q]uels*, marked as doubtful; checked: image, decode; blind reader A 79 or 74, B 79 or 74; 79 gives r; 74 gives q; no other shape gives a word; counted with context only
- {20|30} (04-0117 run 28 group 35, file 0118R) - read: 30 in *tromp[e]rions*, marked as doubtful; checked: image, decode; blind reader A 30 or 20, B 30 or 20; 20 gives c; 30 gives e; no other shape gives a word; counted with context only
- {1000|100} (04-0117 run 31 group 27, file 0118R) - read: 100 in *mo[y]en*, marked as doubtful; checked: image, decode; blind reader A 1000 or 100, B 100; 1000 gives a null; 100 gives y; no other shape gives a word; counted with context only
- {65|63} (04-0117 run 33 group 8, file 0118R) - read: 63 in *éloig[n]é*, marked as doubtful; checked: image, decode; blind reader A 63 or 65, B 63; 65 gives o; 63 gives n; no other shape gives a word; counted with context only
- {39|79} (04-0117 run 34 group 21, file 0118R) - read: 79 in *mêle[r]*, marked as doubtful; checked: image, decode; blind reader A 79, B 79 or 39; 39 gives g; 79 gives r; no other shape gives a word; counted with context only
- {12|42} (04-0117 run 34 group 25, file 0118R) - read: 12 in *[a]ffaires*, marked as doubtful; checked: image, decode; blind reader A 12 or 42, B 12 or 42; 12 gives a; 42 gives h; no other shape gives a word; counted with context only
- {67|69} (04-0117 run 35 group 20, file 0118R) - read: 67 in *n[o]us*, marked as doubtful; checked: image, decode; blind reader A 67, B 69; 67 gives o; 69 gives p; the shape that fits is only A's; a hole in both counts
- {30|20} (04-0117 run 42 group 34, file 0119L) - read: 30 in *[é]tats*, marked as doubtful; checked: image, decode; blind reader A 30 or 20, B 30; 30 gives e; 20 gives c; no other shape gives a word; counted with context only
- {424|124} (04-0117 run 44 group 77, file 0119L) - read: 424 in *[424]*, marked as doubtful; checked: image, decode; blind reader A 424 or 124, B 424 or 124; 424 gives no value; 124 gives s; taken as the place code after "arrêtées à"; the code is not in the key; a hole in both counts
- {30|20} (04-0117 run 46 group 2, file 0119L) - read: 30 in *d[e]mandois*, marked as doubtful; checked: image, decode; blind reader A 30 or 20, B 20; 30 gives e; 20 gives c; the shape that fits is only A's; a hole in both counts
- {67|61} (04-0117 run 50 group 11, file 0119L) - read: 61 in *regime[n]ts*, marked as doubtful; checked: image, decode; blind reader A 61, B 67 or 61; 67 gives o; 61 gives n; no other shape gives a word; counted with context only
- {29|39|79} (04-0117 run 56 group 39, file 0119L) - read: 29 in *qu[e]stion*, marked as doubtful; checked: image, decode; blind reader A 79, B 29 or 39; 29 gives e; 39 gives g; 79 gives r; the shape that fits is only B's; a hole in both counts
- {60|40} (04-0117 run 56 group 111, file 0119L) - read: 60 in *[n]'eut*, marked as doubtful; checked: image, decode; blind reader A 60 or 40, B 60; 60 gives n; 40 gives h; no other shape gives a word; counted with context only
- {115|118} (04-0117 run 59 group 8, file 0119L) - read: 115 in *part[i]culier*, marked as doubtful; checked: image, decode; blind reader A 115 or 118, B 115; 115 gives i; 118 gives m; no other shape gives a word; counted with context only
- {30|36} (04-0117 run 60 group 18, file 0119L) - read: 30 in *susm[e]ntionez*, marked as doubtful; checked: image, decode; blind reader A 36 or 30, B 30; 30 gives e; 36 gives g; no other shape gives a word; counted with context only
- {30|20} (04-0117 run 61 group 45, file 0119L) - read: 30 in *un[e]*, marked as doubtful; checked: image, decode; blind reader A 30, B 20 or 30; 30 gives e; 20 gives c; no other shape gives a word; counted with context only
- {62|61} (04-0117 run 66 group 129, file 0119R) - read: 67 in *p[o]ur*, marked as doubtful; checked: image, decode; blind reader A 62, B 67; 62 gives n; 61 gives n; 67 gives o; the shape that fits is only B's, and the third reader excluded a 7 on the image; a hole in both counts
- {66|62} (03-0321 run 2 group 4, file 0322L) - read: 66 in *n[o]us*, marked as doubtful; checked: image, decode; blind reader A 66, B 62; 66 gives o; 62 gives n; the shape that fits is only A's; a hole in both counts
- {107|102} (03-0321 run 4 group 7, file 0322R) - read: 107 in *d'[ap]parences*, marked as doubtful; checked: image, decode, transcription; blind reader A 107, B 107 or 102; 107 gives a; 102 gives y; the first copy of the letter has 107 here; counted with context only
- {87|82} (03-0321 run 8 group 28, file 0323L) - read: 87 in *don[t]*, marked as doubtful; checked: image, decode, transcription; blind reader A 87, B 87 or 82; 87 gives t; 82 gives s; the first copy of the letter has 87 here; counted with context only
- {87|81} (03-0321 run 9 group 5, file 0323R) - read: 81 in *e[s]t*, marked as doubtful; checked: image, decode; blind reader A 87 or 81, B 81 or 87; 87 gives t; 81 gives s; no other shape gives a word; counted with context only
- {100|700} (03-0356 run 1 group 22, file 0356R) - read: 700 in *exclusion[?]*, marked as doubtful; checked: image, decode; blind reader A 100, B 700; 100 gives y; 700 gives a null; nothing is wanted here; the shape that fits is only B's; a hole in both counts
- {3|5} (03-0356 run 3 group 38, file 0356R) - read: 3 or 5 in *c[o]ntre*, marked as doubtful; checked: image, decode; blind reader A 5, B 3 or 5; 3 gives a null; 5 gives a null; both shapes are nulls, and *contre* stands without the group; counted with context only
- {86|88} (03-0356 run 9 group 4, file 0357L) - read: 86 in *cha[te]auneuf*, marked as doubtful; checked: image, decode; blind reader A 86 or 89, B 86 or 88; 86 gives t; 88 gives u; 89 gives u; 86 gives the t of the name, which still lacks its e; a hole in both counts
- {26|36} (03-0356 run 12 group 7, file 0357R) - read: 56 in *s'ac[com]moder*, marked as doubtful; checked: image, decode; blind reader A 26, B 56 or 36; 26 gives d; 36 gives g; 56 gives m; the shape that fits (m) is only B's; a hole in both counts
- {80|88} (03-0356 run 12 group 31, file 0357R) - read: 80 in *no[s]*, marked as doubtful; checked: image, decode; blind reader A 80, B 80 or 88; 80 gives s; 88 gives u; no other shape gives a word; counted with context only
- {3|8} (03-0356 run 12 group 46, file 0357R) - read: 3 or 8 in *moi[n]s*, marked as doubtful; checked: image, decode; blind reader A 8 or 3, B 3 or 8; 3 gives a null; 8 gives a null; both shapes are nulls, and *moins* stands without the group; counted with context only
- {47|57} (03-0356 run 15 group 1, file 0358L) - read: open in *[r]egiment*; checked: image, decode; blind reader A 47 or 17, B 57 or 17; 47 gives i; 57 gives m; 17 gives b; the word wants r, which no shape gives; a hole in both counts
- ? (03-0356 run 16 group 5, file 0358L) - read: open in *[?]soupcon[s]*; checked: image, decode; blind reader A 1 or 7, B 9 or 7; 1 gives a null; 7 gives a null; 9 gives a null; every shape is a null, and nothing is wanted here; a hole in both counts
- {819|849} (03-0356 run 16 group 15, file 0358L) - read: open in *soupcon[s]*; checked: image, decode; blind reader A 819 or 849, B 89 or 819; 819 gives a null; 849 gives a null; 89 gives u; the word wants s, which no shape gives; a hole in both counts
- {70|30} (03-0356 run 23 group 9, file 0359L) - read: 30 in *l[e]*, marked as doubtful; checked: image, decode; blind reader A 70, B 30 or 70; 70 gives p; 30 gives e; the shape that fits is only B's; a hole in both counts
- {66|68} (03-0356 run 23 group 13, file 0359L) - read: 66 in *tr[o]n[e]*, marked as doubtful; checked: image, decode; blind reader A 66, B 68; 66 gives o; 68 gives p; the shape that fits is only A's; a hole in both counts
- {31|71} (03-0356 run 23 group 16, file 0359L) - read: 31 in *tr[o]n[e]*, marked as doubtful; checked: image, decode; blind reader A 31, B 71 or 74; 31 gives e; 71 gives p; 74 gives q; the shape that fits is only A's; a hole in both counts
- ? (03-0356 run 26 group 22, file 0359R) - read: 12 or 15 in *dav[a]ntage*, marked as doubtful; checked: image, decode; blind reader A 17 or 15, B 12 or 17; 17 gives b; 15 gives a; 12 gives a; a either way, but the two readers do not share a shape that gives it; a hole in both counts
- {89|69} (03-0356 run 30 group 21, file 0359R) - read: 89 in *me[u]t* (m'eût), marked as doubtful; checked: image, decode; blind reader A 89 or 69, B 89 or 69; 89 gives u; 69 gives p; no other shape gives a word; the training letter 03-0390 (run 17) has the same sentence; counted with context only
- {110|118} (03-0356 run 31 group 10, file 0360L) - read: 118 in *com[m]e*, marked as doubtful; checked: image, decode; blind reader A 110 or 118, B 110 or 118; 110 gives d; 118 gives m; no other shape gives a word; counted with context only
- {61|64} (03-0356 run 31 group 31, file 0360L) - read: 61 in *trembla[n]t*, marked as doubtful; checked: image, decode; blind reader A 61, B 61 or 64; 61 gives n; 64 gives o; no other shape gives a word; counted with context only
- {66|86} (03-0363 run 4 group 3, file 0363R) - read: 66 in *n[o]us*, marked as doubtful; checked: image, decode; blind reader A 66 or 68, B 66 or 86; 66 gives o; 86 gives t; 68 gives p; no other shape gives a word; counted with context only
- {70|78} (03-0363 run 4 group 44, file 0363R) - read: 70 in *[p]as*, marked as doubtful; checked: image, decode; blind reader A 70, B 70 or 78; 70 gives p; 78 gives r; no other shape gives a word; counted with context only
- {60|68} (03-0363 run 5 group 54, file 0363R) - read: 60 in *regime[n]ts*, marked as doubtful; checked: image, decode; blind reader A 60, B 66 or 68; 60 gives n; 68 gives p; 66 gives o; the shape that fits is only A's; a hole in both counts
- {64|67} (03-0368 run 2 group 65, file 0368R) - read: 64 or 67 in *n[o]us*, marked as doubtful; checked: image, decode; blind reader A 64, B 67; 64 gives o; 67 gives o; both shapes give the same letter; counted with context only
- {29|89} (03-0377 run 1 group 28, file 0377R) - read: 29 in *accommod[e]ment*, marked as doubtful; checked: image, decode; blind reader A 29, B 89 or 29; 29 gives e; 89 gives u; no other shape gives a word; this paper is decoded, not read, and not counted
- {28|88} (03-0377 run 3 group 23, file 0377R) - read: 28 in *d[e]*, marked as doubtful; checked: image, decode; blind reader A 88 or 28, B 28 or 68; 28 gives e; 88 gives u; 68 gives p; no other shape gives a word; this paper is decoded, not read, and not counted
- {66|68} (03-0377 run 4 group 14, file 0378L) - read: 66 in *soupc[o]n*, marked as doubtful; checked: image, decode; blind reader A 66, B 66 or 68; 66 gives o; 68 gives p; no other shape gives a word; this paper is decoded, not read, and not counted
- {126|128} (03-0377 run 9 group 5, file 0378L) - read: 126 in *cond[u]ite*, marked as doubtful; checked: image, decode; blind reader A 126 or 128, B 126 or 128; 126 gives u; 128 gives x; no other shape gives a word; this paper is decoded, not read, and not counted
- {279|274} (03-0377 run 9 group 28, file 0378L) - read: 279 in *[?]*, marked as doubtful; checked: image, decode; blind reader A 279, B 279 or 274; 279 gives le Czar; 274 gives no value; 279 would be the Tsar in *à l'egard du*; this paper is decoded, not read, and not counted
- {29|24} (03-0377 run 10 group 16, file 0378L) - read: 29 in *fair[e]*, marked as doubtful; checked: image, decode; blind reader A 29, B 29 or 24; 29 gives e; 24 gives d; no other shape gives a word; this paper is decoded, not read, and not counted

## Checks (6 Dec 2026)

- Cold check by an AI agent of ours (Claude Opus 5.5) that built none of the work: every test and decode of rounds 1-3
  rerun twice from clean copies, byte-identical with the records; the FreeTSA receipt verified with `openssl ts
  -verify`; an independent counter gives the same word cover for all nine passages. It found the unmarked departures
  in the round-3 working reading (replaced here), the 156/196 label and a 200-shuffle null (both noted above).
- `scripts/check_reading.py`: every departure marked, all eight readings. `verification/rerun.py`: all as recorded.
- `docs/_check_profile.py flemming1716`: valid. `docs/_check_terms.py`: 0 hits. `docs/_validate.py`: pass.
  `docs/_check_reading.py`: clean-sentence share 0.436 over the readings (weakest 04-0248, 0.326); the readings are
  short cipher runs between clear words, many of them with marked holes.
- Doubtful groups settled by an AI blind reading of image crops (the reader saw no key or earlier reading), 6 Dec
  2026; no person has checked.
- No person has checked the transcriptions or the readings against the images. Several readings rest on one AI
  reader's decision on doubtful groups; these are marked.
- `reading_review`: recorded for every passage by the maintainer review of 5 Dec 2026 (grade B throughout; a model's sentence read of the reading files, not a person's).

## Loss in Copenhagen, 15 September 1716

The 601 active cipher groups on folio 133 describe the generals’ written advice on the proposed landing in Scania and the orders to General Repnin. This copy was enclosed with Manteuffel’s letter of 22 September. The 15 September report has its own [reading, source images and British parallel](september/READING.md) and [replay](september/README.md).

## Loss in Copenhagen, August 1716 (PR #1585, Andrew Beling)

Three chancery copies of Loss's letters, [11 Aug](loss-aug1716/README.md) (Loc. 00695/03 ff. 247r-v), 18 Aug (f. 314v)
and 25 Aug 1716 (Loc. 00695/04 ff. 60v-61r; writer inferred), decoded with key v1 unchanged under a protocol written and
hashed before decoding (order on local file times only; no timestamp, FreeTSA failed). Two blind AI transcriptions per
letter, settled on the image; strict word cover 0.941 (400/425), 0.923 (179/194) and 0.974 (110/113), each above every
one of 1,000 shuffled keys (max 0.660-0.709). At review (9 Dec 2026) `loss-aug1716/verify.py` was rerun with the
pinned lexicon: hashes, decryptions and the three scores as recorded. These are applications of the known key, not held-
out tests of a break, and the strict cover is a dictionary measure, not the read-bar word share, which is not counted for
them (not in `scripts/count.py`). Values outside key v1 (96, 101, 103, 128-130) and name codes 283, 284, 287, 449 are
inferred from context and are holes. The clear French around the cipher was read once and is approximate.

## Loss in Copenhagen, 25 August 1716: two more letters (PR #1666, Andrew Beling)

Two chancery copies of Loss's letters of 25 Aug 1716 in [loss-25aug1716/](loss-25aug1716/README.md), neither the 25 Aug
letter of ff. 60v-61r in `loss-aug1716/`: Loss to Flemming (Loc. 00695/04 f. 46r-v, files 0062R-0063L, the court-martial
in the affair of Kavenac; 78 groups, three AI readers) and Loss to Manteuffel (f. 25r-v, files 0035R-0036L; 281 groups,
two AI readers, the second never saw the key). Key v1 unchanged; protocol and the frozen round-1 scripts hashed and the
manifest hash stamped by DigiCert RFC 3161 (10 Dec 2026 04:06:06 GMT); that the transcriptions came after the stamp rests
on local file times. Strict word cover 0.961 (73/76) and 0.888 (223/251), shuffled maxima 0.725 and 0.676; 1 and 13
groups left unread. Applications of the known key, not held-out tests, and not first decodes: both letters were decoded
by an earlier AI agent of ours on 6 Dec 2026, and this check's reader knew a one-line summary of that result.

The letter to Manteuffel was deciphered at the time: a contemporary hand glossed most runs, and a contemporary clear
copy follows on ff. 26r-27r (files 0037R-0038). The contributor reports that both agree with the decryption and give
**203 = Kniphausen** (four places), **195 = the Prussian court** ("la cour de Berlin", "la Cour de Prusse") and **137 =
"V.E."** (the addressee, Manteuffel; that 137 is his own code is inferred), and a contemporary witness for 96 = x and
100 = y. These values are not added to key v1 and stay holes in the scores. So the clear-pages step below now has one
clear copy of a key-v1 letter. The glosses, the clear copy and the clear French around the cipher were read once, by one
AI reader, and are approximate.

Review (round 33, 10 Dec 2026): `loss-25aug1716/verify.py` rerun with the pinned lexicon (npm
an-array-of-french-words 2.0.0, sha256 75e81515...): the frozen scripts and lexicon match the manifest, both settled
hashes, both decryptions and both scores as recorded. The DigiCert reply verifies against `freeze/MANIFEST.sha256`
(`openssl ts -verify`). The archive's images could not be opened from the review machine (the host is not allowed by
this session's network), so the glosses and the clear copy were not checked at review; they rest on the contributor's
reader. Three settled groups give letters the sense rejects (Flemming r2 g5 81, "gagnsroit"; Manteuffel r17 g27 71, "pt"
for the clear copy's "et"; Manteuffel r1 g2, no o in "vouloir"); they are marked in the README and stay as settled. 888
inside "conj[888]onctures" is read as a null (inferred). As for the August papers, the strict cover is a dictionary
measure; the read-bar word share of these letters is not counted (not in `scripts/count.py`).

## Manteuffel to Flemming, August 1716 (PR #1617, Andrew Beling)

Three papers of Loc. 00695/03 in [manteuffel-aug1716/](manteuffel-aug1716/README.md): Manteuffel to Flemming, Berlin,
8 Aug 1716 (files 0249-0256, whole letter, 985 groups in the settled file), the "Extrait de la lettre à 449" sent with
it (files 0257-0259, 588 groups), and the first part of the 20 Aug 1716 Duplicat (files 0318-0321, 812 groups). Key v1
unchanged; protocol, pass mark (strict word cover 0.85 and above every one of 1,000 shuffled keys) and paper-choice rule
hashed and stamped by DigiCert's RFC 3161 service (9 Dec 2026 09:52:26 GMT; the receipt's imprint is the SHA-256 of
`freeze/MANIFEST.sha256`, checked at review); that the transcriptions came after the stamp rests on local file times.
Two transcriptions per paper (the second reader never saw the key), settled on the image. Strict cover 0.914 (694/759),
0.924 (460/498) and 0.900 (557/619), shuffled maxima 0.667-0.690; the key-blind second transcription alone also passes
(0.898, 0.908, 0.906). Applications of the known key, not held-out tests: the first reader knew key v1 and decoded the
papers one at a time. 41 groups left unread, 19 struck or inked-out groups left out. Later hands have inked out some
groups in the 8 August letter and written names over them (Ilgen, Pocey, le Czar, a word read as Loss); they give no
code values.

Review (round 31, 9 Dec 2026): `manteuffel-aug1716/verify.py` rerun with the pinned lexicon (sha256 75e81515...):
hashes, decryptions and the three scores as recorded; the frozen round-1 scripts match the manifest. Observations kept
for the next round, not applied (the files are frozen): group 11 (a in key v1) adds a surplus a in all 24 places in
these papers and may be a null in this period; 713 and 722 read as nulls here, where this file lists them among the
unresolved name codes; the reading of the extract writes "[154]" in run 6 where the decryption spells
"lesconfe[?]ere[130]" ("les confédérés" in letters), an unmarked departure. The strict cover is a dictionary measure;
the read-bar word share of these papers is not counted (not in `scripts/count.py`). Name codes 101, 135, 137/437, 150,
162, 194, 195, 365, 424, 449, 508, 712, 733 and others are unidentified and are holes.

## Five more papers of August 1716 (batch 3, 11 Dec 2026, Andrew Beling)

In [manteuffel-aug1716b/](manteuffel-aug1716b/README.md), under a protocol stamped by DigiCert's RFC 3161 service before
any transcription (11 Dec 2026 18:49:00 GMT) and a second stamp of the raw and settled transcriptions before any
decoding (19:16:15 GMT; that transcription followed the first stamp and decoding the second rests on local file
times): the rest of the 20 Aug 1716 Duplicat (files 0321R-0324L, 03-0321, 725 groups), Manteuffel to
Flemming, 29 Aug 1716, no. 37, with its P.S. (0356R-0360L, 03-0356, 664), the copies of a letter to Count Werthern [?]
(0363R, 03-0363, 234) and of a billet (0368R, 03-0368, 155) of the same day, and a copy of Loss to Manteuffel, 18 Aug
1716 (0377R-0378L, 03-0377, 257). Key v1 unchanged, frozen round-1 scripts, two transcriptions (the second reader never
saw the key), settled on the image. Strict cover 0.923, 0.958, 0.967, 0.898 and 0.924 against shuffled maxima of
0.655-0.736: all five pass; the key-blind transcription alone also passes. Strict word count (`count_strict.py`, holes
as in `scripts/count.py`): 127/157, 96/131, 37/48, 28/39, 38/61, in all 326 of 436 cipher words (0.748); not added to
the eight-reading measure above. Three copies give checks: the first copy of the 20 Aug letter has the same groups as
the Duplicat in the body (493 of 499 agree; 485 where neither reading is doubtful); 03-0377 is a separately enciphered copy of the Loss letter 03-0399 and
decodes to the same French; the P.S. of 03-0356 is a separately enciphered copy of the passage of the training letter
03-0390 and decodes to the same wording (so it adds no new text). A cipher sentence at the end of the 20 Aug P.S. calls
the clear sentence before it a decoy for interceptors ("ie ne dis ceci que pour donner le change à ceux qui pourroient
intercepter cette lettre"). Applications of the known key, not held-out tests.

Running `manteuffel-aug1716b/verify.py` on Windows: `python -I` ignores `PYTHONUTF8`, so the frozen scripts read files as cp1252 and every decryption reports DIFFERS. Use `python -X utf8 -I verify.py` there; with that, all five decryptions and the scores in `SCORES.tsv` reproduce exactly (reviewer's rerun, 11 Dec 2026). The script itself is frozen and was not changed. The cover scores (0.90-0.97) measure French-word coverage of the decode, not the share read (0.748 strict).

## Files

- `key/key_v1.tsv`: the key, with the source of every value (slip or ours).
- `key/key_v2.tsv` (19 Dec 2026): key v1 plus x, y, z, the null rule (a row `500-9999`) and seven codes from clear
  copies, with the evidence for each. `key/key_v3.tsv` (26 Dec 2026): key v2 with 11 null, 19 b, 92 w; `scripts/decode.py`
  uses it unless given `--v2` or `--v1`. `validation_v2.tsv`: the pairs
  for `docs/_validate.py --pairs` with key v2 (not run: corpus host unreachable).
- `transcription/<doc>_settled.tsv`, `transcription/raw/` (the two transcriptions of each passage),
  `transcription/settlement/` (places in dispute and decisions, 04-0109 and 04-0117; the crop names there are local),
  `transcription/groups/` (groups only, for measuring).
- `decryption/`, `reading/`, `translation/`: per passage, as above.
- `context_words.tsv` and `scripts/totals.py`: the two figures of every counted reading.
- `scripts/decode.py`, `check_reading.py`, `count.py`, `groups.py`, `mk_validation.py`.
- `verification/`: the round-1 freeze with its scripts, settled files and receipt; round-2 and round-3 protocols, settled
  files, results and decodes; `rerun.py`; FreeTSA certificates.

Text and tables CC BY 4.0, code MIT, as the repository. Andrew Beling (ajbeling), with AI agents.


## Contributors’ reading observations

Andrew Beling’s AI readers recorded these observations on 6 December 2026.

- [reading/03-0390.md](reading/03-0390.md) — The change in Prussian policy and the writer trembling after the interview read as connected French. Run 3 breaks off and the party contrasted with the republic in run 10 is still a number.
- [reading/03-0313.md](reading/03-0313.md) — The proposed price of Prussian assistance follows the objection to the Lublin proposal. The final word runs off the page and the person approached is code 279.
- [reading/03-0331.md](reading/03-0331.md) — The second copy continues the argument: once Prussian troops enter Poland, getting them out again would be difficult. Several letters in that clause require restoration.
- [reading/03-0137.md](reading/03-0137.md) — The queen asks for a way to bring the king back from his errors. The mentions of Virmond can be followed, although two other parties are still numbers.
- [reading/03-0139.md](reading/03-0139.md) — The privately drafted letter of exhortation and the German reply refusing even a thaler are intelligible. The German verb after Ich sch- is broken and the official addressed is a code.
- [reading/03-0147.md](reading/03-0147.md) — The alternatives of success and failure in Scania make sense in consecutive clauses. Several actors are still codes and the text supplies only part of the enclosure.
- [reading/04-0096.md](reading/04-0096.md) — The orders to the general and the instructions mentioning Petersburg, Smolensk and Riga are legible in context. The governor clause is damaged and the original held-out score missed its threshold.
- [reading/04-0248.md](reading/04-0248.md) — The argument that leaving the league forfeits its advantages is clear, as is the wish to retain troops in Germany. The numbered propositions contain unidentified names and broken words.
- [may/README.md](may/README.md) — The report that the Danes may refuse help and a crossing into Scania is intelligible in context. The May parallels resolve some geographic names. Readable clauses alternate with doubtful groups.
- [may/28/passages.md](may/28/passages.md) — Section 7 describes where the Russian forces will stay while the Danes hold back. Section 9 distinguishes a report from Manteuffel’s own suspicion. Holstein is supplied from the parallel.
- [july/10/reading.md](july/10/reading.md) — The numbered agenda mentions uncle Albert, troops in the bailiwicks and the king’s father. The identification of Elbing depends on context. The transcription is selective.
- [july/18/reading.md](july/18/reading.md) — Ilgen’s objection to sending troops into Poland and the threat over unpaid debts make sense in the dispatch. The city coded 424 and the exact sense of the devastation passage are unresolved.
- [july/19-1/reading.md](july/19-1/reading.md) — The father and son are at odds, followed by the reference to Argyll and a report about the princess’s maid of honour. Several court figures remain coded. The notice enclosing a new cipher is in clear.
- [july/19-2/reading.md](july/19-2/reading.md) — The objection to Prussian troops entering Poland, the Lublin congress and the published armistice form an intelligible argument. A word in the Latin quotation remains uncertain.
