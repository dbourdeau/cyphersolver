# Ibn al-Durayhim’s Cipher Casebook (Penn LJS 51)

Status: read in part
Outcome: read from existing decipherment (the compiler's own solutions, transcribed from the masters), with keys
recovered from that adjacent plaintext for the keyed chains (`keys_eye/`, `keys.tsv`) and the tree script decoded.
Written up 27 Nov 2026 on the user's instruction ("write up now with the keys we have"), which ends the earlier hold;
page `docs/ljs51corpus.html`. Counts in `texts/stats.json` (built by `build_texts.py`).

## One key, one entry (decision of 27 Nov 2026)

The sign ciphers compared across pieces use distinct alphabets (`keys_eye/REPORT.md`, "Shared alphabets?"). The write-up presents the
volume as one study of one manuscript, the compiler's casebook of solved ciphers, and lists the keys per cipher
(`keys.tsv`, one block per chain); no two ciphers are merged into one key. Two ciphers that a misbound quire split are
one cipher each (46v.11+13r.1, 20r.8+47r.1), and so are 3v.12 and 49r.1 (3v.12+49r.1, 2 Dec 2026). The two ciphers of the volume with pages of their own are not documents of
this target: f. 106v (`targets/qaysarani1350/`) and ff. 48r-48v with 21r l.1-5 (`targets/ljs51f48r/`). On the user's
decision of 27 Nov 2026 five open ciphers were promoted to the catalogue (commit 7c7edcbb50): 3938 (1r.2), 3939
(12v.8), 3940 (12v.11), 3941 (3v.12), 3942 (98v.10). A subsequent request added 30v.7 as catalogue 3943.
3942 was taken out on 27 Dec 2026, when 98v.10 was deciphered (section "98v.10: deciphered" at the end). Only 3938 (1r.2, verse 2) is still open.

## Goal (set 27 Nov 2026)

Transcribe every cipher block and every plaintext passage of Penn LJS 51 (ff. 1r-106v, 212 pages, 209 cipher chains
counted by the page pass), rebuild the key of every chain from the compiler's own plaintext and the red glosses, and
study the manuscript as a whole: the sign alphabets and their families, the techniques the compiler names, the people,
the dating, the compiler's method. End products: a sign-level transcription per chain, a key table per chain with a
measured fit, a corpus table for the paper with George Lasry, and (after review) a write-up.

## Sources

- OPenn master TIFFs `https://openn.library.upenn.edu/Data/0001/ljs51/data/master/0084_NNNN.tif` (2339 x 2959 px, about 20 MB),
  local copy in `output/ljs51/master/` (git-ignored). Image = 6 + 2*(folio-1) for r, +1 for v; image 0217 = f. 106v.
- Page pass: `research/ljs51_pass/` (BRIEF.md, 17 `pages_*.jsonl`, `pages_merged.json`, `chains.json`, gap checks,
  `vet_tashifi.md`, `vet_tiff_check.md`, `prior_art.md`, `FINAL_LEADS.md`). Page-pass readings are model readings of
  1422-px images: starting points, not evidence.
- Related: `targets/qaysarani1350/` (f. 106v, read), `targets/ljs51/` (the failed parallel attempt, record only).

## Plan

0. Masters for all 212 pages; line and block crops; a chain manifest (`chains.json`) with image, lines, block id.
1. Pilot on three chains (a glossed block, a numeral block, the tashifi run) to fix the method and its measures.
2. Cipher transcription: segment glyphs on the master, cluster into sign classes per chain, label by chain.
3. Plaintext transcription from the master (the page pass is the draft), word by word, `[?]` for doubt.
4. Key rebuilding: align signs to plaintext letters (DP), read the red gloss where present, record one key per chain
   and a measured fit (aligned share, purity, nulls, dropped letters). Chains whose counts do not fit are flagged.
5. Whole-manuscript analysis: alphabet families, techniques named by the compiler against techniques found, people and
   dating (checked against biographical sources), the compiler's method and his stated rules.
6. Outputs and review: corpus table, key tables, a report to Daniel; only then a write-up.

## Work state (27 Nov 2026)

- Segmenter v1 (`segment.py`, `evaluate.py`): 90% of reference lines within one sign; known faults listed in README.md;
  a fix (v2, sign crops in `output/ljs51/signs_v2/`) is in progress, tuned on the by-eye counts of the chain records.
- Key tool `rekey.py` + `pilot_report.md`: tashifi key rebuilt from scratch; short chains need by-eye or joint keys.
- Chain records from the masters: `chains_0006_0029`, `0030_0053`, `0054_0077`, `0078_0101` done (89 chains, ff. 1r-48v);
  `0102_0125` in progress; images 126-217 still to do.
- English translations (done by a fork session, handed back 27 Nov): `translation_0006_0053.md`, `translation_0054_0077.md`,
  `translation_0078_0101.md`; each ends with "Suspected Arabic errors" to check on the masters (about 50 items).
- `keys_fork/`: restricted provisional rebuild (control reproduced; 6v.11 partial; 20r.8 at chance, probably two alphabets
  split at 21r l.1; 62 chains skipped for segmentation). `keys_eye/BRIEF.md`: by-eye key pilot brief, not started.
- Unanswered chains so far: 1r.2 (page damaged, red gloss unread; superseded 1 Dec 2026, verse 1 read), 30v.7, 46v.11, 48r.8 (226 signs vs a 72-letter verse).
  f. 73v l.8-12 and 74r l.3-7 are answered on 74v (l.6-7 and l.2-3; chains_0150_0173.jsonl): no longer open.
- Later done: chains_0102_0125, 0126_0149, 0150_0173 (70 chains, all answered); translations 0102_0125, 0126_0149,
  0150_0173; segmenter v2 (signs_v2); by-eye key pilot on 5 chains in keys_eye/ (all consistent, red gloss 119/119).

## People: Shihāb al-Dīn al-Mutarjim identified (27 Nov 2026)

Lead from Yıldırım & Aydın, "Mu'ammâyı Çöz", GTTAD 8/18 (2026), pp. 1013-1028 (doi 10.53718/gttad.1966046), which
cites Ṣafadī on al-Mutarjim al-Baghdādī and does not know LJS 51. The *Wāfī* entry was read on Shamela
(https://shamela.ws/book/6677/1666, ed. Arnāʾūṭ-Muṣṭafā, vol. 7, pp. 94-95):

> المترجم البغداذي: أحمد بن عبد الله بن داود بن علي بن أحمد بن محمد شهاب الدين البغداذي المعروف بالمترجم، رأيته بدمشق غير مرة،
> وهو فرد الزمان ونادرة الأوان في حل المترجم، وإمام في الكتابة المنسوبة وتعتيقها. أول وروده إلى دمشق وصف لشيخنا العلامة شهاب الدين
> أبي الثناء محمود فأحضروه إليه إلى ديوان الإنشاء فكتب له لغزا مترجما فحل المترجم واللغز في الوقت الحاضر ... وآخر عهدي به في سنة
> خمس وأربعين وسبع مائة بدمشق ثم توجه إلى القاهرة.

(Summary: Aḥmad b. ʿAbd Allāh b. Dāwūd, Shihāb al-Dīn al-Baghdādī, called al-Mutarjim. Ṣafadī calls him the best of his
age at solving ciphers and a master of proportioned script. When he first came to Damascus he was brought to Shihāb
al-Dīn Maḥmūd in the Dīwān al-inshāʾ, who set him an enciphered riddle, and he solved both cipher and riddle on the spot.
Ṣafadī last saw him in Damascus in 745/1344-45, after which he went to Cairo. He also wrote a verse blurb for Ṣafadī's
*Jinān al-jinās*.)

LJS 51 matches:
- "al-Shaykh Shihāb al-Dīn al-Mutarjim" is the main correspondent: chains 6v.11, 10v.13, 11v.11, 12v.8, 37r.11, 40v.5,
  64r.3, 65r.5 ("al-Shaykh Shihāb"), 73r.5, 78r.12. **59r.2 gives his ism: الشيخ الفاضل شهاب الدين احمد المترجم.** Aḥmad +
  Shihāb al-Dīn + al-Mutarjim + a cipher specialist: same man as Ṣafadī's, **identification firm** (pending a check of
  the 59r reading on the master TIFF).
- 60r.5: "Kamāl al-Dīn, son of the qāḍī Jamāl al-Dīn, son of al-Shihāb Maḥmūd" brings the compiler a cipher. Al-Shihāb
  Maḥmūd is the chancery head of Ṣafadī's anecdote (Shihāb al-Dīn Maḥmūd b. Salmān al-Ḥalabī, d. 725/1325, my
  identification, not checked in a source here). So a grandson of that man is in the compiler's circle.
- 38v.10: a verse praising Tāj al-Dīn Ibn al-Durayhim (d. 762/1361) for حل المترجم. (Correction 27 Nov: the GTTAD
  article does not quote this verse; its Table 1 only lists Ibn al-Durayhim. The verse is al-Jawlānī's, sent in cipher
  to the compiler.)

## Compiler: very probably Ibn al-Durayhim (27 Nov 2026; `identity_ibn_durayhim.md`)

