# arrangoiz1864: two letters between Maximilian's envoys, 1864, in two ciphers (Brussels, Rome and Paris)

Status: both documents read in part. Arrangoiz to Aguilar, 26 July 1864: 14 of 17 cipher words (82.4%). Aguilar to Hidalgo, after 18 August 1864: 3 of 6 (50%). Every hole is blocked from outside. **Of the note, Roberto Narváez printed a reading in 2019;** see "Who read it before".
Key state: letter, a book cipher, key recovered here for 36 of 41 signs, the book unknown. Note, a syllable code, key rebuilt from the values written over another letter, as Narváez had done in 2019; three codes for names or titles have none.

The sense of the ciphered passage is whole. What is missing is one short word before *Emperor*, a name cut down to its initial, and in the note who and what is meant.

## How the cipher of the letter works
It is a book cipher, and Arrangoiz explains it himself, in clear, on 19 May 1864 [5]:

> "Dos libros iguales. quiere V. poner razon; busca V. la r; esta, por ejemplo en la cuarta línea de la pag.a 10; pone V. 10/4 y así de las demás letras"
>
> "Two like books. You want to write *razon*; you look for the r; it is, say, in the fourth line of page 10; you put 10/4, and so on for the other letters."

So each sign is a page over a line and stands for one letter. A letter can have many signs. The words are parted by spaces.

One worked word, image 6, third line of the passage:

| sign | 5/8 | 7/4 | 1/2 | 1/5 | 3/9 | 1/3 | 7/6 |
|---|---|---|---|---|---|---|---|
| letter | t | r | a | t | a | d | o |
| also in | *tantas* | *cruces, desprecio, emperador* | *ha, emperador* | - | *dado* | *dado, emperador, de* | *nos, dado, subditos, solo* |

*nos han tratado*, "have treated us". Six of its seven signs are checked by other words; 1/5 stands here only.

**How it was read without the book.** The clear words give the way in: "todos los gobier-nos ._s" is *nos*, and "á sus" with eight signs ending in the same two is *subditos*. Those letters open the rest.

What we do not know is where in the line the letter stands. One page and line always gives one letter here, so it is a fixed place, perhaps the first letter. He does not say.

## How the code of the note works
Hidalgo sent Aguilar this code with his letter of 18 August 1864. Over the numbers in that letter someone has written their values (`key_source_1864-08-18.txt`). They show a plain order:

| numbers | values |
|---|---|
| from 34 | single letters: 34 a ... 42 i ... 47 n, 48 o ... 51 r, 52 s |
| from 92, ten for each consonant | before a, e, i, o, u, then after them: 102 ca, 103 ce, 104 ci ... 107 ac |
| above 211 | whole names and titles: 367 is the nuncio, Meglia |

So 42 165 103 47 203 is i-no-ce-n-te, *inocente*. Of the 12 groups read, 4 have a value written over them in Hidalgo's letter and 8 follow from the order.

The order is tight. The glosses leave four blocks open for the consonants from f to m. Of the 35 ways to fill them, 4 give words for both *ob.eto* and *a.ar.e*, and all four give *obgeto* or *objeto*, and *alarme* (`controls/note_order.py`). Whether 133 is *ge* or *je* is not settled.

Narváez built a table from the same glosses before us and read *inocente* and *alarme* with it. He differs on the first word: he takes 100 as *bo* and thinks 133 may be a slip for 103, *ce*, and so prints *boceto*, "sketch". In the order above, 92 to 96 are *ba* to *bu* and 97 to 101 are *ab* to *ub*, so 100 is *ob*. 133 stands clearly on the page, and his table has no value for 132 to 141. The word is then *obgeto*, with nothing altered.

## What was happening
On 10 April 1864, at Miramar near Trieste, the Archduke Maximilian accepted the crown of Mexico [1]. He and Charlotte entered Mexico City on 12 June [2]. The three men of these papers were his envoys:
- **Ignacio Aguilar y Marocho** was named envoy to the Holy See on 10 April [3].
- **Francisco de Paula de Arrangoiz** had been asked in March to take Brussels and London [4]. He signs as Aguilar's kinsman and compadre.
- **José Manuel Hidalgo** had been kept in Paris as Maximilian's channel to the French court [4]; he was later listed as minister there [4].

They wrote in cipher because Arrangoiz believed the Belgians read the mail: "aquí abren toda la correspondencia de las legaciones", "here they open all the correspondence of the legations" [5].

