# Ankara, Adnan Ötüken 06 Hk 3655: the enciphered headings of a Turkish riddle book

Status: in progress (headings read except five; site write-up not made, it waits for Daniel's go-ahead)

- Ankara Adnan Ötüken İl Halk Kütüphanesi 06 Hk 3655, Mecmû'a-i İnşâ', portal.yek.gov.tr/works/detail/588875, 93 images. The riddles (lugaz, muamma) carry their answers as red headings in three systems:
  trees (read in a sibling session, `research/sweep_2026-12-28_tree_script_turkey`, not in this folder), **kemsalâ** letters and **dotted digits**.
- Image 6 is an index of the answers of images 45-57, by folio, written wholly in kemsalâ.
- Read on 28 Dec 2026 from the parent session's screenshots of the portal's viewer. All transcriptions are a model's, by eye. No reader of Ottoman Turkish has checked them.

## Files
- `kemsala.tsv` (84 headings), `digits.tsv` (44), `index_f0.tsv` (71 lines of the index): place, cipher form, reading, meaning, the riddle's opening words, fit, confidence. The openings are quick readings, to find the riddle by; they are not an edition.
  Place = image, side (R/L), order of that system on the page. Right page of image N = f. (N-6)b, left page = f. (N-5)a, the number the index uses.
- `key.tsv` both keys. `decode.py` decodes the tables and lists every row that is not letter for letter. `control.py` -> `control.txt`. `trees_for_control.tsv`: 82 tree words of the sibling session, used only by the control.

## Keys
1. **Kemsalâ** swaps the undotted letters in pairs: k-m, ṣ-lâ, l-h, d-r, s-ʿ, a-w, ḥ-ṭ. Every dotted letter stays. The key was not recovered here: it stands in Millet, Ali Emiri Manzum 470 f. 87b and in print (below).
   ṣ-lâ, which the specimen there does not use, is used here in Mustafa (12R6) and mikras (21L1). The scribe adds an alif after ṣ in the index (gülâbdân, hilâl).
2. **Dotted digits**: each number is the abjad value of a letter; no dot = units, one = tens, two = hundreds, three = thousand. Zeros sometimes replace the two dots (18L, 37L1, 46R1). Mostly right to left; 20R3, 21R2, 25L3, 37R4 and 43R1 run left to right.
   Kh is written 8 (ḥ) in some words. Worked out here from the headings; no description of the rule was found in what was read (below). A sibling session sees the same rule in Princeton Garrett 1178H f. 26v.

## Result
| | headings | riddle spells or states the word | whole word, good | medium | uncertain or unread |
|---|---|---|---|---|---|
| kemsalâ | 84 | 10 | 69 | 2 | 3 |
| digits | 44 | - | 39 | 3 | 2 |

118 of 128 headings (92%) are good or stated by the riddle. "Good" for 13 of them, the personal names on images 12-14, rests on the name alone where the riddle was not worked out.
77 of the 83 kemsalâ headings read decode letter for letter. The other six are spelling: dolab written دولب, Osman عتمان (twice), öreke اورهكه (three times).

## Checks (`control.txt`)
- **Index against trees and digits, same riddle** (the independent test: different systems, so neither reading depends on the other key). Trees: 18 of 23 exact; random reciprocal pairings of the same 14 signs average 0.36, best 10 of 23, in 5,000 trials.
  Digits: 4 of 8 exact; random average 0.01, best 2. Of the other nine, eight are the same word spelled a little differently (two with a doubled alif); one, f. 49 قویق (kayık?) against the tree word kamış, does not agree.
- **Kemsalâ page headings found in the pooled tree and digit words** (108 words): 14 of 69 forms, random average 0.37, best 7.
- **Digits with shuffled letter values**: 0 of 8 in 5,000 trials; with the dots ignored 0 of 8.
- **Index against kemsalâ headings**: agreement here checks the copying, not the key, as both are in the same system.
- Limits: the readings were made knowing the key, and doubtful signs were looked at again with a word in mind. The tree words of images 52L, 53L and 57R were still doubtful or not listed in the sibling's table when compared.
  No outside Ottoman word list was used: none is in the repository.

## What the index settles in the trees (for the sibling session)
- 53L ق و ه = kova, bucket, the sign Aquarius (index قووه; riddle on a watery sign). 47L = cemre(t) (index جمرات). 48L1 = matara. 57R = çeşm, eye. 52L ط ر ل stands in the index too, as طرل; word not identified (a painted toy that sounds).
- 54R: a riddle with the numbers 360 and 361, no heading: index یل, year. 57L: no heading: index gergef, embroidery frame.

## Prior art
- **The kemsalâ key is old and in print.** al-Qalqashandî, Subh al-aʿshâ IX (Dâr al-Kutub al-ʿIlmiyya 1987), 231, https://shamela.ws/book/9429/4382, from Ibn al-Durayhim (14th c.): the script "known as al-qummî", with the verse
  كم أو حط صلا له در سع and Muhammad written كطكر, exactly as on 12L1. The Arabic form goes on to swap dotted letters too (f-y, b-z, kh-sh ...); the Turkish one does not.
- Esra Egüz, "Priştineli Begzâde Nûrî Divanı ve Divan'daki Şifreli Yazılar", Türkiyat Araştırmaları Dergisi 27 (2010), 297-311, https://dergipark.org.tr/tr/download/article-file/258480: explains hatt-ı kemsalâ on f. 87b with its couplet.
- Bünyamin Taş, RumeliDE 16 (2019), 328-342, https://dergipark.org.tr/tr/download/article-file/805863: uses 06 Hk 3655 for the tree script only; nothing on the other headings or the index.
- **Not seen: Elif Nur Anbar's MA thesis (Gazi Üniversitesi, listed 2016), a transcription and study of ff. 6-55 of this manuscript.** It may give the answers and may already read these headings. So the readings here are not claimed as new.
- Not seen: Tökel 2002, Bingöl, Çelebioğlu 1998, Şenödeyici 2008-2012. Web searches for the headings: nothing. Repository: no earlier use of this key found.

## Remaining gaps
- 12R2, 13L2 - blocker: illegible; name headings, forms not certain on the captures (Bâlî?; Sırrî in clear or ʿAdî)
- 19L2 - blocker: illegible; short red word, riddle "three legs, one eye, no teeth, mouth open"
- 23R1 digits - blocker: illegible; first digits blurred; reads most like kestane, which does not fit the riddle (many teeth, breaks stone, groans)
- 37L1 digits 8 1 100 - blocker: illegible; a dot under the first sign; no word
- 20R4 digits - blocker: illegible; pilav is clear in the first four signs, six more are not read
- index f. 45 قیه قهك, f. 49 نحدهكل, f. 49 قویق, f. 50 چورد - blocker: illegible; need a close-up; the first belongs to image 50L, not seen
- image 50L - blocker: needs-physical-access; no capture of the page; index gives tesbih and an unread word

Images still wanted from the portal's viewer (not fetched here, as the parent session was using it): 50 whole, 58, and close-ups of 6, 12R, 13L, 19L, 20R, 23R, 32L, 37L, 54L.

## Transcription doubts
- بوهی (12R2) - read: Bâlî?; checked: image, decode; could be بواهی
- سری (13L2) - read: open; checked: image, decode; clear Sırrî or cipher for ʿAdî
- red word (19L2) - read: none; checked: image; too small on the capture
- first two digits (23R1) - read: 20 60?; checked: image, decode; dots blurred
- 8 (37L1) - read: 8 with a dot below; checked: image, decode; no word
- 3 (10R5) - read: 3; checked: image, decode; çeşm fits the riddle
- 8 6 1 50 (32L4) - read: havan?; checked: image, decode; sense not settled

## Escalation
- [x] siblings: the tree headings of the same book and the index compared riddle by riddle; Garrett 1178H uses the digit rule
- [x] clear-pages: the riddles themselves; ten state their word
- [x] known-keys: kemsalâ key applied unchanged; digits by abjad value
- [ ] print: Egüz, Taş and al-Qalqashandî read; the Anbar thesis not reached
- [n/a] key-rebuild: both keys complete
- [x] retry: doubtful headings enlarged a second time; 10R1, 37L2 and 44R2 settled, the rest wait for better images
