# Ankara, Adnan Ötüken 06 Hk 3655: the riddle answers in swapped letters (kemsalâ), and the index

Status: read (90 of 92 headings), written up

- Ankara Adnan Ötüken İl Halk Kütüphanesi 06 Hk 3655, Mecmû'a-i İnşâ', portal.yek.gov.tr/works/detail/588875, 93 images. The riddles (lugaz, muamma) carry their answers as red headings in three systems: trees, letters and digits.
  This folder: the **kemsalâ letters** and the book's index of answers, which is in the same key. The **digits** are in `targets/ankara3655digits/` (another key, another page). The trees were read in a sibling session (`research/sweep_2026-12-28_tree_script_turkey`, not on main when this was written); their words are used here only as a check.
- Images 4-6 are the book's own index of answers, headed فهرست لغزات, by folio, in kemsalâ (two entries in digits, two in clear).
- Written 12 Jumada I 1216 (20 Sept 1801), the day the news of the taking of Alexandria came, by the colophon as the thesis below reports it (not seen here).
- Read on 28 Dec 2026 from screenshots of the portal's viewer, then from the facsimile of images 4-58 at the end of Elif Nur Anbar's thesis (below). All transcriptions are a model's, by eye. **No reader of Ottoman Turkish has checked them.**
- Images: the portal shows them only in its own viewer and the facsimile belongs to the thesis, so none is kept here or shown on the page; the page has a drawing.

## Files
- `kemsala.tsv` (92 headings, 99 words) and `index_f0.tsv` (235 cells of the index, 32 of them without an entry, one of these standing for five riddles): cipher form, reading, meaning, and for the headings the riddle's opening words, fit and confidence. The openings are quick readings, to find the riddle by; they are not an edition.
  Place = image, side (R/L), order of that system on the page. Right page of image N = f. (N-6)b, left page = f. (N-5)a, the number the index uses from f. 11 on; for images 8-10 the index is one lower.