**Why the crosses rankled.** On the day he accepted the crown, Maximilian restored the Order of Guadalupe [6]. He gave at least eight of its grand crosses to Belgian ministers and high officials, and lower grades to many more; Arrangoiz received the diplomas at Miramar and handed them out in Brussels himself [7]. Nothing came back. On 13 June he wrote to Aguilar, in clear [8]:

> "En cuanto á cruces no hay nada absolutamente que esperar de aquí. De Austria tampoco pues solo á Gutierrez lo han hecho formal. Y de ahí? Hay esperanzas?"
>
> "As for crosses, there is absolutely nothing to hope for from here. Nor from Austria, for only to Gutierrez have they made it formal. And from where you are? Is there hope?"

Six weeks later he says it again, and puts the angry part in cipher.

In print he told the story himself, in 1869 and again in 1871-72: crosses were lavished on no country as on Belgium, "á pesar de que el rey Leopoldo no daba ni la sencilla de caballero á ningún mejicano", "although King Leopold would not give even a plain knight's cross to any Mexican", and the king had not even answered Maximilian's repeated requests [7]. There Leopold gave none. The "only one" of the letter is what all the governments together had given, which fits Gutierrez and Austria.

[1] Arrangoiz, *Méjico desde 1808 hasta 1867*, vol. III (Madrid 1871-72), p. 199. [2] The same, appendix, p. 46. [3] CEHM-Carso, IX-1.1-8.39.1, by the archive's summary (record 21362); not read by us. [4] Arrangoiz, *Apuntes para la historia del segundo imperio mejicano* (Madrid 1869), p. 175 (Hidalgo) and pp. 177-178; *Méjico*, vol. IV, p. 21, list of legations, autumn 1865. [5] CEHM-Carso, IX-1.1-8.75.1, image 4, read on the image. [6] *Méjico*, vol. III, appendix, p. 38. [7] *Apuntes*, p. 196; *Méjico*, vol. III, pp. 222-223. [8] CEHM-Carso, IX-1.1-8.98.1, images 2 and 5 (filed out of order), read on the image.
Texts: https://archive.org/details/apuntesparalahis00arra, https://archive.org/details/mejicodesde1808h34arra.

## What the letters say
**Arrangoiz, 26 July 1864.** A long, lively private letter.
- He is delighted at the welcome given to the Emperor and Empress. He had told Maximilian at Miramar that the Indians would be his strength for now, but that a hundred thousand Europeans a year must come.
- He had warned Mr Fould against the French finance commissioner Budin, whose blunders made trouble for "our Emperor".
- He congratulates Aguilar on his wife's appointment as lady of the palace, and jokes about etiquette.
- He hopes the American war will end in the independence of the South and the loss of California and Oregon. He fears Mr Gwin's plans for Sonora.
- The American minister in Brussels has not paid him the customary visit.
- **In cipher:** expect no crosses; all the governments have treated the Emperor's ministers with contempt, beginning with the Belgian. The Emperor has given so many, and his subjects have had only one.

**Aguilar to Hidalgo.** A few lines, probably for the telegraph: tell someone that a printed booklet has an innocent purpose, and that he is not to be alarmed. Who, and what the booklet is, stands in the three open codes. *Le* in "de que le hablo" may be that person, as translated, or Hidalgo.

## Documents
Centro de Estudios de Historia de México (CEHM-Carso, Fundación Carlos Slim), Mexico City, Fondo IX-1, papers of Ignacio Aguilar y Marocho.

