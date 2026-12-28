# Ankara, Adnan Ötüken 06 Hk 3655: the enciphered headings of a Turkish riddle book

Status: in progress (135 of 137 headings read; site write-up not made, it waits for Daniel's go-ahead)

- Ankara Adnan Ötüken İl Halk Kütüphanesi 06 Hk 3655, Mecmû'a-i İnşâ', portal.yek.gov.tr/works/detail/588875, 93 images. The riddles (lugaz, muamma) carry their answers as red headings in three systems:
  trees (read in a sibling session, `research/sweep_2026-12-28_tree_script_turkey`, not in this folder), **kemsalâ** letters and **dotted digits**.
- Images 4-6 are the book's own index of answers, headed فهرست لغزات, by folio, written in kemsalâ (two words in digits, two in clear).
- Written 12 Jumada I 1216 (20 Sept 1801), the day the news of the taking of Alexandria came, by the colophon as the thesis below reports it (not seen here).
- Read on 28 Dec 2026, first from the parent session's screenshots of the portal's viewer, then from the facsimile of images 4-58 at the end of Elif Nur Anbar's thesis (below), which has the pages the screenshots lacked. All transcriptions are a model's, by eye. No reader of Ottoman Turkish has checked them.

## Files
- `kemsala.tsv` (92 headings), `digits.tsv` (45), `index_f0.tsv` (235 cells of the index, 31 of them left empty by the scribe): place, cipher form, reading, meaning, the riddle's opening words, fit, confidence. The openings are quick readings, to find the riddle by; they are not an edition.
  Place = image, side (R/L), order of that system on the page. Right page of image N = f. (N-6)b, left page = f. (N-5)a, the number the index uses from f. 11 on; for images 8-10 the index is one lower.
- `key.tsv` both keys. `decode.py` decodes the tables and lists every row that is not letter for letter. `control.py` -> `control.txt`. `trees_for_control.tsv`: 82 tree words of the sibling session, used only by the control.

## Keys
1. **Kemsalâ** swaps the undotted letters in pairs: k-m, ṣ-lâ, l-h, d-r, s-ʿ, a-w, ḥ-ṭ. Every dotted letter stays. The key was not recovered here: it stands in Millet, Ali Emiri Manzum 470 f. 87b and in print (below).
   ṣ-lâ, which the specimen there does not use, is used here in Mustafa (12R6) and mikras (21L1). The scribe adds an alif after ṣ in the index (gülâbdân, hilâl).
2. **Dotted digits**: each number is the abjad value of a letter; no dot = units, one = tens, two = hundreds, three = thousand. Zeros sometimes replace the two dots (18L, 37L1, 46R1; at 37L1 the first sign has one dot, 80). Mostly right to left; 20R3, 21R2, 25L3, 37R4 and 43R1 run left to right.
   Kh is written 8 (ḥ) in some words. Worked out here from the headings; no description of the rule was found in what was read (below). A sibling session sees the same rule in Princeton Garrett 1178H f. 26v.

## Result
| | headings | riddle spells or states the word | whole word, good | medium | uncertain or unread |
|---|---|---|---|---|---|
| kemsalâ | 92 | 11 | 79 | - | 2 |
| digits | 45 | - | 44 | 1 | - |

134 of 137 headings (98%) are good or stated by the riddle. "Good" for 14 of them, personal names on images 12-14, rests on the name alone where the riddle was not worked out.
84 of the 91 kemsalâ headings read decode letter for letter. The other seven are spelling: dolab written دولب, Osman عتمان (three times), öreke اورهكه (three times).
**Changed after the facsimile was seen:** nine headings added (8L1 keman, 14R5 Ali, 14R6 Osman, 36L1, 50L1 tesbih, 50L2 kıl kalem, and on 58R şamdan in digits, kiraz and sünger in kemsalâ);
read for the first time: 13L2 Ali, 19L2 kilid (padlock), 20R4 whole (pilav, yoğurt), 37L1 fak (snare); confirmed by the index: 10R5, 22L2, 23R1, 32L2, 32L4; corrected: 56L1 devît, not devât.

## Checks (`control.txt`)
- **Index against trees and digits, same riddle** (the independent test: different systems, so neither reading depends on the other key). Trees: 65 of 82 exact; random reciprocal pairings of the same 14 signs average 2.6, best 43 of 82, in 5,000 trials.
  Digits: 31 of 43 exact; random average 0.6, best 16. The high best scores are pairings that share most of the true pairs. The rest are the same word spelled a little differently, except three:
  f. 9 چوجق, child, for "child in its mother's womb"; f. 15 تیر for "bow and arrow"; f. 49 قایق, boat, against the tree word kamış, reed, which the riddle asks for (a slip of the index).
- **Kemsalâ page headings found in the pooled tree and digit words** (113 words): 15 of 74 forms, random average 0.36, best 7.
- **Digits with shuffled letter values**: at best 1 of 43 in 5,000 trials; with the dots ignored 0 of 43.
- **Two index words are in digits where the page has trees**: 3 80 400 = جفت (35R) and 400 10 1000 = تیغ (36L), both exact.
- **Three answers from other manuscripts**, given in footnotes of the thesis: fil, iğ and çadır for the riddles at 8R1, 8R2 (trees) and 9R1 (digits). All three are the words read here.
- **Index against kemsalâ headings**: agreement here checks the copying, not the key, as both are in the same system.
- Limits: the readings were made knowing the key, and doubtful signs were looked at again with a word in mind; the index was copied by one reader who knew the headings.
  No outside Ottoman word list was used: none is in the repository.

## What the index settles in the trees (for the sibling session)
- 53L ق و ه = kova, bucket, the sign Aquarius (index قووه; riddle on a watery sign). 47L = cemre(t) (index جمرات). 48L1 = matara. 57R = çeşm, eye. 52L ط ر ل stands in the index too, as طرل; word not identified (a painted toy that sounds).
- Heading words in the index that the sibling's table lacked: 16L2 gergef (كركف), 21L çadır, 23R2 ab (water), 28R1 kirm (worm), 29R2 körük (bellows), 35L2 halka (written طلقه). 23R3 has كیود, not settled.
- 54R: a riddle with the numbers 360 and 361, no heading: index یل, year. 57L: no heading: index gergef, embroidery frame.

## Prior art
- **The kemsalâ key is old and in print.** al-Qalqashandî, Subh al-aʿshâ IX (Dâr al-Kutub al-ʿIlmiyya 1987), 231, https://shamela.ws/book/9429/4382, from Ibn al-Durayhim (14th c.): the script "known as al-qummî", with the verse
  كم أو حط صلا له در سع and Muhammad written كطكر, exactly as on 12L1. The Arabic form goes on to swap dotted letters too (f-y, b-z, kh-sh ...); the Turkish one does not.
- Esra Egüz, "Priştineli Begzâde Nûrî Divanı ve Divan'daki Şifreli Yazılar", Türkiyat Araştırmaları Dergisi 27 (2010), 297-311, https://dergipark.org.tr/tr/download/article-file/258480: explains hatt-ı kemsalâ on f. 87b with its couplet.
- Bünyamin Taş, RumeliDE 16 (2019), 328-342, https://dergipark.org.tr/tr/download/article-file/805863: uses 06 Hk 3655 for the tree script only; nothing on the other headings or the index.
- **Elif Nur Anbar, "Milli Kütüphane 06 Hk 3655 numaralı mecmuanın (6-55) çeviri yazımı ve incelenmesi"**, MA thesis, Gazi Üniversitesi 2016, adviser Ahmet Mermer, YÖK thesis no. 440992, open access at https://tez.yok.gov.tr (read 28 Dec 2026, after the first readings).
  It transcribes the riddles (the published text runs to no. 213 of 288, f. 41b by its count) and gives a facsimile. It says the coded words above the poems could not be solved and prints them as pictures; it calls some headings number-abjad and some shape-abjad;
  and it says most words of the index cannot be read and the rest do not match the poems. It does not mention kemsalâ, and prints at least one kemsalâ heading as if in clear (8L1 مكون, really كمان). So it did not read these headings, apart from the three answers taken from other manuscripts (above).
- **So no earlier reading of these headings or of the index was found.** That is as far as the search below goes.
- Not seen: Tökel 2002, Bingöl, Çelebioğlu 1998, Şenödeyici 2008-2012. Web searches for the headings: nothing. Repository: no earlier use of this key found.

## Remaining gaps
- 12R2 بوهی - blocker: too-short; a personal name, Bâlî?, with two extra strokes; its riddle is not worked out
- 36L1 مجكل - blocker: too-short; clear on the page but no word found in cipher (كجمه) or in clear; the riddle suggests a flask
- 23R1 - read as kestane, and the index agrees; the riddle (many teeth, breaks stone, groans) fits a saw or a harrow better. Not a gap in the reading
- index f. 17 كیود and f. 50 چورد - blocker: too-short; the first decodes to میار, the second to çadır where the riddle is on a locust (perhaps a slip for جدور = جراد)

No image is wanted from the portal any more.

## Transcription doubts
- بوهی (12R2) - read: Bâlî?; checked: image, decode; two short strokes before the ه
- مجكل (36L1) - read: none; checked: image, decode, index (empty there)
- تمدهكل (index f. 49) - read: tekerleme; checked: image, decode, riddle; the م is flat and could be ح
- قنریلیل (index f. 13) - read: kandil; checked: image, decode, page heading; miswritten at the end
- first digits (23R1) - read: 20 60 400; checked: image, decode, index; settled

## Escalation
- [x] siblings: the tree headings of the same book and the index compared riddle by riddle; Garrett 1178H uses the digit rule
- [x] clear-pages: the riddles themselves; ten state their word
- [x] known-keys: kemsalâ key applied unchanged; digits by abjad value
- [x] print: Egüz, Taş, al-Qalqashandî and the Anbar thesis read
- [n/a] key-rebuild: both keys complete
- [x] retry: every doubtful heading looked at again in the facsimile; all settled but 12R2 and 36L1
