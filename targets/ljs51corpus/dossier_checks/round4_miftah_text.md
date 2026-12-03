# Round 4: the full Miftah text searched against LJS 51

Checked 29 Nov 2026 for `identity_ibn_durayhim.md` (sections 5-6). Nothing was sent or posted, and no existing file was edited. Short phrases only are quoted.

## Method and what was fetched

- **Miftah al-kunuz (edited text).** Arabic Wikisource, the volunteer transcription of Mrayati, Meer Alam, al-Tayyan, *'Ilm al-ta'miya* vol. 1 (Damascus 1987). Fetched through the MediaWiki API, not the web pages. Page title: `صفحة:علم التعمية واستخراج المعمى عند العرب الجزء الأول.pdf/NNN` (printed page = NNN - 8). Fetched: scan 100-126 (biography), 311-400 (the Miftah, with its introduction and facsimile captions), and 127-281 (Kindi, Ibn 'Adlan, the editors' analysis). **Scan 282-310 and 278-279 are not on Wikisource** (they have no page, or a blank one). So the end of Ibn 'Adlan's treatise, including his printed p. 272 (his Fahlawi verse), could not be read as text. Scan 319-328 are facsimile plates with captions only.
- **Qalqashandi, *Subh al-a'sha* 9** (OpenITI Shamela 9429), lines 85241-85690 (9:228-251), the chapter that quotes Ibn al-Durayhim.
- **Other works of Ibn al-Durayhim: not reachable.** I found no digital text of *Idah/al-Mubham fi hall al-mutarjam*, its abridgement, the verse rules (*nazm li-qawa'id fann al-mutarjim*), the Cairo manuscript (Dar al-Kutub majmu' 139) or *Dhat al-qawafi*. One web search turned up nothing. The verse rules survive only as the text the Miftah glosses.
- **Saved texts (scratchpad, not the repo):**
  - `C:\Users\dbour\AppData\Local\Temp\claude\8c8edc9b9253b550\15881fcf-0fff-4838-8a69-d56452db58ac\scratchpad\miftah_full_text.txt` (scan 100-126 and 311-400, plus the Qalqashandi chapter; 146,653 characters).
  - `C:\Users\dbour\AppData\Local\Temp\claude\8c8edc9b9253b550\15881fcf-0fff-4838-8a69-d56452db58ac\scratchpad\edition_other_sections.txt` (scan 127-281).
- **Search.** 213 LJS 51 plaintexts (`chains_all.json` 'plaintext' field plus `texts/arabic_*.md`). Normalisation: diacritics stripped; alef forms to ا; ى to ي; ة to ه; hamza carriers folded. Exact 4-word and 3-word windows, then all 2-word windows of words of 3+ letters, then a fuzzy character-trigram pass. A separate string search was run over every file in `targets/ljs51corpus`. **Limit:** the corpus holds the compiler's decipherments and the quoted `technique_note` prose, not a full transcription of his connecting prose. Overlap in that prose would not be found.

## 1. Verse and plaintext overlap

Exact windows between any LJS 51 plaintext and the Miftah/Qalqashandi text: **one hit, 5r.12** (below). Nothing else at 4 words. At 3 words the only others are `ولا بد من` and `ما يكون من` in the editors' analysis (function words, not meaningful). The 2-word pass gives only name phrases (تاج الدين, ابن دنينير, فضل الله), already known.

| Test | Result |
|---|---|
| (a) 65v dialogue verse «قالت لترب معها منكرة ... قالت فتى متيم يشكو الجوى قالت بمن» | **Not found.** 0 hits for قالت لترب, متيم يشكو, يشكو الجوى, قالت بمن in the Miftah, Qalqashandi, Kindi, Ibn 'Adlan or the editors' analysis (transcribed pages only). |
| (b) 87v pair «كم عاقل عاقل اعيت مذاهبه» | **Not found** (0 hits, as the earlier agent had it; also 0 in the other sections). The 87r/87v plaintexts «كم من قوي قوي» and «كم فاضل فاضل» are not there either. |
| (c) other verses on 65v-66r, 87r-87v, 102v (65v.2, 66r.10, 87r.3, 87v.8, 102v.11) | **Not found.** |
| (d) «صد عني فلا تلم يا عذولي / لست أسلو هواه ...» and «لا تقل قد أسا ففي الوجه منه» | **In the Miftah/Qalqashandi (scan 367, printed p. 359; Subh 9:244, labelled «لمصنف هذا الكتاب علي بن الدريهم الموصلي») and in no LJS 51 file at all.** The four-line prayer «الحمد لله على ما ألهما» is likewise absent from LJS 51. So the compiler never copies these verses. |

