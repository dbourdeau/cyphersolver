# Earlier passes on the scroll (2-20 December 2026), superseded by NOTES.md and reading.md of 24 December 2026

Kept for the record. The sign values used here (one sign for both n and l, a dot for g) and many of the readings below were wrong; do not quote from this file.

Second of the two "ciphered documents" published by Hayrullah Örs, "Topkapı Sarayı Arşivinde Bulunan Şifreli İki Vesika",
Belleten 28/109 (Jan 1964) 85-87. Two paper scrolls found among foreign-language papers in the Topkapı palace library:
no. 1 (Turkish, 13 x 66.5 cm, falsified harac figures, reading printed in full p. 87) and no. 2 (Persian, 13 x 55 cm,
about 33 lines, "Padişaha sunulan farsça övgü"). Both use one monoalphabetic cipher of 27 invented signs for the Arabic
letters, written right to left. Örs printed the key and the Persian plate and withheld the Persian reading
("Farsça vesikanın okunmasını, merak edenlerin kendilerine bırakıyorum"). Shelfmark not printed (now presumably BOA
TS.MA.e); date unknown (Örs wonders about Mustafa III). Found in the BOA sweep of 2 Dec 2026,
`research/sweep_2026-12-02_boa/` (README there holds the full record; `candidates.json` holds the lead row, merged as lead 11394 on 20 Dec 2026).

`sweep_2026-11-28_topkapi` row 13 records both scrolls as a known decipherment: true of no. 1 only.

## What was done (3 Dec 2026)

- Better image found: DergiPark `article-file/2798268` (1900 x 2800 px page images; plates on pp. 5-7). The belleten.gov.tr
  PDF is 958 px; its `_original` PNGs are smaller.
- Key read from the 2x plate (my reading, not checked against another source): top row from the right ا ب ت ث ج ح خ د ر ز
  س ش ص ض; bottom row from the right ط ظ ع غ ف ق ك ل م ن و ه ی (27 letters, no ذ; no signs for پ چ ژ گ). Templates cut
  into `research/sweep_2026-12-02_boa/ors/keytpl.pkl`.
- Segmentation, watershed split, template matching and k-means clustering were tried on both plates; none gave a usable
  sign classifier. Test on Turkish line 1 (opening letters known): first sign matches (ب, 0.72), the rest do not.
  Signs are 12-17 px wide, bold and simplified against the key drawings, and run together in the dense lines.
- No Persian text corpus is in `lang/` (Arabic only).
- No reading of the Persian scroll was made; none is published (Örs; Bingöl SDÜ 56 (2022) and Vakanüvis only cite him).

## What was done (20 Dec 2026): reading by eye

- Lines cut from the DergiPark page images (`dp4.png`, `dp5.png` in `research/sweep_2026-12-02_boa/ors/`), enlarged 4-6x
  and read by eye against the key, not by template matching.
- Control on scroll no. 1 (Turkish), line 1, against Örs's printed reading "Be dergâh-ı ...": the signs read
  ب د ر گ(ك) ا ه as expected. The bold "8"-shaped sign is ه here, not ز, though the drawn key has an 8-like sign for ز. Reading by eye with
  context works where the classifier failed.
- Scroll no. 2 (Persian), first body lines (from the right), tentative:
  - line 1: ? ع ا ه ? ب ا د ? ? ; "باد" possible, rest unresolved.
  - line 3: ‹ م ه ك ≈ . ه ♈ و ا ه ... ; "مه" (moon) possible.
  - line 4: Σ م(♋, underline lost?) ر . ك ر ♈ و ه ; "قمر" if Σ is ق.
  - These are guesses, not a reading: ♈ stands for both د and ی in the drawn key, and ‹/Σ (ق or خ), ≈/ꝏ (ف, م or ع)
    and 8 (ه or ز) are not yet separated.
- Next: transcribe all about 40 lines into sign classes with the ambiguities kept, then decode with a Persian n-gram
  model (none in `lang/` yet; add a classical Persian verse corpus), checking each word by eye.

- Second pass, same day (line crops 4-6x; read from the right, sign by sign against the key):
  - Line 9 (counting the two header lines as 0-1): ص و ر ت گ(ک + dot) ه | ب ر | ... ; "صورت" and "بر" read with the
    key values as printed.
  - Lines 12 and 13 each contain the group و ا ز, i.e. "و از" (and from); line 12 opens ا ز, "از".
  - So the 8-shaped sign is ز here, as in the key. (Superseded the same day: the calibration on the Turkish scroll
    below shows the bold closed 8 is ن/ل, and the open ʒ is ز; the "از" groups use the open form.) A dot after a sign looks like the marker for the Persian letters
    with no key sign (ک+dot = گ), as on the Turkish scroll (درگاه).
  - The key's values hold so far; what slows the reading is separating signs at this resolution, not the key.
- Corpus for checking: Ganjoor poems (Hugging Face `kakooch/ganjoor-processed`, `poems.jsonl`, 205 MB) downloaded to the
  scratchpad; 5-gram letter model being built (not yet added to `lang/`).

## What was done (20 Dec 2026, third pass): sign-by-sign transcription and partial reading