| document | shelfmark | record |
|---|---|---|
| Arrangoiz to Aguilar, 26 July 1864; cipher on image 6 | IX-1.2-8.142.1, 8 images | https://www.cehm.org.mx/Buscador/FichaBasica/21464?Tipo=A |
| Aguilar to Hidalgo, undated | IX-1.1-8.26.1-2, 3 images | https://www.cehm.org.mx/Buscador/FichaBasica/21348?Tipo=A |
| Hidalgo to Aguilar, 18 August 1864 (source of the note's key) | IX-1.2-8.164.1, 4 images | https://www.cehm.org.mx/Buscador/FichaBasica/21486?Tipo=A |
| Arrangoiz to Aguilar, 19 May 1864 (explains the cipher) | IX-1.1-8.75.1 | https://www.cehm.org.mx/Buscador/FichaBasica/21398?Tipo=A |
| Arrangoiz to Aguilar, 13 June 1864 (crosses, in clear) | IX-1.1-8.98.1 | https://www.cehm.org.mx/Buscador/FichaBasica/21421?Tipo=A |

No image is included. We have not established the archive's terms for its images, so the pages are linked.

**Corrections to the catalogues.** The archive's gives the note's place as Paris. "Hidalgo Paris 7 Rue Panthievre" is the address; the note was written elsewhere, probably in Rome. It is later than 18 August 1864, when Hidalgo announced this code and added that he would not trust it to the post. It may be a good deal later: by the letters of 27 August and September that Narváez cites (p. 168), the key was still being promised and had not arrived. Entry 11453 of this repository's catalogue already has Rome; to it can be added the date (after 18 August 1864), the source of the key and the printed reading of 2019. Its remark that the repeated numbers "do not settle a word" no longer holds.

## Who read it before
- **Roberto Narváez, 2019, the note.** Roberto R. Narváez, *Criptografía diplomática, política y militar en México (1813-1926)* (Mexico City: SRE, 2019), pp. 158-163, prints Hidalgo's letter with its values, the note with a picture (fig. 3), and a table of letters and syllables rebuilt from them. He reads *boceto inocente* and *alarme* and leaves 360, 355 and 289 open. Our key was made from the same values without his book, which we compared afterwards. It agrees with him on two of the three words and corrects the first (see above).
- **The same book, p. 168, the cipher of the letter.** He prints Arrangoiz's explanation of 19 May 1864 and a sentence of 13 June. He does not mention the letter of 26 July or any message in this cipher: we looked at the photographs of his index, which sends *Arrangoiz* to p. 168 only, and of every page it gives for Arrangoiz and Aguilar.
- **Aguilar and Hidalgo**, no doubt, in 1864. No decipherment stands on either document. The archive's summary of the letter passes over the ciphered lines; the note is catalogued only as "nota en clave".
- **The values over Hidalgo's letter** of 18 August are of the time. That letter is used here as a source and not counted.
- **In this repository:** the note is catalogue entry 11453, taken from lead 1456, which was closed for Hidalgo's letter. No target covers it. The letter of 26 July is in neither the catalogue nor the leads.
- Of the letter of 26 July we found no reading in print or online. **Not seen:** three theses of the National University of Mexico, at least two of them on Aguilar (nos. 0643237, 0677228, 0681218), which may quote these papers: the university's server did not answer on 21 December 2026, by script or in a browser. G. García's *Correspondencia secreta de los principales intervencionistas mexicanos* covers 1860-62 by its title and was not opened.

## Checks
1. **The signs were read three times**, by three AI readers, two of them with no sight of an earlier text: no difference in 77 signs. The 15 groups of the note and the 14 of Hidalgo's letter were read twice, with no difference.
2. **Solved twice.** A second AI reader worked the letter out by hand from its own transcription before opening the first reading, and got the same words, with *la* left open.
3. **The repeats.** 77 signs, 41 different. 15 values stand in two or more words and cover 51 signs, with no conflict. **The other 22 values, the l of *la* among them, rest on one word each.**
4. **A search by program** (`controls/solve.py`), with no claimed value given to it, over 28,019 word forms from 3.7 million words of the period:

| test | result |
|---|---|
| scored with the neighbouring words | the reading is first of 65,547 fillings kept |
| scored without them | 35th of 31,446; the first differs only in *las, la* for *han, ha* |
| signs shuffled, 30 times | 29 give no filling at all, the other scores far worse (-160.6 against -103.4) |
| 24 other passages of Arrangoiz enciphered the same way | 317 of 360 words right (88%), 5 of 24 passages wholly right |

   The search keeps the best 100,000 at each step (20,000 in the last two tests), so it is not exhaustive. Alone it errs in about one word in eight. It supports the reading; the repeats and the sense carry it.
5. **Each word on the key from the other fourteen.** Five words are spelled out whole by the others. The rest have 1 to 16 listed fits and take 0.99 or more of the weight, except *belga* (0.91; *bella, felia, pelea* give no sense after "empezando por el") and *la* (0.73).
6. **Outside support.** The clear letter of 13 June and the printed accounts of 1869 and 1871-72 make the same complaint.
7. **Statistical validation** (`docs/_validate.py`): too short to test.
8. `replay.py` checks transcriptions, tables, key and readings against each other and recounts; `docs/_replay.py` finds no unmarked difference.

No person has checked the images, the readings or the translations.

## What to know before relying on it
- **Why *la* is a hole.** Its l, 7/12, stands nowhere else, and *ha* or *ya* would fit the signs. The repository counts only sure words. With *la* counted, the letter would have 2 holes in 17 words and pass the rule for short texts as "read". We did not take that.
- **Proposals for the open words, not counted:**
  - `5/7 5/11 5/14` before *emperador*: *nro*, short for *nuestro*. "Nuestro Emperador" stands in clear on image 3. *Tal* is possible; *del* is unlikely after a clear *de*, and *ese* because s is 7/3 all seven other times.
  - `2/4 - -`: an initial. G would be Gutierrez, whom the letter of 13 June names in this connection. It would be a second sign for g, which the cipher allows.
- **The pages used** are 1-9, 11, 15 and 16, and page 7 gives 27 of the 77 signs: he worked from a few open pages. We compared the letters of page 7 with 976 scanned texts at hand; the best match was no better than chance.
- **The rubbed-out word.** In the note, before 34 142 51 153, a word in clear was written and rubbed out. What is left, a low round letter and then a tall loop, would suit *al...*, so perhaps *alarme* was begun in clear and then put in code. One reader saw this; it is not evidence we rely on.
- ***Inocente*** follows *obgeto* with no space or stop; the division is ours.
- "Resuella" (image 7) is the word on the page: General Chapelié "has not breathed a word yet".
- The clear text has one reader and is not a critical text.

## Transcription doubts
- 7/3 (image 6, last sign of *cruces*) - read: 7/3; checked: image, decode, transcription; the 3 is written over another figure.
- 1/2 (image 6, sixth sign of *emperador*) - read: 1/2; checked: image, decode, transcription; written over 7/4, the sign before it.
- 2/4 (image 6, last sign) - read: 2/4; checked: image, transcription; the 2 is strengthened or written over another figure. A hole in any case.

"Transcription" means another reader's. No other sign or group is in doubt.

## Remaining gaps
- `5/7 5/11 5/14`, `2/4` and the l of *la* (three words of the letter) - blocker: no-key-material; none of the five signs is repeated in a word that reads. The book would settle all three. Arrangoiz asked Aguilar to choose it and had sent to Paris for it by 13 June; neither letter names it. Aguilar's own letters to Arrangoiz, which would, are not among the catalogue records we swept.
- 360, 355 and 289 (three words of the note) - blocker: no-key-material; each stands once and no gloss is known. Narváez left them open too. The key sheet that Hidalgo made in August 1864 would settle them. It is not among the records we swept, and no other letter in this code was found there.

## Escalation
- [x] siblings: every letter of Arrangoiz, Hidalgo and Facio in the catalogue records we swept (21323-22018) was looked through on its images, in reduced size, and every page with cipher enlarged. No second letter uses this book. A number code in Arrangoiz's letters of 1865 is a different system and is not part of this target. Catalogue entry 518, Arrangoiz to Alphons de Pont, Paris, 5 September 1863, partly in cipher (Vienna, Haus-, Hof- und Staatsarchiv), is not online and was not seen.
- [x] siblings, other copies: none found; a private letter and a draft.
- [x] clear-pages: both documents were read whole, and the letters of 19 May, 13 June and 18 August for the key.
- [x] known-keys: the archive's jargon key DCXIX.1.67 is another system.
- [x] print: Arrangoiz 1869 and 1871-72, searched for this complaint and for the cipher. Narváez 2019, chapter IV, read for these papers. The three theses above were not seen.
- [x] key-rebuild: the note's key comes from the glosses and their order; the letter's from its repeats.
- [x] retry: all signs of the open words looked at again on the enlarged image.

## Credit
- The papers: Centro de Estudios de Historia de México (CEHM-Carso), Fundación Carlos Slim.
- The values written over Hidalgo's letter of 18 August 1864 are the source of the note's key.
- Roberto Narváez (2019): first reading of the note and first table of its code; he also prints Arrangoiz's explanation of the book cipher.
- Andrew Beling (ajbeling), with AI agents: the letter of 26 July, with its key; for the note, the corrected first word; transcriptions, translations, checks.

Tools: Claude Opus 5.6 (transcription, solution, translation), with other agents of the same model for the blind transcription and the independent check.
