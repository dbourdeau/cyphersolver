# Penn LJS 51: transcription and key rebuilding across the whole manuscript

Status: in progress
Outcome: not yet set (corpus project; per-chain outcomes go in `chains.json`)
Held: nothing from this folder goes to the website, the catalogue, the README or DECODE until Daniel has reviewed the
final list (instruction of 27 Nov 2026). Build no `docs/` page, add no ledger row.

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

## Work state (27-28 Nov 2026)

- Segmenter v1 (`segment.py`, `evaluate.py`): 90% of reference lines within one sign; known faults listed in README.md;
  a fix (v2, sign crops in `output/ljs51/signs_v2/`) is in progress, tuned on the by-eye counts of the chain records.
- Key tool `rekey.py` + `pilot_report.md`: tashifi key rebuilt from scratch; short chains need by-eye or joint keys.
- Chain records from the masters: `chains_0006_0029`, `0030_0053`, `0054_0077`, `0078_0101` done (89 chains, ff. 1r-48v);
  `0102_0125` in progress; images 126-217 still to do.
- English translations (done by a fork session, handed back 28 Nov): `translation_0006_0053.md`, `translation_0054_0077.md`,
  `translation_0078_0101.md`; each ends with "Suspected Arabic errors" to check on the masters (about 50 items).
- `keys_fork/`: restricted provisional rebuild (control reproduced; 6v.11 partial; 20r.8 at chance, probably two alphabets
  split at 21r l.1; 62 chains skipped for segmentation). `keys_eye/BRIEF.md`: by-eye key pilot brief, not started.
- Unanswered chains so far: 1r.2 (page damaged, red gloss unread), 30v.7, 46v.11, 48r.8 (226 signs vs a 72-letter verse).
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
- 38v.10: a verse praising Tāj al-Dīn Ibn al-Durayhim (d. 762/1361) for حل المترجم. (Correction 28 Nov: the GTTAD
  article does not quote this verse; its Table 1 only lists Ibn al-Durayhim. The verse is al-Jawlānī's, sent in cipher
  to the compiler.)

## Compiler: probably Ibn al-Durayhim (28 Nov 2026; `identity_ibn_durayhim.md`)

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

## f. 48r l.8 - 48v l.13 deciphered (28 Nov 2026; `solve_48r/REPORT.md`)

Blind annealing (ar-mamluk, word spaces) read it as the f. 21r rhymed-prose riddle (plaintext of 20r.8); aligned,
218/229 signs (95.2%), after a 2x re-read 220/228 (96.5%), take a one-to-one key, covering 232 of the riddle's 293 letters (to جملته). Not an open lead any
more. The cipher corrects the 20r.8 record: ترميها (not توهمها), يحمد منها (not وخمد).

## Identity passages and codicology checked on the masters (28 Nov 2026; `identity_readings.md`)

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
  48r.8 cipher (read with the 48r key unchanged: the last third of the 21r prose), so f. 21r once followed f. 48v and
  quire 4 (ff. 21-28) probably also stood after f. 48; the joins 12v→? and 28v→49r are still to check.

## Unanswered chains after the recheck (28 Nov 2026; `chains_missed.jsonl`, `recheck_unanswered.jsonl`)

- 48r.8: answered by the 21r-21v rhymed prose (the plaintext of 20r.8: the same text enciphered again, 'ورابعها'), found
  independently twice: by group-length search (43/49 groups) and by blind annealing above. Leaf probably lost after f. 48.
- 46v.11 (33 signs) + 13r.1 (44 signs): one cipher in one key, split across a displaced leaf; plaintext 13r l.5-7
  (قلت لنفسي حين مالت الى وزاره الشام وفعل / الاثام اين الحجى ...). Codicology check owed (13r follows 12v in the binding).