Method. Each line of the Persian plate (`dp5.png`, x 872-1342, bands from `lines.json`) was cut into connected
components, boxed and numbered right to left at 5x (`cc.py`), and every sign was given a shape code (`CODES.md`).
Lines 2-17 and the checks below were read by me; lines 18-40 by two image-reading agents working from the same code
table and three calibration lines, then re-read by me in the fourth pass (below). The codes were decoded with a Persian
letter 5-gram model built from Ganjoor (2.56 M hemistichs; `fa5.pkl`), each code standing for the set of letters it may
be, and the best string was cut into words with a Ganjoor word list (`dec2.py`, `stream.py`). Working files (codes,
transcriptions, decoder, full decode) are in the shared notes folder `side-session-notes/local_29ba8ab5.../ors1964_reading/`,
not in the repo.

Calibration on scroll no. 1 (Turkish), lines 1-3, against Örs's printed reading ("Be dergâh-ı gerdun misal arza-i
kemterin-i bendegân oldur kim çün Padişah ..."), signs read right to left:
- بدرگاه گردون: blade ب, ♈ د, ψ ر, Ш ک, h ا, horned Ծ ه; then Ш+dot گ, ψ, ♈, "S2" و, bold 8 ن.
- کمترین بندگان: Ш ک, eye-on-bar م, ψ ر, ♈ ی, 8 ن; blade ب, 8 ن, ♈ د, Ш گ, h ا, 8 ن. So the bold closed 8 is ن.
- مثال ... اولدر: the line-final bold 8 is ل (مثال), and h S2 8 ♈ ψ = اولدر. So the bold 8 serves ن and ل.
- پادشاه: blade, h, ♈, hooked cross ش, h, horned Ծ ه.

Sign values used for the Persian scroll (the key holds; what the drawn key does not show is how the hand reduces it):

| shape in this hand | letter | evidence |
|---|---|---|
| "h" (stem, hump right) | ا | key; Örs: the most frequent sign |
| slanted blade | ب (پ) | key; بدرگاه, بوجود |
| slanted crossed loop "ᘔ" | ت | key ♂-with-arrow; صورت, گرفته |
| bold closed 8 | ن, ل | Turkish بندگان, مثال; Persian سلیمان, ممالک |
| open "ʒ"/"3" | ز | key; از, زمین |
| horned oval on a stem "Ծ" | ه | key; درگاه, پادشاه, فرمانده |
| "S2"/ᘐ and Ω | و | گردون, بوجود |
| dome with two curls on a bar | م | key; ممالک, کمترین |
| two curls on a stem (♈) | د (ی) | key; گردون, بندگان |
| circle with a vertical stroke | ی | کمترین, زمین; the letter model prefers ی (mean log-prob -3.83 against -3.92 for ت, -3.93 for د) |
| ψ with a curl | ر | key |
| Ш / H / Π with dots | ک, گ (with a dot) | key; کمترین, گرفته |
| two short bars joined (♊ squashed) | س | سلیمان |
| long wavy double bar | ف | گرفته; key ≈ |
| ♎ (hump on a bar over a bar) | ص | صورت |
| "ↄc" | ع | عالم, عبودیت |
| "ɷ9" squiggle (♍) | ض | عرضه (lines 23, 32.5) |
| small ʎ | ح | مرحمت |
| Σ | خ | key |
| diamond | ج | key; بوجود |
| hooked cross | ش | Turkish پادشاه |

Line-by-line (line numbers as in `lines.json`, 0-1 = the two header lines in the box, 32 holds two text rows, given as
32 and 32.5). Codes right to left as in `CODES.md` (T = slanted crossed loop ت; `?` doubtful; `x/y` either). In the
reading, **bold** = word read and checked by eye sign by sign; ‹ › = word given by the letter model from the codes, not
checked by eye; … = unread. 41 text lines, 577 signs transcribed (header box, about 15 signs, not transcribed).

