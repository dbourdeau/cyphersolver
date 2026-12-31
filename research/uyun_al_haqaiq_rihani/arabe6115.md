# BnF Arabe 6115: another witness of the script, with the letters written under the signs

Supplement to Feng-Yi Wang's notes (`README.md`, `key.tsv`), added 31 Dec 2026. Neither the key nor the notes' figures were changed.
Read by an AI model (Claude) from the BnF images; **no reader of Arabic has checked it.**

Paris, BnF, Arabe 6115 (fragments), ff. 117-119, views 136-139: https://gallica.bnf.fr/ark:/12148/btv1b100313326 . Images: Bibliothèque nationale de France.
Found in the page-by-page sweep of the BnF Arabic manuscripts, Dec 2026.

On views 136-137 a reader wrote the plain letter faintly under almost every sign. On view 139 a reader wrote answers in the margin, in dotted digits.

## What it says

| Place | Reading | Meaning |
|---|---|---|
| v.136 (`arabe6115_v136.jpg`) | وزن دانق فانه يموت لوقته وساعته | "the weight of a daniq, and he dies at that very moment" |
| v.137 right (`arabe6115_v137_right.jpg`) | سك وقيراط عنبر خام | "sukk perfume and a qirat of raw ambergris" |
| v.137 left, line 1 (`arabe6115_v137_left.jpg`) | [لحم] فرس وعرقه | "[flesh of] a horse, and its sweat" |
| v.137 left, line 2 | ضفدع كبير اخضر | "a big green frog" |
| v.137 left, line 3 | ليلسعه الافاعي ... | "so that the vipers bite it ..."; the last four signs are not settled |

The frog and vipers fit the words the notes quote from Toronto `t_032` L2 (ضفدع, كبير, الافاعي, تلسعه).

## The parallel asked for in "Next Steps": Arabe 2685 f. 17

v.136 has the same recipe as Arabe 2685 view 17 (وان اطعمت منها لاي من اردت ... وراس هذه الدابة اذا حمل). In 2685 the words فانه يموت لوقته وساعته stand in clear and
are followed by signs; here the same words stand in signs with their letters. So the signs of 2685 view 17 most likely repeat the clear words before them. They are too deformed to
check one by one.

## Comparison with `key.tsv`

`arabe6115_tokens.tsv` lists 70 signs of views 136-137; `python arabe6115_check.py` compares them.

- 46 signs were matched to a sign with a value in the key. All 46 agree: 33 confirmed, 4 probable, 9 disputed (counted as agreeing with either value). Shuffled letters: 4.8 on average, 13 at best.
- **This is a new passage, but not a blind test.** The same reader named the signs and read the letters, and set aside the signs with no safe match. A second person should name the signs from the
  images with the letters covered.

## Out of sample: the margin of f. 119 (view 139)

The margin gives the content in ordinary digits: no dot = units, one dot = tens, two dots = hundreds (`arabe6115_v139_margins.jpg`, read right to left; the second strip is turned upright).

- Second strip: 6 1 30 2 50 30 80 10 1 30 9 70 1 40 = والبن[ج] في الطعام, "and henbane in the food". The sixth number has a dot, 30 (ل), where the word needs 3 (ج): taken as a slip.
- The signs at the end of lines 4-5 of `arabe6115_v139_lines.jpg`: `B + J 8 -o TRI | -o o : I J (stroke with loop) 8 I o`. With the key: و ا ل ع ف ه/ص | ف م ي ا ل ? ع ا م.
  Ten of the margin's fourteen letters stand there by the key, in the same order (وال ... في ال?عام); the gap gives a new value, the stroke with a loop = ط. One o is left over. CAP_I = ا and COLON = ي are both supported.
- The noun differs: the margin says البنج (henbane), the signs by the key say العفص (gall nuts). Not explained.
- First strip: 3 30 4 800 2 70 = جلد ضبع, "a hyena's skin", with Turkish *sırtlan*, hyena, beside it. The signs of line 1 end ل ض ب ع, "the hyena"; before that stand س ا and `<`.
  Perhaps [ل]سان الضبع, "the hyena's tongue", but that needs `<` = ن, while the key and view 137 have د.

## Values it suggests (not entered in `key.tsv`)

| Sign | Letter | Seen | Bears on |
|---|---|---|---|
| B with two round bowls | و | 2 + 1 on v.139 | CAP_B: two shapes may have been taken as one |
| B with a pointed left side | ق | 2 | CAP_B = ق. But the first sign of v.136 also looks pointed and is glossed و |
| Triangle | ه | 4 | TRI_L: ه each time on views 136-137 |
| capital I with a hook, a dot or a loop at its right | د, ف, ل | 1 each | compare CAP_I and `CAP_I_2DOT` |
| shape like open ح | ر | 6 | another sign for ر beside TWO |
| shape like ح ending in a loop | ن | 2 | ن was missing from the table |
| T with a serif | ز | 1 | TEE; ز was missing |
| upright stem with a loop at its right (b) | ن | 1 | not to be confused with SIX_B = و |
| small curl | و | 2 | another sign for و |
| bracket ⊐ with a long bar | ب | 1 (v.139, from the margin) | differs from BRK_R = ك |

A four-sided barred sign on v.136 is glossed ق, but the word فانه needs ه.

## Still unread

About 9 signs on view 138, the last four of view 137, and about 13 in lines 2-3 of `arabe6115_v139_lines.jpg`. None of this reads the signs of Arabe 2685 view 82 (catalogue 13166).
Prior art: nothing on this text in DECODE, on Cryptiana, or in three web searches (31 Dec 2026).