- 49r.1 (42 signs, new record): answered by the last 12 words of the 49r l.6-7 verses; 'فلم تنحل الا بعد تعب كثير' is its.
- 12v.8 and 12v.11 LOSE their 13r candidates (13r l.5-8 answer 46v.11+13r.1): now unanswered.
- 30v.7 (81 signs, 20 groups): still unanswered after reading ff. 30r-31v and a group-length search over all 1,034
  passages (best 9/20 lengths wrong). Next: rebuild 30r.4's key and test it here.
  Correction (Brice Dudout, 27 Nov 2026): 30r.4 does have clear text, after its cipher (end of f. 30r, f. 30v ll. 1-2);
  only 30v.7 lacks one. Brice ran the 30r.4 -> 30v.7 test as a pre-registered measurement, frozen before any letter was
  applied: two blind transcriptions arbitrated (81 signs, 20 groups, 21 classes); the 30r.4 key (24 letters) gives 24/24
  words of its clear text; it covers 9 of 21 classes by shape (27 of 81 signs, 33%). Freeze manifest SHA-256
  462bc50be812214bf20965a8d59ba81dbd84e29b6f73bf34e236142024708a83, frozen 2026-11-27T21:45:55Z, received by email the
  same day before the run. Criterion fixed in advance: S >= 0.6 x informative groups and S >= best of 200 random
  controls + 2. His caveat: under the shape map غ ("THREE") would be 8.6% of the text, ~15x normal, so he doubts the
  shapes transfer. He will report the one result either way. Not on issue 1023 (LJS 51 held confidential).
- 1r.2: plaintext lost (page damage); red gloss unread.
Record edits owed (not yet applied): merge 46v.11+13r.1; clear 13r candidates from 12v.8/12v.11; 48r.8 plaintext = 21r,
heading ورابعها; and the 32 category-(a) readings in `errata.json`.

## Second witness of the f. 63v tree rule: Gotha A 2758 f. 120v (30 Nov 2026; `prior_art_2.md`, `research/gotha_a2758/README.md`)

The last leaf of Gotha Ms. orient. A 2758 has 16 trees that decode with the f. 63v / *Miftah* rule (right = word, left = place) to
ا ل س ا م ع ل ا ا م ي ص ا ل ح ا, repeated in the Arabic line below the trees. Counts are one reader's and unreviewed; the sense,
the top three lines and the leaf's date are open. Not a lead (it carries its own plaintext). Not yet used in the study or on the page.

## Remaining gaps / Escalation

To be filled as the work proceeds. Known now: f. 4v-5r pairing is unverified.
f. 63v (28 Nov, keys_eye/63v.trees.json, 63v.1.json): the tree script is a branch-count code on the abjad words:
right-side branches = abjad word (1 ابجد ... 8 ضظغ), left-side branches = place in the word; 78/79 trees fit (3.15 torn);
Eastern order except ص = 1/5. The record's plaintext is wrong in four words: read ايري ... لا يجوز ... يجوز فنكته (both
ciphers and the red letters agree; chains_0126_0149.jsonl and translation_0126_0149.md not yet corrected). Prior art
(`prior_art_2.md`, 28 Nov): the same rule is in Ibn al-Durayhim's Miftāḥ al-kunūz fī īḍāḥ al-marmūz (Mrayati et al.,
Arabic vol. 1, Damascus 1987, p. 335: «القلم المشجر، وهو مبني على كلمات (ابجد)», right branches = abjad word, left =
place; alif a Y fork), the only treatise author to describe it per the editors (p. 185); a tree alphabet without a stated
rule is also in Shawq al-mustahām (Hammer 1806, Arabic p. 38). Qalqashandī (Ṣubḥ 9:229-232) omits it. So the method is
known; its use in LJS 51 and the 63v decipherment are not reported anywhere read. The Miftāḥ's first kind is «باب
المقلوب» followed by ibdāl, as f. 102v assumes; the title «مفتاح الكنوز في حل الرموز» is attested in the codex's contents
leaf and in Ṣafadī (editors' note p. 309). Penn/Christie's/Schoenberg descriptions name no compiler.
