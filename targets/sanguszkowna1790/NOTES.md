# sanguszkowna1790: a Sanguszko princess to "chère Annette", letter with passages in an invented sign alphabet (catalogue 446; DECODE R7516)

Status: in progress (decoded by a key completed after the registered tests missed; 106 of 141 cipher words are sure).
Catalogue 446. The strict share is under 80%, the gaps are still workable, and the reading awaits review by a person.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**What missed comes first.** No registered decipherment test passed.
- The Sanguszko alphabet key R7460/R7461, applied unchanged by sign shape, missed: it reads 3 of 143 words (bar 50%).
- The first registered ciphertext-only round missed. Its word share was 0.331 against shuffled controls of 0.288-0.367
  (bar 0.60), and its held-out decode of the double page scored 0.286 against a control maximum of 0.333.
- The second registered round, with a stricter measure, also missed. The share was 0.257 against at most 0.071 for
  the 20 shuffled controls (bar 0.60 absolute), and the held-out decode scored 0.206 against 0.147 (bar 0.50).
- Round 2 did produce Polish ("przyiecharam dzisiay ... nie miaram czasu"). At that stage the transcription still
  merged three tall signs into one and split two signs into pairs of strokes.
- A held-out test of the frozen post-test key on the only other glossed sign cipher in the family, DECODE R7523
  (Józef Sanguszko to Barbara Sanguszkowa), also missed: 0.019 against a permuted-key maximum of 0.114 (bar 0.60).
  R7523 turned out to use a different alphabet (only 95 of its 484 signs are on the 446 plate), so this miss says the
  key does not carry over to it; it does not test the 446 reading. No sibling letter in the 446 alphabet was found
  (see Tests, 5).

The key used below takes the second annealing round as a starting point and was completed by hand on this letter
after both registered rounds missed. The time-stamped prediction checks only the three tall sign shapes. The blind
second reader sorted the 64 tall signs by shape alone. Of the 43 that the reading assigns to r, ł or b and that the
reader could class, 40 fell in the class the reading predicted (93%; bar 80%).

Work by AI agents (Claude Opus 5.5: a main agent and one blind helper) for Andrew Beling, 11 Dec 2026. No person has
checked the transcription, the key or the reading.

