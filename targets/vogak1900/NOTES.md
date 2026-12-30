# Thirteen telegrams of Giers to Colonel Vogak, Peking to Tientsin, 28 May to 10 June 1900 (catalogue 12611 to 12623)

Status: attempted, open. A three-letter code: 411 groups, 247 different; no value of the code is known. Transcribed by Tarruck Wheeler with Claude (issue #4460, CC BY 4.0); not read.

[Transcription](transcription.txt) · [count script](count.py)

## The documents

Politisches Archiv des Auswärtigen Amts, RZ 201/18497, images 618 to 709: thirteen telegrams of the Russian minister in Peking, N. K. Giers, to Colonel K. I. Vogak (Wogack) in Tientsin, intercepted during the Boxer rising. 12616 runs over images 643 to 645, 12611 over 618 and 619, 12615 over 631 and 632. Each telegram matches the number of words the clerk charged for (contributor's count). George Lasry's WWI Cipher Repository lists them as undeciphered and has its own transcription, for example [12616](https://www.ww1ciphers.com/message/paaa-rz201-18497-img643).

## The system

Not the letter cipher of `targets/giers1900`: the 1,233 letters hold no c, q or w (in the five giers1900 telegrams q and w are 56 of 1,375 letters, so about 50 would be expected). Each group is taken as one code value. `python count.py` gives 411 groups, 247 different, 1,233 letters; the most frequent groups are rin (15), yng (14) and jpv (12).

Letter frequencies by place in the group (30 Dec 2026): the first letter has an index of coincidence of 0.121 (r begins 120 of the 411 groups, j 48, y 38), the second 0.050 and the third 0.048. A letter cipher on Russian cannot reach 0.121 in one column (plain Russian is about 0.055), so a letter or period-3 cipher is ruled out: the groups are code values, and the first letter looks like a section of the code book.

Words sent in clear: soobschu (12614), beretsia and telegrafiruite chto sdelaete (12616), vozstanolenii (12619), ostavim (12622).

## The images

Politisches Archiv, Invenio viewer: [RZ 201/18497](https://politisches-archiv.diplo.de/invenio/invenio-viewer/lixe/view/f5a285cc-4cda-4f7a-9d2a-85386b7f073c#item=0&page=694) (page = image - 1). Single images load by curl from `https://politisches-archiv.diplo.de/invenio/invenio-viewer/lixe/files/f5/a2/f5a285cc-4cda-4f7a-9d2a-85386b7f073c/RZ_201_18497_NNN.jpg`. The file is the Beiband ("Aufgefundene Original-Telegramme fremder Vertretungen in Peking aus der Zeit des Boxeraufstandes, ad A 2743 de 1901"): forms only.

Checked 30 Dec 2026: the 18 sheets of the thirteen telegrams, the wrapper (images 001 and 721), the envelope "Englische Gesandtschaft" (002) and images 696 to 720 carry no German pencil, gloss or decode. The form of 12621 (image 695, No. 794, 27 words, taken in 11.30 a.m. on 8 June) agrees with transcription.txt. George Lasry's [code page](https://www.ww1ciphers.com/code/russian-legation-1900) reports that Willisch, of the Foreign Office cipher bureau, thought the telegrams could be solved only if their exact texts were published, so the Germans did not read them; the covering file A 2743/1901 was not opened.

Lasry also shows that the code is one-part: groups that are neighbours in the alphabet stand in the same telegrams (tok/tol, uxk/uxl, zkr/zks, jpu to jpz), 27 such pairs among 247 groups against about 12 by chance. If the plaintext of any telegram turns up, its values will give positions in the book for the rest.

## Transcription doubts

- Five letters - read: (l or e)ih, o(v or r)x, (e or l)ye, (l or e)dd as in transcription.txt; checked: the review of #4460 compared five telegrams (images 618, 631, 643, 654, 693) with Lasry's transcription: the groups agree, and Lasry has lih, ovx, lye and ldd.

## Remaining gaps

- The code values - blocker: no-key-material; no code book, and no clear copy by Giers or Vogak, is known.

## Escalation

- [x] siblings: telegram 415 of 2 June (image 650, read in targets/giers1900) tells the admiral that Giers is telegraphing Vogak to send Cossacks for the Europeans who fled Paotingfu; 12616 (No. 412, taken in about 3:25 pm) is very likely that order (contributor's crib, not tested against the groups). The Belgian minister's telegram of 3 June (targets/joostens1900) names Ossent, Madame Astier and two Italians as missing.
- [x] clear-pages: the clear words above; no gloss on the sheets (all 18 sheets seen 30 Dec 2026, see The images).
- [x] known-keys: the giers1900 key fails (no c, q, w).
- [x] print (30 Dec 2026, in part): *Krasny Arkhiv* 1926, no. 1 (14), "Bokserskoe vosstanie" (A. L. Popov; full text on [DrevLit](https://drevlit.ru/docs/kitay/XIX/1880-1900/Boxer_vosst/text.php)) prints Giers's secret telegrams to St Petersburg of 7 and 9 June 1900 and none to Vogak. Web searches found no edition of the Giers-Vogak telegrams. Not searched: the Russian General Staff's *Sbornik materialov* on China 1900 and AVPRI/RGVIA inventories, which are not online.
- [x] print, Myshlayevsky (30 Dec 2026): A. Z. Myshlayevsky, *Voennyia deistviia v Kitae 1900-1901*, vol. 1 (St Petersburg 1904) and *Prilozhenie k 1-mu tomu* (1905), on archive.org ([vol. 1](https://archive.org/details/voennyiadiestvi00myshgoog), [Prilozhenie](https://archive.org/details/voennyiadiestvi01myshgoog)); Google OCR searched for Vogak and Giers. No Giers-Vogak telegram is printed in full; the book works from Vogak's reports. Three cribs, none tested against the groups:
  - vol. 1, p. 26: on 15 (28) May Giers telegraphed Alekseyev "directly and through the military agent, Colonel Vogak": «прошу немедленно доставить дессантъ сто человѣкъ въ Таку, для слѣдованія въ Пекинъ». The copy through Vogak is very likely 12611 (urgent, handed in with the telegram to Alekseyev); the words are quoted, so they are the best crib in the set.
  - Prilozhenie, p. 298: at the consuls' meeting of 27 May (9 June), 10 p.m., Vogak, "guided by the telegram of the minister, who proposed to him to send to Peking an additional landing party of the same strength as the others", sent 100 men. That telegram is 12621 (8 June) or 12622 (9 June); paraphrase only.
  - vol. 1, p. 55: on 26 May (8 June) "our minister, asking for reinforcements, reports that the Chinese government has promised to restore the railway to Tientsin" (through Vogak's reports). Paraphrase only.
  - The quote tested (30 Dec 2026, [crib_test.py](crib_test.py)): with the group order required to follow the Cyrillic order of the words, as a one-part code needs, and up to two other groups between words, the whole quote fits nowhere in the thirteen telegrams. Without that requirement it fits as often as random word lists with the same repeated въ (614 alignments against 324-430), and its parts fit as often as reversed or random lists. So either the copy to Vogak does not carry the quote word for word, or the book is not in Cyrillic word order. Negative.
  - Prilozhenie no. 2 is Nechvolodov's report to Vogak of 22 May (4 June) on the Cossacks sent for the Paotingfu fugitives, the sequel of 12616.
- [ ] key-rebuild: the contributor's guesses (jpv a stop or "and"; groups in r mostly endings or small words; uxk the Cossacks or the missing people) are not confirmed.

## Credit

Tarruck Wheeler with Claude: transcription, the correspondents and the crib (issue #4460, CC BY 4.0 for the transcription; the scans are not covered). Daniel Bourdeau: catalogue 12611 to 12623.
