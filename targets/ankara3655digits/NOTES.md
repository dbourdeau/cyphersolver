# Ankara, Adnan Ötüken 06 Hk 3655: the riddle answers in dotted digits

Status: read (45 of 45 headings), written up

- Ankara Adnan Ötüken İl Halk Kütüphanesi 06 Hk 3655, Mecmû'a-i İnşâ', portal.yek.gov.tr/works/detail/588875, 93 images. The riddles (lugaz, muamma) carry their answers as red headings in three systems: trees, letters and digits.
  This folder: the **digits**. The swapped letters and the book's index are in `targets/ankara3655/` (another key, another page).
- Written 12 Jumada I 1216 (20 Sept 1801), the day the news of the taking of Alexandria came, by the colophon as the thesis below reports it (not seen here).
- Read on 28 Dec 2026 from screenshots of the portal's viewer, then from the facsimile of images 4-58 at the end of Elif Nur Anbar's thesis (below). All transcriptions are a model's, by eye. **No reader of Ottoman Turkish has checked them.**
- Images: the portal shows them only in its own viewer and the facsimile belongs to the thesis, so none is kept here or shown on the page; the page has a drawing.

## Files
- `digits.tsv` (45 headings, 58 words, 277 numbers): each number with its dots written out as zeros, reading, meaning, the riddle's opening words (quick readings, not an edition), fit, confidence. Place = image, side (R/L), order of that system on the page. Right page of image N = f. (N-6)b, left page = f. (N-5)a, the number the index uses from f. 11 on; for images 8-10 the index is one lower.
- `key.tsv`; `control.py` -> `control.txt` (uses the decoder and the index of `../ankara3655`). `transcription.txt`, `decryption.txt`, `reading.txt`, `translation.txt`.

## Key
Each number is the abjad value of a letter. No dot = units, one = tens, two = hundreds, three = thousand. Zeros sometimes replace the two dots (18L, 37L1, 46R1; at 37L1 the first sign has one dot, 80). Mostly right to left; 20R3, 21R2, 25L3, 37R4 and 43R1 run left to right.
Kh is written 8 (ḥ) in some words (censer, toothpick), 600 in henna. Ch, p and g have no number and are written as j, b and k.
**The key is old and in print** (correction, 28 Dec 2026: an earlier version of these notes said the rule was worked out here and that no description was found). It is the second kind of "Indian pen" in Hammer, *Ancient Alphabets* (London 1806), p. 7, for units, tens and hundreds (the *Shawq al-mustaham* ascribed to Ibn Wahshiyya), and again in Mrayati, Meer Alam and at-Tayyan, *'Ilm al-ta'miya*, vol. 2, pp. 174-175;
BnF Arabe 2595 states it in words, with three dots for ghayn. All seen for `targets/qusuny1700/` (`paris/print_check.md`), where the same key reads BnF Arabe 2728 and 2718. In this session the rule was first inferred from the headings, before that was known.

## Result
45 of 45 headings, 58 of 58 words, every number accounted for. 44 fit their riddle or are confirmed by the index; one (23R1, kestane, chestnut) is clear and confirmed by the index, but its riddle (many teeth, breaks stone, groans) does not fit a chestnut.
After the facsimile was seen: 58R1 added; 20R4 (pilav, yoğurt) and 37L1 (fak, snare) read whole; 10R5, 23R1 and 32L4 confirmed by the index; hacıyatmaz moved from 39R1 to 38R1, where it stands.

## Checks (`control.txt`)
- **Digits against the index at the same riddle** (the index is in another system, so this is an independent test): 31 of 43 exact (one of them, 56R3, without its last word, which the index leaves out). With the letter values shuffled, at best 2 of 43 in 5,000 trials; with the dots ignored, 0 of 43. The other twelve are the same answer spelled differently, miswritten, or, for 9L1 and 48R1, with only the first of two words.
- **Two index entries are themselves in digits**, where the page has trees: 3 80 400 = جفت (35R) and 400 10 1000 = تیغ (36L), both exact.
- **One answer from another manuscript**, given in a footnote of the thesis: çadır, tent, for the riddle at 9R1. It is the word read here.
- Limits: the rule was inferred from these same headings, doubtful signs were then read with it in mind, and the index was copied by the same reader.

## Prior art
- The key: above.
- **Elif Nur Anbar, "Milli Kütüphane 06 Hk 3655 numaralı mecmuanın (6-55) çeviri yazımı ve incelenmesi"**, MA thesis, Gazi Üniversitesi 2016, adviser Ahmet Mermer, YÖK thesis no. 440992, open access at https://tez.yok.gov.tr (read 28 Dec 2026, after the first readings).
  It transcribes the riddles (the published text runs to no. 213 of 288, f. 41b by its count) and gives a facsimile. It says the coded words above the poems could not be solved and prints them as pictures; it calls some headings number-abjad and some shape-abjad;
  and it says most words of the index cannot be read and the rest do not match the poems. It does not mention kemsalâ, and prints at least one kemsalâ heading as if in clear (8L1 مكون, really كمان). It read none of these headings except 9R1, tent, taken from another manuscript.
- **So no earlier reading of these headings was found.** That is as far as the search goes: Tökel 2002, Bingöl, Çelebioğlu 1998 and Şenödeyici 2008-2012 were not seen; web searches for the headings gave nothing.

## Transcription doubts
- first digits (23R1) - read: 20 60 400; checked: image, decode, index; settled
- first digit (37L1) - read: 80; checked: image, decode, index, riddle; the dot under the 8 is clear in the facsimile
- three dots (20R4) - read: 1000; checked: image, decode, index; settled