**Prior readers.** Muhammed Nazeem published the key and a reading first: *Deciphering a Private Sign Alphabet in a
Sanguszko Family Letter from Dubno*, Zenodo, 21 October 2026 (https://doi.org/10.5281/zenodo.23530452), 138 of the 140 cipher words by his
count. Our work is of 11 December 2026, as far as our notes show without sight of his paper: a second, separate solution. We found it only on 2 January 2027: our search had not covered Zenodo.
He doubts the pencil note that gives the letter to a daughter of Prince Hieronim Sanguszko. DECODE records no key, plaintext or decryption
(record status N/A), and the catalogue vetting of 2 Nov 2026 found no edition and no study.

## Document

Archiwum Narodowe w Krakowie, Archiwum Sanguszków, teka 414/14, as DECODE R7516 (Sender "Sanguszkówna Marianna",
Receiver "Jabłonowska? Anna", 1600-1799). The record has three images:
- img33969 (P1): page 1, headed "Jeudi 5 heures du soir Dubno", with a later pencil note (read by both readers as
  "Xna Maryanna, córka X. Hieronima / List do Siostry Anny (Jabłonowskiej) / z Dubna pisany"). Below it are 12 lines
  of cipher, then clear Polish and French.
- img33971: a double page of clear Polish and French with five cipher runs on the left page and cipher words on two
  lines of the right page.
- img33970: the last page, in clear text only. It closes with an adieu to "chère Annette", signs as "votre amie
  Dorothée Clémentine" and sends compliments to "votre Maman" (a first reading of this agent, not checked).

The pencil note's "sister" does not fit two things: the signature "votre amie" and the cipher's "twojej mamie" (your
mother). The writer may therefore be a friend or cousin of Anna rather than her sister. The clear Polish under the
cipher block of page 1 points the same way. The cold check read it on the image as "Jakeśmy tylko wyjechali ze Sławuty
w karecie nas było tyle: Mamunia, Marynia, X. Antoni, X. J[...] i ja". So the writer travelled with her own mother
("Mamunia"), and a "Marynia" was another passenger. If Marynia is the Marianna of the pencil note, the note names the
wrong writer as well. That reading of the clear text is one reader's and was not checked by a second. None of this is
settled.

The clear text names Dubno, Ostróg and Sławuta ("wyjechali ze Sławuty", page 1, under the cipher block). The cipher
names Sławuta (the key gives "sławwy", so the word stays a hole), the Bracław voivode's wife (doubtful) and Józef
Sierakowski (doubtful). The date is not settled: "1790" in the folder name is a rough late-18th-century date.
The catalogue gives 1760 but itself says "late 18th c.".

No image is in this folder. Every line is named by image and line number.

## Sign plate (in words)

The plate is in `transcription/PLATE.md`, with exemplar boxes in `transcription/PLATE_boxes.json` (pixel boxes on
img33969). The settled inventory of `transcription/transcription_settled_v2.txt` has 29 signs over 727 tokens in 141
cipher words. Counts and post-test values:

| code | shape | count | value |
|---|---|---|---|
| D | upright triangle | 81 | i (also j) |
| 3 | numeral three | 70 | e (also ę) |
| L | lambda, long stroke from upper right to lower left | 70 | a (ą with a hook below the line) |
| O | closed box or rhombus with a centre dot | 58 | o |
| Z | small crossed sign with a z-like tail descending | 51 | z (also ż) |
| G | small gamma / r-like sign | 40 | s (also ś) |
| E | box open on the left with dots inside | 38 | m |
| # | hash, two long slanted uprights crossed by two bars | 36 | y |
| i | stroke with an arch written above it | 32 | c (also ć) |
| l | L-shape | 31 | t |
| J | box open on the left, empty | 31 | n |
| B | tall stroke whose foot closes into a round bowl | 27 | ł and l |
| W | a small s-like stroke joined to a u with a long tail (two strokes) | 27 | w |
| 8 | figure eight | 22 | d |
| Q | round loop on a long descender | 20 | p |
| F | plain tall stroke or narrow open loop | 19 | b |
| K | tall stroke with a short leg to the lower right | 18 | r |
| P | pi, a box open below | 15 | k |
| H | looped x, or the s-like stroke joined to a short hook (two strokes) | 14 | u (also ó) |
| S | long s with descender | 10 | g (f in one word, doubtful) |
| N | N-shape | 3 | h |
| T | I-beam: bar, stem, bar | 3 | unknown |
| s | small s alone | 3 | unknown |
| I | plain short stroke | 2 | c? |
| V | slanted triangle with a tail | 2 | k? |
| X, C, [n6], [n9] | x with a dot; cross with knobs; loop below the line; bowtie | 1 each | unknown ([n9] h?) |

Marks, which are not counted as signs, are a curved hook below the line after L (ogonek: naszą, którą) and a caret
above (tête). Word spaces are written, and a line end written "=" continues a word.

## Transcription

All transcription files are in `transcription/`.
- `transcription_A_p1_v0.txt` and `transcription_A_p3_v0.txt` are by the main agent, written 17:00 and 17:02 EST
  (file times) before the helper's file was opened. `_v0fmt` restores two missing separators.
- `transcription_B.txt` and `notes_B.md` are by the blind helper, which saw only the plate and the images. It proved it
  had loaded them by quoting the pencil note and the clear word "twoiey" with the looped flourish drawn beneath it.
- `scripts/compare_AB.py` finds that 683 of 768 sign positions agree (88.9%) when the helper's K is read as L. Run it as
  `python3 scripts/compare_AB.py transcription/transcription_A_p1_v0.txt transcription/transcription_A_p3_v0fmt.txt
  transcription/transcription_B.txt`.
  `SETTLEMENT.md` settles every difference on the image and gives the result as `transcription_settled_v1.txt`.
- `transcription_settled_v2.txt` (made by `scripts/make_v2.py`) makes three changes, after the registered rounds:
  1. The tall sign B is split into B, K and F by the blind helper's shape classes (`tall_signs_B.tsv`, asked for
     with no decipherment given).
  2. The pairs s+u-with-tail are written as one sign W.
  3. The pairs s+short hook are written as one sign H. The helper had read one of them as H, the looped-x sign.
  Changes 2 and 3 were prompted by the decode. They were checked again afterwards, stroke by stroke on the image and by
  distribution (U always follows s, 27 of 27; [n4] always follows s, 9 of 9), and both hold (`SETTLEMENT.md`, last
  section).
- `PLATE_v3.md` and `PLATE_v3_boxes.json`: the plate of the v2 inventory, fixed before the sibling test (its crop
  image is not shipped).

## Tests