| line | codes (right to left) | letter-model decode | reading | English |
|---|---|---|---|---|
| 0-1 | H0: ? o b a s X n 8 a / H1: b m a 8 x y y (ink blot over the right end of H0) | که با فشان ا / بمان خر ر | … | unread (a title; Örs's "Beyit" not found here) |
| 2 | n e a 8 m b a d l ? | ن عالم بای در | … **عالم** ‹باد› … | … the world, may [it] be … |
| 3 | s y . m a 8 d . o j a | فرمانده جا | **فرمانده** ‹ج›… | commander (ruler) of … |
| 4 | b m 8 k s 8/z d m a 8 e | بملک سلیمان ع | **به ملک سلیمان** ‹ع›… | in the kingdom of Solomon … |
| 5 | x f y k . y d w 8 | خیر گردون | ‹خیر› **گردون** | … of the heavens |
| 6 | ? b y l m . m . a 8 k . | سبرد ممالک | … **ممالک** | … the realms |
| 7 | a m ح? o y k 8 m a q e k 8 o | ام و هر کن ما قع کنه | … | unread (6x: ا م ʎ(ح) ه ر گ ‖ ن م ا ? ک ن ه; "اما هر" ruled out by the third sign) |
| 8 | e Ʒ d ? m 8 k s d y W 8 a | علیه من / عزیز من | … (عزیز من withdrawn: the second sign is Ʒ, not ز) | unread |
| 9 | ص w y t k . o b y f l k . 8 o | صورت که بر فلک نه | **صورت** ‹گه› **بر فلک** ‹نه› | the form … upon the sky … |
| 10 | a w ʔ d b d m 8 k y ? n s X ? 8 | او زیبد ملک را (blind codes) | ‹او› ‹زیبد ملک را› … | … the kingdom befits him … |
| 11 | b w ف d ف? 8 k y a ‖ b Ʒ d o ف y w a 8/m? | بو فی فلک را بنده فروان (mix, blind codes) | … ‹فلک را بنده› … | … the sky (is his) servant … |
| 12 | a Ʒ d 8 t a w a 8 d f Ʒ e 8 ●(fused) | الدنیا والدین علی (ar) | **الدنیا والدین** ‹الاس›(-لام) | … of the world and the faith, (of) Islam |
| 13 | Ʒ a m w a 8 m s Ʒ m t 8 | لام والمسلمین | (‹الاس›)‹لام› **والمسلمین** | … and the Muslims |
| 14 | ʔ d 8 a 8 8̆ o T [extra] e a Ʒ d ف/s? y d y a Ʒ? ? ? | زین الله تعالی سریر … | **زین الله تعالی** ‹سریر› ‹العز(ة)› | (may) God Most High adorn the throne of glory |
| 15 | b w j w d o w a ف a ض e 8 t | بوجوده و افاض علی (6x, every sign) | **بوجوده و افاض علی** | by his existence, and has poured forth upon |
| 16 | ? ل? a z? m f 8 a? / a? T y e f 8 o m? | (ar) | ‹(ال)عالمین› **آثار عدله** ‹و…› | the worlds the traces of his justice … |
| 17 | ? o : k m ? y t 8 b z d k a | به کمترین بزد سا | **به کمترین بندگا**- | to the least of the servants |
| 18 | n o. d a P(غ/ط?) e b w d t T w a x d? a? - | نهی اط عبودیت و اخا | -**ن** ‹ه› ‹داغ› **عبودیت و** ‹اخ›… | … the brand of servitude and … |
| 19 | e? y . X? b t 8 j a? 8 d a y d n? d e a k t? - | عرش بدن جان دارین دعاست | ‹عرش› ‹بین›? **جان دارد** … ‹دعاگو›‹ی›? | (throne?) … has a soul … (praying?) |
| 20 | . d ف T y a w y a d b a X d n? | دفتر اوراد باشد ن | **دفتر اوراد باشد** … | may it be a book of prayers … |
| 21 | a? k o ف o. y s T 8 t a? ʔ b w | اکه فهرست نیاز بو | … ‹که فهرست› ‹نیاز› … | … that the list of (my) need … |
| 22 | : a ʔ e t 8 e b w d t T w | از عین عبودیت و | **از عین عبودیت و** | from the very essence of servitude, and |
| 23 | z 8 w ص k w d T e y ض o | زلو ص سودت عرضه | … **عرضه** | … petition |
| 24 | d a y d : o m t X o a z X . y ? | دارد همیشه از شرم | **دارد همیشه از** ‹شر›… | has, always, from … |
| 25 | y f T e a 8 t d w a m j o a 8 | رفت عالی دوام جهان | ‹ر›**ی تعالی دوام جهان** | … Most High: the lasting of the world |
| 26 | n ? w b x ت d w 8 T x s a W | او بخت دولت خفا و | … **و بخت دولت** ‹خ›… | … and the fortune of the state … |
| 27 | d? k a y t a s T d e a m t 8 m a | یکاری است دعا می نما | … ‹کاری› **است** **دعا** ‹می نما›… | … it is a deed … prayer … |
| 28 | X y s T x b t 8 T y a b X ? y | حرفت خ بین ترابشکر | … ‹ترا› ‹بشکر›? | unread (… you … with thanks?) |
| 29 | - w y a d n 8 o T j m x . ص w | و را دانه تحم خص و | … ‹مخصو›(ص) | … special … |
| 30 | b t 8 d . s . T d a f m a m . f s y b t : | بی نیست دایما میسر بت | ‹بین› **دست** **دایما** **میسر** ‹ب›… | … hand … always … made possible … |
| 31 | a t 8 8 t a z w m s . k . 8 T a x . y | این نیاز و مسکنت اخر | **این نیاز و مسکنت** ‹اخر› | this need and humility … |
| 32 | غ. x e d j s t d a y a 8 s 8 k | غ خ عی جست یاران سنک | … | unread |
| 32.5 | : ? . y w ض k X T . e y ض . o . a ? | مروض کشت عرضه ای | … ‹گشت› **عرضه** … | … became … petition … |
| 33 | - b 8 d o m x 8 ص b f . m 8 . d w 8 | بنده مخلص بیمن دول | **بنده مخلص بیمن دول**(ت) | the sincere servant, by the blessing of the state |
| 34 | w d a d k s T y t j 8 a 8 n y a s | و دادگستری جنان ار اس | **و دادگستری** ‹جنا›… | and justice-dispensing … |
| 35 | ? a s T k o k b k w X a o f 8 | است که کبک و شاه دل | **است که** … ‹شاه›… | is that … king … |
| 36 | - y a m k y ف . T o a 8 . d : | رام گرفته اند | **(آ)رام گرفته اند** | have found rest |
| 37 | . y s a b a e a f t b k m . 8 d x o y . (blind: y X a b a e a d 8 d/o b k m 8 d x o y) | رسا با عادت بکمند خهر | … ‹با› … **بکمند** … | … with the lasso … (line 38: the servants, captive) |
| 38 | b 8 d k a 8 k y ف T a y w s a t ? | بندگان گرفتار وفایی | **بندگان گرفتار** ‹وفای›… | the servants, captive of (loyalty?) |
| 39 | m y ح m T T a a 8(dotted) x t a ? e a 8 . m | مرحمت تا از خدای عالم | **مرحمت** ‹تا› … ‹خدای›/‹خیال› **عالم** (از withdrawn: the sign is the dotted 8) | mercy … the world |
| 40 | b a z d T a d . n 8 . f a y d a 8 e b a d : | بازیتا داندارد ان عباد | ‹بازدیاد› … **العباد** | in increase … the servants (of God) |

Measured (by sign count, after the ninth pass below; 574 body signs, 16 header signs). Words read as sense cover
365 body signs (64%):
- by eye, 291 signs (51%): every sign's shape seen and the word fixed by its signs; 52 of these are in the Arabic
  formulas of lines 12-16 (الدنیا والدین, والمسلمین, زین الله تعالی, بوجوده و افاض علی, آثار عدله), which the Turkish
  scroll and the corpora give from outside;
- classifier-backed: the sign classifier agrees with the by-eye codes; it adds no word of its own;
- model- or crib-suggested, 74 signs (13%): the shapes are read but the word is the model's or the formula's choice,
  or a shape is doubtful or read differently by the blind second reader: عرش, فهرست, نیاز (l. 21), کاری, مخصو(ص),
  گشت, شاه, خدای/خیال, بازدیاد, (ال)عالمین, سریر, العز(ة), الاسلام, زیبد ملک را, فلک را بنده, داغ.
- withdrawn: از (l. 12), از … و از … زمین (l. 13), عزیز من (l. 8), all read with ز for the Ʒ sign; از (l. 39),
  whose sign is the dotted 8.
Lines with no word read: 7, 8, 28, 32 (and the header).

What the read part says. The vocabulary is that of a petition-and-praise addressed to the sultan, as Örs says
("sadece dua ve övgüler"): the ruler (فرمانده) of the world (عالم), the kingdom of Solomon (ملک سلیمان), the realms
(ممالک), the heavens (گردون, فلک), the earth (زمین); then the writer's side: to the least of the servants (به کمترین
بندگان), servitude (عبودیت, twice), "may it be a book of prayers" (دفتر اوراد باشد), petition (عرضه, twice), prayer (دعا), the fortune of the state (بخت دولت),
"this need and humility" (این نیاز و مسکنت), "the sincere servant, by the blessing of the state" (بنده مخلص بیمن
دولت), justice-dispensing (دادگستری), mercy (مرحمت), "God Most High: the lasting of the world" (…ی تعالی دوام
جهان), and near the end the servants (بندگان, عباد). بنده مخلص is the same as "bendei muhlis" in the Turkish scroll. The phrase
کمترین بندگان is the same as "kemterin-i bendegân" in the opening of the Turkish scroll, which supports the reading
and suggests both scrolls come from one writer. Lines 12-13 give the ruler's Arabic titles, "… of the world and the faith, (of) Islam and the Muslims"
(الدنیا والدین ‹الاسلام› والمسلمین). Lines 14-16 carry the Arabic prayer for the ruler that opens the Turkish scroll: "(may) God
adorn the (most glorious) throne by his existence, and he has poured forth upon the worlds the traces of his justice"
(زین الله تعالی ‹سریر› ‹العزة› بوجوده و افاض علی ‹العالمین› آثار عدله), placed, as in the Turkish, just before
"to the least of the servants" (line 17). Örs also says the word "Beyit" occurs in one place; it was not found
in the codes (it could be in the unread header box).

