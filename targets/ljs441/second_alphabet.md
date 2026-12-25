# The second alphabet: how the first line was read

Signs: `second_alphabet.txt`; key: `second_key.tsv`; output of the key: `second_decryption.tsv`; sentences: `second_reading.md`, `second_translation_en.md`.

## F. 20r line 14: read (23 Dec 2026)

`4 I 2' X 8 2' T X 2 8 2' X 3 4 ص T 2'` = ع ش ر ه د ر ا ه م د ر ه م ع ق ا ر = **عشره دراهم درهم عقار**, "ten dirhams, one dirham of drug".

- The way in was the sentence: "its key is added to it, and it is, for every ...". A quantity should follow. "Ten" (ʿashara) then "dirhams" (darāhim) and "a dirham" (dirham) fit only if the X is a letter, h.
  Until then the X had been taken as a word divider here, which left fourteen signs and no reading.
- Eight repeats are required and all are there: r four times, h three times, ʿ, d and alif twice each.
- One blemish: m is "2" in *darāhim* and "3" in *dirham*. BnF Arabe 2616 writes "2" both times. The two signs differ by one tooth.
- Paris has the same line in Arabe 2615 (views 32 left and 33 right; twice the X has a cup on top) and in Arabe 2616 (view 65 right; r changes shape there).
- A parallel, not the same dose: the urine recipe on f. 21r says in clear "a tenth of its weight of the key" (`reading.md`). The coded line is in the hair recipe.
- *Sh* and *q* occur once each, so only the sense supports them; the last word depends on the *q*, so *ʿaqqār* rests partly on the sense.
- Control (`second_alphabet_test.py`): in the Arabic texts of `lang/corpora` no other stretch of 17 letters has these repeats, whether 2 and 3 are the same letter or not. The figures are in NOTES. The texts are mostly verse, and "ten dirhams" is not in them, so another phrase could still fit.
  **It is no support for the reading** (Brice Dudout, 24 Dec 2026; run with `--decoys 200`, 24 Dec): none of 200 patterns made by putting the same signs in random order fits any stretch either, and of 100 real 17-letter phrases
  with nine different letters only one has a second phrase with its pattern. Any pattern with this many repeats would give nought in texts of this size.
- A separate AI agent copied the signs of both lines, here and in Arabe 2615, from cropped images without the key, the reading or any other file. It gives the same 17 and 7 signs with the same repeats. Its one difference: the fifth sign of f. 21r has a small loop here and none in Paris.
- The early reader's letters above the line (k l s / q sh r / b w l / ʿ ṣ a f r) are a wrong guess. They would make the 2 with a loop four different letters, and they skip the X.

## F. 21r line 20: probably "camphor", not counted as read

`T 2 3~ T 3+ hook 2'` = alif, ?, ?, alif, ?, ?, r with the alif and r of f. 20r. The sentence is "every key also needs the addition of a tenth of [seven signs]".

- Of the al- words of this length in the same texts, 19 fit once the letters known from f. 20r are barred from the open places. *Al-kāfūr*, camphor, is much the commonest (174 times) and the only one we recognise as a substance.
- It was proposed on 22 Dec from the repeats, the sense and the last letter, which was then known only from the early reader's guess. Alif in first and fourth place and final r now rest on f. 20r.
- Against it: the "2" would have to be l here, while the first line has "2" for m. If l is "2" and m is "3", the "2" in *darāhim* is an early slip shared by the three copies seen. The letters k, f and w occur nowhere else, so nothing checks them.