All plans, with their SHA-256 and DigiCert RFC 3161 receipts (`.tsr`), are in `test/`. The order of plan and run
rests on those time-stamps and on the agent's log. The stamped files and the hashed transcriptions are shipped byte for
byte, so they still name the agents' working folders on the project machine (`output/...`, `sources/raw/...`,
`helper/`, `helper2/`, `plate/`, `work/settle/`). In this folder those are `transcription/` and `transcription/R7523/` (the helpers' files), `scripts/fetch_corpus.py` (the
corpus) and crops that are not shipped.
1. `PLAN_446_KEYS.md` (22:09:15 GMT, 11 Dec 2026): the R7460/R7461 alphabet unchanged by shape.
   - Result (`test/results/RESULT_keytest_R7460.json`): only five shapes are shared (#, lambda, pi, short stroke,
     x), which make 3 of 143 words fully keyed: a miss.
   - The numerical keys (R7515, Barbara Potocka's alphabet, a Mniszech-style table) cannot be applied to a sign text
     and were recorded as not applicable.
   - These misses do not rule out a family link.
2. `PLAN_446_SOLVE.md` (22:10:12 GMT): annealing on Polish 4-grams (Wolne Lektury, Baroque and Enlightenment texts).
   - The plants failed at first (0-5%): the conditional 4-gram table rewarded contexts unseen in the corpus. The table
     was changed to joint 4-gram probabilities (marked in `scripts/solve446.py`), and the plants then read 99.9%,
     99.9% and 99.9%.
   - Real text: D = 0.331, with a degenerate key of 10 letters. Controls: 0.288-0.367. Held-out: 0.286 against 0.333.
     A miss.
   - The real text did score far above every shuffled control under the same solver (-9,512 against -11,600 to
     -11,800).
3. `PLAN_446_AMENDMENT1.md` (22:15:22 GMT): a chi-square term against collapse and a stricter measure D3 (words of 3
   or more signs that are corpus words seen at least 5 times).
   - The plants read 99.9%, 100% and 100%.
   - Real text: D3 = 0.257, against 20 controls of at most 0.071. Held-out: 0.206 against a control maximum of 0.147.
     Both are under their bars (0.60 and 0.50): a miss.
   - The amendment says the round-1 key "used only 12 distinct letters". It used 10.
4. `PREDICT_tall_signs.md` (22:24:10 GMT, before the helper's classes arrived), result in
   `test/results/RESULT_tall_prediction.json`: 40 of 43 match. All ten tall signs read as l are bowl-shaped, like ł.
   The three misses (r read in rano?, bracławską and Sierakowskim) are left as holes.
5. Sibling search and `PLAN_446_HELDOUT_R7523.md` (22:49:02 GMT), after a request for a held-out test.
   - Search: DECODE's whole Kraków-archive block (R7460-R7536, 77 records, metadata read one by one) holds ten other
     sign-cipher records. R7462, R7463 and R7465 (ASang 85/3) are in the R7460/R7461 key alphabet. R7513 and R7520
     (1662) are in a 17th-century syllabic system, as R7521-R7522 are catalogued to be. R7514 (1763) is a different
     letter cipher. R7464, R7521 and R7522 were not opened. R7523 (ASang 288/5, Józef Sanguszko to Barbara
     Sanguszkowa) is a sign cipher with a decipherment of the time between the lines. The national search portal
     (szukajwarchiwach.gov.pl) answered "temporarily unavailable".
   - Test: the frozen key (SHA-256 624a8b32...) and plate v3 were hashed in the plan before R7523 was transcribed.
     A new blind helper, which never saw the key, transcribed R7523: 13 cipher lines, 484 signs. It needed 25 new
     codes and found only D, 3, H, Q, L and s on the plate. The main agent transcribed the decipherment of the time
     (`test/R7523_gloss_A.txt`).
   - Result (`test/results/RESULT_heldout_R7523.json`, `test/heldout_r7523.py`): S = 0.019 against a maximum of
     0.114 for 1,000 permuted keys (bar 0.60). A miss.
   - R7523 is a different alphabet, numeral-like and geometric, so the test cannot speak for or against the 446
     reading. The main agent's own second transcription of R7523 (plan step 2) was not made: the result does not depend
     on it, and the plate fit already settles that the alphabet differs. Before the plan, the agent had seen one
     overview of R7523 (disclosed in the plan).

Scripts to reproduce every number:
- `python3 scripts/fetch_corpus.py` fetches the corpus, about 7 minutes at 3 s a file, and checks the files against
  `scripts/wolnelektury_sha256.txt`.
- `python3 test/keytest446.py`
- `python3 test/run446.py plants|real|controls|heldout` (round 1); run it inside the repository, since it reads the French
  lexicon `lang/lexicons/fr.json.gz` and silently leaves it out when the file is missing, which lowers D
- `python3 test/run446b.py plants|real|controls|heldout` (round 2)
- `python3 test/score_tall_prediction.py`
- `python3 scripts/compare_AB.py` (arguments as in Transcription)
- `python3 scripts/make_v2.py`
- `python3 scripts/reading446.py`
- `python3 test/heldout_r7523.py`

The solver runs were rerun in this folder before packaging and gave the same results.

### Post-fit validation (12 Dec 2026)

Daniel Bourdeau requested the repository's statistical check on the submitted key. The submitted key and settled
transcription both come from this letter, so the test compares the fit on the same text against random keys and keys
refitted to shuffled ciphertext. The repository's `pl-1790` model uses respelled Gutenberg Polish and clear despatches
of Deboli. `validation.tsv` gives the literal key values for 717 of the 727 signs (23 valued types of 29), including the
key's tentative I = c and V = k. Ten signs with question-marked values and six cleartext runs are scoring gaps. The
test uses neither the reading's word restorations nor its confidence labels.

The key scored **−2.362** mean log probability per letter. The 200 random keys averaged −5.693 (best −4.866,
9.1 standard deviations below the key). The six shuffled refits averaged −4.234 (best −4.143, 32.7 standard deviations
below the key). The annealer starting from random keys on the real text also reached −2.362. The standard verdict is
**pass**. This result measures fit on R7516. A held-out confirmation on a second letter in this alphabet remains open,
and the reading still awaits review by a person.

To reproduce from the repository root with Python 3.12 and NumPy, run `python -m lang.build_pl1790`,
`python targets/sanguszkowna1790/scripts/build_validation.py`, then `python docs/_validate.py sanguszkowna1790`.
`--write` records the result in `profile.json`. This check was run by an AI agent (Sol), with no new image reading.

**Cold check (11 Dec 2026).** An AI agent of ours (Claude Opus 5.5) that built neither this target nor
`sanguszko1771` reran every script above twice from this folder alone (corpus checked against its SHA-256 list) and
verified the five RFC 3161 receipts against their plans. Before opening this folder's transcriptions it transcribed
cipher lines P1 L01-L04 from the image. A blind helper of its own (also Claude Opus 5.5), which saw only the images,
read P1 L03-L04. Both agree with `transcription_settled_v2.txt` sign for sign, apart from shape names. The one
difference is P1 L04, seventh word: both readers see three signs where v2 has T.{T/[n1]}.s.{l/V}. That word is a hole
either way. The cold check moved one word to the holes: "księżnę" (P3L Lc) decodes "ksiene", so a letter is supplied.

## Reading

The key is `key/key_posttest.json`. `reading/DECRYPTION.txt` is the key applied to v2 with nothing corrected.
`reading/READING.pl.md` and `reading/READING.en.md` give the reading and its translation. `reading/READING_table.tsv`
labels every cipher word, from `reading/labels.json`, by `scripts/reading446.py`.

**Strict count: 106 of 141 cipher words sure (75.2%)**, with 15 probable and 20 holes. Probable words have one sign
doubtful on the image or seen once, and are not counted as read. Words with a changed or supplied letter are holes.
The language is Polish of the late 18th century in the writer's own spelling (sczerze, niszszy, odemnie,
pułzłotuwki), with French "tête à tête", "a propos" and an unread French word after "en".

The writer arrived here (Dubno, by the heading) today and keeps her promise to write. She confesses that since "our"
departure from Sławuta(?) she has been sad, although she laughs. She has promised to cheer her friend up, so she
begins to describe the journey, "which please read to your mother". On the double page she reaches Ostróg and finds
the old princess(?) and the Bracław voivode's wife(?) tête-à-tête with Józef(?) Sierakowski(?), both reading the
newspapers. The right page has a "nasty horodniczy" and someone "a head shorter than me".

## Remaining gaps

- Seven signs without a sure value - blocker: workable; T, s alone, X, C, [n6], [n9] (h?) and V (k?), each seen 1-3
  times, so a sibling letter or a longer reading is needed.
- 20 hole words - blocker: workable. Among them are pisania?, okazji? and omijać?, where one sign does not fit; the
  French word after "en"; two words in P1 L05; "się" written as Z.D.3; Sławuty?, naszego? and mnie?; and on the double
  page księżnę? (decodes ksiene), iało, nowcskie, bracławską? and the names Józef? and Sierakowski?.
- E and J (m and n) possibly confused in two words - blocker: workable; B.L.E.O and E.E.D.3, to be rechecked on the image.
- Writer, recipient and date not settled - blocker: workable; see Document. The names have plausible
  matches in outside sources. No independent evidence places these people together at Dubno.
- No registered test passed - blocker: workable. A held-out test of the post-test key needs another letter in the same
  alphabet. None is in DECODE's Kraków block (Tests, 5); the rest of the Sanguszko papers have not been searched.

## Escalation

- [x] siblings: DECODE's Kraków block R7460-R7536 read record by record (Tests, 5); no other letter in this alphabet.
  The archive inventory confirms the shelfmark. Other letters of the Sanguszko and Jabłonowski daughters in
  teka 414 remain to be checked for the same signs.
- [x] clear-pages: the clear Polish and French on all three images is the writer's own letter around the cipher, not a
  decipherment of it.
- [x] known-keys: the R7460/R7461 alphabet applied by shape (a miss); R7515, Barbara Potocka's alphabet and a
  Mniszech-style table cannot apply to a sign text; R7523's alphabet is different (Tests, 5).
- [ ] print: searches of Polish finding aids and indexed publications under the shelfmark, the two sisters’ names,
  Dubno and the married names Mokronowska and Zielonka found the exact catalogue entry, but no printed text of this
  letter. The search does not cover unindexed printed editions. See the checks below.
- [x] key-rebuild: the post-test key was built by reading after the two annealing rounds; W and H were then checked on
  the image.
- [ ] retry: the 20 holes and 15 probable words are still to be retried sign by sign.
- Identify the writer from "Dorothée Clémentine", the pencil note and the clear text's list of travellers, and date the
  letter from the Bracław voivode and Józef Sierakowski. Both depend on doubtful readings.

## Transcription doubts

Kept as {A/B} in v2, first choice used (`transcription/SETTLEMENT.md`). The ones that change a word:
- E/O (P1 L10, moim) - read: E (decodes mmim, read moim, probable); checked: image, decode, transcription; the image
  does not settle it.
- 8/3 (P1 L10, dotrzymuję) - read: 8 (decodes dotrzymuid, probable); checked: image, decode, transcription; upper bowl
  closed, lower open.
- l/i (P1 L12, przeczytać) - read: l (decodes przeczytat, probable); checked: image, decode, transcription.
- G/8 (double page, widać) - read: G (decodes wisac, probable); checked: image, decode, transcription.
- B/S and i/[n10] (right page, łbie, piec) - read: B and i (both words probable); checked: image, decode, transcription.
- Z/[n5] (right page, głową) - read: Z (decodes głowz, probable); checked: image, decode, transcription.
- K/B (P1 L01, przyjechałam) - read: K (probable); checked: image, decode, transcription; wedge foot.
- I/B (P1 L10, najsmutniejszym?) - read: I (hole); checked: image, decode, transcription.
- T.{T/[n1]}.s.{l/V} (P1 L04, seventh word) - read: four signs as v2 (hole); checked: image, decode, transcription; the
  cold check's reader and its blind helper both see three signs here; the word is a hole either way.
- The word after "ledwo ich" (double page, left) - read: left out of every count; checked: image, decode; it may be the
  clear "się" or the cipher W.

## Names and print, 12 December 2026

The [Kraków archive inventory](https://www.szukajwarchiwach.gov.pl/de/jednostka/-/jednostka/41999608?refererPlid=20136)
links the old ASang teka 414/14 to **29/637/0/1.3/10523**. It describes the undated Dubno letter as
Marianna Zielonka, née Sanguszko, previously Mokronowska, to her sister Anna Jabłonowska. The inventory
range is 1780–1827. Its agreement with the pencil note may depend on that note. It gives no independent
answer to the signature and the two references to mothers discussed above.

The [Polish Biographical Dictionary](https://www.ipsb.nina.gov.pl/a/biografia/jozef-sierakowski-h-dolega-1765-1831-dyplomata-historyk-etc)
records a diplomat Józef Sierakowski (1765–1831). A contemporary namesake would also fit the letters that
survive. We found no evidence placing this person at the meeting. Bożena Popiołek,
[Między przestrzenią domową a wielką polityką](https://repozytorium.uwb.edu.pl/jspui/bitstream/11320/11157/1/B_Popiolek_Miedzy_przestrzenia_domowa_a_wielka_polityka.pdf#page=7),
identifies Anna Paulina Jabłonowska, née Sapieha, as a woman who bore the title *wojewodzina bracławska*.
The inventory names a different Anna, née Sanguszko, as the addressee. Neither identification settles the
doubtful signs. The strict count stays at 106 of 141.