Verdict of the sourced check: supported, not proven. For: f. 102v "my book Miftāḥ al-kunūz fī ḥall al-marmūz", chapter
al-maqlūb (Ṣafadī's list of his works, A'yān 3:525, has a Miftāḥ fī ḥall al-rumūz; his surviving treatise is
Miftāḥ al-kunūz fī īḍāḥ al-marmūz); the Kitāb al-Ajwiba al-Shāmiyya (80v) is in his works list; the Dunaynīr/Durayhim pun
argued in the first person (49v-50r); the patron al-ʿAlāʾī = ʿAlāʾ al-Dīn Ibn Faḍl Allāh, kātib al-sirr in Cairo (62r:
"after the death of his brother the amir Ṣalāḥ al-Dīn", d. Ṣafar 760, A'yān 5:490-491), which dates 62r to 760/1359 or just
after; Aleppo with Ibn al-Wardī, Cairo-Syria travel, unpaid treasury money all match Ṣafadī. Against/open: the compiler
never names himself; the refused vizierate (45v-46r) and Alexandria (99r) are not in the biographies; 102v, 50r, 62r, 39r,
80v and 45v must be checked on the masters; Mrayati vol. 3 not read.
- The compiler's formula فحللته في الحال بحضوره (7r, and f. 106v) is the same on-the-spot solving scene as Ṣafadī's.

What follows for dating: al-Mutarjim was active in Damascus before 725/1325 (Maḥmūd's lifetime) and still there in
745/1344-45. A grandson of Maḥmūd is an adult in the book. Ibn al-Durayhim is praised in it. Together these put the
correspondence c. 1325-1360, consistent with the sweep's 1330-1370 and narrower.

Open (hypothesis, not checked): "al-maqarr al-sharīf al-makhdūmī al-ʿAlāʾī", the master to whom al-Mutarjim writes, may be
ʿAlāʾ al-Dīn ʿAlī b. Yaḥyā Ibn Faḍl Allāh al-ʿUmarī, kātib al-sirr in Cairo 743-769/1342-1367. That would fit
al-Mutarjim's move to Cairo after 745. Test against the book's place names (65r.5 says the compiler wrote "in Aleppo") and
the ʿAlāʾī's titles. Also still to check: Ibn Ḥajar, *al-Durar al-kāmina* (Aḥmad b. ʿAbd Allāh), for a death date.

## f. 48r l.8 - 48v l.13 deciphered (27 Nov 2026; `solve_48r/REPORT.md`)

Blind annealing (ar-mamluk, word spaces) read it as the f. 21r rhymed-prose riddle (plaintext of 20r.8); aligned,
218/229 signs (95.2%), after a 2x re-read 220/228 (96.5%), take a one-to-one key, covering 232 of the riddle's 293 letters (to جملته). Not an open lead any
more. The cipher corrects the 20r.8 record: ترميها (not توهمها), يحمد منها (not وخمد).

## Identity passages and codicology checked on the masters (27 Nov 2026; `identity_readings.md`)

- 102v l.6-10: «في كتابي مفتاح الكنوز في حل المرموز من باب المقلوب», first person, حل (not ايضاح), the compiler's own narrative.
- 50r l.6-7 (new reading): in defending «ابن دريهم» in his own cipher verse he writes «الاول ان لقب الجد الاعلى الدريهم مصغرا»:
  the laqab of his remote ancestor is al-Durayhim. The nearest the book comes to naming him.
- 49r l.8-9: «ولي تصانيف فيه» (he has written works on cipher). 62r l.6: «بعد وفاة اخيه الامير صلاح الدين» (certain).
- 45v l.10-12 corrected: called to take the vizierate of al-Sham, he refused unless the mukus were abolished, and asked to
  be excused; the release went through the patron before the sultan. 80v: الاجوبة الشامية named, without كتابي.
- He is never named by ism or nasab. Verdict: identification strongly supported.
- Codicology: quire 3 (ff. 13-20) is bound out of place and belongs between f. 46 and f. 47 (46v→13r split inside a word;
  20v→47r: 20r.8 is the first half of the riddle cipher 47r.1; "third" at 20r, "fourth" at 48r). A physical check of
  Penn's irregular q6-q7 collation is owed.
- Key wave ff. 13r-24v (keys_eye/REPORT.md): 20r.8 + 47r.1 is one cipher (336 signs, 98.8% consistent; plaintext =
  riddle verses 1-8, cipher readings differ from the clear riddle in five places). 21r l.1-5 (62 signs) is the END of the
  48r.8 cipher. The f. 48r key directly supplies 59 of the 62 continuation values. The continuation records an alif variant
  and a horned sign used for two letters (see `targets/ljs51f48r/reading.md`). The textual join places f. 21r after f. 48v and
  quire 4 (ff. 21-28) probably also stood after f. 48; the joins 12v→? and 28v→49r are still to check.

## Unanswered chains after the recheck (27 Nov 2026; `chains_missed.jsonl`, `recheck_unanswered.jsonl`)

- 48r.8: answered by the 21r-21v rhymed prose (the plaintext of 20r.8: the same text enciphered again, 'ورابعها'), found
  independently twice: by group-length search (43/49 groups) and by blind annealing above. Leaf probably lost after f. 48.
- 46v.11 (33 signs) + 13r.1 (44 signs): one cipher in one key, split across a displaced leaf; plaintext 13r l.5-7
  (قلت لنفسي حين مالت الى وزاره الشام وفعل / الاثام اين الحجى ...). Codicology check owed (13r follows 12v in the binding).
- 49r.1 (42 signs, new record): answered by the last 12 words of the 49r l.6-7 verses; 'فلم تنحل الا بعد تعب كثير' is its.
- 12v.8 and 12v.11 LOSE their 13r candidates (13r l.5-8 answer 46v.11+13r.1): now unanswered. Read 1 Dec 2026 from an
  external text (section "12v.8 and 12v.11 read" below).
- 30v.7 (81 signs, 20 groups): deciphered 2 Dec 2026 (section "30v.7 deciphered" below). Before that: unanswered after reading
  ff. 30r-31v and a group-length search over all 1,034 passages (best 9/20 lengths wrong); the 30r.4 key does not read it.
- 1r.2: plaintext lost (page damage). Superseded 1 Dec 2026: verse 1 of two read from the red gloss and the sign shapes, see "1r.2: verse 1 read" below.
The published texts apply the two cross-quire joins and assign the riddle on f. 21r to 48r.8. The early master-image
corrections are listed in `errata.json`. Later by-eye comparisons are recorded under each chain in
`keys_eye/REPORT.md` and in its JSON alignment. The chain files preserve the earlier transcriptions for comparison.

### Corrections from comparison with the signs

- 42v.3: the final sign in the doubtful قصب gives قصت. The key report leaves the unexpected wording in place.
- 43v.11: the cipher has الغمائم and خبت where the record has الغمام and a doubtful جبت.
- 45r.11: the six-sign group gives الاولى. The record's الاوايل has an additional letter.
- 49v.2: the record already names Ibn Dunaynir. The ending من ابن دنينير او ابن دريهم supplies the second name and explains the discussion on f. 50r.
- 51r.5: لي belongs in جاد لي منك, as in the reply at 51v.9. In 51r.10 the two final alifs of the written verse do not have corresponding signs.
- 69v.11: the sign for م and the clear copy on f. 70r support مدمعي. The cipher has فهذا where the record has بهذا.
- 87r.3: line 3 repeats قوي in both black signs and red letters. The chain record counted that group once. On line 7 the red من lies above black في. On line 10, position 12, the red غ lies above the sign that writes خ in خليج and خفي.
- 87v.8: the outer margin of line 12 supplies the ر of كثرت. An insertion mark places it inside the word, and the marginal sign carries its own red ر.
- 98v.10: the four cipher lines have 4, 3, 2 and 3 dividers, including the closing one. The earlier record counted 11. Groups 4 and 12 are identical and group 7 differs from them only at its first sign. Neither written form repeats a word.

## f. 63v tree script and prior art (27 Nov 2026)

f. 63v (27 Nov, keys_eye/63v.trees.json, 63v.1.json): the tree script is a branch-count code on the abjad words:
right-side branches = abjad word (1 ابجد ... 8 ضظغ), left-side branches = place in the word; 78/79 trees fit (3.15 torn);
Eastern order except ص = 1/5. The record's plaintext is wrong in four words: read ايري ... لا يجوز ... يجوز فنكته (both
ciphers and the red letters agree; chains_0126_0149.jsonl and translation_0126_0149.md not yet corrected). Prior art
(`prior_art_2.md`, 27 Nov): the same rule is in Ibn al-Durayhim's Miftāḥ al-kunūz fī īḍāḥ al-marmūz (Mrayati et al.,
Arabic vol. 1, Damascus 1987, p. 335: «القلم المشجر، وهو مبني على كلمات (ابجد)», right branches = abjad word, left =
place; alif a Y fork), the only treatise author to describe it per the editors (p. 185); a tree alphabet without a stated
rule is also in Shawq al-mustahām (Hammer 1806, Arabic p. 38). Qalqashandī (Ṣubḥ 9:229-232) omits it. So the method is
known; its use in LJS 51 and the 63v decipherment are not reported anywhere read. The Miftāḥ's first kind is «باب
المقلوب» followed by ibdāl, as f. 102v assumes; the title «مفتاح الكنوز في حل الرموز» is attested in the codex's contents
leaf and in Ṣafadī (editors' note p. 309). Penn/Christie's/Schoenberg descriptions name no compiler.

## Write-up state (27 Nov 2026)

Counts at the write-up (`texts/stats.json`, from `chains_all.json` and `keys_eye/` as copied at the final build): 207
ciphers (211 chain records, less the two merges and the two ciphers with pages of their own), 15,203 signs in the current count. The
compiler answers 200 in full (14,832 signs, 97.6%), 3 in part, 4 not at all. Update 1 Dec 2026: 12v.8 and 12v.11 read from an
external text, so 202 read in full (14,907 of 15,204 signs, 98.0%), 3 in part, 2 not at all. Update 2 Dec 2026: 30v.7 read
(94 signs) and 3v.12 joined to 49r.1 (70 signs), so 206 ciphers, 204 read in full (15,073 of 15,200 signs, 99.2%), 2 in part (88v.10 moved to read on 13 Dec 2026, below). Sign counts come from the key files where
a chain is keyed (most record totals were segmenter counts). A chain that the record
called answered in part but whose by-eye key aligns at least 95% of its signs with the plaintext and leaves no explicitly unresolved position is counted as answered
in full (2r.4, 4v.8, 7r.5, 7v.12, 10v.1, 11r.10, 12r.8). The decryption files follow the plaintext as enciphered (from
the key files) for keyed chains, and the corrected chain record for the rest. The fraction read is not raised to "read":
one cipher stays open in part (1r.2, verse 2), blocked from outside (below; 88v.10 was open until 13 Dec 2026 and 98v.10 until 27 Dec 2026). The 30v.7 test with the 30r.4 key (`keys_eye/30v.7.json`, key_test_30r4): nine shapes are shared, but the 30r.4 key does not read it.

## Chance tests by starting folio

Nine whole-cipher batches using docs/_validate.py (ar-mamluk, order 4, full effort, seed 1) covered all 14,035 aligned occurrences of 200 letter keys (rerun 2 Dec 2026 with 12v.8, 12v.11, 30v.7 and 3v.12+49r.1). All nine passed against both controls. The f. 63v branch rule was too short alone and passed pooled with ff. 61–72. The f. 14v undotted-class system falls outside the single-letter model; the pilot alignment triggers its polyphony cutoff. The companion ciphers at f. 48r (including f. 21r) and f. 106v passed separately. Batch verdicts apply to groups. See validation_batches.json for memberships, input hashes and scores. Reproduce with `python targets/ljs51corpus/validate_batches.py`.

## 12v.8 and 12v.11 read from an external text (1 Dec 2026; `solve_12v/REPORT.md`)

The two verses "each in a different pen" that al-ʿAlāʾī "solved and wrote nothing on" (12v l.4-7) are a two-verse
epigram (ṭawīl) of ʿAbd al-Ṣamad ibn al-Muʿadhdhal (Basra, d. c. 240/854–5), found by isomorph search of the classical
Arabic poetry corpus (`lang` ar-classical-poetry; text and attribution from aldiwan.net via the Ashaar dataset, whose record
links poetry.dctabudhabi.ae poem 53826 (did not resolve); not checked against a printed edition):
تكلفني إذلال نفسي لعزها / وهان عليها أن أهان لتكرما — تقول سل المعروف يحيى بن أكثم / فقلت سليه ربَّ يحيى بن أكثما.
12v.8 = verse 1: 41 signs = 41 letters, 9 groups = 9 words, one key for 40 of 41 signs (S15 is alif once, lam once).
12v.11 = verse 2 up to رب: 34 signs = 34 letters, 9 groups = 9 words, one key (S1 writes ت and ث; ي has two signs);
the repeated name at the end of the verse is not enciphered. The re-read on the master found a 34th sign of 12v.11 at
the gutter end of l.12 (greyer ink, the form of S1, the ث of أكثم). Control: the 46v.11+13r.1 cipher planted in the
corpus came out at 12 violations against 46 for the next position; 12v.11 came out at 5 against 11. The f. 13r verses
were tested first and do not fit. Outcome method for these two: key recovered based on plaintext from external
sources. Catalogue 3939 and 3940 are taken out.
2 Dec 2026, 12v.8 write-up: on the reviewed sign list (sign_relabels.json) S14 at 10.3 is a thin S7 and was merged,
so the 12v.8 key has 16 signs for 15 letters (alif S7 and S15, lam S3 and S15), not the 17 of the by-eye record;
the ten recurring signs cover 35 of the 41 signs and keep one letter each except S15.
2 Dec 2026, 12v.11 write-up: the viewer's boxes find 14 signs on l.12 and 10 on l.13 (key: 15 and 11), so four
snippet labels were shifted; relabelled in sign_relabels.json (l.12 k12 S16->S6, k13 S1->S16; l.13 k5 S4->S5, k6 S13->S4).
The gutter S1 of l.12 and a faint S13 on l.13 have no box (sign list: 32 of 34 placed). Open: boxes for those two.
2 Dec 2026, 106v.6 snippets checked on image 0217: lines 3-7 right; line 1 box k6 (lettered J) is the small alif
above the line, un-lettered (J, K, T of line 1 have no box); line 2 had no lettered box, seven lettered (sign_relabels.json
adds). Sign list: 81 of 89 placed. Open: boxes for J, the K T of line 1 and the Y D M of line 2.

## 30v.7 deciphered (2 Dec 2026; `solve_30v/REPORT.md`, `keys_eye/30v.7.json`)

The block that follows "then he wrote to him after that" (30v l.6) opens with the cipherer's own line of l.5 without
its first word and goes on in rhymed prose on -اف:
الشيخ من وسط نجد لا من الاكناف وفي الفواحش مفنن كامل الاوصاف يري دخول جهنم ان حوي الارداف ويدعي انها
("The shaykh is from the middle of Najd, not from its edges; in lewdness versatile and of perfect qualities; he thinks
entering Hell worth it if he gets hold of the hindquarters, and claims that they ..."). 81 signs = 81 letters, 20
groups = 20 words, 21 signs for 19 letters, one letter per sign.
How: the verse-corpus search found no source (50 violations; control 12); blind annealing fixed only ا, ل and the
rhyme pattern; a dictionary beam search gave الاكناف, كامل الاوصاف, مفنن; الاكناف pointed to the clear line of l.5, whose
word lengths 5 2 3 3 2 2 7 are groups 1-7. On the 27 Nov labels the line had 2 conflicts in 24, all on S6. Re-read at
2x, the twelve ayn-like signs under S6, S10, S15 are five shapes (S6 م, S10 د, S15 once, S20 ج, S21 س); a second reader
grouped the twelve crops blind into the same classes. With them the line fits 24 of 24 and its 15 signs fix 48 of the
57 signs of groups 8-20; the words fix the other six (ح, ص, ر, ه, and the two signs of ويدعي).
Its end and its solution (found the same day, after the reading): the block runs on at the top of f. 4r, l.1-2, 13
signs in the same alphabet, من جمله الالطاف (94 signs, 23 groups in all), and 4r l.2-7 is the compiler's remark and
solution: فاحضرها الشيخ شهاب الدين الي فحللتها سريعا وهي / الشيخ من وسط نجد لا من الاكناف وفي الفواحش مفنن كامل
الاوصاف يرى دخول جهنم ان حوى الارداف ويدعي انها من جملة الالطاف. It equals the reading word for word (`verify.py`).
The chain record had these lines under 3v.12, with لدن for لا من and انجى للارداف for ان حوى الارداف.
Two joins of text follow. F. 4 followed f. 30 (30v l.13 → 4r l.1). And 3v.12, now the two rows of 3v l.12-13 only (28
signs, 8 groups), is the first part of 49r.1: its groups take هتفن ضحى على بان بسلع سواجع كم سلين, the first eight
words of the verses on 49r l.6-7, with the 49r.1 sign values; so f. 49 followed f. 3 (read by eye on one crop; joint
key file and second reader owed). With 46v→13r, 20r→47r and 48v→21r that makes five joins; the quire structure has
not been examined.
Outcome for 30v.7: key recovered from adjacent plaintext, then confirmed by the compiler's solution. Written up on 2 Dec
2026 on the user's decision ("Build pages now"), with catalogue 3943 and 3941 taken out; the joint key of 3v.12+49r.1 is
`keys_eye/3v.12+49r.1.json` (70 signs = 70 letters) and the sign boxes of f. 3v are in `reviewed_boxes.json`
(`solve_30v/boxes_3v.py`, not reviewed by a person). Brice Dudout had shown from the catchword of 30v that the cipher ran
on to a lost or displaced page (`dudout/codicology/`, J23, 28 Nov), and his pre-registered free decipherment of the 81 signs
was measured as a failure with no reading (`dudout/f30v7b/`, 29 Nov). He is asked to review (PR 1184).
The 3v rows have had a second model reader (blind shape matching) and no person.
98v.10 tried the same day and not read (solve_30v/REPORT.md): transcription unchanged on a re-check, no text in the
volume with its repeat pattern, the dictionary search undecided. The stain shared by 98v and 99r shows they have faced
each other since the stain, not that f. 99 followed f. 98 in the text. On 3 Dec 2026 a letter 5-gram search proposed a
text for all 51 signs (four lines of rajaz about an old fur cloak); see "98v.10: a proposed reading" below. It was a
proposal then; the two open signs were settled on 27 Dec 2026 ("98v.10: deciphered" at the end).

## 88v.10 read from a parallel verse (13 Dec 2026; issue #2070, cameronswendt; `keys_eye/88v.10.json`)

Contributor: Cameron Wendt, GitHub `cameronswendt` (the issue form left the credit field empty; he gave the name and login in the thread), with ChatGPT (he names it Astra 6.3 Ultra). Result: key recovered from an external plaintext.

- The by-eye key (from the compiler's clear copy on 89r l.1-2, which is torn) had one cup shape S3 = ع at signs 3 and 27, ذ at sign 28, and no value for the dotted cup at sign 42. Contributor's reading: sign 3 plain cup (ع); signs 27 and 42 the dotted cup (غ; the dot is above the cup at 27 and inside it at 42); sign 28 = د.
- His script (`check.py` in the issue, two pinned inputs, SHA-256 checked) tests the repeat pattern of the 44 signs against every 44-letter window of the OpenITI text of Ibn Aydamur al-Mustaʿsimi, al-Durr al-farid (2,854,895 letters, 2,854,852 windows). Rerun here on 13 Dec 2026: both hashes match; the by-eye grouping and the three other groupings give no match; the regrouped pattern (sign 27 the dotted cup) gives exactly one, offset 2201290, in entry 13,732: مشعوفة بخلافي لو أقول لها يوم الغدير لقالت ليلة الغار ("so in love with contradicting me that were I to say to her 'the day of al-Ghadir', she would say 'the night of the Cave'").
- The match uses the pattern only. The letters of the match then agree with the by-eye key, which came from the compiler's copy, at 41 of 44 signs; the three differences are the ones above. The compiler's copy as transcribed reads العذير, the record called the dots unclear: the same skeleton as الغدير. So the clear copy and the anthology agree on the skeleton and the cipher settles the dots.
- Dots checked by eye on the 1,800-px derivative of image 0181 (`docs/library/detail/0084_0181.jpg`) at his boxes (2339 x 2959 master pixels: sign 3 (1210, 1858, 1378, 1967); sign 27 (389, 1998, 557, 2107); sign 42 (700, 2152, 868, 2261)): 27 a cup with a dot above, 42 a cup with a dot inside, 3 a plain cup. The master TIFF itself was not opened.
- Caveats he states and we keep: the anthology was chosen after the verse was found, and a regrouping of the cups was needed to get the one hit, so the match shows the fit, not how likely it was to find it. Two cups with the dot in different places counted as one letter is his reading of the scan. Whether the verse is the compiler's own or quoted from the anthology is not known; the 89r l.2 word is supplied from the anthology, not read from the page.
- Open: a person (an Arabist, or a check on the master TIFF) has not confirmed the dots; the sign-list pages (`docs/ljs51-signs/`) and the generated key tables need a rebuild to show S16 = غ twice. Blocker: none for the reading itself.

## Remaining gaps
- 1r.2 verse 2 (catalogue 3938; f. 1r l.4-7, signs 4.12-7.9, 36 of the 76 signs) - blocker: illegible; no written plaintext (lost with the damaged first leaf), and the red letters over lines 5-7 are gone or reduced to dots on about a quarter of the signs (9 of 36) (two independent passes on the OPenn master, the only image online); 9 of its signs are shapes verse 1 does not use, so verse 1's key cannot supply them

## Escalation
- [x] siblings: the whole volume searched for each open cipher's plaintext (page pass, gap checks, recheck; the 1,034-passage group-length search for 30v.7); the misbound quire found 46v.11+13r.1, 20r.8+47r.1, 48r.8 and 49r.1
- [x] clear-pages: every clear passage of ff. 1r-106v read on the masters for the chain records; the open ciphers have none that fits
- [x] known-keys: the cross-cipher tests found no shared alphabet between distinct pieces (keys_eye/REPORT.md); the 47r key tried on 48r.8 (no), the 30r.4 key tried on 30v.7 (nine shared shapes, does not read it)
- [x] print: Mrayati et al. vols. 1-2, Mir 'Alam 2018, Qalqashandi, Safadi, Penn/Schoenberg/Digital Scriptorium (prior_art_2.md): no edition or decipherment of LJS 51
- [x] key-rebuild: 199 tables in keys.tsv, including the taṣḥīfī classes and the tree rule. The sign-alphabet keys come from the compiler's plaintext and await independent confirmation. 21 sign alphabets have 1,291 agreements in 1,296 red-letter comparisons. The test of 3v.12 as a simple substitution gave a chance-level fit.
- [x] retry (1r.2, 1 Dec 2026): siblings (42v.3 uses the same sign set with another key: 4 of 54 letters agree), known texts (the casebook plaintexts, five Mamluk corpora, 788,143 verses, OpenITI 700-900 AH: not a known text), key rebuild from the red gloss (verse 1 read), then verse 2 retried with that key, shape matching, a dictionary search and a metre search: no line that scans
- [x] retry: the unanswered chains rechecked on the masters (recheck_unanswered.jsonl, chains_missed.jsonl): 46v.11, 48r.8 and 49r.1 answered, 12v.8/12v.11 lost their candidates
- [x] outside-text search (1 Dec 2026): isomorph search of the open ciphers against the classical Arabic poetry corpus (788,143 verses) and the Mamluk corpora, with a planted positive control (solve_12v/): 12v.8 and 12v.11 read (two verses of Abd al-Samad ibn al-Muadhdhal); run on 30v.7 on 2 Dec 2026 (no source; best 50 violations against 12 for the control); 98v.10 run on 27 Dec 2026 by its decrypted words (solve_98v/usage.py, parallel.py): no copy of the verse, one parallel epigram of Ibn Nubata
- [x] retry (30v.7, 2 Dec 2026): clear-pages again with a shorter window (the clear line of 30v l.5 is groups 1-7), then a re-read of the look-alike signs on the master and the key rebuilt from that line: deciphered (solve_30v/REPORT.md). The same two moves were then due on 3v.12 (joined to 49r.1, 2 Dec 2026) and 98v.10 (signs re-read, no change; deciphered 27 Dec 2026)

## Transcription doubts
- 105v.6 heading mark - read: unresolved; checked: image, decode. The verse runs left to right. Its signs restore كم قد حللت من الالغاز معجمة at the damaged opening of the clear copy. The isolated pointed mark on the heading line could be a heading device or a prefix before كم. All 129 signs from line 6 onward align with the verse; the heading mark has no established value.
- tree 3.15 (f. 63v, row 3, tree 15) - read: ل; checked: image, decode, transcription (the sign cipher 63v.1 and the red letter); crown torn, L3 R4 at face value would be م, the couplet and the red letter give ل
- S6 (13r.11, f. 13r) - read: ب and once ي; checked: image, decode; one shape for both letters (a skeleton spelling), kept as written
- W4 (18r.11, f. 18r) - read: ر (8 times), م once; checked: image, decode; the one م is a look-alike, kept with the key's majority
- HK, OM, AY, XN, K (48r.8) - read: see targets/ljs51f48r; checked: image, decode; settled on that page's 2x re-read
- 43 plaintext words (errata.md, verdict c) - read: as in the chain records, marked [?]; checked: image, decode (the cipher's group lengths where keyed); not settled from the image, they keep their mark
- 1r.2 signs 2.11, 3.1, 3.8, 3.11 (f. 1r, verse 1) - read: م, غ, س, ه; checked: image, decode; the red letter over each is too faint to name, the letter comes from the word (المومنين, غضنفر, سوره); 2.11 is the same sign as 2.6 and 2.13 (م), the other three occur once
- 1r.2 verse 2 (signs 4.12-7.9) - read: unresolved; checked: image, decode, transcription (a second, independent pass over the red letters); the letters in reading_1r.2.md do not make a line that scans, so they keep their mark
- 22v.9 and 24v.6 sign classes - read: letter-shape classes; checked: image, decode; 22v.9 does not fit as a substitution (40%), 24v.6 breaks in the lam-alif-like and alif-like classes: both keys stay unconfirmed
- 98v.10 S15 and S17 (f. 98v l.12 and l.13) - read: د and ث; checked: image, decode; each shape occurs once and is clear on the image, so the doubt is the letter: S15 from the parallel in Ibn Nubata, S17 from the sense (reading_98v.10.md)


## 1r.2: verse 1 read, verse 2 open (1 Dec 2026; `reading_1r.2.md`, `keys_eye/1r.2.json` "reading")

Sign list (1 Dec 2026): 1r.2 is relabelled from the reviewed boxes, 76 signs under 30 shape labels and one abraded sign (X1).
The new S-labels are numbered by first occurrence and are not those of the earlier inventory (kept in keys_eye/1r.2.json
under inventory_2026_11), where S1/S2 and S5/S9/S16 were one sign each. Boxes: reviewed_boxes.json, applied with
`python tools/ljs51_apply_reviewed_boxes.py --images output/ljs51` after any re-segmentation and before the viewer builds
(`build_ljs51_viewer_data.py` and `build_ljs51_viewer_analysis.py`, both with `--signs signs_v3`).
Dividers (2 Dec 2026): the reading table now carries the dividers of the second attempt below (after 4.14 and after
5.12, so ten word groups) and of the box review (one after 7.9 closes the cipher). The word break before 7.3 has no
divider stroke (two dots above the sign, no stem) (`reading_1r.2.md`, keys_eye "reading": word_breaks_without_divider,
closing_divider_after).

The opening cipher of the volume (f. 1r l.2-7, catalogue 3938) is two verses in one invented alphabet with a later
reader's red letter over most signs. Counted on boxes reviewed sign by sign on the master (Daniel Bourdeau: boxes,
tracings of faded signs and shape matches, by eye for shape, not for the Arabic): 76 signs, by line 16, 14, 13, 12,
12, 9. The corpus inventory's earlier by-eye count was 79 and stays in the corpus totals. Word dividers are a stem
under three dots; sign 4.11 is the faded divider that ends verse 1; "7.10" is the first letter of the compiler's
remark in plain script.

- Verse 1 (signs 2.1-4.10, 40 signs): بباب امير المومنين غضنفر ذو سوره فاقت علي كل زاير = ببابِ أميرِ المؤمنينَ غضنفرٌ / ذو سَورةٍ فاقت على كلِّ زائرِ,
  "At the gate of the Commander of the Faithful is a lion, whose fury surpasses every roaring one". Read from the red
  letters, the sign shapes (every repeated sign keeps one letter) and the sense; both halves scan as tawil, the second
  with a shortened first foot. Four letters rest on the word alone (2.11 م, 3.1 غ, 3.8 س, 3.11 ه). Not found in
  OpenITI (700-900 AH repositories) nor in the 788,143-verse corpus. Model reading; no Arabist has checked it. The reviewer also read and rated each red letter; the final letters differ from his earlier readings at 2.11, 2.13, 3.14 and 4.9. The opening words begin two other tawil verses in the verse corpus.
- The key from verse 1: 19 letters (ب ا م ي ر ل و ن غ ض ف ذ س ه ق ت ع ك ز). The long misreading that blocked it: the
  S-shaped red mark over the bowl sign is a dotless ي, not ك.
- Verse 2 (signs 4.12-7.9, 36 signs, 9 word groups): not read. State: [?]تي [?]ري[?] عاد بالم[??]ه ت[?]ي ال[?]رار[?] [??] ابن ثاير. Standing on a red letter or a known
  sign shape for each letter, seldom both: عاد (5.5-5.7, red letters only), بالم (5.8-5.11), ابن (7.3-7.5), ثاير (7.6-7.9, rhyming with زاير). No wording of the open words
  scans as tawil (metre search per half-line over a vocalised lexicon; the close نِ ثائرِ needs short-long before اب,
  which ال?رار? cannot give), so one or more letters are wrong or a sign is missing from the count. About nine signs could not be matched to a sign of verse 1 (4.12, 5.1,
  5.4, 5.5, 5.7, 5.12, 6.1, 6.4, 6.8; 6.12 = 7.1 is a tenth, close to the ي hook of 4.9). A second, independent pass
  over the red letters gave 9 of the 36 as unreadable or without red (5.8, 5.11, 5.12, 6.1, 6.5, 6.10, 6.12, 7.1, 7.2).
- Not a known text: casebook plaintexts, five Mamluk corpora, the verse corpus, OpenITI phrase searches. Sibling 42v.3
  uses the same sign set with a different key (4 of 54 letters agree) and confirms the dotted-stem dividers.
- Writer: the heading of f. 1r seems to read "ثم كتب لي شمس الدين ابن ... المذكور" (the writer of 42v.3?); not
  established, and the correspondents table leaves 1r.2 without names.
- Tools: `signs_review.py` (box, lasso and trace review page), `red_1r_*.py` (red-letter checks, shape matching,
  dictionary and metre searches); working images and the review exports are in `output/ljs51/red_1r/` (git-ignored).

Second attempt on verse 2 (1 Dec 2026, after the sign list was relabelled; not read):
- Word division. Enlarged crops of the worn left ends of lines 4-6 show a word divider (dots over a stem) after 4.14,
  after 5.12 and after 6.12. The one after 5.12 is not in the reviewed boxes: with it, 5.8-5.12 (بالم + one sign) is a
  word and 6.1-6.2 (one sign + ه) is a word of its own, ten word groups instead of nine. Left of the divider that closes
  line 6 there is more faint ink (a short upright stroke and two low strokes, about x 700-780 of the master): possibly a
  lost sign at the line end, not established.
- 6.12 and 7.1 (one sign, label S29) have the form of verse 1's ي at 4.9 (an open C), fainter and with a heavier top.
  As ي they give ال[?]راري (البراري, الدراري, الذراري, السراري are the words of that shape in the verse corpus) and
  ي + the abraded 7.2, which with the next word would be يا ابن ثاير. That wording does not scan: a tawil line must
  end short-long-long-short-long-short-long, and راري يا ابن ثاير puts a long syllable where the first short is needed.
  So one of 6.10 (ا, by shape; its red letter is gone), S29 = ي, or the two-sign count of 7.1-7.2 is wrong.
- Syllable count. With 36 signs and the long vowels and closed syllables that the firm pieces already hold, the line
  as counted has at most about 25 syllables; tawil needs 28. Signs are missing from the count, or the line is defective
  (verse 1's second half is itself one syllable short as read: ذو سوره where له سوره or وذو سوره would scan).
- Searches. Web search for the verse 1 wording and for its key words: nothing. Verse corpus (788,143 verses): 41 verses
  end in ثاير, none with ابن before it and none with عاد, بالم or a word of the ال[?]رار[?] shape; word-pair search
  over the slots (each open sign as any letter) gave no pair that carries across two slots except يا ابن.
- Red letters looked at again at 5x and 6x: over 4.14 a bowl with two marks above it (ت rather than ي); over 6.3 a
  bowl with dots (ت or ن); over 6.4 a clear ل; over 6.2 a ring (ه). None of this fixes a word.
- Metre search (solve_1r2/metre.py, metre2.py): vowelled word forms from the verse corpus (317,196 bare forms) are
  fitted to each word slot's sign pattern, and a beam keeps only word sequences that scan as tawil, ranked by word
  and word-pair counts. Check on verse 1: the line scans only with a short-long word where ذو stands (له, لها, على
  come out), so verse 1's second half is a syllable short as written. Verse 2 with the 36 signs as read and the ten
  word groups: no sequence scans. With the looser settings (second foot free, word 7 of two to four letters, a lost
  first letter, a lost word before word 7, words 4 and 4b joined) sequences scan, but none makes a sentence. Verse 2
  stays unread: the open signs and the missing syllables leave the line under-determined.
- Reviewer's call (1 Dec 2026): the faint ink left of the divider at the end of line 6 is a sign. Verse 2 then has
  37 signs and word 7 is three signs (the faded sign, 7.1, 7.2); the sign has no box yet and is not in the sign list,
  which still counts 76. Whether 6.12 and 7.1 are verse 1's ي was left open. Metre search rerun with the three-sign
  word 7 (solve_1r2/cfg3.json): still no sequence that scans and makes a sentence.
- Second half, working hypothesis (1 Dec 2026, not a reading). Verse 1's second half as read opens with two long
  syllables (ذو سو), the licensed dropping of the first short of a tawil half-line. Tested by half-line
  (solve_1r2/metre3.py, cfg4.json): ت[?]ي ال[?]راري + a lost word of two or three syllables at the worn end of line 6
  + يا ابن ثاير scans, with or without that dropped short; e.g. تضي(ء) / تجي(ء) / تحيي + الدراري + فيك / منك. The
  letters of 6.4 and 6.8 and the lost word are not fixed, so this is a frame, not a text. The first half does not scan
  with عاد بالم… in any wording of 4.12-6.2 as counted (only a short-long word in place of عاد scans, and عاد stands
  on a clear red ع ا د): signs are probably also lost at the worn ends of lines 4 and 5, which is why a divider
  follows 5.12 and 6.1-6.2 would be the tail of a word begun there.
- Conjecture tested and not adopted (1 Dec 2026): ذاك كريم عاد بالمشرفيه / تلك الدراري [..] يا ابن ثاير. It scans in
  both halves with the dropped first short (solve_1r2/cfg5.json), and the red letters over 4.12-4.14 can be read
  ذ ا ك. Against it: 4.13 is the sign of 4.1 and 6.3 (ت), not the ا sign; 6.5 has the open-C form of verse 1's ي
  (2.7), not a form of its own, so تلك needs ي read as ك; بالمشرفيه needs two signs (ر ف) after 5.12, where the page
  shows a word divider and then clean paper. With the signs as they stand (… عاد بالم[?] | [?]ه | تلي …) neither half
  scans. Verse 2 stays unread.
- Measured sign matching (1 Dec 2026, solve_1r2/match.py): ink of each sign cut from the master (dark against the
  local background, red removed), scaled to one frame, and compared by chamfer distance over small rotations,
  stretches and shifts, plus a size term. Calibrated on verse 1, where the letters are known: same-letter pairs sit
  below different-letter pairs 93% of the time, and the nearest neighbour of a verse 1 sign has its letter in 27 of
  30 cases. The method is weak on faded signs and wide boxes (it misses 7.5, which by eye is plainly the ن sign).
  Verse 2 signs matching a verse 1 sign below the 1% level of different-letter pairs: 5.6, 5.9, 6.10, 7.3, 7.7 (ا),
  6.7 (ل), 6.9, 6.11, 7.9 (ر), 7.4 (ب). New from it, checked by eye afterwards:
  - 5.4 is the ف sign of 3.4 (stem, bowl, closing loop), not a new sign: word 2 ends in ف, so [?]ريف, and شريف if
    5.1 (a new sign, under a toothed red letter) is ش.
  - 4.12 is nearest the ق sign of 3.14 (a tall wavy stroke), at the edge of the strong level.
  - 4.13 and 6.3 are one sign, but it is not the form of verse 1's ت at 4.1; the letter ت for it rests on the red
    letter over 6.3 alone.
  - 5.3 and 6.5 are one sign and nearest verse 1's ي; 4.14 (two detached bars, faded) does not match them.
  - 6.12 and 7.1 are nearest verse 1's ي (4.9) but not within the strong level; 5.2 is nearest the ل and م signs
    by measure while its red letter is ر.
  - No match for 5.5, 5.7, 5.12, 6.1, 6.4, 6.8, 7.2, 7.6: these stay signs of their own.
  Conjecture from this for the opening, not adopted: قتل شريف عاد بالم… (it scans with the dropped first short).
- After the matching (1 Dec 2026): whole-line metre search with word 1 = قت[?] and word 2 = [?]ريف
  (solve_1r2/cfg6.json): no wording scans, with or without the dropped first short in either half, so the metre
  cannot be used to choose words while signs are missing. By eye, two more possible identities, neither measured as
  a match: 6.1 has the build of the ه sign of 3.11 (broken top strokes, a stem, a bowl below), which would make
  6.1-6.2 ه + a sign under a red ring (هو or هم); 6.8, a bare stem, could be the و sign (2.12, 3.7) with its top hook
  worn off, and the small red hook over it is like the red و over those. Skeleton as it stands:
  قت[?] [?]ريف عاد بالم[?] | [?][?] | ت[?]ي ال[?]رار[?] | [faded sign] ي[?] | ابن ثاير.
- Proposed reading on the model's own sign calls (the reviewer left them to the model; table in reading_1r.2.md):
  حتي شريف عاد بالمر هو تلي الدراري ايا ابن ثاير. Low confidence on حتي, بالمر, هو, the د of الدراري and ايا; it does not scan
  and the sentence is weak. Not counted as read.

Verse 2 re-read from the red letters under a decorrelation stretch (1 Dec 2026; a reading of every word, metre not confirmed):
- Method. The page crop is flattened (Gaussian background removed per channel), converted to LAB, whitened by PCA and
  re-centred (`solve_1r2/dstretch.py`, the DStretch method used on faded pigment). The later reader's red letters, most
  of them near-invisible in the plain scan, come out saturated red; each was read at 6x beside the plain crop
  (`solve_1r2/dstiles.py`, sheet by `solve_1r2/sheet.py`). All sign calls below are the model's.
- Red letters now legible: over 4.12 the head of ف with its dot, over 4.13 a tooth with two dots to its right (ت), over
  4.14 a bowl (ى); over 5.1 a toothed body with a three-dot cluster above (ش), 5.2 ر, 5.3 a small cup (ي), 5.4 a flat
  stroke with a head at the right (ف); 5.5 ع, 5.6 ا, 5.7 د; 5.10 ل; over 5.12 an upright with a loop at its foot (ط);
  over 6.1 dots only (ي, body lost), 6.2 a ring (ه); 6.3 a bowl with dots (ت), 6.4 ل, 6.5 dots (ي); 6.6 ا, 6.7 ل,
  6.8 a small angled letter (د), 6.9 a tick (ر), 6.11 a tick (ر); 7.3 ا, 7.4 ب, 7.5 ن; 7.6 ث with its dots stacked,
  7.8 a small mark, 7.9 ر; over 7.2 three dots stacked as over 7.6 and no body (ث).
- Dividers. The stretch also shows the dividers inside lines 6 and 7 (dots over a stem): after 6.2, after 6.5, after
  7.2 and after 7.5, which confirms the word groups.
- Sign calls. 6.1 is the open-C ي sign with a cross tick (compare 4.4); 6.2 is the ه sign of 3.11; 5.12 is a new sign,
  and of the letters not yet used by either verse only ط makes a word of بالم[?]يه; the faded ink at the end of line 6
  is taken as the ل sign (short slanted strokes); 6.12 = 7.1 is the ي sign of 4.9. The red letters give ل over the
  circle 6.4 and د over the stem 6.8, signs that are not verse 1's ل and not 5.7's د: either the alphabet has second
  signs for some letters or the reader erred there.
- Reading: فتى شريف عاد بالمطيه تلي الدراري ليث ابن ثاير, "A noble youth who came back on his mount, following the
  bright stars: a lion, the son of an avenger." The ليث answers the غضنفر of verse 1.
- Grades. فتى, شريف, عاد, ابن, ثاير: red letters legible. تلي and الدراري: red letters legible, two signs with a second
  form. بالمطيه: ب ا ل م by sign, ط from the red letter and the unused-letter argument, ي and ه by sign (المنيه is the
  alternative if 5.12 is a second ن). ليث: weakest (faded first sign, 7.2 abraded, red dots only); يا is the alternative.
- Open check: the line as read does not scan as tawil (it is three syllables short, as every wording of the counted
  signs is), so either signs are lost or the couplet is defective. The reading is given as probable, not as verified.

Verse 2, metre found and the eighth word settled (1 Dec 2026, later the same day; supersedes ليث in the entry above):
- The line as read from the red letters is not tawil and cannot be made tawil (21 syllables against 27-28). It scans
  as rajaz: فَتىً شَريفٌ عادَ بِالمَطِيَّه = short long short long | long long short long | short long long, and
  تَلي الدَّراري يا ابنَ ثائِرِ = short long short long | long long short long | short long. The two halves agree on
  their first eight syllables. With ليث the second half does not scan (long long long short in the second foot); with
  يا it does. So the eighth word is يا (7.1 ي by sign, 7.2 the ا sign, an abraded ring whose tail runs into the
  crease), and the faint ink left of the divider that closes line 6 is not counted as a sign (the reviewer had
  judged it a sign; the call here is the model's, on the metre).
- Second signs for a letter are a feature of this alphabet, not an error of the red reader: ع has one sign at 4.2
  (علي) and another at 5.5 (عاد), both under a clear red ع. On the same pattern: ل at 6.4 (circle) beside the ل sign
  of 6.7, د at 6.8 (stem) beside 5.7, ف at 4.12 beside 3.4 and 5.4.
- Reading of verse 2: فتي شريف عاد بالمطيه تلي الدراري يا ابن ثاير. "A noble youth has come back on his mount. You
  follow the bright stars, son of an avenger." Grade: probable. Doubtful letters: 4.12 ف, 5.12 ط (ن would give
  بالمنيه), 6.1 ي, 6.8 د, 7.2 ا. Verse 1 (tawil) and verse 2 (rajaz) differ in metre; left as found.
- Recorded in keys_eye/1r.2.json (verse_2 text, letters, state "read, probable"), on the page fragment
  writeups/1r.2.html and in translation_supplement.md. The corpus tables (chains_all.json, texts/) still carry verse 1
  with "[... 9]" for verse 2: the page's count stays 40 of 76 until the verse 2 reading is reviewed.

Verse 2: the proposed reading did not pass review (1 Dec 2026, evening). Verse 2 stays not deciphered.
- Blind re-read. A separate instance of the model was given the stretched tiles of the 33 glossed signs and no wording.
  It agreed on the clear red letters only: ل at 6.4 and 6.7 (high), ا at 6.6 and 7.3 (high), the ن or ت bowl at 6.3
  (high), ه at 6.2, ن at 7.5, ث at 7.6, ر at 7.9, dots only over 6.1 and 6.5. It did not arrive at the letters the
  proposal needs elsewhere: 5.1 (it gave لا, ك, ى, not ش), 4.12 (د, ك, ر), 4.13 (ا, ل: one upright), 5.2 (ل, ن, ك),
  5.4 (ب, with a dot below), 5.12 (a loop on a stem: ف, و, م), 6.8 (ل, س, ن), 7.2 (dots: ت, ن, ي). On the signs: 6.2 is
  the sign of 3.11 (yes); 6.1 as the ي sign (cannot tell, leaning no); 6.12 = 7.1 (yes) and = 4.9 (leaning yes); 7.2 as
  the ا sign (cannot tell: the crease runs down to the left, the ا tail curves right); 4.2 and 5.5 differ (yes);
  6.8 and 5.7 differ, 6.4 and 6.7 differ (yes).
- Prosody review. A separate instance, given only the two lines, scanned verse 1 as tawil (kharm at the start of the
  second half, rare there; a dropped و is possible) and verse 2 as 11 + 10 syllables, six short of tawil, failing at
  the fourth syllable. First half acceptable rajaz; the second half's ending (short long) is not a canonical rajaz
  close, and the halves do not rhyme with each other. Sense: grammatical but flat; عاد بالمطيه odd (one returns على a
  mount). Likelier words named for their slots: بالمنيه, البراري. Verdict: unlikely to be the intended partner of
  verse 1; words probably missing or misdivided around شريف عاد and before يا ابن.
- So the wording فتي شريف عاد بالمطيه تلي الدراري يا ابن ثاير is kept as a proposal only (keys_eye verse_2: state
  "not read", the letters with question marks). Firm: عاد, بالم, ل at 6.4 and 6.7, ابن, ثاير, and that some letters
  have two signs (ع at 4.2 and 5.5).
- Blocker for the rest: illegible. The red letters over 4.12-5.4, 5.8-5.12, 6.8-7.2 do not resolve on the one image
  online even after the stretch, and two readers of the same pixels disagree on them.

The compiler's comment after cipher 1r.2 (1 Dec 2026, seen on the master image; partly legible):
- The cipher ends at 7.9 with a divider. The rest of line 7 and line 8 are plain Arabic in the compiler's hand:
  وجعل (end of line 7), then on line 8 [..] الالف واحدا لعلمه [..] حرف [..], "and he made [the sign of / for] the alif
  one, because he knew [..] letter [..]". The words between لعلمه and حرف and the end of the line are not read; line 9
  is lost with the damage to the leaf.
- What it tells: the sender gave the alif a single sign on purpose, which implies the other letters were given more
  than one. That agrees with the page: ا is one sign throughout (the ring with a long tail), while ع has two signs
  (4.2, 5.5), ي two (bowl, two bars), and the red reader's ل sits over two signs (6.4, 6.7).
- Consequence for verse 2: a sign that verse 1 does not use need not be a new letter; it can be the second sign of a
  letter verse 1 already has. The argument used for ط at 5.12 (the only unused letter that makes a word) does not hold.
- Heading (line 1): ثم كتب لي شمس الدين ابن [..] المذكور. The name after ابن begins الص and may be الصايغ; not certain.

Verse 2 against the red reader's own alphabet (1 Dec 2026, late; no reading):
- Method. The 40 red letters of verse 1, whose letters are known, were cut from the stretched image and set out by
  letter as a reference for this reader's hand (`solve_1r2/ref.py`). The hand writes isolated forms: ب a flat stroke
  with a dot below, ف a bowl with a dot above its right end, ن a deep U with a dot, ل a tall hook, م a small head with
  a tail down, و a comma, ر a short curved stroke, ي a dotless S rising to the right (2.7, 4.4, 4.9) or a small
  crescent (2.15), ت a flat bowl with two dots, ذ and ز an angle or curve with a dot, ق a ring over a bowl with dots.
- Unclear verse 2 letters set against it: 4.13 a head with a tail down, the form of م at 2.13 (not ت); 4.14 a deep U,
  the form of ن at 3.3 with no dot left, or the small crescent ي of 2.15; 4.12 a blob with a stroke rising to the
  upper right, the form of the reader's ي or of ك at 4.5; 5.3 the crescent ي of 2.15; 5.2 the ر of 2.8; 5.12 an
  upright with a loop at its lower right, which no verse 1 letter has (ط is written so); 6.8 a bowl at the left with
  an arm rising to the right, nearest the reader's ي, also possible for ب or س with the dots lost; 6.2 a closed ring
  (ه); 6.1 and 6.5 dots with no body; 5.1 has no counterpart in verse 1 (a cup with a long arm to the upper right and
  a mark above).
- Signs: 4.13 (a stem with an open curl at its foot) is not the sign of 6.3 (a stem standing on a closed base); it is
  close to the faint م sign of 2.6. So the first word is not [?]تي. With 4.13 = م and 4.14 = ن or ي the word is
  [?]من or [?]مي (زمن, يمن, كمن, ثمن, ممن are words of that shape); none is fixed.
- This weakens the proposed فتي and leaves 5.1, 5.12, 6.8, 7.1-7.2 as before. Verse 2 stays not deciphered; the
  proposal in keys_eye is kept only as a record of the attempt.

Hypothesis rounds on verse 2 (2 Dec 2026; five hypotheses a round, each tested; no reading claimed).
Round 1:
- H1, the compiler copied the plaintext under the cipher on f. 1r: confirmed for verse 1 only. Line 10 of the page
  (faint, under repair tissue) opens باب امير المومنين after background removal, the opening of verse 1 as read from
  the red letters. The rest of line 10 and lines 11-14 do not come out on the master image; only two line ends show
  where the tissue is torn: [..]شكور (مشكور?) and مطاع شديد. Verse 2 is not recovered this way.
- H2, the sender is the Shams al-Din Ibn al-Rida al-Hanafi of 42v.3: confirmed. The heading reads
  ثم كتب لي شمس الدين ابن الرضى المذكور; the name has the ض and returning ى of الرضى on f. 42v. The guess الصايغ is
  withdrawn. المذكور shows he was introduced earlier, so f. 1r did not open the book.
- H3, the remark after the cipher is the usual lam-alif remark: confirmed on a re-read at higher zoom. Line 7 end and
  line 8 read وجعل اللام الف واحدا لعلمه [..] المذكور في ال[..] (the م of اللام has its tail below the line): he made
  the lam-alif one sign, as the compiler says of 42v.3 and of 106v.6. The reading of 1 Dec (the alif one sign, so
  other letters have several) is withdrawn. Two signs for ع (4.2, 5.5) and for ل (6.4, 6.7) still stand on the red
  letters, but the remark no longer explains them.
- H4, a lam-alif sign stands in verse 2 (verse 1 has no لا) and it is 5.1: supported. 5.1 is a sign verse 1 does not
  use; its red letter is a cup with a long right arm and a mark above, the form of an isolated لا (the blind re-read
  of 1 Dec gave لا first). With it the second word is لا + ر (5.2, by sign and red) + ي (5.3, by sign and red) +
  5.4, whose red letter is a flat stroke with a dot below (ب; the 1 Dec blind re-read saw the same dot): لا ريب,
  written as one group. 5.4 is not the ف sign of 3.4 and 3.12 (those have the loop at the left and no tall stem).
  Working reading of 5.1-5.4: لاريب, medium confidence; شريف is dropped.
- H5, the key of 42v.3 carries over to 1r.2 sign by sign, or by a fixed shift of the alphabet: not confirmed. Shared
  shapes mostly carry other letters (the ε with a tail is ل there and ا here, the ط shape ع there and ت here, the ring
  ح there and ل here, the ٢ is ق there and و here; only the comb ن and the ص-boat ك agree), and no shift in abjad or
  hija order fits those pairs.
Round 1: 4 of 5 confirmed or supported.

Round 2 (2 Dec 2026), the first word and three doubtful letters, each set beside known red letters:
- H6, 4.14 is ي: confirmed. The sign is the two-bar ي sign (6.5, 7.8) and the red letter is the small crescent that
  stands over the ي of 5.3 and 2.15.
- H7, 4.12 is ك: supported by the red letter only. It is a diagonal rising to the upper right from a foot, the form of
  the red ك over 4.5 (and of this reader's ك on f. 1v). The sign is not the ك sign of 4.5.
- H8, 4.13 is م: supported, as on 1 Dec (a head with a tail down, the red م of 2.13).
  With H6-H8 the first word is كمي (kamiyy, an armed champion). Medium to low confidence: one letter by sign, two by
  red letter alone.
- H9, 5.12 is ن (بالمنيه): not confirmed. The red letter is an upright with a loop, not the dotted cup of 3.3 and 7.5.
- H10, 6.8 is ذ (الذراري): not confirmed. The red letter is a small open cup, not the angle with a dot of 3.6.
Round 2: 3 of 5 confirmed or supported.
Round 3 (2 Dec 2026), against the same reader's red letters on f. 1v (cipher 1v.3, plaintext known):
- H11, the new words occur together in the verse corpus: not confirmed (كمي لا and لا ريب عاد do not occur).
- H12, 5.12 is ط: confirmed. The red ط of طرفي on f. 1v (row 5) is an upright with a loop at its lower right on a
  short base, the form over 5.12. With 6.1 ي and 6.2 ه the word is بالمطيه.
- H13, 5.1 is لا and not ك on the form alone: not confirmed. This reader's ك also has a long rising arm; f. 1v has no
  لا to compare. لا is kept because كريب is not a word, لاريب is, and the compiler says the cipher has a lam-alif.
- H14, 6.8 is ب (البراري): not confirmed. The red letter is a small cup with no dot left; ب is the only letter that
  makes a word of ال[.]راري with that form, which is not a reading of the letter.
- H15, the line as now proposed scans as tawil: not confirmed.
Round 3: 1 of 5 confirmed.
Wording after round 3, a proposal and not a reading: كمي لاريب عاد بالمطيه تلي ال[ب]راري ي[ا] ابن ثاير. Firm or
supported: كمي (medium to low), لاريب (medium), عاد, بالمطيه (medium), ابن, ثاير. Open: 6.5 (dots only), 6.8,
7.1-7.2, and the metre.

Rounds 4 to 6 (2 Dec 2026): no hypothesis confirmed in three rounds running, so the rounds stop here.
Round 4:
- H16, a blind re-read by a separate instance of the model (14 red letters, no wording given, this reader's letters
  on f. 1v as reference) gives the letters called in rounds 1-3: not confirmed as a whole. It agreed on ك for 4.12
  (first choice, low confidence), ب for 5.4 (first), ط for 5.12 (first, low), ت for 6.3 (high). It did not agree on
  م for 4.13 (it saw one slanted stroke: ا, ل, د) or on ي for 4.14 and 5.3 (a cup: ن first, ي third), and for 5.1 it
  put ك before لا. Specks only over 6.1, 6.5, 7.1, 7.2.
- H17, 7.2 is the ا sign (يا): not confirmed (specks and an abraded sign on a crease).
- H18, 6.8 against the reader's letters on f. 1v: not confirmed (a cup with no dot: ن by form, which makes no word).
- H19, the sixth word is تلك and not تلي: not confirmed (6.5 is the two-bar ي sign of 7.8).
- H20, the lost lines of f. 1r show through on f. 1v: not confirmed (nothing mirrored there; the leaf is torn and
  patched at that corner).
Round 5:
- H21, 4.13 is the ا sign (كان for the first word): not confirmed (a stem with a curl at its foot, not the ring with a
  long tail).
- H22, verse 1 is found on the web: not confirmed. H23, the verse 2 wording is found on the web: not confirmed.
- H24, 6.8 is ن: not confirmed (النراري is no word). H25, 5.2 is ل: not confirmed (5.2 is the ر sign of 2.8).
Round 6:
- H26, the first word is كمن (4.14 the ن sign): not confirmed (4.14 is not the comb on a stem).
- H27, 6.8 is a stray stroke and not a sign: not confirmed (it has its own red letter).
- H28, 6.9 and 6.11 are different signs: not confirmed (both the crossed loop of 2.8).
- H29, the sign of 6.12 and 7.1 is a letter other than ي that makes better words: not confirmed (no letter gives a
  word for both ال[.]رار[x] and [x][.]).
- H30, the line ends مطاع شديد and [..]شكور on f. 1r belong to the plaintext of this cipher: not confirmed (neither
  fits the end of verse 2, ابن ثاير).
State of verse 2 after the rounds: not deciphered. Proposal: كمي لاريب عاد بالمطيه تلي ال[.]راري ي[.] ابن ثاير
("A champion, no doubt, came back on the mount ... son of Thāʾir"). Grades: عاد, ابن, ثاير firm; لاريب and بالمطيه
medium (two of their letters each agreed by the blind re-read); كمي low; تلي by sign; 6.8 and 7.1-7.2 open. The line
does not scan as the tawil of verse 1. Blocker for the rest: illegible on the one image online; the compiler's own
copy of the plaintext on the same page is under repair tissue.

Verse 2: twenty more rounds of tested hypotheses (2 Dec 2026, rounds 7-26; five hypotheses a round, 99 in all since round 8 tested four, 16
supported). Verse 2 stays not deciphered. The proposal of rounds 1-6 (كمي لاريب عاد بالمطيه تلي ال[.]راري ي[.] ابن ثاير) is revised to
[.]تي ظريف عاد بالمطيه تلي ال[.]راري [.]ي[.] ابن ثاير. No sign call was referred to a person.
What changed:
- Word 1 is [.]تي, not كمي. 4.13 is the ت sign (a stem on a looped base, as 6.3 and 4.1), not the م sign of 2.6 (a
  stem with a hook); checked twice (rounds 8, 26). 4.14 is the two-bar ي sign. 4.12 is a sign verse 1 does not use;
  its red letter was read ك, م or ف by the blind readers and is not fixed (فتي would be the natural word; متي possible).
- Word 2 is probably ظريف, not لاريب. 5.4 red is ف as the second blind reader's first choice (the dot below judged
  stray); 5.1 is a sign verse 1 does not use, red read ظ or ك (كريف is no word). لا ريب is rare in the verse corpus
  (20 in 788,143, 8 of them لا ريب فيه). Grade medium-low. ظريف occurs elsewhere in the manuscript (rhymed piece,
  texts/arabic_0054_0077.md line 133).
- Word 3 عاد stands (5.5 red an undotted ع; جاد and حاد not supported by the red letter).
- Word 4 بالمطيه stands at medium: 5.12 red is ط as two blind first choices, the only lexicon fit for بالمط?ه; 5.11
  is the م sign (بالعطيه rejected).
- Word 7 has three signs, not two: there is a faint sign with its own red speck at the end of line 6, after the
  divider that closes ال[.]راري; then 7.1 (the sign of 6.12, ي) and 7.2 (abraded on a crease, not visibly the alif
  sign). Before ابن the commonest words of that shape in the corpus are the vocatives فيا 53, ايا 37, ويا 35; سيف 20,
  جيش 4, شيخ 0. None is shown by the signs or the red specks.
- 6.8 stays open (الدراري 125 in the corpus, البراري 11).
Structure:
- Verse 1 uses 19 letters; verse 2 brings 11 or 12 signs verse 1 does not use. In 20,000 random pairs of corpus
  verses the second verse brought 9 or more new letters in 1.7% and 10 or more in 0.4%. So the excess is not chance:
  either the couplet was built to cover the alphabet or some letters have second signs. Second signs are certain for
  ع (4.2, 5.5) and ل (6.4, 6.7) from clear red letters, so a strict one-sign-per-new-letter assignment is excluded,
  and it gave no sentence when tried (solve_1r2/pangram*.py).
Metre: nothing scans as tawil (rounds 7, 21: 23-24 syllables against 27-28). The first half scans as rajaz with a
pause at بالمطيه; the second half scans only with a two-sign يا ابن, which the sign count contradicts. Unresolved.
Controls:
- Blind reader on ten known red letters of verse 1: first choice right 6 of 10, in the top three 8 of 10 (known ك
  read as م, known ف read as ن). That is the ceiling for any red-letter argument here.
- The second blind reader (given the f. 1v hand as reference) has the proposal's letter in its top three at 5 of 6
  doubtful places; the first (no reference) at 0 of 5.
- A template matcher of red-letter masks failed its own control (top choice 5 of 29) and was not used.
Sources and copies: no other copy or capture of f. 1r online, no transcription in Penn's record, no quotation of the
verses or of Ibn al-Radi found (rounds 14, 23). The plaintext copy under the repair tissue (lines 9-12) gave nothing
more under black-hat filtering (round 22).
Round log (H = hypothesis; names in plain transliteration):
- R7 metre (tawil beam search, cfg7): H31 H1=4.12-6.2 with kmy/la ryb/ad/bilmatiyya scans: no. H32 W1 free: no. H33 W2 one word: no. H34 H2 tly al?rary .. ibn ?ayr: no. H35 H2 loose: no. 0/5
- R8 sign identity (plain tiles): H36 4.13 = t sign S16 (4.1, 6.3; open loop; red tooth + two dots): supported. H37 6.1 = y sign 4.4: no (distinct). H38 6.12/7.1 = y sign 4.9: no (distinct small C with dot). H39 5.4 = f sign 3.4: no. H40 (moved to R9). 1/4+
- R9 first letter and W2 (f.1v forms of j/kh, corpus): H40 4.12 red = h (hatta): no (his h/j/kh body is a zigzag). H41 5.4 red = j/kh: no (flat bar + dot below; b stands). H42 W1 = ktb: no. H43 4.12 red = m (mata; his m on 1v is a long slanted stroke): possible, not confirmed. H44 corpus has X la rayb + verb: no (la rayb 20 times in 788k verses, 8 of them la rayb fihi). 0/5
- R10 LM decode (lmdecode.py, wide letter sets): H45 top line = proposal: no. H46 W2 = karim: no (5.4 red not m). H47 tilka al-harara: no (6.5 is y sign; 6.12 not h sign). H48 bil-mawadda/mahabba: no (5.12 not w sign). H49 ya ibn favoured by LM: yes but trivial, not counted. 0/5
- R11 pangram structure (pangram.py, pangram2.py): observation: verse 1 uses 19 letters; 10 are missing (th j h kh d sh s. t. z. + lam-alif = the 29 of the alphabet with lam-alif); verse 2 has 10-11 signs verse 1 does not use. H50 strict pangram (each new sign = a missing letter): no (7 consistent assignments, none a sentence). H51 5.1 = z. (new sign, new letter; red = upright + loop + mark above, his t.-form with a dot) and 5.4 = f (red bar with mark above right; f sign by the first inventory): W2 = zarif: supported, medium-low. H52 5.5 = j (new sign, a has its own sign 4.2; red zigzag body is his j/h/kh/a family): jada bi- : possible, not confirmed. H53 5.4 is the f sign by shape: no (mirror form). H54 6.4 = lam-alif: no (tala + 6.5 gives no word). 1/5
- R12 metre and LM of the revised line (fata zarif jada bil-matiyya / tali al-darari ya ibn tha'ir): H55 H1 scans u-u- --u- u-- (rajaz trimeter): holds. H56 H2 scans the same: no (one syllable short at the close). H57 same metre as verse 1: no. H58 corpus has jada bil-X idiom: yes (jada bil-mal 7, bil-wasl 6 ...), supports jada over ada: counted. H59 al-darari far commoner than al-barari etc. (125 v 11): yes but 6.8 not d by sign or red: not counted. 1/5
- R13 structure tests (simulation, pangram3.py, TEI): H60 the number of signs new in verse 2 (9-11) is beyond chance for a second verse (20,000 random verse pairs from the corpus: P(>=9 new letters)=1.7%, P(>=10)=0.4%): confirmed; so either the couplet was built to cover the alphabet or verse 2 uses second signs. H61 a wording that uses all missing letters makes a sentence: no. H62 OPenn has another capture of f.1r: no. H63 bil-mat?a has one lexicon fit (bil-matiyya): yes, counted. H64 W5 under the new-letter rule (taji, tahi, tashi) beats tali: undecided, no. 2/5
- R14 web and lexical: H65 a known alphabet couplet with ghadanfar online: no. H66 revised wording online: no. H67 6.8 a variant of the d triangle (al-darari): no. H68 4.12 is the f sign: no. H69 hatta/shatta zarif reads better than fata zarif: no. 0/5
- R15 second blind check (reference: his letters on f.1v) and one sign test: H70 5.11 is the a sign (bil-atiyya): no (ring on a stem with a blob, the m sign of 2.11/2.13). H71 5.1 = z.: blind ranks z. = k first (low); karif is no word, zarif is: supported, counted. H72 5.4 = f: blind first choice (tick above right end as on his f; the dot below judged stray): confirmed. H73 5.5 = j (jada): no (undotted, a first). H74 4.12 = f: no (k > m > f). Also 5.12 = t. first choice again (medium). 2/5
- R16 control and W1: control: ten verse 1 red letters with known answers read blind: 6/10 first choice, 8/10 in top three; the known k (4.5) read as m first, the known f (3.4) as n first. H75 blind first choice >= 80% right: no (60%). H76 4.13 = t by red (upright with two small marks above): weak, not counted. H77 W1 = kana (three blind first choices): no (4.13 is not the alif sign, 4.14 not the n sign). H78 W1 = mata: undecided, no. H79 W1 = fata: undecided, no. 0/5
- R17 end of line 6 and start of line 7 (enlarged): H80 7.2 is the alif sign: no (a small abraded cluster). H81 the faint ink at the end of line 6 is a sign (it has a red speck above it): supported, counted. H82 7.1 is the sign of 6.12: yes (open C with a blob at the upper right), counted. H83 the eighth word is ya (two signs): no. H84 a divider stands between 6.12 and the faint ink: yes, counted. So word 6 ends at 6.12 and word 7 has three signs: [faint] + 7.1 + 7.2. 3/5
- R18 word 7 with three signs (LM): H85 word 7 is a vocative of the form [.]ya (the commonest three-letter words before ibn with y in the middle are fa-ya 53, a-ya 37, wa-ya 35): supported, counted. H86 the faint first sign can be named (f, w or alif): no. H87 7.2 red is the remains of an alif stroke: weak, not counted. H88 word 7 is wa-huwa (sign of 6.12/7.1 = h): no (not the h sign of 6.2). H89 the line with a three-sign word 7 scans as rajaz or tawil: no. 1/5
- R19 the faint sign at the end of line 6 (enhanced, beside known signs): H90 it is the w sign (wa-ya): weak, no. H91 the f sign: no. H92 the alif sign: no. H93 the two-bar y sign: no. H94 it is offset ink and not a sign: not shown, no. 0/5
- R20 template matching of red letters (tm.py: red masks, normalised, best correlation against 37 known red letters): control leave-one-out top1 5/29, top3 17/29. H95 the matcher is usable (top1 >= 50%): no (17%). H96 4.14 = y: top match y, tool unreliable, not counted. H97 5.3 = y: same. H98 6.8 = y-like crescent: same. H99 5.12 = t.: no reference t. on this page, matched d. 0/5
- R21 text-only prosody and wording review of the partial line by a separate instance: H100 some completion with these word lengths scans as tawil: no (23-24 syllables against 27-28). H101 the line scans as rajaz throughout: no (reviewer counted three shorts at bil-matiyyati tali when the ta marbuta is vowelled; with a pause at the half-line the first half is rajaz, the second is not settled). H102 a verse holding every letter is a known device (bayt yajma huruf al-mujam; reviewer from memory, not verified here): supported, counted. H103 jada or hadin is better than ada: not by the red letter (undotted ayn), no. H104 word 7 is jaysh or shaykh (pattern [.]y[.], each brings two missing letters): proposed, to test in R24, not counted. 1/5
- R22 the plaintext copy again (black-hat morphology after bilateral filtering, lines 9-12): H105 line 10 left of al-muminin gives letters: no. H106 line 11 gives letters: no. H107 line 9 beyond its right end: no. H108 black-hat brings out more than the Gaussian difference: no. H109 any ink is recoverable under the tissue left of mid-line: no. 0/5
- R23 web search for other witnesses: H110 another copy of the treatise with this page is online: no. H111 Ibn al-Radi's verses are quoted in literature online: no. H112 Penn's catalogue gives a transcription of f. 1r: no. H113 a facsimile differs from the scans: not shown, no. H114 another capture of f. 1r exists: no. 0/5
- R24 word 7 as a noun before ibn (tiles of 6.12, 7.1, 7.2; verse corpus bigrams): H115 jaysh (red over 7.2 would be three dots): two specks only, and jaysh ibn 4 in corpus: no. H116 shaykh: 0 before ibn in corpus, no dot evidence: no. H117 sayf (20 before ibn in corpus): 7.2 is not the f sign of 3.4 and the faint sign not the s sign: no. H118 a three-sign word 7 completes a rajaz second half: no (only two-sign ya ibn scans; sign count and metre conflict). H119 the corpus shows a three-letter word after al-darari or al-barari that fits: no. 0/5
- R25 searches of the verse corpus (788,143 verses, unvocalised) and of the manuscript's own readings: H120 a verse with ada bil-matiyya: no (bil-matiyya once, other verse). H121 a verse ending ibn thair: no. H122 fata zarif is an attested collocation: once (fata zarifan), weak, not counted. H123 zarif occurs elsewhere in LJS 51: yes, in the rhymed piece arabic_0054_0077 line 133 (kull zarif ... tawqi sharif), counted. H124 42v.3 by the same sender shares words with the proposal: no. 1/5
- R26 closing sign checks and agreement count: H125 4.13 is the t sign of 6.3 and 4.1 (stem on a looped base), not the m sign of 2.6 (stem with a hook): supported. H126 4.14 is the two-bar y sign of 4.4 and 6.5: supported. H127 the second blind reader (given the f. 1v reference hand) has the proposal's letter in its top three at the control rate (80%): 5 of 6 doubtful places (5.1, 5.4, 5.5, 5.12, 4.12; not 4.13): supported. H128 the first blind reader (no reference hand) agrees at those places: no (0 of 5). H129 4.12 can be fixed among f, m, k: no. 3/5

Verse 2: two new routes (2 Dec 2026, evening). Verse 2 stays not deciphered; one letter is now settled.
Route 1, the alphabet elsewhere in the manuscript (solve_1r2/alphamatch.py): negative.
- The 76 reviewed sign crops of 1r.2 were embedded with the shapes network (shapes/cnn.pt) and each sign's mean
  compared with every sign of the other 205 ciphers. Over all ciphers, 641 pairs matched in shape at cosine 0.6 and 33
  of them stood for the same letter (5.1%, the chance level). The best ciphers agree on 2 letters out of 4 to 6 shape
  matches (24v.6, 64r.3, 74r.3, 2r.4). No cipher shares this alphabet, so the unknown signs cannot be looked up.
  Printed alphabets outside the manuscript were not compared.
Route 2, the red reader's hand from the whole manuscript (redref.py, red1r2.py, redcnn.py, redens.py): worked.
- The same red hand glosses 25 pages. 1,028 red letters over cipher signs were cut from the master scans, 1,005 of them
  with a known letter from the readings (all 28 letters; ظ once, ث and ز five times each). The forms are constant
  (sheet: output/ljs51/red_1r/redref_a.png).
- A small network was trained on them with artificial fading. Held-out pages: first choice 86% (75% when faded).
- The red letters of f. 1r were cut again from the decorrelation stretch (red pieces assigned to the nearest sign,
  body and nearby dots kept; solve_1r2/red1r_cutouts.png). Control on the 40 known letters of verse 1, ensemble over ten
  cut-out settings and five seeds: first choice 33 of 40, top three 35 of 40; 19 of 19 at confidence 0.5 or more,
  10 of 13 between 0.3 and 0.5, 4 of 8 below 0.3. (The blind readers had 6 of 10.)
- Verse 2, with the cut-outs set beside the reference letters (solve_1r2/verse2_red_vs_reference.png):
  5.1 = ش (0.49 in the ensemble, 0.58 at the base setting; by eye a س body with dots above, the form of every ش in
  the reference, and nothing like this hand's ظ, which is ط with a dot). So word 2 begins with ش: شريف, as first
  proposed on 1 Dec, not ظريف (rounds 11, 15) and not لاريب.
  5.4: ب 0.42, ف 0.17 (a flat stroke with a mark at its right end). شريف is kept as the common word; شريب (drinking
  companion) is possible.
  5.5: ح 0.35, ج 0.25, ع 0.17. This lowers عاد from firm to open among عاد, حاد and جاد; the sign is not the ع sign
  of 4.2, and جاد بالـ is an attested idiom (round 12).
  4.12: س 0.37, م 0.13, ص 0.12; by eye a slanted band, thicker at the upper right. With the blind readers (ك, م, ف)
  the only letter on both lists is م (متي); not settled. 4.13: ن 0.23, which is ت with its dots faded as easily as ن.
  6.8: ب 0.20, س 0.19 (البراري or السراري); not settled. 5.12: no call (fragments; ط 0.08). 7.1, 7.2 and the faint
  sign: no usable red.
  Agreeing with the earlier reading at 0.5 or more: 6.3 ت, 6.4 ل, 6.6 ا, 7.3 ا, 6.11 ر.
- Proposal now: [.]تي شريف [.]اد بالمطيه تلي ال[.]راري [.]ي[.] ابن ثاير (was [.]تي ظريف عاد بالمطيه تلي ال[.]راري [.]ي[.] ابن ثاير).
- What is left cannot come from this image: 4.12, 5.12, 6.8 and word 7 have too little red left for any reader.

Two further tests on verse 2 (2 Dec 2026, later; no reading):
- Show-through on the verso. The mirrored image of f. 1v (0084_0007) was registered to f. 1r by correlating the recto's
  black ink with the verso's paper tone after its own ink was masked (`solve_1r2/showthrough_reg.py`): one clear peak,
  88 px across and 8 px up, z = 6.6, so recto ink does show on the back. The show-through map
  (`solve_1r2/showthrough.py`) is far too weak to give letter shapes: the well-preserved cipher lines 5-6 cannot be
  made out on it, the red glosses leave nothing, and the band of the covered plain copy (lines 9-12) shows only paper
  texture. Closed, negative.
- Joint decode (`solve_1r2/joint.py`). Evidence combined: the red-hand classifier's probabilities at the open places,
  the fixed letters at places written with verse 1 signs, the identity of the signs 6.12 and 7.1, and word and
  word-pair counts from the verse corpus. Best per word: word 1 متي, then حتي, ستي, فتي; word 2 شريف, then غريب, شريب;
  word 3 جاه, جاد, عاد, حاد within one unit; word 6 البراري, then الدراري, السراري; word 9 ثاير. Word 4 does not come
  out as بالمطيه (the classifier has no usable red at 5.12 and 6.1, and the word is rare), so that word rests on the
  sign evidence alone. Word 7 with the sign of 6.12 in the middle: فيا, ليك, ويا, ايا lead, none separated.
  The decode supports شريف and ثاير, puts ب beside د at 6.8 (البراري, "the wilds", against الدراري), and separates
  nothing at 4.12, 5.5 or word 7. No change to the proposal; verse 2 stays not deciphered.

Metre search rerun on the current letters (2 Dec 2026, later; no reading):
- Verse 1 rescanned by hand: first half regular tawil (faulu mafailun faulu mafailun); second half
  (ذو سوره فاقت علي كل زاير) opens with a long syllable, i.e. tawil with the first short dropped (kharm). So the
  licence is in the sender's own verse and was allowed in the search.
- `solve_1r2/metre3.py` with `cfg8.json`: vowelled forms from the verse corpus for each word slot, kept only if the
  half-line scans as tawil, full or with kharm; half-line break tried after word 3, 4 and 5. With the current letters
  (.تي / شري. / [جحخع]ا. / بالم..ه // تل. / ال.رار. / ... / ابن / .اير) no break gives a line of real words that
  both scans and makes sense. Breaks after word 3 and word 4 die outright; the others return only strings such as
  تَلَّةٍ الدراري عَلَيَّ ابن ..., which are not Arabic sentences.
- `solve_1r2/metre4.py` (no lexicon, every vowelling of the letter skeleton allowed): the skeleton can be made to scan,
  so the sign count alone does not rule tawil out. What fails is the set of words proposed.
- By hand: with word 6 read as ال[.]راري (long final i) no placement in a tawil half-line works, whatever word 7 is
  (after it four metrical positions remain before ابن, and word 7 has three signs). So if the line is tawil, word 6
  does not end in a long i, or the words around it are misread. The metre therefore points at words 5 to 7, the
  stretch with the least red ink left.

The metre used to locate the wrong words in verse 2 (2 Dec 2026, later; no reading):
- Test (`solve_1r2/metre8.py`, engine in `metre4.py`, `metre5.py`): only the firm letters are kept, every vowelling
  is allowed (no more syllables than letters), and the line must scan as tawil, full or with the first short dropped
  in either half, with the half-line ending at a word end. Control (`metre9.py`): verse 1 passes; of 537 real tawil
  lines from the verse corpus 398 pass (74%), of the 217 with 38 letters or fewer 182 pass (84%). So a "no" from the
  test is strong evidence, not proof.
- Result: no vowelling of verse 2's firm letters scans. The line is one syllable short.
- Where (`metre10.py`): the line can scan if word 3, word 4 or word 6 alone is given up; giving up word 1, 2, 5, 7 or
  9 alone does not help. The freed word then needs one syllable more than its letters can carry as now read:
  word 3 three syllables (long-short-long) from three signs with an alif in the middle, which is impossible; word 4
  six syllables, where بالم..ه can carry five; word 6 six, where ال.رار. can carry five. Adding one letter to word
  3, 4 or 6 also lets the line scan; adding one to word 1, 2, 5 or 7 does not.
- So the metre accepts words 1, 2, 5, 7 and 9 as they stand ([.]تي, شريف, تلي, the three-sign word, ثاير) and says
  the fault is in one of [.]اد, بالمطيه, ال[.]راري: a sign missed or lost there, or a word boundary misplaced.
  Number of letters in real tawil lines (`metre6.py`, 9,222 lines): verse 2's 37 signs are at the 3rd percentile and
  its 31 letters other than alif at the 7th; verse 1 has 40 and 35. Short, but within the range.
- Looked at on the master image, enlarged: word 3 has exactly three signs between its two dividers (zigzag, alif
  sign, triangle), so no sign is missing there. Word 4 runs over the line break (5.8-5.12, then 6.1-6.2) with no sign
  missed at either line end. Word 6: 6.8 is a bare thin upright close against the right side of the r sign 6.9, with
  a faint red mark of its own; it is the least certain sign of the three words, and was read as one letter. Not
  resolved. The proposal is unchanged; verse 2 stays not deciphered.

Sign 6.8 examined (2 Dec 2026, later):
- The sign. A bare thin upright, the height of its neighbours, with no dots, in the same thin ink as 6.7. Set beside
  all 76 signs of the page it has no twin: no other sign is a bare upright (the slanted stroke at 2.2, 2.4 and 7.4 is
  part of the b sign, with its angle and dot). It is not a word divider (those are three dots over a stem that starts
  lower), and not part of the r sign 6.9: 6.11, 3.5 and 4.10 are the same r sign with no stroke, and the reader gave
  6.8 a red letter of its own.
- Its red letter. With red and black separated, the mark over 6.8 is a small shallow cup, about 30 by 18 px, with a
  short rising right arm and no dot left; the top of the black upright starts just under it, where a dot below would
  sit. The speck to its left belongs to 6.9. Cut by hand and given to the red-hand classifier (`solve_1r2/red68.py`,
  5 seeds, 5 thresholds): ب first in all three cuts (0.16 alone, 0.26 with the stroke top, 0.36 with the speck at its
  left), س second (0.13-0.24); ل, ن, د and ذ are at 0.05 or below. Controls cut the same way on the same line:
  6.4 ل 0.73, 6.11 ر 0.68, 6.6 ا 0.50, 6.7 ل 0.35 (all right); 6.3 gives ب 0.19 over ت 0.17 (right letter second).
- Call: 6.8 is most likely ب, a second sign for that letter, and word 6 البراري ("the wilds"); س (السراري) is the
  runner-up. د and ذ (الدراري, الذراري) are now unlikely on the ink. Confidence low to medium: at this classifier
  score the control was right about three times in four.
- The metre is not helped: البراري scans like الدراري, so the missing syllable is still to be found in word 3, 4 or 6.
- Tried on the way: the compiler's comment (وجعل [..] الالف واحدا) might say the lam and the alif were given one sign.
  The word before الالف is too faint to read on the master image. Tested with `solve_1r2/metre11.py`: putting
  lam-alif at any single sign of verse 2 does not let the line scan with real word shapes. Not supported.

Which of words 3, 4, 6 is wrong: word 4 (2 Dec 2026, later):
- On the master image, enlarged, a word divider (three dots over a stem) stands at the end of line 5, after 5.12
  (`solve_1r2/line5_end_divider.jpg`). The sender's practice at line ends, checked on the same page: line 2 ends with
  a word (المومنين) and has a divider after its last sign; line 3 ends inside a word (فاقـ / ت) and has none; line 6
  has one after 6.12. So a word ends at 5.12, and 6.1-6.2 are a separate word of two signs. The key file's own word
  marks already start a word at 6.1; the proposal بالمطيه had read across the divider and is withdrawn.
- New division of verse 2, ten words: 4.12-4.14 / 5.1-5.4 / 5.5-5.7 / 5.8-5.12 / 6.1-6.2 / 6.3-6.5 / 6.6-6.12 /
  [faint] 7.1 7.2 / 7.3-7.5 / 7.6-7.9. Current state:
  [.]تي شريف [.]اد بالم[.] [.]ه تلي ال[.]راري [.]ي[.] ابن ثاير (6.8 leaning to ب).
- Word 4 is now ب ا ل م + 5.12. The argument for ط at 5.12 that no other word fits بالمط?ه no longer holds; what is
  left for ط is the form of the red letter. Corpus words of the shape بالم.: بالمر 59, بالمن 33, بالمد 23, بالمس 11
  (بالما 370 is excluded, 5.12 is not the alif sign); بالمط once.
- The new word is 6.1 + ه. Corpus: به 31,910, له 28,798, then نه, يه, ره, مه, فه, طه (159). 6.1 was taken as the
  two-bar ي sign; its red letter is gone. Not settled.
- Metre (`solve_1r2/metre12.py`): with the new division and word 4 read as bil-m., the letters-only test still finds
  no scanning line. So removing بالمطيه does not by itself repair the metre; one more fault remains, in word 3, in
  these two words, or in word 7. Verse 2 stays not deciphered.

Signs 5.12 and 6.1 examined (2 Dec 2026, later):
- 5.12, the sign: a rounded body with crossing strokes at its lower right, faded; no twin among the page's signs.
  Its red letter, with red and black separated (`solve_1r2/sign_5_12_enlarged.jpg`): an upright in two faded pieces
  (about 37 px tall) with a round mark at its lower right, and specks below. Set beside this reader's own letters
  from the 25 glossed pages (`solve_1r2/reader_h_t_reference.png`): his ط is an upright with an oval loop running
  to the right from its foot (7 examples, all alike); his ه is a plain closed ring with no upright (43 examples).
  The red of 5.12 has the upright, so it is not his ه. The classifier on a hand cut (`solve_1r2/red512.py`) says ه 0.43,
  ع 0.10, ط 0.09, but it was trained on 43 ه against 7 ط, and no control was run on that imbalance; the call is
  made on the form. Call: ط (medium). ظ is the only other letter of that build; no dot is left above to show it.
  Only the four 5.12 windows in `red512.py` were measured; its other windows were guessed and their rows are not used.
- 6.1, the sign: a top bar (heavy at the left, faint to the right), a stem down from it, and a bowl to the right ending
  in a blob (`solve_1r2/sign_6_1_enlarged.jpg`). That is the build of the ي sign of 4.4, 4.14 and 6.5 (top bar,
  join at the left, bottom bowl), drawn more angularly. Its red letter is two or three specks only; the classifier
  gives nothing (د, ن, ذ, ف all near 0.13). Call: ي by the sign (medium); the red neither supports nor contradicts it.
- 6.2: the red letter is a plain closed ring, which is this reader's ه. Firm.
- Result: the two words either side of the divider are ب ا ل م ط and ي ه, the same seven letters as بالمطيه.
  So the letters stand, and what is in question is the divider after 5.12. Either the sender marked a break inside
  بالمطيه at the line end (line 3, the only other line that ends inside a word, shows no such mark even enhanced),
  or these are two words that I cannot read as Arabic. The first is the simpler account but has no second example
  on the page. This qualifies the withdrawal of بالمطيه recorded earlier today: the letters are kept, the word
  division is open.
- The metre is unchanged by this: the line is still one syllable short. With words 4 and 6 examined on the page,
  the places left are word 3 ([.]اد), word 7 and the first letter of the line.

Red reference set cleaned and the classifier retrained (2 Dec 2026, evening; no letter changed):
- Daniel circled six wrong cuts on the reference sheet of ه ط م و ف د. All 1,000 labelled cuts of `redref.npz` were then
  checked by eye on numbered sheets (`solve_1r2/redclean_sheets.py`), with 5-fold cross-validation as a pointer
  (`redclean_cv.py`: 91% of cuts agree with their label, 74 flagged). 67 cuts were dropped
  (`solve_1r2/redref_removed.json`): 23 with two letters in one cut, 36 blobs or fragments (11 of them from image
  0113 and 11 from 0199, where the red boxes are bad), 8 that show another letter than their label. 933 are left.
  The open, د-like ه (5 cuts on 5 pages) is a real form of this reader and was kept.
- Fair test (`redclean_eval.py`: same held-out pages, same test letters, four folds): trained on the uncleaned set
  0.966 / 0.945 / 0.965 / 0.930 on clean letters, on the cleaned set 0.981 / 0.948 / 0.970 / 0.944; on artificially
  faded letters 0.783 / 0.757 / 0.809 / 0.746 against 0.791 / 0.799 / 0.789 / 0.754. A small gain on crisp letters,
  none that can be told from noise on faded ones.
- Control on the 40 known red letters of verse 1 (automatic cuts): 30 of 40 uncleaned, 29 of 40 cleaned. (The 33 of
  40 recorded earlier today was an earlier run; today both sets give 29-30.) With the cleaned set three wrong calls
  are above 0.5 (2.11 م called ر 0.69, 2.15 ي called ت 0.55, 3.6 ذ called و 0.52), so a probability over 0.5 is
  not a safe call on this page. The limit is the fading of f. 1r, not the labels of the reference set.
- Verse 2, automatic cuts, cleaned against uncleaned: the top letter is the same at 31 of 37 signs. Firmer: 6.2 ه
  0.17 to 0.59; 5.5 ح 0.29 to 0.46; 7.1 ب 0.21 to 0.41; 6.11 م 0.35 (it is read ر by its sign; the hand cut says ر
  0.76). Changed: 5.7 ه 0.52 (was ه/ذ 0.20; it is read د by its sign, and the hand cut says و 0.31, د 0.15),
  6.12 و 0.54 (was ف 0.24; read ي), 7.5 ه 0.17 (the ن of ابن; nothing usable). None of these is strong enough,
  given the control, to change a letter.
- Hand cuts again: 5.12 upright with round mark ه 0.63, ط 0.10 (before: ه 0.43, ط 0.09); the upright alone ا 0.63,
  the round mark alone ه 0.67. So the retrained classifier does not support ط; it reads the two parts as ا and ه.
  The ط call rests only on my comparison of the form with the seven clean ط of this reader (upright with a loop to
  the right of its foot), and is lowered to low-medium. If the round mark is a ring and the upright is not part of
  the letter, 5.12 is ه. 6.8 with the mark at its left: ب 0.42, س 0.18 (before ب 0.16-0.36): ب is kept.
- Verse 2 stays not deciphered.

Sign 5.7 examined (2 Dec 2026, night): د kept.
- The sign: a triangle standing on its point, with a blob at its upper left corner and faint grey marks under the
  point (`solve_1r2/sign_5_7_enlarged.jpg`). It is the only triangle on the page (S24). Verse 1 has no د, so a sign
  that verse 1 does not use is what a د needs; ه already has a sign (the ring of 3.9 and 6.2).
- The red letter: one of the best kept on the line. A thin hook at the top and a heavy foot running out to the lower
  left, open to the left. Set beside this reader's letters (`solve_1r2/sign_5_7_red_vs_dal_he.png`): it is his د
  (36 clean examples, thin top and heavy foot to the left, e.g. cuts 25, 398, 512, 876). His open ه (8 examples) is
  near it but its lower end curls back up towards the top, closing the letter; 5.7 does not do that. His و has the
  weight at the top, the reverse.
- Classifier (cleaned set, `solve_1r2/red57.py`), hand cut: tight window ه 0.40, د 0.31; wider window د 0.35, ه 0.26.
  It cannot tell د from the open ه; nothing else is in play. The ه 0.52 of the automatic cut and the و 0.31 of the
  earlier hand cut came from windows that cut the top of the letter off or took in the neighbour.
- Call: د, medium to high, on the form. ه is the only alternative.
- Word 3 is then [.]اد with 5.5 = ح, ج or ع: جاد (430 in the verse corpus, "was generous"), عاد (893), حاد (166).
  With ه it would be جاه ("rank", 160). After شريف both جاد and جاه make sense.
- Metre: no help either way. Word 3 is three signs with an alif in the middle between two dividers, so it is long +
  short or long + long whichever letter ends it; the scan found on freeing word 3 needs three syllables there. So
  the missing syllable is not to be found by changing a letter of word 3; if it is in word 3, the fault would be a
  sign missed between the dividers, and none is visible.

Sign 5.5 examined (2 Dec 2026, night): ح, medium; word 3 حاد.
- The sign: a slanted zigzag of four strokes with two crossbars, used once (`solve_1r2/sign_5_5_enlarged.jpg`). It
  is not the ع sign of 4.2. Verse 1 has no ح, ج or خ, so a sign verse 1 does not use is what any of them needs;
  ع already has a sign.
- The red letter: well kept. A closed head at the top, a neck down to the left and a heavy base, the figure of a 2.
  Beside this reader's letters (`solve_1r2/sign_5_5_red_vs_ha_jim_ayn.png`): his ح, ج and خ are all that figure of
  a 2; his ع (41 examples) has a head open to the right, like a 3 turned round. So 5.5 is of the ح family, not ع.
  His ج carries a heavy dot at the right of the body in all 18 examples, his خ a dot above in all 7. At 5.5 nothing
  is above the letter (red signal 50 at most, under the paper's 95th percentile of 68), and at the right there is
  only a faint speck touching the body (86, 11 pixels; the letter is 255). That is not a dot of the weight he gives ج.
- Classifier (cleaned set, `solve_1r2/red55.py`), hand cut: ح 0.48, ع 0.21, ج 0.08; with the speck ح 0.44, ع 0.15,
  ج 0.13; wider ح 0.42. Controls in the same run: 5.6 ا 0.72, 5.7 د 0.35.
- Call: ح (medium). ج if its dot has faded away; ع unlikely; خ no.
- Word 3 is then حاد. In the verse corpus حاد ب.. is rarer than جاد ب.. (19 against 152), but the only line where
  any of the three stands before بالمط.. is "ترنم حاد بالمطايا وسائق" (حادٍ, the driver who urges the camels on
  with song), and "وثور حاد بالرفاق" is of the same kind. So حاد بالمطيه, "a driver urging the mount on", is an
  attested turn of phrase, and it goes with تلي البراري. This is support from sense, not a proof, and it leans
  on 5.12 = ط, which is itself low-medium.
- Metre: unchanged. حادٍ is two long syllables, the same as the scansion already tried for word 3; the line is still
  one syllable short.

Sign 4.12 examined (2 Dec 2026, night): not settled; ك by the form, س by the classifier, no word either way.
- The sign: a tall, thin, wavy stroke ending in a small hook at the lower left (`solve_1r2/sign_4_12_enlarged.jpg`,
  `sign_4_12_vs_page_signs.png`). Used once. It is not the س sign of 3.8, the ك sign of 4.5 or the ف sign of 3.10;
  the nearest on the page is the faint م sign of 2.6 (a thin stem with a hooked foot), but the foot turns the other
  way. The sign does not decide the letter.
- The red: three pieces lie over 4.12 and 4.13. Over 4.12 a lumpy diagonal rising to the upper right, with a small
  tick at its lower left; over 4.13 a heavy slanted blob with small marks above it.
- Against the known red letters of this same page (`solve_1r2/sign_4_12_red_vs_page_letters.jpg`): the ك of 4.5 is
  the same build, a foot at the lower left and a lumpy diagonal rising to the upper right, longer than this one.
  The م of 2.11 and 2.13 is a thick head with a short steep tail, not this. The س of 3.8 is a short flat body with
  a dot, not this. The ف of 3.10 is a clump. So by form on this page: ك.
- Classifier (cleaned set, `solve_1r2/red412.py`): diagonal alone س 0.29, ر 0.20, و 0.17, م 0.13; diagonal with the
  tick س 0.72; the automatic cut س 0.41. But the same classifier misses both letters that matter here on verse 1:
  the known س of 3.8 (called ل) and the known ك of 4.5 (called ي). So its س is not a safe call, and I keep ك from
  the form, low to medium. م is the second choice.
- Word 1 (4.12-4.14, with 4.13 the ت sign and 4.14 the ي sign): كتي is not a word (1 in the verse corpus); ستي is
  rare (8); متي 1,311 and فتي 1,486 are the words of that shape, and the red does not support م or ف well. If 4.13
  were م (its red is unclear; its sign is the ت sign of 6.3 and 4.1 by shape) the word would be كمي, "a man in
  armour", or سمي; if ن, سني. None is fixed, and the first word stays [.]تي.
- Metre: a three-syllable first word (سنيّ, سميّ, كميّ) was tried in the metre test: no scan. Unchanged.
- Calibration of the retrained classifier on the automatic cuts of verse 1: 22 right of 25 at 0.5 and over, 6 of 9
  from 0.3 to 0.5, 1 of 6 under 0.3.

Sign 4.13 examined (2 Dec 2026, night): ت, by the sign; and a correction to 4.12.
- The sign: a stem coming down into a loop that turns to the right, with a base stroke running out to the left
  (`solve_1r2/sign_4_13_enlarged.jpg`, `sign_4_13_vs_t_and_n_signs.png`). Set beside the page's signs it is the sign
  of 6.3 and 4.1, stroke for stroke; 4.1 is the ت of فاقت in verse 1, and 6.3 has a clear red ت over it (a flat bowl
  with two dots). It is not the ن sign (2.16, 3.3, 7.5: a w on a stem) and not the م sign (2.11, 2.13: a ring on a
  stem; 2.6 a stem with a hook). So ن and م, which the red had suggested, are shut out by the sign: each has its
  own sign on this page and this is not it.
- The red over it is broken (`sign_4_13_red_vs_page_letters.jpg`): a heavy slanted piece at the left, a small tick
  at the right, faint traces between them, and a small mark above. It is not the clean two-dot bowl of 4.1 and 6.3,
  but it is what such a bowl leaves when its middle has gone: the two ends, and one of the dots. The span from the
  heavy piece to the tick is 42 px, the bowl of 6.3 about 47. Classifier on hand cuts (`solve_1r2/red413.py`):
  nothing usable (ن 0.32 for the whole, ه 0.23 for the heavy piece alone); in the same run it gets the ت of 4.1
  (0.63) and of 6.3 (0.31) and misses the known ن of 3.3.
- Call: ت, medium to high, on the sign.
- Correction to the note on 4.12 above: the tick lies at x 821, inside the box of 4.13 (784-828), not of 4.12
  (835-871). It is the right end of the bowl of 4.13, not a foot of the letter over 4.12. The red of 4.12 is then
  the diagonal alone, and the likeness to the ك of 4.5 (a foot with a diagonal) falls away. Alone, the diagonal is
  thicker at its upper right end, which is how this reader builds his م (2.11, 2.13: a head with a tail down to the
  left), though longer and flatter than those; classifier س 0.29, ر 0.20, و 0.17, م 0.13. 4.12 is open again:
  م or ك, low.
- Word 1 is [.]تي. The words of that shape are متي (متى, 1,311 in the verse corpus) and فتي (فتى, 1,486); with م
  for 4.12 it is متى, "when". Both scan short-long, so the metre is as before, one syllable short.

Sign 4.14 examined (2 Dec 2026, night): ي, by the sign, medium.
- The sign: two short bars one over the other, smudged, with a faint link at the left
  (`solve_1r2/sign_4_14_enlarged.jpg`, `sign_4_14_vs_page_y_and_n.jpg`). That is the two-bar form of the ي sign at
  6.5 and 7.8 (a top bar and a bottom bar joined at the left), itself the flattened form of the open C of 4.4, 2.7
  and 4.9. It is not the ن sign (a w on a stem) nor the ه sign (a ring). The smudging keeps it at medium.
- Left of it, at the line end, is a dark slanted mark outside the sign box (about x 692-714, y 935-971). It is not
  boxed and I have not identified it; it may be what is left of the divider that should close word 1.
- The red: well kept, a U with thick tips, 37 px wide, with no dot (above it the red signal is 87 at most, under the
  paper's 95th percentile of 108; the U itself is 248). On this page the reader writes ي two ways: an S rising to the
  right (4.4, 2.7, 4.9) and a small bowl (2.15); the U is of the second kind, larger. It is also the shape of his ن
  at 3.3, which shows no dot either. So the red fits ي in its bowl form or ن, and does not choose.
- Classifier (cleaned set, `solve_1r2/red414.py`), hand cut: ه 0.30, ي 0.16, ن 0.13; with the smudge above ي 0.20,
  ه 0.15. Not usable: it calls the known U-shaped ن of 3.3 ه as well (0.22), and gets one of the three known ي.
- Call: ي, on the sign. A bowl-form ي at the end of a word is what the alif maqsura of متى or فتى would be.
- Word 1 stays [.]تي, and the metre is unchanged.

Word 8 sign by sign, and the joint pass (2 Dec 2026, night): no line found; verse 2 stays not deciphered.
- Word 8, the faint sign at the end of line 6 (`solve_1r2/word8_line6_end_enlarged.jpg`): after the divider that
  closes word 7 there is a short upright tick with two short marks below it, and one red speck above. It is a sign
  and it had a red letter, but neither can be made out. The nearest shape on the page is the faint م sign of 2.6
  (a thin stem with a blob at its foot); that is a resemblance, not an identification.
- 7.1 (`word8_line7_start_enlarged.jpg`, `word8_signs_vs_page_signs.png`): an open C with a blob at its upper end,
  the same sign as 6.12 stroke for stroke. Whatever 6.12 is, 7.1 is. 6.12 is read ي as the last letter of
  ال[.]راري; the red over 6.12 is a compact blob and over 7.1 a speck, so the letter rests on that word.
- 7.2: a small knot of ink with light spots inside it, worn, on a crease. At the same scale it has the size and
  build of the ر sign (a triangle with two eyes; the worn one at 4.10 looks like it). ر, low. Red: two specks.
- Right of 7.1, at the line start, are a solid dark dot, a brown smear and a curved stroke below. I take the curve
  for the top of a letter of line 8 and the rest for a stain; I see no sign there.
- So word 8 is [.]ير at best ([.] the faint sign): غير, خير, سير, طير, مير are words of that shape. Not fixed.
- Joint pass (`solve_1r2/joint2.py`, `joint3.py`; `all_sign_shapes_1r2.png` shows one example of each of the 30
  sign shapes): each word slot was given every letter its signs now allow, every word of the verse lexicon
  (317,196 forms) that fits was taken with its attested scansions, and the whole line was tested as tawil (full, or
  with kharm in either half). Result: no line scans
  - with the letters as called, the divider after 5.12 kept or ignored;
  - with every open sign free (4.12, 5.5, 5.7, 5.12, 6.1, 6.8, the faint sign, 7.2);
  - with any one short word given up entirely (any word of its length), or any two;
  - with one letter added at any place in any word (a sign missed);
  - with a one- or two-letter word added between any two words (a short word missed).
  The only runs that scan (divider kept, 5.12 free, word 6 free) need a three-letter word to carry four syllables
  from a one-off vowelling in the lexicon; they are not lines.
- By hand the reason is plain. A tawil half-line has 13 or 14 syllables. Words 1-4 give at most 13
  (fa-tiy-yun sha-ri-fun ja-da bil-ma-tiy-ya-ti), and the first three feet can be made to scan that way only with a
  three-syllable first word and جادَ / حادَ, but the fourth foot (short-long-short-long) cannot be had from طيه. The
  second half, ta-li l-ba-ra-ri + word 8 + bni tha-i-ri, has a long syllable where the second foot must begin short.
  So the fault is not one letter and not one missed sign: at least two things in the transcription are wrong, or
  the line is not in the metre of verse 1.
- That last possibility is not tested. The rhyme of ثاير with زاير speaks for a second verse of the same poem; but
  the heading says the cipher was written to the compiler by Shams al-Din Ibn [..], and a line ending in ابن ثاير
  could also be a name. I have no evidence for that beyond the failure of the metre.
- Where this leaves verse 2: ten words; ابن ثاير firm; شريف, حاد, تلي medium; بالمط | يه, [.]تي, ال[.]راري,
  [.]ي[.] open. No further gain is to be had from this image by the methods used here.

Five routes worked through (2 Dec 2026, night). None of them gave verse 2.
1. Sign search across LJS 51: already run (`solve_1r2/alphamatch.py`), negative. No other cipher in the manuscript
   uses this alphabet with this key; 42v.3 has the same sender and sign set with another key. Nothing new to add.
   Plaintext under the repair tissue, looked at again with four enhancements (grey high-pass at two scales, blue
   channel, L minus b*; `solve_1r2/tissue_*.jpg`): line 10 opens باب امير الم… and fades to the left; where the next
   line should carry verse 2 (master y 1900-2010) only specks and tissue fibres show, nothing legible. The two
   exposed pieces lower down are clear: [م]شكور (y about 2062) and مطاع شديد (y about 2387). Neither is a word of
   the proposal and neither rhymes with زاير, so they are not the end of verse 2; they belong to other text of the
   compiler (not identified). Line 9 at the right shows a few letters that I could not read. Blocker: illegible on
   the one capture.
2. Sign-by-sign check of the words graded medium (`solve_1r2/medium_words_signs_vs_verse1_a.jpg`, `_b.jpg`): each
   sign set beside the verse 1 signs of the letter it is called. They hold for 5.3 ي, 5.8 ب, 5.9 ا, 5.10 ل (faint),
   5.11 م, 6.3 ت, 6.5 ي, 6.6 ا, 6.7 ل (damaged), 6.9 ر, 6.10 ا, 6.11 ر, 7.3 ا, 7.4 ب, 7.5 ن, 7.7 ا, 7.8 ي, 7.9 ر.
   One does not: 5.2 (`solve_1r2/sign_5_2_vs_r_l_m_signs.jpg`). The ر sign is a wide triangle with two eyes side by
   side (box width/height 0.77-1.57 over seven examples). 5.2 is tall and narrow (0.64), a small loop above a larger
   loop, which is the build and the proportion of the ل sign (0.45-0.66; 4.3, 4.6, 5.10). Its red letter is a small
   hook: classifier ر 0.24, ل 0.09; an earlier blind reader gave ل, ن, ك. So by sign 5.2 is ل (medium), by red ر
   (weak). This reverses H25 of the 1 Dec rounds ("5.2 is the ر sign of 2.8"), which was judged without the
   proportions. With ل the second word is ش ل ي [ف/ب], no Arabic word; حليف, صليب, جليل and the like would need 5.1
   or 5.4 changed as well, against their red letters. شريف is kept in the proposal line as the only word, and its
   grade drops from medium to low: sign and word disagree at 5.2.
3. Word dividers recounted on lines 4-7 (`solve_1r2/line4_dividers.jpg` to `line7_dividers.jpg`): every mark of
   three dots over a stem was counted afresh. Line 4: after 4.1, 4.4, 4.6 and 4.11 is itself a divider. Line 5:
   after 5.4, 5.7, 5.12. Line 6: after 6.2, 6.5, 6.12. Line 7: after 7.2 (its dots sit against the ا sign 7.3),
   after 7.5, after 7.9. No divider missed and none extra; the ten-word division stands, including the unexplained
   one after 5.12.
4. Other metres (`solve_1r2/joint4.py`, output `joint4_out.txt`): the line was tested as tawil, basit, kamil,
   wafir, rajaz, sari, ramal, khafif, mutaqarib, munsarih, madid, hazaj, mujtathth and mutadarik. With the hand
   scansions of each word (one or two real vowellings, `metre5.FIX`) it scans in none of them; with one word freed
   only rajaz passes, and only with بالمطيه given up. Runs on the lexicon scansions do report fits in several
   metres, but each rests on a vowelling nobody would read here (حاد or ثاير as one syllable, ابن as three), so
   they are artefacts and are not counted. The lexicon has no entry for بالمطيه, so the earlier joint pass
   (`joint2.py`) could only test the as-called line in its B runs; that limit is noted here. Result: the line as
   transcribed is not verse in any of the fourteen metres. Either it is prose (a name and titles after the verse
   would be normal in a letter opening), or two or more letters are still wrong. Prose cannot be tested by metre
   and gives no new constraint.
5. Another copy: web searches repeated tonight for the wording of verse 1 (two phrasings) and for the sender with
   the treatise title: nothing, as in rounds R14 and R23. Gotha A 2758 is a different text (a tree-alphabet leaf);
   it has no copy of this page. No second witness is known online.
State: verse 2 not deciphered. What changed tonight: 5.2 is now doubtful (ل by sign), which weakens شريف; the
division is confirmed; verse form is no longer assumed for verse 2.

## Signs grouped by shape across ciphers (30 Nov 2026; `shapes/README.md`)

docs/ljs51-signs/shapes.html groups the 3,986 catalogued signs by shape across the 206 ciphers (CNN trained only to
separate signs within a cipher, cannot-link agglomeration, then pruning of poorly fitting signs). Review of 1 Dec 2026: 20r.8+47r.1 and 47r.1 were
counted as two ciphers (now pooled), and the worst-fitting group members were mostly wrong (now pruned). After it:
229 shapes recur in 3+ ciphers and hold 3,392 of 3,966 signs; the commonest is in 63 ciphers as 19 letters. Shapes
rarely keep a letter: the best of those in 8+ ciphers is ba' in 8 of 10. Gold check 66/117 pairs grouped, none mixed.
Method, scores and limits in shapes/README.md.

Review by eye of the shapes (1 Dec 2026, shapes/review_2026-12-01.json): 580 signs in 159 shapes marked as not
belonging, 17 notes; applied in cluster.py (575 signs taken out). 7r.5 S10, 43r.1 S4, 43r.6 S14,
44r.10 S16 and 103v.2 S9, marked as the three dots of a word divider, were checked on the crops against each line's
plaintext (1 Dec 2026): all five are dividers, each a three-dot group at a word boundary (من | مد, جود | فقال,
رايت | من, انتقاص | كل, من | هذا), four of the same form as the dividers on their line. They lost their letter
(sign_relabels.json round 5), and the letter each carried went to the unlettered box beside it (adds: 43r.1 l.1 k3 ن,
43r.6 l.7 k4 د, 44r.10 44v l.1 k3 ت, 103v.2 l.3 k2 ص; 7r.5 l.6 k8 as S12 م, with k9 S12 read off-key as ن as at k0).
7r.5 S10 is gone from the list (3,985 rows). The shape groups were not retrained; the five were already out of them.
Second pass the same day (shapes/review_2026-12-01b.json): 79 more signs in 32 shapes. Open for the sign list: two
ring signs under different labels in one cipher, 59r.2 S3 (ha') / S9 (fa') and 12v.11 S11 / S13. Retraining the network
on the review did not improve held-out agreement (shapes/README.md), so the reviews are applied as decisions.
Third pass (shapes/review_2026-12-01d.json): 22 more signs in 11 shapes marked and taken out.
Merges of small shapes (shapes/review_2026-12-01e.json): 12 approved (32 signs moved), 2 signs moved on notes, 1 shape dissolved, 39 kept apart.
Fourth pass (shapes/review_2026-12-01f.json): 21 signs marked; three T-on-legs shapes joined. Open for the sign list: two T-on-legs signs under different labels in 24r.7 (Pm, T) and 58r.11 (S9, S21).

Same-cipher look-alikes found by the shape reviews, checked on every occurrence (1 Dec 2026): 24r.7 Pm and T are one
sign (a bar on three legs, both ra): merged in sign_relabels.json ('merges'), so 24r.7 has 27 signs; the visual key
record (docs/ljs51-keys/records/24r.7.json) was merged by hand, as build_visual_keys.py reads keys_eye, which keeps the
transcription as made. Kept apart: 58r.11 S9 (a T on one stem with curled ends) and S21 (a bar on three legs) are two
forms, both ba'; 59r.2 S3 (ha') and S9 (fa') look alike, two rings, but the plaintext gives them different letters, so
merging them would claim a sign for two letters (open); 12v.11 S11 (a teardrop) and S13 (a round ring), unlettered
at the time; since 1 Dec 2026 both are ya' (solve_12v/REPORT.md), two signs for one letter, kept apart.
Every key surface now shows each sign's shape across the book: the key table of each cipher page
(tools/ljs51_key_tables.py, last column), the sign list, the 3D book's key drawer and sign panel, and the visual keys,
all from docs/ljs51-signs/shape_of.json (written by shapes/page.py; rerun tools/ljs51_key_tables.py after page.py, since
shape numbers change between builds).

## Visual keys retired; companion ciphers in the sign list (1 Dec 2026)

The visual-keys viewer (docs/ljs51-keys/, build_visual_keys.py) is retired: the sign list (docs/ljs51-signs/) does its
job, and docs/ljs51-keys/index.html and companions.html now redirect there, keeping the #cipher hash. Its files are in
git history before this date; keys.css moved to docs/ljs51-signs/.
The two companion ciphers, studied as targets of their own, are now in the sign list and the 3D book:
companions_to_keys_eye.py writes keys_eye/48r.8.json (targets/ljs51f48r: 290 signs on 48r, 48v and 21r l.1-5) and
keys_eye/106v.6.json (targets/qaysarani1350: 89 signs; the unread damaged group on l.7 gets no letter). Their boxes were
checked by eye, one reader, against the companion samples and the transcriptions; corrections are in sign_relabels.json
(round "companion 1 Dec 2026"): 106v l.6, 9, 11, 12 and 48v l.2 shifted by one where the segmenter cut too many or too
few boxes; 106v l.7 (the damaged line) cannot be matched box by box and is left unlettered. 48r l.9: the boxes run
Q W where the transcription has W Q (الاكانف); recheck_2x.md reads it as the scribe's transposition, so it was left as
transcribed (the box order may come from overlapping boxes). Settled 2 Dec 2026: the page has Q W (re-read at 4x), the transcription is corrected and the transposition withdrawn (targets/ljs51f48r/NOTES.md, Correction). Open: the shape grouping (shapes/page.py) predates the
companions, so their signs show "not grouped by shape"; a second reader has not checked their boxes.

## Dudout's review of 12v.8, 12v.11 and 1r.2 (PR 1184, 2 Dec 2026)

Brice Dudout's comment was checked against the master images the same day.

- Accepted: 240 AH = 854-5 CE; 12v.11 سليه رب = "ask Him, the Lord of" (not a vocative), and the sentence on her power cut; 1r.2
  5.2 is the ل sign (S6), 5.4 is the ف sign (S11), a divider ends line 2, لعدم for لعلمه on line 8 (and the next words then read
  المامه بالمترجم فحلل[ت], read here), the proposed verse 2 is marked rejected, the count of new signs is withdrawn.
- Already fixed on main when he wrote: the four slipped labels of 12v.11, with their counts.
- Open: 1r.2 3.8 (س) and 4.7 (ز) look like one sign (زوره?); 6.1; 3.9 is و by shape and red letter; whether 12v.11 S11 and S13 are
  one sign; a printed edition of the verses; Mrayati vol. 3; the mixed groups in shapes.html (he offers a list).
- Not changed: the method label of 1r.2 (the red letters stand beside the signs, so "adjacent plaintext" is the nearest of
  Lasry's categories).

## Dudout's review of 30v.7 and 3v.12+49r.1 (PR 1184, second comment, 2 Dec 2026)

Dudout could not break either reading. Dudout's own transcription of 30v (27 Nov) and blind shape classes (29 Nov, hashed only locally)
read our text with no conflict, and Dudout rebuilt the joint key from their own transcription. Checked against the master images:

- Accepted: 49r l.6 برجع for يرجع; S15 = S12 in the joint key (23 shapes); the catchword of 30v is no evidence for the join.
- Probable: 30v.7 S15 = S10 (label kept); the ن of 4r l.1 is the 3 shape.
- Open: S6b = S6 (Dudout's plate) or not (the earlier model reader); how f. 3 closed a quire; no Arabist.

## 98v.10: a proposed reading, checked by a model session (3 Dec 2026; `reading_98v.10.md`, `keys_eye/98v.10.json` "proposed_reading")

Superseded on 27 Dec 2026: see "98v.10: deciphered" at the end. Kept as the record of 3 Dec 2026. The scripts of that day were never
deposited; the folder `solve_98v/` now holds the ones of 27 Dec. The proposal is under "history" in the key file.

Status: proposed, not adopted. The class of the target and the outcome of 98v.10 (not solved) do not change.

Daniel Bourdeau put a model-found reading of the 51 signs to Brice Dudout on 3 Dec 2026 (PR 1184): لي فروه لم ارضها طولا جعلت
عرضها عتيقه خبرتها فاعجب ور?ت ارضها, four lines of short rajaz (a a b a). The scores and controls he gave (best -174.7
against -178.5 for the best of 100 shuffles; two blind model ratings) are recorded as reported: the scripts (`solve_98v/`) are not
in the repository and were not re-run here. Dudout's check (a separate Claude session that had not seen the text transcribed the
lines blind from the 2339 x 2959 px image; he checked every difference himself):

- Confirmed: the same 51 signs and 12 groups (S5 is one sign; S9 in group 7 is the two triangles; no divider at the ends of
  lines 11 and 12); a word in every group; the rajaz metre and the rhyme; the أرضها pun (verb from رضي, then a noun).
- Rejected: رثّت (the earlier choice for sense): it makes أرضها the subject and the rhyme vowel changes from fatḥa to ḍamma
  (iṣrāf). ورثتُ and وردتُ keep the fatḥa.
- Unresolved: S17 (ث or د), so the last verb; S15 (خ, ص or س: خبرتُها, صبرتُها, سبرتُها all scan). S7, S10, S14, S15 and S17 occur
  once. One sign per letter is an assumption. His guess that ورثتُ plays on أرض "shivering" (Lisān al-ʿArab) is a guess.
- No outside copy known: line 9 calls it the compiler's own verse (من نظمي). He advised publishing the last verb as unresolved.

Who has looked: a model found it, a second model session transcribed and checked it, Dudout directed that check and read the
images. No Arabist and no other person has checked the Arabic, above all line 4. Under the read bar and the 19 Nov rule (sure
words only) the last verb is not sure, so nothing here is "read". A page, if one says anything, must say "proposed reading,
unresolved last verb".

Next: publish `solve_98v/`; a poetry-corpus search for the verse (the way 12v.8 and 12v.11 were found); an Arabist for lines 2
and 4; S15 and S17 are the only places a new image check could help.

## 1r.2 verse 2: four further routes, all negative (11 Dec 2026)

Prompted by the f. 58r remark (the compiler changed غرب to اشرقا to harden a pun), checked whether verse 2 hides a planted pun: ث (7.6, sign S30) and ز (4.7, S19) are different signs under a ث red letter that three readings agree on, so زاير/ثاير is a real one-letter pair (and a changed rhyme letter), but no verse 2 word shares a dotless skeleton with a verse 1 word. A one-word swap keeps the metre, so it cannot explain a line that scans in none of 14 metres.
- Second signs by position (207 chains with alignments, 14,815 signs). Of 193 letter-chain cases with two or more shapes (n of 4 or more), 21 are fully predicted by word position (initial/medial/final) against 17.4 expected when positions are shuffled (max 27 of 200): no rule. Shape switches along the chain: 210 observed against 222.6 shuffled (112 letters with two shapes): no key drift either. So the extra signs in verse 2 are not positional forms of known letters.
- Sign-only decode (`solve_1r2/signonly.py`; verse 1's letters locked by shape label, 4.13/4.14/5.2/5.3/6.1/6.5 freed, all other new signs free, ten word groups, unigram+bigram beam over poetry, prose-only and all Mamluk corpora). The line is under-determined: thousands of lines score within a point of each other, filled with frequent words (e.g. اني وكيف بان بالما له تري الدراري يا ابن ساير; prose: ذاك الكف زاد بالما له تلك الدراري يا ابن ساير). Stable across corpora: الدراري (or البراري), يا ابن, a rhyme word -اير, بالم+letter. Agreement with the red letters rises above chance (5.05 of 15 against 2.2) only because the freed ي signs (4.14, 5.3, 6.5, 6.12, 7.1) re-derive ي; at the nine genuinely new signs (4.12, 5.1, 5.5, 5.7, 5.12, 6.1, 6.4, 6.8, 7.6) the top lines agree with the red letter 0 times. Nothing independent supports or contradicts the red letters there.
- Line 10 copy under the tissue (high-pass and black-hat, y 1620-2120): باب امير المو… is visible to about المومنين and fades to specks left of it; nothing is legible where verse 2's copy would run (lines 11-12), only [م]شكور and مطاع شديد lower down, as before.
Blocker unchanged: illegible on the one capture.

## 1r.2 · The lion and the proposed rhyme (18 Dec 2026)

Correction to the 5.2 test. Al-Qalqashandī, Ṣubḥ al-aʿshā III, 549–550, uses شليف for a load of straw.
This removes a lexical objection to the black ل. No secure Mamluk use for a cowardly rider emerged.
On 41r.3 the transcription خد | يه completes five two-letter groups. It shows a split before يه is
possible elsewhere, with a different sender and no corresponding run here. Keep the divider after 5.12.
The trace after 6.12 may belong to the next word. The reading حيث needs both that trace and damaged 7.2.
No trial settles the combined lam-alif, metre or syntax.

The article source [1r.2](writeups/1r.2.html#lion-and-rebel) links the historical checks. Al-Dhahabī
quotes ʿUmāra using ثار of ʿAlī ibn Mahdī. His son ʿAbd al-Nabī fits ابن ثائر descriptively.
A limited search of 254 OpenITI works found no standalone ابن ثائر or بن ثائر. Attached particles,
variant spellings and markup can hide matches. Al-Khazrajī no. 640 reports a brother of the slain
Wahhās petitioning the Baghdad caliph. Neither he nor Tūrānshāh is identified as the lion.
Fityān's 110 couplets (al-Dīwān 32310) share only على كل as a consecutive word pair in the
normalized comparison. The unnamed rebel and pursuit in 68–71 do not supply missing signs.
Keep the first verse at 40/76. No change to key, credit, outcome, translation or ledger.

## 98v.10: deciphered (27 Dec 2026; `reading_98v.10.md`, `solve_98v/`, `keys_eye/98v.10.json`)

Outcome: key recovered from ciphertext-only (15 of 17 signs; the other two inferred); all 51 signs have a value; catalogue 3942 taken out.

    لي فروةٌ لم أرضَها / طولاً جعلتُ عرضَها / عتيقةٌ دبّرتُها / فاعجبْ ورثتُ أرضَها

"I have a fur that did not please me; / I turned its width to length. / An old one, I made it do: / now marvel, I
have inherited its land!" Short rajaz, a a b a. عتيقة is also "freedwoman" and دبّر "to promise a slave freedom at one's own death", so
"I inherited her land" is the marvel. That explanation is ours, not the compiler's.

- 15 of the 17 signs come from the search, which was written again and rerun, because the scripts of 3 Dec were never deposited. The search
  gives the same first text with the parallel below taken out of its training corpus.
- S15 = د (دبّرتها; not خ, ص or س as proposed on 3 Dec): Ibn Nubata al-Misri (d. 768/1366), *Diwan* (OpenITI JK007636, V01P1143), has an
  epigram on a darned jubba in the same metre and rhyme, with لم أرضها, فاعجب and عتيقة, and دبّرت right after عتيقة. The models do not favour د: on
  letters seven unused letters score better, خ best. The sign rests on the parallel.
- S17 = ث (ورثت): inferred. د has a sign now, second signs for a letter are rare in the volume (46 of 839 letters that occur twice), and
  the inheritance completes the joke. ورحت also scans and scores slightly better.
- Controls: 30 real verses of this length, same search: at least 90% of the letters right in 18; 30 shuffles of the signs (groups 4, 7 and 12 kept): best
  -129.1 / -129.5 (letters / words) against -122.5 / -124.3 for the cipher. The adopted text scores -127.7 / -125.5, below the search's own first text and above every shuffle.
  All 30 real verses score better than the cipher (-89.0 to -120.9 on letters), with the advantage of being in the training corpus.
- Two later tests (27 Dec 2026) do not settle S15 or S17: their shapes never stand for د or ث in the other ciphers (0 of 46, 0 of 23; `shapes.py`; shape is a
  weak guide), and one versified law text joins freeing, tadbir and inheritance (`pun.py`). Both letters stay inferred. Blocker: each sign occurs once;
  only the compiler's lost solution, another copy, or an Arabist's judgement could add to this. 383 OpenITI works of about
  750-925 AH have no copy (`outside_copy.py`); Safadi's *Najm al-dayaji*, which held his riddles with
  Ibn al-Durayhim, is reported lost; Ibn al-Durayhim's own record of the exchange, *al-Muhawara al-Salahiyya* (Escorial 432, ed. Ayish), has no copy either (all 160 pp., OCR text).
- The verse on f. 99r is another text (62 or 50 letters, other group lengths, no repeated word). A quire ends at f. 98; a leaf may be
  lost there. That is an inference: the catchword cannot be read.
- Not done: no Arabist has checked it; the printed Diwan was not opened. The compiler gives no solution in the volume as bound.