## What was done (20 Dec 2026, fourth pass): by-eye re-read of lines 18-40 and the header

- Lines 18-40 re-read by me, sign by sign, on the grey 5x crops, against the agents' codes; the table above now holds
  my codes (file `tr4.txt` in the shared notes folder). Corrections: the "ɷ9" squiggle is ض (‹ع ر ض ه› twice, lines 23
  and 32.5; the key's ♍), the agents' crossed loops are mostly ت and the circle with a vertical stroke ی, the long wavy
  bar is ف (گرفته, گرفتار), the Ω with closed feet in line 33 is م (مخلص), the small ʎ in line 39 is ح (مرحمت), and
  the dotted "h" in line 26 is ت (بخت).
- Header box transcribed: H0 `? o b a s X n 8 a`, H1 `b m a 8 x y y` (right to left). An ink blot covers the right end
  of H0. The letter model gives nothing that reads (که با … / بمان خر ر); the header stays unread.
- New words: جان دارد, دست را … باشد, عبودیت و (second time), دارد همیشه از, ی تعالی دوام جهان, و بخت دولت, است … دعا,
  دست دایما میسر, این نیاز و مسکنت, بنده مخلص بیمن دول(ت), و دادگستری, است که, بندگان گرفتار, مرحمت … از خیال عالم,
  بازدیاد(?) … عباد.

## What was done (20 Dec 2026, fifth pass): lines 18-40 again at 6x

- Every line 18-40 re-read at 6x on fresh crops; doubtful signs are now marked `?` in the table codes. Changes:
  - The "⊐=" / "⊐_" sign (a hook joined to a bar) is ف, not س: it gives دفتر اوراد باشد (line 20, every sign read)
    and که فهرست (line 21), and خفا… in line 26 (so دولتخواه there is ruled out).
  - Line 18: the "P with a bar and a stem" looks like the key's ط ("7"); the span before عبودیت (ن ه دا ط) is unread.
  - Line 19 ends `n? d e a k t?`, possibly ‹دعاگوی› with the و not seen; doubtful.
  - Line 22: the letter model reads `a l e t 8` as العدل (t as د), not checked.
  - Line 39: خدای عالم or خیال عالم; the squiggle sign there is the doubtful one.
- Re-decoded (`tr5.txt`, `stream.py`, in the shared notes folder). Unread lines 21 and 23-29 were tried against the
  petition vocabulary (کمترین بندگان, دولت, دعا, عبودیت, the Turkish scroll's "bendei muhlis", "arza") with no new word.

## What was done (20 Dec 2026, sixth pass): classifier, lattice decoding, prose model, descreening

Scripts and outputs are in the shared notes folder (`ors1964_reading/`: `svm.py`, `latdec.py`, `runsim.py`, `calib.py`,
`fit.py`, `probs.json`, `lat16.txt`). Results, method by method:
- Image. The halftone screen is a 2.5-px dot grid at 45° (FFT peaks at ±0.29 cycles/px); a Gaussian notch filter
  removes it. The descreened plate shows the same signs: it adds no sign to the header or the blank lines. Only one
  independent scan of the plate exists online: belleten.gov.tr `issue63191.pdf` holds only the issue's cover pages, and
  the 2025 TTK book sample shows Örs's key (Şekil 41), not the scroll. So scans could not be combined.
- Sign classifier. The Turkish plate is too fused to label in bulk (about 10 connected components a line, most of them
  joined clusters), so the training set is 362 Persian sign tiles labelled by hand from the by-eye codes (28 classes).
  HOG features with an RBF SVM, augmented by shifts and rotations. Accuracy, each line tested by a model trained
  without it: 80% top-1, 91% top-3. On 17 Turkish signs whose values are certain from Örs's printed reading (none in
  training): 15/17 top-1, 16/17 top-3. On the eight blank lines the classifier mostly gives the same codes as the
  by-eye reading (line 7: `a m a? o a? y k 8 m a …`), so those lines are not blocked at sign identification.
- Turkish check on two values. Turkish line 1 opens ع ر ض ه ("arza" in Örs's reading): ↄc = ع and the squiggle
  = ض are confirmed from the Turkish scroll.
- Prose model. 1.35 M letters of Persian prose fetched from the Ganjoor API, one request at a time: Golestan,
  Beyhaqi's Tārīkh, and Qā'em-maqām's Monsha'āt (inshā letters, the nearest genre). Letter 5-grams, word unigrams
  and bigrams, mixed with the Ganjoor verse model; the vocabulary already read is weighted up.
- Lattice decoder (`latdec.py`). Beam search in which every output word must be a lexicon word. The many-to-one signs
  (ن/ل, د/ی, ت/ی/د, the folded dotted letters) are handled as letter sets. Tested on 52 held-out Monsha'at sentences
  encoded through the same sign sets: 95% of letters right with no noise, 88% with 10% of signs unknown, 81% with 20%.
- Run on the scroll's codes, it reproduces the by-eye words on the read lines. On the unread lines it gives a few
  model-only words (L10 ‹ناصحان›, L12 ‹از دنیا›, L15 ‹عالی›), none of them backed by a second method; they are not
  counted. It also reads L40 `a 8 e b a d` as العباد, which the signs carry (counted, +2 signs).
- Component lattice. Per-sign classifier probabilities plus a skip option for spurious components. Calibrated on half
  of the by-eye lines and tested on the other half: 73% of the gold letters recovered (89% on the tuning half). Left
  free, it writes fluent Persian unsupported by the signs (L7 ‹مسلمان›, L8 ‹عزم سفر›, and on L20 it breaks the checked
  دفتر اوراد باشد). Its output on the unread lines differs from the token decoder's everywhere, so none of it is counted.
- Line-fit diagnostic (`fit.py`). Per-sign score of the best lexicon path, against simulated prose at 0-30% sign noise
  (10th percentile −4.26 to −4.45). Lines 7, 14, 18, 23, 28, 29, 32, 32.5 and 37 fall below it: they probably hold
  fused or misread signs, or a sign value missing from the table. Lines 10, 11 and 16 fit about like prose but give
  no sentence.
- By eye, line 7 at 6x: ا م ʎ ه ر گ ‖ ن م ا ? ک ن ه. The third sign is the small ʎ (ح in مرحمت), which rules out
  the decoders' "اما هر".
- Structure. No rhyme across line ends. Örs's "Beyit" was not found. The Turkish formula ("arza-i kemterin-i
  bendegân oldur kim") matches L17-18 (به کمترین بندگان), but the next span (ه دا ط …) does not read as آن است که.

## What was done (20 Dec 2026, seventh pass): language per line, the Arabic formula of lines 14-16

- "Beyit". No ب ی ت group in any line or the header; the nearest, `b t` at both ends of line 30, is not followed by
  ت. Örs's "Beyit" is not in the transcribed text.
- Language per line. Arabic model built the same way as the Persian one (Qur'an, quran-simple-clean from
  api.alquran.cloud, plus al-Ṣafadī and al-ʿUmarī prose from `lang/corpora`; 250 k tokens; held-out 10%). Every line
  was scored under both. Persian fits better on almost every line. Arabic fits better on lines 10, 15 and 28, even
  allowing for the Arabic model's lower baseline (simulated median −3.79 against −3.59).
- The Arabic decode of lines 14-15 gave "… سریر اعز / بوجوده …". That is the Arabic formula in the opening of the
  Turkish scroll (Örs's reading "zeyyen Allahü taâlâ serir-i azze bi vücudehu ve efad-ı alel âlemin asar-ı adlehu ve
  cudehu": زیّن الله تعالی سریر العزّة بوجوده وأفاض علی العالمین آثار عدله وجوده). Checked at 6x:
  - line 15, every sign: ب و ج و د ه ‖ و ا ف ا ض ع ل ی = بوجوده و افاض علی (hook-and-bar ف, squiggle ض, 8 ل,
    circle-with-stroke ی);
  - line 16: … ع? ا ل? م ی ن ‖ ا ث ر ع د ل ه … = ‹(ال)عالمین› آثار عدله (ᘔ here is ث; the ا of آثار is not seen);
  - line 14: ‹ز› ا ل لّ ه = الله (the alif, then 8 twice with an uzatma mark over the second, the pattern Örs says
    first gave him the word Allah), then four unread signs, then س ر ی ر ‹ا ع ز› = سریر اعز. تعالی is not in
    the four signs between.
  So the Persian scroll carries the same Arabic prayer for the ruler as the Turkish one, at the same place in the
  petition: after the ruler's titles and before "to the least of the servants" (به کمترین بندگان, line 17 = "men
  kuluna" in the Turkish). With بنده مخلص = "bendei muhlis", the two scrolls look like one petition in two languages,
  or two petitions from one writer.

- Blind second transcription. A subagent given only a sign table (`SIGNS.md`) and the 6x crops transcribed lines
  7, 10, 11, 14, 16, 18, 23, 28, 29, 32 and 37 without my codes (`blind_tr.txt`, `blind_codes.txt`). It agrees with
  me on most signs. Where it differs, and what that does:
  - Line 7: it also sees ح as the third sign.
  - Line 14: it reads z d 8 a 8 8 o = زین الله at the start, where I had read the first signs as ϱ ꝏ.
  - Lines 11 and 32: it reads the hook-and-bar as ف, which gives ‹فلک را› (line 11, checked at 6x; the hook there
    has a single bar, so counted as suggested) and ‹… فلک› (line 32, not counted).
  - Line 14: it reads the سریر sign as ف, so سریر moves to suggested.
  - It separates a "3 with a bar" / ℓ shape from the open ʒ (lines 10, 14, 16, 23, 28). In عالمین (line 16) that
    shape stands where ل is expected. It may be a second ل, or another letter; doubtful, listed below.
  - It notes a P-shaped sign that matches the key's غ (lines 18, 32), and a two-part ↄ + ɑ sign that I had coded as
    ع (lines 16, 23).
- Key audit (`audit.py`). For every sign class, each letter outside its current set was added in turn, and the
  whole body was re-scored with the word-level decoder. The gains mostly favour common letters (و ر ا), so they
  measure where a class sits rather than its value. The ع class and Σ gain from almost any letter: they stand mostly
  in unread spans, while their values are confirmed in read words. The one specific signal is the blade, which gains
  +48 from ا against a median +12 for other letters: some "blade" codes may hide a second sign. No class shows a
  clear wrong value.
- Known-text search. Web searches for "سریر العزة بوجوده" with "آثار عدله", and for the Persian phrases (دفتر اوراد,
  نیاز و مسکنت, بنده مخلص), found no source text.
- Segmentation. The blind reader's fused blobs (line 7 z+k, line 18 a+8) were decoded as split alternatives: line 7
  gives ‹… هر کلمات …› (k 8 m a T = ک ل م ا ت, with T where I had q). Not counted: the line's opening (ا م ح ه)
  makes no word.

## What was done (20 Dec 2026, eighth pass): the Ʒ sign, the titles of lines 12-13, line 14

- Known-text window search (`winsearch.py`). Every 9- and 10-sign window of the codes was turned into a pattern of
  letter sets and searched in 1.57 M letters of prose, Qur'an and Arabic adab text, ignoring word spaces. First run
  hits: line 15 (هوافاضعلی, found in the Arabic corpus) and line 12, which matches الدنیاوالد… if its second sign
  is ل.
- Line 12 at 6x: h Ʒ ♈ 8 ⴲ h Ω h 8 ♈ ꝏ Ʒ = ا ل د ن ی ا و ا ل د ی ن, **الدنیا والدین**.
- Line 13 at 6x: Ʒ h m ‖ Ω h 8 m ≈ Ʒ m ⴲ 8 = (…)لام **والمسلمین**.
- So the "3 with a bar" (Ʒ) is a ن/ل sign, like the bold 8, not ز. The z/l tile sheet (`zsheet.png`) shows two
  shapes I had coded as z or l:
  - Ʒ: ل in الدنیا, المسلمین, عالمین; ن in والدین, بندگان (line 17);
  - the curly ʔ: ز in زین (formula), نیاز (line 31) and از (line 24); ز also in از عین (line 22) and زیبد
    (line 10).
- Örs's key draws ز as a curled figure-eight, ل as a curled P and ن as a "6". The hand reduces these, and the reading
  follows the plate.
- Recoded (Ʒ → ن/ل/ز, ʔ → ز/ل) and re-decoded every line under the Persian and Arabic models (`runall_fa.txt`,
  `runall_ar.txt`). The second search run finds, sign for sign, "…الدنیا والدین … لام والمسلمین" (lines 12-13,
  six corpus hits per window), "…ترین بندگان" (line 17) and "بنده مخلص" (line 33).
- Line 14 now reads ʔ ♈ 8 h 8 8̆ Ծ ᘔ [extra sign] ↄc h Ʒ ♈ = **زین الله تعالی**: the Turkish formula's "zeyyen Allahü
  taâlâ", sign for sign, with one extra sign after ت (blind ص?, mine ↄ-; probably a filler). Then ‹سریر› ‹العز(ة)›.
- The opening of the Persian petition is therefore: praise of the ruler (lines 2-11, … ‹زیبد ملک را›); his titles
  "… الدنیا والدین ‹الاسلام› والمسلمین" (lines 12-13); the Arabic prayer "زین الله تعالی سریر العزة بوجوده و افاض علی
  العالمین آثار عدله" (lines 14-16); then "to the least of the servants" (line 17). This is the order of the
  Turkish scroll.
- Line 17 opens with a stroke and ه before کمترین; "و جوده" (the end of the Turkish formula) is not there.

## What was done (20 Dec 2026, ninth pass): all z/l signs by shape, mixed model, the P sign

- Every component the classifier puts near z or l (45, outside the lines already done) was put on one sheet
  (`zall.png`). The curly ʔ (ز) is at 2.9, 6.3, 10.2, 21.9, 24.11 and 28.9 (line.component). Almost all the others
  are Ʒ or the bold 8, both ن/ل. So the recoding of the eighth pass (z → ن/ل/ز, l → ز/ل) holds for the whole body.
  The by-eye از of line 39 is withdrawn: its sign is the dotted 8.
- Mixed Persian-Arabic model (letter tables and lexicons pooled), for a petition that switches language. Re-decoded
  my codes and the blind codes (`runall_mix.txt`). New: line 11 with Ʒ = ن gives ‹… فلک را بنده› (b Ʒ d o =
  بنده). Its next signs ف ر و ا ● do not make بنده فرمان: the sign is Ω (و), not the dome (م).
- The P-shaped sign (lines 18 and 32) lies between Örs's ط ("7") and غ ("P"): a P with a bar on top. In line 18,
  ♈ h P before عبودیت gives ‹داغ عبودیت›, "the brand of servitude", a stock phrase for devoted service. Counted as
  suggested (the sign is doubtful). Line 32 opens with the same sign; no word there.
- The two-part ↄ + ɑ sign the blind reader noted (lines 16, 23) stands in عدله and عرضه: it is ع.

- Window search against the Ganjoor verse text (59 M letters, `winverse.py`), with my codes and the blind codes.
  The hits confirm phrases already read: کمترین بندگان, به ملک سلیمان, فرمانده, عرضه دارد همیشه (lines 23-24 run on),
  دست دایما, نیاز و مسکنت, بنده مخلص, گرفته اند, بندگان گرفتار. They also find ‹او زیبد ملک را› (lines 9-10) and
  ‹فلک را بنده› (line 11) in verse, which supports both suggested readings. No window of lines 2-9 matches a known
  verse, so if the "Beyit" Örs mentions is there, it is not in Ganjoor.
- Line 37: both transcriptions agree on blade Ш dome 8 ♈ = **بکمند** ("with the lasso"), just before line 38's
  "the servants, captive" (بندگان گرفتار). Counted by eye. The signs around it (با عاد…, خ ه ر) make no word.

## What was done (20 Dec 2026, tenth pass): lines 2-6 and 28 again at 5-6x with the corrected values

- Line 2: ن(with a dot) ↄc h 8 dome blade h ♈ ʔ … = ن عالم باد ز …: only عالم ‹باد› reads.
- Line 3: the first sign is the hook-and-bar (ف), so فرمانده is ف ر م ا ن د ه by shape; then ج ا ●.
- Line 5: Σ ꝏ ψ ‖ Ш ψ ♈ Ω 8 = خ ? ر ‖ گردون (‹چرخ› and ‹خسرو› do not fit the signs).
- Line 6: ? blade ψ ʔ ‖ dome dome ɑ 8 Ш = ? ب ر ز ‖ ممالک; no word before ممالک.
- Line 28: ʎ ψ (wavy ف) ᘔ Σ blade ♈ Ʒ ᘔ ψ h blade X ψ = ? ر ف ت خ ب ی ن ت ر ا ب ش ? ر; no reading holds.
- Lines 39-40: the closing was tried against the stock endings (رب العباد, بمنه و کرمه, والسلام); the signs before
  العباد (y d / f a y d) do not give رب.
No new word this pass. The unread spans now need either a better image or a sign value not yet seen.

## Gaps as they stood on 20 December

- Header box (lines 0-1, 16 signs) - blocker: illegible in part; an ink blot covers the right end of H0, and the transcribed signs give no word
- Lines 7, 8, 28, 32 (no word read) and the unread spans of the other lines (37% of the body; the line-fit test points to code errors in lines 7, 14, 18, 23, 28, 29, 32, 32.5, 37) - blocker: illegible in part; signs fused or ambiguous in the halftone plate, and the codes give no sentence
- Recurrent doubtful signs (the "P with a bar" in lines 18 and 32, ط or غ; the closed "h/b" that is ا or ن; the ♈ that is د or ی) - workable: a side-by-side sheet of all instances against the key

## Escalation as it stood on 20 December

- [x] siblings: scroll no. 1 (Turkish) used to calibrate the sign forms against its printed reading (lines 1-3); gave ن/ل for the bold 8, ه, و, م, ش
- [x] clear-pages: n/a, no clear copy known
- [x] known-keys: Örs's printed key applied to every line; it holds
- [x] print: Örs 1964; Bingöl 2022 (two papers) and the 2025 TTK sample PDF; no printed Persian reading found
- [n/a] key-rebuild: the key is printed; the obstacle is the images, not the key
- [x] retry: second to fourth passes 20 Dec (component boxes, shape codes, letter-model decode, Ganjoor window search, by-eye re-read of every line and the header); 50% of body signs read as words (44% by eye, 7% model-suggested); fifth pass at 6x on lines 18-40; sixth pass: sign classifier (80% held-out), prose-model lattice decoder (88% letters on held-out prose at 10% noise), descreening; no new word beyond العباد; seventh pass: Arabic model per line found the Arabic formula of lines 14-16 (from the Turkish scroll), blind second transcription, key audit, known-text search; eighth pass: Ʒ = ن/ل, ʔ = ز, titles of lines 12-13 and زین الله تعالی (line 14); 62% read; ninth pass: all z/l signs sorted by shape, mixed model, داغ عبودیت; 63% read; tenth pass: lines 2-6 and 28 re-read, no new word (64%)
- [ ] open: side-by-side sheet of the doubtful signs, aimed first at the lines the fit test flags (7, 14, 18, 23, 28, 29, 32, 32.5, 37)

## What would unblock it

A better image of the plate or the scroll would; none is online (the belleten.gov.tr copies are smaller than the
DergiPark page images). On the present images: the doubtful-sign sheet above.

## Doubts as they stood on 20 December

- 20 Dec (third pass): the bold 8 is both ن and ل (checked on the Turkish scroll); the open ʒ is ز; ♈ is د, and the
  circle with a vertical stroke is mostly ی. The drawn key's ♈ for both د and ی is not how the hand writes ی.
- The short-bar sign is س and the long wavy bar ف; in lines 18-40 the codes now write ف (and ص, ض, ح, ت, غ where read) as letters.
- The "ɷ9" squiggle is ض in عرضه (lines 23, 32.5); in line 39 the letter model reads it as ل (خیال), not checked.
- Ʒ (3 with a bar) is ن/ل, and the curly ʔ is ز (eighth pass); every earlier z/l code was re-sorted by shape for lines 12-17, 22 and 31, but not yet sign by sign for the other lines.
- The P-shaped sign with a top bar (lines 18, 32): between the key's ط and غ; غ in داغ (line 18) by sense.
- Some "blade" codes may hide a second sign (audit: ا fits better).
- ↄc = ع and the squiggle = ض confirmed by Turkish line 1 (عرضه, "arza").
- Line 7 sign 3 is the small ʎ (ح?), not ا.
- The hook-and-bar sign (⊐=) is ف (دفتر, فهرست); the plain two-bar sign is س (دست, مسکنت, سلیمان).
- `T` (slanted crossed loop) is ت; in lines 39-40 the model reads one T as ی (مرحمت … , بازدیاد), doubtful.
- Dots: a dot after ک makes گ; the three-dot groups (lines 10, 17, 24, 30) are not explained (ornament, or the dots of
  ث/ش/پ/چ).
- Line 32 of `lines.json` holds two text rows (32, 32.5).
- Long horizontal strokes at line ends are fillers or the uzatma marks Örs mentions, not letters.