Fuzzy matching produced only noise (scores of 0.6-0.77 on short common phrases); the one real fuzzy match is 5r.12.

## 2. The one real overlap: the f. 5r-6r "four kinds in one" cipher is the Miftah's worked example (scan 346, printed p. 338)

The Miftah, in its section on letters as names of genera (*dhu ribat wa-sharh*), gives an example of a cipher with layers hidden inside it:

> مثاله: (رأيتُ بحلب أسداً حطوماً فصدمه ظهرُ مجَنِّي المرصع وسط هالته بدرةٍ تَبْهَرُ). فمن أسماء الأجناس هو (موسى) ومن أوائلها (حامد) ومن أول الكلمات (رب احفظ ما وهبت).

LJS 51, chain 5r.12 (read on the image by the earlier work):
- The plaintext is «رايت كلبا اسدا احطوما فصدمه ظهر مجنى المرصع وسطها النه بدت تبهره». **The 4-word window «فصدمه ظهر مجني المرصع» is identical.** The record's other words are misreadings of the Miftah's wording: كلبا = بحلب; احطوما = حطوما; وسطها النه بدت = وسط هالته بدرة. `keys_eye/REPORT.md` had already corrected it to «رايت بحلب اسدا حطوما ... وسط هالته بدره تبهر» from the key, without citing the Miftah. The Miftah now confirms that correction independently.
- The compiler's 5r l.3-10 announcement («اربعة انواع من التراجم ... لفظ خبر ... في معنى الدعاء ... اسم نبي ... اسم رجل شكور») and 6r l.1-10 give the same four layers as the Miftah: the wording; the prayer «رب احفظ ما وهبت» from the initial letters; the name Musa (من أسماء الأجناس); the name Hamid (من أوائلها). Even the genus words match: Halab (a city), asad (a beast), mijann (a weapon).
- The Miftah is the only source I found that has it. Qalqashandi's chapter omits the whole section on genera (0 hits for حطوما, رب احفظ ما وهبت, رباط وشرح, مجني المرصع). Another hit is in the editors' analysis (scan 131, printed p. 123), which quotes the example; that is the editors summarising the Miftah, not an independent witness.
- This is **not a transmitted verse**; it is a made-up example sentence. For the same reason, chance coincidence is not a possibility: the layering (prophet name inside prayer inside wording) and the sentence are the author's own construction.

What it shows: the LJS 51 compiler presents this cipher to his patron as his own composition («I swear I know no one in this age who could solve this»), and it is the Miftah's own example. Either he is the author reusing his example, or a later hand lifted it from the Miftah. In a book where the compiler elsewhere writes «my book Miftah al-kunuz» (102v) the first reading is the natural one, but it is not proof (see "Bearing" below).

## 3. Technique names and schemes shared by LJS 51 and the Miftah