- `key.tsv`. `decode.py` decodes the tables and lists every row that is not letter for letter. `control.py` -> `control.txt`. `trees_for_control.tsv`: 82 tree words of the sibling session, used only by the control.
- `transcription.txt`, `decryption.txt` (the key's output, unedited), `reading.txt`, `translation.txt`; the same for the index as `index_*.txt`.

## Key
**Kemsalâ** swaps the undotted letters in pairs: k-m, ṣ-lâ, l-h, d-r, s-ʿ, a-w, ḥ-ṭ. Every dotted letter stays. The key was not recovered here: it stands in Millet, Ali Emiri Manzum 470 f. 87b and in print (below).
ṣ-lâ, which the specimen there does not use, is used here in Mustafa (12R6) and mikras (21L1). The scribe adds an alif after ṣ in the index (gülâbdân, hilâl).

## Result
| headings | riddle spells or states the word | whole word, good | uncertain | unread |
|---|---|---|---|---|
| 92 | 11 | 79 | 1 | 1 |

90 of 92 headings, 97 of 99 words (98%). "Good" for 14 of them, personal names on images 12-14, rests on the name alone where the riddle was not worked out.
84 of the 91 headings with a reading decode letter for letter to the usual spelling. The other seven are the scribe's spelling: dolab written دولب, Osman عتمان (three times), öreke اورهكه (three times). The reading keeps them as written.
**Changed after the facsimile was seen:** eight headings added (8L1 keman, 14R5 Ali, 14R6 Osman, 36L1, 50L1 tesbih, 50L2 kıl kalem, 58R1 kiraz, 58R2 sünger); 13L2 Ali and 19L2 kilid (padlock) read for the first time; 22L2 and 32L2 confirmed by the index; 56L1 corrected to devît; the candlestick heading moved from 38R1 to 39R1, where it stands.

## The index
203 entries. For 179 the key gives the intended word letter for letter (ch, p and g not told from j, b and k); 22 are slips or another spelling of a word that is clear from the page heading, most of them single letters; two give no word. The reading column has the intended word. Three entries are not settled: f. 17 كیود (decodes to میار), f. 47 حده (طرل, no word found) and f. 50 چورد (çadır, tent, where the riddle is on a locust; perhaps a slip for جدور = جراد).

## Checks (`control.txt`)
- **Index against trees and digits, same riddle** (the independent test: different systems, so neither reading depends on the other key). Trees: 65 of 82 exact (62 if the extra dots of ch, p and kh are also required); random reciprocal pairings of the same 14 signs average 2.6, best 43, in 5,000 trials.
  Digits: 31 of 43 exact (30 if the last word of 56R3, which the index leaves out, is required); random average 0.6, best 16. The high best scores are pairings that share most of the true pairs. The rest are the same word spelled a little differently or miswritten, except three:
  f. 9 چوجق, child, for "child in its mother's womb"; f. 15 تیر for "bow and arrow"; f. 49 قایق, boat, against the tree word kamış, reed, which the riddle asks for (a slip of the index).
- **Page headings found in the pooled tree and digit words** (113 words): 15 of 74 forms, random average 0.36, best 7.
- **Two answers from other manuscripts**, given in footnotes of the thesis: fil and iğ for the riddles at 8R1 and 8R2 (trees). The index has the same words.
- **Index against kemsalâ headings**: agreement here checks the copying, not the key, as both are in the same key.
- Limits: the readings were made knowing the key, and doubtful signs were looked at again with a word in mind; the index was copied by one reader who knew the headings. No outside Ottoman word list was used.

## What the index settles in the trees (for the sibling session)
- 53L ق و ه = kova, bucket, the sign Aquarius (index قووه; riddle on a watery sign). 47L = cemre(t) (index جمرات). 48L1 = matara. 57R = çeşm, eye. 52L ط ر ل stands in the index too, as طرل; word not identified (a painted toy that sounds).
- Heading words in the index that the sibling's table lacked: 16L2 gergef (كركف), 21L çadır, 23R2 ab (water), 28R1 kirm (worm), 29R2 körük (bellows), 35L2 halka (written طلقه). 23R3 has كیود, not settled.
- 54R: a riddle with the numbers 360 and 361, no heading: index یل, year. 57L: no heading: index gergef, embroidery frame.

## Prior art
- **The kemsalâ key is old and in print.** al-Qalqashandî, Subh al-aʿshâ IX (Dâr al-Kutub al-ʿIlmiyya 1987), 231, https://shamela.ws/book/9429/4382, from Ibn al-Durayhim (14th c.): the script "known as al-qummî", with the verse
  كم أو حط صلا له در سع and Muhammad written كطكر, exactly as on 12L1. The Arabic form goes on to swap dotted letters too (f-y, b-z, kh-sh ...); the Turkish one does not.
- Esra Egüz, "Priştineli Begzâde Nûrî Divanı ve Divan'daki Şifreli Yazılar", Türkiyat Araştırmaları Dergisi 27 (2010), 297-311, https://dergipark.org.tr/tr/download/article-file/258480: explains hatt-ı kemsalâ on f. 87b with its couplet.
- Bünyamin Taş, RumeliDE 16 (2019), 328-342, https://dergipark.org.tr/tr/download/article-file/805863: uses 06 Hk 3655 for the tree script only; nothing on the other headings or the index.
- The same verse stands in the handbook BnF Arabe 2703 ff. 5r-5v (`targets/arabe2703/`), as the key of the Qummi pen.
- **Elif Nur Anbar, "Milli Kütüphane 06 Hk 3655 numaralı mecmuanın (6-55) çeviri yazımı ve incelenmesi"**, MA thesis, Gazi Üniversitesi 2016, adviser Ahmet Mermer, YÖK thesis no. 440992, open access at https://tez.yok.gov.tr (read 28 Dec 2026, after the first readings).
  It transcribes the riddles (the published text runs to no. 213 of 288, f. 41b by its count) and gives a facsimile. It says the coded words above the poems could not be solved and prints them as pictures; it calls some headings number-abjad and some shape-abjad;
  and it says most words of the index cannot be read and the rest do not match the poems. It does not mention kemsalâ, and prints at least one kemsalâ heading as if in clear (8L1 مكون, really كمان). It read none of these headings: its three answers from other manuscripts belong to two tree headings (8R1, 8R2) and one digit heading (9R1).
- **So no earlier reading of these headings or of the index was found.** That is as far as the search goes: Tökel 2002, Bingöl, Çelebioğlu 1998 and Şenödeyici 2008-2012 were not seen; web searches for the headings gave nothing.

## Remaining gaps
- 12R2 بوهی - blocker: too-short; a personal name, Bâlî?, with two extra strokes; its riddle is not worked out
- 36L1 مجكل - blocker: too-short; clear on the page but no word found in cipher (كجمه) or in clear; the riddle suggests a flask
- index f. 17 كیود, f. 47 حده and f. 50 چورد - blocker: too-short; single words, see "The index"

## Transcription doubts
- بوهی (12R2) - read: Bâlî?; checked: image, decode; two short strokes before the ه
- مجكل (36L1) - read: none; checked: image, decode, index (empty there)
- تمدهكل (index f. 49) - read: tekerleme; checked: image, decode, riddle; the م is flat and could be ح
- قنریلیل (index f. 13) - read: kandil; checked: image, decode, page heading; miswritten at the end

## Escalation
- [x] siblings: the tree and digit headings of the same book and the index compared riddle by riddle
- [x] clear-pages: no clear list of answers in the book; two index entries (question, answer) stand in clear
- [x] known-keys: kemsalâ key applied unchanged
- [x] print: Egüz, Taş, al-Qalqashandî and the Anbar thesis read
- [n/a] key-rebuild: the key is complete, seven pairs, all used
- [x] retry: every doubtful heading looked at again in the facsimile; all settled but 12R2 and 36L1