| LJS 51 | Miftah | Match |
|---|---|---|
| 102v.11: a cipher "from the chapter of al-maqlub in my book", the solver expects it to be taken for al-ibdal | Scan 332-334: the kinds open with al-maqlub; the maqlub items are phrased with the verb *yubaddil* ("swap"), and the section closes: «وكلُّ هذه من نفسِ حروفِ الكلمِ بغيرِ زيادةٍ ولا تغييرٍ، بل من بابِ المقلوبِ» (scan 334). Al-ibdal follows at scan 335. | The taxonomy fits, and it explains the compiler's remark that a maqlub looks like an ibdal: the Miftah's own wording for transposition is "swap". |
| 102v.11 rule: each word written as its even-position letters in order, then its odd-position letters in reverse | Not among the listed schemes. I ran it on the Miftah's example words: محمد gives حدمم, علي gives ليع, مسعود gives سودعم; the Miftah gives حمدم/دمحم/دحمم, لعي/يلع/يعل, مدسوع/دموسع/عسمود/وسعمد. | **Not an exact Miftah scheme.** It sits in the family "take a letter, leave a letter, then take what was left" (scan 334), which the Miftah says yields «اصطلاحات كثيرة». |
| 59v.7: a palindromic verse, "forwards and backwards" | Reversal only as «يكتب معكوساً» (scan 333); no palindrome verse. | Weak (the same word family only). |
| 37v.12-38v: «القلم القمي», «القلم الفهلوي», "most people take the Qummi for the Pahlavi" | Scan 335: «القَلَمَ القُمِّيَّ» with the mnemonic verse, then «القَلَمَ الفَهلَويَّ» with its verse (the verse itself is a missing image on Wikisource). Editors' analysis, scan 175: the author illustrates the "unregulated" substitution with three pens, Qummi, Fahlawi (from Ibn 'Adlan's *al-Mu'allaf lil-Malik al-Ashraf*, p. 272) and a third unattributed. | Same two pens, and the compiler's "Qummi is not Fahlawi" correction is a point the Miftah's scheme supports (separate pens, separate verses). |
| 38v l.6, the compiler's Qummi key line: «كمر او حيط صلاله در سع يغي برخش غضنج تدنو» | The Qummi mnemonic: Miftah «كَمْ أَوْ حَطٍ صِيلاً لَهُ دُرَّ سَعَّ / فِي بَرَّ خَشَّ غَضَّ ثَجَّ ثَذْ نَقَّ»; Subh 9:231 «كم أو حط صلا له در سع / في بز خش غض ثج تدفق». | **Same verse.** LJS 51 agrees with Qalqashandi's «صلا» (no ya, against the Miftah manuscript's «صيلا») and its ending ت د... (against «ثذ نق»). It is a corrupt or abbreviated copy, so no more than "the same verse family, closer to the Subh text of the verse than to the Istanbul copy". |
| 38v l.4, the Fahlawi sample, ends «...مذ سخطت غصن على لا اقط» | The editors' footnote (scan 335, n.): the Fahlawi verse reads «لاقط» in the Istanbul manuscript and in Ibn 'Adlan (91b), "correctly with fa, since qaf is at the start". The editors' table (scan 176, OCR-garbled) shows a verse ending «... من سخت نضع على السد قطر». | **Probable same verse** (ending «على لا اقط» against «لاقط»; «مذ سخطت» against «من سخت»). The table is OCR noise and the Fahlawi image is missing, so this needs the printed page 272/vol. 1 table. |
| 63v: «القلم المشجر» (tree script) | Scan 343 (printed p. 335): «القلم المُشجر، وهو مبني على كلمات (ابجد)». | Already in `NOTES.md` and `prior_art_2.md`. Unchanged. |
| 86v.9: «القلم القبطي», «عقد تسعين بالحساب القبطي» | Scan 332: the Coptic pen has 32 letters and "the Coptic reckoning pen is another". Scan 339: abjad numbers by «عقداً بالأصابع». | A pen name and the idea of finger-reckoning, both present; the specific knot of ninety is not in the Miftah. Weak. |
| 5r: «ما اعتدناه من الحروف المقطعة والصور المنوعة» (separated letters, varied shapes) | Scan 347: «ومنهم مَنْ يرسم الحروف بأشكال يخترعها ... وهذا الذي نضربه مثالاً لمقصود هذا الكتاب» (the invented-shapes system is the book's chosen example). | Same system; most LJS 51 ciphers are of it. Generic. |
| 94v.5: optional groups «ان شا تركه», a struck-out addition in the middle | Scan 338, 340: adding or dropping letters; «أغفالاً زيادةً» (nulls). | Generic family. |
| 80r.9: "seven pens" | Scan 331-332 lists the world's scripts. | **No match**: LJS 51's seven pens are calligraphic hands (ghubar, riqa', muhaqqaq, naskh, tawqi', rayhani, thuluth). |
| The "genera" key, «من اسماء الاجناس» | Scan 344: the *dhu ribat wa-sharh* table (alif = names of people, ba = vegetables ... mim = cities). | Used in 5r. In 84r.12 «الاجناس» means paronomasia: not this. |

Not found in LJS 51: letters as chessboard squares, the holed board and thread, beads, abjad-number spelling (the finger-reckoning at 86v excepted), lunar mansions, the Maghribi abjad warning.

## 4. Which pairs of "solved ciphers" does the Miftah give?

The edited Miftah gives two worked solutions, and neither is in LJS 51: (1) the verse pair «صد عني فلا تلم» / «لا تقل قد أسا» (labelled the author's own, and solving to "al-Durayhim"; Subh 9:240-244); (2) a four-line prayer «الحمد لله على ما ألهما...» (scan 368). The text before the Miftah (scan 311-315) is a different work (a Maghribi decipherment of 626 AH, bird-names), not Ibn al-Durayhim's. The treatise carries no correspondence, no named solver and no patron.

## Bearing on the identification

**For, and specific.** Three independent overlaps tie the compiler's text to this treatise and no other source seen: (1) the 5r.12 example sentence, with its four layers, is word for word the Miftah's (and is in no other text searched, Qalqashandi included); (2) the maqlub/ibdal taxonomy of 102v is the Miftah's, down to the fact that the Miftah's maqlub is phrased as "swapping"; (3) the Qummi and Fahlawi pens, with the Qummi key verse in a form close to the transmitted one. Together with the 63v tree script already known, the compiler uses, as his own practice, kinds that the Miftah describes and that few other treatises do. This fits the compiler being the author or someone who had the book to hand.

**Limits.**
- The Miftah survives in one copy copied in 1149 AH, and the overlap is with the text as edited. Overlap shows the compiler knew the Miftah's content. It does not by itself decide between its author and a reader or pupil who has the Miftah (a pupil would also write «my book» only if he copied the author).
- In favour of the author side: the 5r example is presented as the compiler's own composition and a challenge; the compiler calls the Miftah «my book»; and the 102v rule is not one of the listed schemes, so he is not just working through the treatise's list. Against any pure copyist reading: the LJS 51 reading of the example differs in spelling (كلبا for بحلب), which looks like the copyist's reading error in the plaintext transcription, not a variant of the text.
- The verses on 65v/87r (the «المفتاح» question) remain **not found** in the Miftah. The 87v pair is in Sakkaki; the 65v dialogue verse is in neither. Neutral, as before.
- The Fahlawi match depends on OCR noise.

## NEW leads, not closed

1. **Ibn 'Adlan, *al-Mu'allaf lil-Malik al-Ashraf*, p. 272 (scan 280 on Wikisource, a blank page)** and scan 282-310 (not transcribed). The Fahlawi verse as text lives there, and the Istanbul MS carries the same verse as an image. Compare it with LJS 38v l.4; needs the printed vol. 1 p. 272 or the Wikisource page image.
2. **The facsimile plates (scan 319-328, printed pp. 311-320)** show "image missing" on Wikisource. P. 313 is the manuscript page with the tree script, and p. 316 a cipher "as in Subh al-a'sha"; the Fahlawi image at scan 335-336 and the page with the first example's ciphertext. They would let LJS 51's ciphertext shapes be compared with the author's own shapes for the examples. Needs the printed book or the PDF.
3. **A full LJS 51 transcription of the compiler's prose** (not only decipherments) to search against the Miftah for parallel wording: the preface-style passages at 5r l.3-10 and 49r «ولي تصانيف فيه». Not done here because the corpus lacks it.
4. **Earlier agents' leads still open:** Escorial 432 (Safadi-Ibn al-Durayhim conversation, 56 ff.); the English vol. 3 of *Arabic Origins of Cryptology*; Ibn Nubata's epigram on Ibn Durayhim.
