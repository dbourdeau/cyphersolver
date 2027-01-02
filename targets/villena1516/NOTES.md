# Don García to the Marquis of Villena or don Alonso Téllez, Brussels, 31 March - 22 April 1516 (AHNOB, FRIAS,C.128,D.17)

Status: read. 4336 of 4677 cipher words (92.7%).
Key state: rebuilt from the letter; no key, sibling letter or clear text was at hand. Of the 520 covers 363 are sure, 113 probable and 43 open; one is a null.

Catalogue 845, "Carta cifrada de García" ([PARES 3954500](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3954500), five images). Brice Dudout found it and described the code on 28 October 2026. The record gives no sure date and the catalogue has "probably 1475-1479". The letter was written in the spring of 1516.

[Signs](transcription.txt) · [graphic signs](SIGNS.md) · [each graphic sign on the images](signs.tsv) · [key](KEY.md) · [key for programs](key.json) · [script](decode.py) · [output](decryption.txt) · [Spanish](reading.txt) · [words in another form than the key](forms.tsv) · [English](reading_en.md) · [work log](WORKLOG.md) · [solver and tests](scripts/README.md)

## What it says

A Castilian at the court in Brussels reports to his patrons at home. King Ferdinand is dead, young Charles has just taken the title of king beside his mother, and Cardinal Cisneros governs Castile.

- **King Ferdinand's men are doing well.** Everyone thought that his ambassador would fall after the funeral. He has his authority "oy como de primero, y está muy querido". Of the old servants of King Philip and of Charles "ay poca memoria", and "a lo cierto acá huyen de castellanos".
- **A challenge.** Don Pero Vélez de Guevara tells the king that the ambassador has spoken against the loyalty of Castile, and asks to face him. The ambassador stands in the room and "disimuló que no lo oía, y calló". Vélez repeats the challenge in writing. The ambassador answers that he had said the words by way of narration ("narrativamente") and "que no quería defenderlas". So the king forbids the challenge "so pena de la vida".
- **Chièvres.** He lets nobody who could harm him come close to the king: some get offices, others get embassies "mucho bien lexos". His words are few and "mucho graciosas", and once weighed "son tan generales que no valen un dinero". His wife "es mucho cuerda y la que le govierna".
- **The king.** "Delante Xevres está mesurado, y en su ausencia luego habla."
- **The ambassador in Castile**, Adrian of Utrecht, is held here for a "persona de poco saber". The king asks the Pope for a cardinal's hat for him. Some say, "aunque yo no lo creo", that he settles with everyone there for money and that it is shared out in Brussels.
- **Sicily.** When the king's courier reached Palermo, the people rose and shouted "la Reina la Reina". The count of Golisano went against the viceroy's house, trained two cannons on it and took it. The viceroy and the courier got out in hiding.
- **Naples.** Chièvres and the chancellor are about to go to Cambrai to meet the French, so that it may be seen "si tiene justicia el rey al reyno de Nápoles".
- **Advice.** Win the cardinal, or join the favourites of King Ferdinand, or join the grandees and the Emperor. Write to the king, to Chièvres and to the Emperor. Do not send secrets with the ambassador's courier, "porque acá también toman las cartas". And "que no se pueda saber que yo lo escribo".

## The letter

- One page (image 1), three double spreads (images 2-4) and the outside of the last sheet (image 5): 403 lines. It was written over three weeks: "oy postrero de março" (1.1), "en dos días de abril" (3L.17), "hecha a veinte y dos de abril" (4R.66).
- **The day.** *Postrero* is in clear, and the last day of one month comes before the second day of the next. `delarca` *veinte* stands only here; it is sure because the outside has "xx" in clear and the next word is *dos*.
- **The month and the year** are not in clear. They rest on the events: Ferdinand is dead (23 January 1516), Charles is newly king, Cisneros governs, and the revolt of Palermo is news of the last fifteen days.
- The writer copied one passage twice, on another page: 3R.40 - 4L.33 repeats 2R.26 - 3L.29. The first copy has 888 signs and the second 863. 846 are the same in the same order, 95.3 % of the first and 98.0 % of the second; twenty-eight places differ (`scripts/copies.py list`). The reading follows the first copy. The second is a witness for the transcription. It is not printed again in the reading and not counted.
- The top corner of image 4, right, is torn. About 28 words are lost (4R.9-13 and one at 3R.11).
- Outside, in clear: "Para el señor marques de Villena / o don Alonso Te Lles su hermano"; above the seal "primera de xx[ij]", the first letter of the 22nd; along the edge, in another hand, "cartas en cifras de don G[arcí]a". The middle of that name cannot be made out on the image. It is filled in from the title of the record.

## The code

Every word is replaced by an ordinary Castilian word: `vadillo` is *que*, `gracioso` is *de*, `torcato` is *por*. Common words have two or three covers. A cover carries all the forms of its word, and small signs add an ending. Rare words are left in clear or built from pieces. Names, and some words that would give the matter away, are spelt out in graphic signs ([SIGNS.md](SIGNS.md)).

The list follows the alphabet: words in a- have covers in b-, words in c- have covers in f-, words in p- have covers in t-, and so on. Covers in c- are kept for persons and lands, covers in d- for numbers and time; a few persons and lands have covers in a- (`alinde` *cardenal*, `astorga` *Nápoles*). The table is in [KEY.md](KEY.md).

The code gives a word, not its form. The endings, tenses and accents of the reading are chosen from the sentence. 131 words are printed in another form than the entry of the key (*dixo* for `guanteꝭ` *dize*); [forms.tsv](forms.tsv) lists them all.

The transcription has 5,681 cover words, 75 runs with 427 graphic signs and 336 words in clear, both copies of the repeated passage included. Without the second copy it has 4,869 cover words and 73 runs with 416 signs. The counts of the reading are without it.

## How it was read

1. The counts showed a code of whole words: the commonest covers behave like *que*, *de*, *y*.
2. Eight versions of a first solver, with the project's general Spanish model, failed.
3. A model of word trigrams was built from printed letters of the time (Cisneros and his secretaries, Fuensalida, Cortés, the house of Alba and others). The models of `lang/` are models of letters, and a code of whole words needs one of words, so it is made by a script of this folder. With it the solver ran without any crib, and 67.5 % of the tokens already had the value of the final key. Run again on the present transcription, the best of twelve chains has 72.7 %.
4. The graphic signs were solved as a letter cipher from the sentences around them: archbishop of Zaragoza, viceroy of Naples, Pero Vélez de Guevara.
5. When 207 covers had a value, the order of the initials was noticed. From then on it was used to choose among the words for a rare cover.
6. The rare covers were ranked with three language models (7, 40 and 70 thousand million parameters) that saw the sentence and the words allowed by the initial.
7. Every sure value was tested again without the order (below), and the marks of the reading follow the result.
8. On 1 January 2027 other models reviewed the work (below). The transcription, the key and the marks were corrected.

Steps that failed are in [WORKLOG.md](WORKLOG.md).

**What the solver knew.** It had no text of this letter. But the model that did the work and the three judges are language models, and they know the history of 1516 in general. The first full draft is of 13:37 on 31 December 2026; it is not in this folder. The first source on the events was opened at 15:52. The key was still changed until 21:18 and again on 1 January 2027. Two values rest on a source, `guzputaro` *Diego* and `atalejo` *Gueldres*, and both are marked as probable. LNIDO de VA[R]GAS (4R.34) was read after a source was known.

Tools: Claude Opus 5.6 in Claude Code made the transcription from the images, the solver, the reading and the translation. The judges of single words were salamandra-7b, ALIA-40b and Llama-3.3-70B-Instruct, run on local machines. The programs are in [scripts](scripts/README.md).

## Checks

- **The order of the initials.** Of the 207 values fixed before it was noticed, 162 have the commonest initial of their class (78 %). The same values dealt out at random give 47 ± 3, and at most 59 in 20,000 trials. Another 97 values were only probable at that hour and had no part in the table: 54 of them fit it, at random 7 ± 3, at most 20 (`scripts/rule_test.py`). In the finished key 310 of 324 word covers fit, but that is no test, because the order helped to choose the rare ones.
- **Control text.** Other letters of the time were enciphered here in the same system and length (4,900 tokens, 8 % of them damaged) and given to the same solver. In two texts the best three or four chains of six gave back 72-79 % of the tokens. The other chains stayed in false tables, with a worse score (`scripts/control.py`).
- **Words in random order.** The same program was given the same cover words in a random order, six orders with two chains each. The best score is −30,950. In the order of the page twelve chains reach −26,630 (`scripts/blind_run.py 12 200 shuffle`).
- **The project's letter test** (`docs/_validate.py` on [validation.tsv](validation.tsv), model `es-modern`): verdict *underdetermined*. The reading scores −1.953 per letter. That is better than keys dealt out at random (−2.298) and worse than keys fitted to the same words in random order (−1.824). A made-up reading gets the same verdict. The values of this code are whole words, and the letters inside a word are good Spanish wherever the word stands. So a test on letters can neither confirm nor refute a code of this kind. The test before this one works with words.
- **Blind test.** At 474 places the word was hidden and two models chose from 16,664 words. They were not told the cover, the order or the value. For values with three places or more the best word is the one of the key at 92 of 200 places. It begins with a letter that the order allows at 97 (by chance 18), and then it is right at 91 (`scripts/blind_test.py`). The sentence around the gap was this reading itself, so the test shows that the key agrees with itself. It is not evidence from outside.
- **Values that stand on one place** are 75 of the 363 sure ones. Such a value counts as sure when the best word of the blind test is the one of the key (46), when it is the best word that the order allows, with p of .95 or more (12), or for another reason (17: pieces that finish a word, look-alikes of a sure cover, the date, or words in clear beside it). If all of them were holes the share would be 91.1 %; with the values on two places as well, 88.8 %.
- **Another text.** The three models filled 120 words hidden in a memorial written at Brussels in March 1516 and printed in 1875. Of the 45 words given with p of .9 or more 41 are right.
- **The count.** The project's program and `scripts/marks.py` agree: 4677 cipher words and 341 holes, 194 doubtful, 55 with no value, 27 supplied, 37 with letters supplied and 28 lost with the paper. Three of the doubtful words are in clear on the page (1.40, 2R.43, 3L.27). The other 281 words in clear are left out, and so are nine words of the page that the reading leaves out; if these nine were holes, the share would be 92.5 %. If the 131 words in another form were holes too, it would be 89.9 %. The bar for "read" was 95 % when this was written; since 1 January 2027 it is 75 %.

These figures cannot be repeated from this folder alone, because they need the downloaded texts, the large models or the sheets of the reviewers: 67.5, 72.7 and 72-79 % of the tokens, the scores −26,630 and −30,950, 41 of 45 words, and the counts under Reviews. The answers of the blind test are here as a table.

## Reviews

All of them are of 1 January 2027, by models, each in a session of its own, at the contributor's request. No person has checked the signs, the reading or the translation.

- **Blind transcription** (Claude Fable 5.2). Twenty lines drawn at random, enlarged, with the list of the covers and nothing else. Of 295 words 218 are the same (74 %); where the reviewer had no doubt, 204 of 237 (86 %). All 77 differences were looked at again on the enlarged page. One was a slip of our transcription (3R.53), two places are now marked as doubtful (2R.14, 3R.14), and one word was a word in clear (2R.43).
- **Reading and marks** (Claude Fable 5.2), from the transcription, the output, the key, the reading and the notes, without the images and the sources. Two passes, the second after the corrections; grade B in both. The narrative parts read as connected Castilian. These places still give no sense: 2L.11-16, 2L.20-22, 3L.5, 3L.11-12, 3L.35-37, 3R.1-5, 4R.1-8, 4R.33-34, 4R.49-51, 4R.56-57. Of 40 sure covers drawn at random from those with one or two places it found 34 sure, 5 probable and 1 doubtful. The six are now probable. The second pass asked for a mark on eight more words (1.13, 2R.43, 3L.5, 3L.12, 3L.29, 4R.3, 4R.50, 4R.63), and they have it. It gave "no cosa" (4L.46) about 85 %; both covers are sure, so these two words have no mark. Four of these places were looked at again later the same day (next section).
- **Notes, figures and sources** (Claude Fable 5.2). The figures, the table of sources and several sentences were corrected.
- **Translation** (gpt-6.3-astra), compared with the Spanish sentence by sentence: 54 places corrected. The same model declined to review the transcription, the key and the reading.

After the reviews some 65 places were corrected or marked. The share fell from 94.5 to 92.7 %.

## Four passages looked at again (1 January 2027, after PR #5899)

At the merge the maintainers named four passages that gave no sense yet: 2L.11-22, 3L.5-12, 3R.1-5 and 4R.1-8. Every cover of these lines was compared once more, enlarged, with clear examples of the same cover, and the phrases were looked for in printed letters and chronicles of the time. The work is by Álvaro Lozano Murciego (elloza) with Claude Opus 5.6 (AI). No person has checked it.

In these lines no value of the key and no cover of the first copy changed. What changed is the form of two words, the cut of two sentences and two marks of doubt. All four passages are advice, and they can now be followed as sentences. Some words in them are still open, and they are listed here.

- **2L.8-22: Diego Flores and the cardinal.** Flores has been taken into the king's household and is a friend of the writer. The marquis should write to him graciously, as if he knew nothing of his affairs, "que puede aprovechar mucho si quiere, porque se cree que governará a Xevres". The other Castilians resent it. While the king is here nothing will be provided, neither offices given nor vacant ones. Once they are there, all of it will fly into the cardinal's hand. So the marquis should approve of it and win his goodwill.
  - Changed: `tox` is *puede* here, not *pueda*, because the *que* before it means "for".
  - Still open: who `deudo`, `aldabon` and `carnicero` are; `hul` *está*, where the sentence asks for *escribir* (2L.11).
- **3L.5-12: the ambassador.** They should know in Brussels that the marquis is a great person in the kingdom, that his kinsmen are in talks with him and that they are to follow his advice. For this it is good to win the ambassador through the cardinal. By this courier they write very well of him to the king, and that has been bad for business there. The marquis should also let it be known that he bears no ill will to King Ferdinand's men, because they favour the king's journey.
  - Changed: `hermizes` is *escriben*, not *escribir* (3L.7). 4R.20 says the same of the cardinal: "el cardenal dize mucho bien al rey del embaxador". A full stop stands before "Se cree" (3L.10).
  - *Hablas* (3L.5) has no mark any more. The same phrase is in print: "andavan en hablas con la Princesa" (Fuensalida to the Catholic Monarchs, Brussels, 22 November 1500, [*Correspondencia*](https://archive.org/details/correspondenciad00gm), Madrid 1907, p. 164).
  - The second copy helps twice. At 4L.13 it has `4 xaffo *do*` *ha si-do*, where the first has only *si-do*. At 4L.17 a struck word and `SR` after `xaffo` had been left out of the transcription, so this copy too has *sin que vea primero al Emperador*.
  - Still open: the verb of "sus deudos en hablas con él", which both copies lack; `hiꝭ` *en*, where the sentence asks for *es* (3L.5, 3L.6), and `bal` *quiere*, where it asks for *antes* (3L.9), the same in both copies; `juan_gꝭ` [?favorecen] and `datuu` [?meses]. The sentence can also be cut before "por el cardenal".
- **3R.1-5: Chièvres.** The marquis should write to him as a friend and put it to him that, before the journey, he settles ("entablase") in one of the greatest offices of Castile. Without authority he could not do what serves the king, nor what suits himself.
  - Nothing changed here. Later events agree with the advice: Chièvres was *contador mayor*, chief of the treasury, from 1517, and the office was later sold to the duke of Béjar ([Wikipedia, "William de Croÿ"](https://en.wikipedia.org/wiki/William_de_Cro%C3%BF), opened after the reading was made; not checked in a printed work).
  - Still open: `g?` at the torn edge; `O S` [?o] [?y]; `galuan` [?dél] after *rey*, perhaps a slip, because the sentence does not need it.
- **4R.1-8: what to complain of.** The letter of the grandees should also speak of the little memory that the king has of the affairs of Castile, of the great memory that he has of "sus servidores deservidores", those of his servants who failed him, and of how all are astonished at it. They should write in the same way to Chièvres and to all the lords there, and send somebody from Castile who does it in the name of all. If he does it well, the matter will mend.
  - *Deservidores* (4R.3) has no mark any more. The same two covers, `gracioso xifo`, give it at 2L.29, "los servidores o deservidores de rey Felipe", and the texts behind the word model have it at 64 places.
  - Still open: `josepe` [?hazen], `hitze`, `?coꝭ`, and `hur huꝭ`, twice, for which "en es[o]" is only a guess. The order of the initials speaks against *hazen* for `josepe`: covers in j- stand for words in f-.

### The words in clear (the same evening)

The project's key replay (`docs/_replay.py`) was tried on this folder, with an adapter written by Qwen (a local model). The program compares letter by letter and has no class for a listed form of another length (*dize*, *dizen*), so 227 words stay as unmarked differences. For a code of whole words it cannot come out clean, and no `replay.py` is kept. Its list was useful all the same. All 131 rows of forms.tsv stand at their place, and no cover without a value is printed without a mark. The words in clear that differ from the page by more than spelling were looked at again, enlarged:

- `galga` (1.19) had been given as *diga*, in clear. It is a cover. *Diga* suits the sentence, and other covers of *dezir* begin with g- too (`gri`, `gan`, `gace`), but it stands on one place only. It is now [?diga].
- `adelicado` (4R.31) had been given as two words in clear. It is *a* in clear and the cover `delicado` *dos*, written together. The reading is the same, *a dos días*, and *dos* now counts as a cipher word.
- Letters mended in the transcription: *alegue* (2L.35), *llegan* (4R.22), *fender* (3R.24, 3R.25), *goberno* (4L.57), *demostracion* (1.35) and *Interpetr* (3L.4). In the last two words the *t* before *r* has a tail like a *g*; the second copy writes *Interpetr* with a plain *t* (4L.11). In the reading only *llegan* changes; it had *llega*.
- Slips of the writer that the reading corrected without saying so are now listed under Transcription doubts.

The count went from 4333 of 4675 to 4336 of 4677 words; the share is 92.7 % as before.

## What other sources confirm

Nothing in this table was used for the key, except where it says so. The times are those at which each source was first opened, on 31 December 2026 if no day is given; they do not show what the model already knew. The 1875 volume of letters to Cisneros is also part of the text behind the word model (step 3).

| in the letter | in the source | opened |
|---|---|---|
| Palermo: the courier with the viceroy's papers, "la Reina la Reina", two cannons, the count of Golisano takes the house, the viceroy and the courier leave in hiding (3R.14-19; draft of 13:37) | A man of Charles's brings the viceroy's confirmation. The crowd takes the city's guns and shells the palace for seven or eight hours. Moncada leaves about midnight, 8-9 March 1516, by a hidden door and embarks ([Trasselli](https://www.storiamediterranea.it/wp-content/uploads/2019/09/C.-Trasselli-Da-Ferdinando-il-Cattolico-a-Carlo-V-volume-II.pdf), vol. II, pp. 542-544). The count of Golisano had spread the news of the king's death ([Dizionario Biografico, "Moncada, Ugo"](https://www.treccani.it/enciclopedia/ugo-moncada_(Dizionario-Biografico)/)). **Not in these sources:** the cry, the number of cannons, the count at the house, the courier's flight | 19:49 |
| Sicily is given to the ambassador that King Ferdinand had in Milan, "y que le lleva el despacho el doctor de GUEVARA" (3R.20-21) | Charles sends "il commendator Diego de l'Aquila e il dottor Fernando Guevara" (Trasselli, vol. II, p. 574). Diego de Aguila was Ferdinand's ambassador in Milan in 1515 ([Calendar, Spain, vol. 2](https://www.british-history.ac.uk/cal-state-papers/spain/vol2/pp251-276), no. 218) | 19:50 |
| King Ferdinand's ambassador in England has come and goes back there for the new king (1.28-31; draft) | The Spanish envoy, a bishop, is not yet at Brussels on 14 March 1516 and is there on the 17th; the king "will send the Bp. of Trynople as resident to England" ([Letters and Papers, vol. 2](https://www.british-history.ac.uk/letters-papers-hen8/vol2/pp460-475), nos. 1668, 1679, 1690, [1711](https://www.british-history.ac.uk/letters-papers-hen8/vol2/pp475-482)). Only no. 1690 calls him bishop of "Helna"; that the two are one man is our conclusion | 19:53 |
| *Valdés*, in clear in the letter, "el que vive con el embaxador del Emperador" (2R.4-5; draft) | "Diego de Valdes, servant of Andrea de Burgo" (Letters and Papers, vol. 2, no. 1687). De Burgo writes to the Emperor for Chièvres and the chancellor ([no. 1766](https://www.british-history.ac.uk/letters-papers-hen8/vol2/pp497-510)) | 19:53 |
| Chièvres and the chancellor go to Cambrai in two days to meet the French about the right to Naples (4R.31-33; draft) | The French claim Naples, and Cambrai was proposed for the meeting (no. 1764, 14 April). "Chievres and the Chancellor" go for Brussels (no. 1782). **Two things differ:** in no. 1764 it is the French king who must "establish his right before persons appointed to judge it", and by 18 April the meeting was fixed for Noyon in early May | 15:55 |
| The ambassador in Castile is out of favour and is said to use money; "si no se enmienda, lo quitarán" (3L.37-45, 3R.38-4L.33; draft) | "acá están muy mal con el deán de Lovayna, y en tanta manera que creo que le mandarán venir", and it is said that he "aya resçibido algo" ([Carretero 2024](https://doi.org/10.14201/shhmo20244621546), pp. 43-44) | 17:11 |
| Chièvres is a native of France (2L.48; draft) | "es natural de Françia de padre y de madre" (Carretero, p. 25) | 17:11 |
| King Ferdinand's servants are taken into the household (4R.21-27) | "all the officers of the Catholic King are received here"; "el de lanuça y la parcialidad de la Reyna se adelantan en todo" (López de Ayala, 12 July 1516, [Calendar, Spain, Supplement](https://www.british-history.ac.uk/cal-state-papers/spain/supp/vols1-2/pp141-153), no. 27) | 16:49 |
| The king will not go to Castile "sin que primero vea al Emperador" (3R.32; draft) | "El emperador tanbien creo que querrá ver su nieto, y el obispo teme esta vista" (the bishop of Badajoz to Cisneros, Brussels, 8 March 1516, *Cartas de los secretarios*, 1875, appendix 3). The English summary ([Calendar, Spain, vol. 2](https://www.british-history.ac.uk/cal-state-papers/spain/vol2/pp276-286), no. 246) has only that the Emperor "wishes to have an interview with the Prince" | 17:52 |
| Diego Flores (2L.8) | "Diego Flores, thesorero de Madama" (Carretero, p. 39). **Taken from the source**: `guzputaro` = *Diego* comes from here | 17:11 |
| The licentiate de Vargas is to find the ducats for the voyage (4R.34-36); VERGAS and ÇAPATA are named together (2L.32-33) | 17,500 ducats for the fleet of 1516 come from the treasury of the licentiate Francisco de Vargas (Carretero, p. 31), and the accounts have "Juan Zapata (sobrino de Vargas)" (p. 36). Nothing there places Vargas in Flanders. VARGAS stood in the draft at 4R.37; 4R.34 was read **after** the source was known | 17:11 |
| `atalejo` is on bad terms with the king, has armed men or ships, does harm in the king's land and may delay the voyage (3L.13-15, soon after 2 April) | The duke of Guelders: he "takes his subjects prisoners" (25 March 1516, Letters and Papers, vol. 2, no. 1706), his men have taken a ship and armed it (nos. 1727, 1765), and he "had entered Friesland with 2,500 foot" (18 April, no. 1782). **Taken from the source**: `atalejo` = [?Gueldres]. A reviewer had proposed him before, from the sentence alone | 1 January, 02:59 |

The bishop's arrival also corrected a doubtful number. `dela_mesa` stood as [?tres]. The bishop came between 14 and 17 March and the page is of 31 March, so he had come about fifteen days before. The value is now [?quinze], and it still counts as a hole.

Is this key evidence from outside the text? The order of the list is inside the letter, but it was found after the values that it tests. The events were found after the draft, in sources that were not used for it. No held-out page, no key and no second letter is known so far. Whether this is enough is for the maintainers to judge.

## Who wrote it

The note on the outside calls him don García. The letter shows a Castilian of rank: he speaks with the king and with Chièvres on the same day, the count of Nassau talks to him, and he advises the marquis as one of the family's men.

**Don García de Padilla** fits, but this is not proved:

- He had come to Brussels before the letter: "Don Garçía de Padilla vino acá. A holgado el obispo con él" (report to Cisneros from the circle of the bishop of Badajoz, February or March 1516; Carretero, p. 43).
- His mother Isabel Pacheco is said to be a natural daughter of Juan Pacheco, first Marquis of Villena. Then the two addressees, Diego López Pacheco and Alonso Téllez Girón, were his uncles (Fiz Fuertes and Pascual Molina, [Anuario UAM 28, 2016](https://doi.org/10.15366/anuario2016.28.005)). This was seen only in a search extract; the article was not opened.
- He was at this court in the following months: López de Ayala names him on 28 July and 30 August 1516 (Gayangos and de la Fuente, *Cartas de los secretarios*, 1875, letters XLVIII and XLIX).

Nobody has compared the hand with a letter of his.

## Persons

| cover or signs | who | from what |
|---|---|---|
| `quartago` | Guillaume de Croÿ, lord of Chièvres (Xevres) | governs the king; native of France; goes to the French with the chancellor. Covers in q- stand for words in m-, so the list probably had *monseñor de Xevres* |
| `alinde` | Cardinal Cisneros | governs the kingdom; while he lives the king can stay where he likes (3R.34) |
| `alualate` | "embaxador" for every ambassador. Alone it is King Ferdinand's at Brussels, Juan de Lanuza (Calendar, Spain, vol. 2, no. 214); "que está allá" is Adrian of Utrecht; "del Emperador" is probably Andrea de Burgo | the sentences |
| `carnero`, `cadroneꝭ`, `cabrito`, `cordero` | King Ferdinand, King Philip, the Queen (Juana), the Emperor | many places |
| `zaffa` | queen, here Ferdinand's widow Germaine: "la reina de los [?aragoneses]" | writes to France |
| MADAMA | Margaret of Austria | wants the government of the Low Countries |
| `quartillo` [?Madama] | by the sense the king's sister Leonor: small, unmarried, loved by the king, useful for a marriage in Portugal | 3L.48-59. Letters of the time call her "madama Leonor", and covers in q- stand for words in m- |
| `deudo` (7 places) | open: a Castilian lord who goes in and out of the chamber, an old servant of King Philip, who protests that the ambassador sits above the grandees | candidates: the bishop of Badajoz, the Marquis of Aguilar, don Juan Manuel |
| `aldabon` (5) | open: came, kissed the king's hands, and has no part in business. Chièvres promised him something and sent him a thing that the courier from Sicily had brought; "él no quiere" (3R.9-14) | candidate: don Juan Manuel, who "aún no es venido a la corte" in the report of February or March (Carretero, p. 44) |
| `atalejo` (2) [?Gueldres] | the duke of Guelders | the sentence (3L.13-15) and the letters of March and April 1516 (above). It is one passage, so it stays marked |
| `dura` (2), `carnicero`, `corduero`, `caballero`, `catal` (1 each) | open | |

## Values kept although a model prefers another word

85 weak covers were tested on all their places together (`scripts/joint_test.tsv`). For 65 the value of the key came first. Of the other twenty, four are only probable now. In five the model only prefers another form of the same word, or the value tested then is not the one of the key now (`milmanda`, `mote`, `bal`, `hex`, `hol`). Eleven covers (36 places) count as sure against the model, for these reasons:

- `honffubia` *embió*, not *escribió*: a person or a thing is sent (2R.24 "embió al Francia un …, y que es vuelto allá"; 4L.34 "su capellán, que acá embió").
- `ayxlea` *toman*, not *tienen*: "acá también toman las cartas"; "ellos lo toman bien".
- `falsete` *castellano*, not *consejo*: "una carta en castellano"; "los otros castellanos".
- `mur` *hallar*, not *hacer*: "los que él quiso bien hallan todo el favor".
- `librazo` *ganar*, not *ver*: "para ganarle la voluntad"; "gane al cardenal".
- `longbardo` and `lonbardia` *governar*, not *venir* or *ver*: the two look alike and share the sentences "cómo govierna la cosa del reyno" and "saber para governar al rey".
- `xacobe` *sentar, sentir*, not *saber*: "se sienta sobre los grandes"; with *con-* it gives "no consientan".
- `velde` *quedar*, not *haber*: "quedar esta tierra sin señor"; "quedando él".
- `frai` *contrario*, not *cabo*: "ni quieren oyr lo contrario"; "y al contrario".
- `vado` *qual*, not *que*: with `bal` it makes *qualquier*.

`gan` *digo* (13 places) is not one of them: over all its places the models prefer *dezir*. The review asked for marks where *dar* would be the usual word: "diga acá aviso" (2R.20), "diga sobre todo acá noticia" (2R.46), "aviso digo a vuestra señoría" (4R.40). They were not marked, because this letter always writes *dar* in clear (*dan*, *da*, *doy*, *do*, *dando*), and `gri` *dize* also stands with *aviso* (3L.47, 4R.19). One place speaks against *digo*: at 4R.38 `vadillo gan 4` looks like *queda*, and there `gan` would be *da*. It is marked, [?queda].

## Transcription doubts

The images are the weakest point of the work. A page has about 1,000 by 1,685 pixels, a letter without strokes about 9 pixels, and the paper is stained. All these places were enlarged eight times and read again. "Transcription" means the second copy of 2R.26 - 3L.29, the only other witness.

- common covers with a letter blurred or lost: `fran[cisco]` (3R.5), `elnec[io]` (3R.13), `[a]cerca` (4R.14), `a[rope]` (2R.12), `[h]ul?` (3R.10), `hiꝭ?` (4R.11), `b[iꝭ]?` (4R.2), `h[...]?` (4R.3), `h[an]?` (4R.4), `m[aluenda]?` (4R.13), `S?` (4R.1, 4R.10) - read: the common cover, with [?] except *bien* (3R.13) and *tiempo* (4R.14); checked: image, decode; what is left of the word and the sentence agree
- `nuncio?` (4R.15) - read: [?juntos]; checked: image, decode; the writer had begun the same words a line before and struck them out
- `hiꝭ` *en* / `huꝭ` *es* - read: [?es] for `hiꝭ` at 1.51, 2L.43, 2L.54, 3L.5, 3L.6, 3L.24, 3L.42 and 4R.36, [?en] for `huꝭ` at 1.20, [?está] for `huꝭ` at 2R.43; checked: image, decode, transcription; the two covers differ in one small stroke, and at 2R.43 the second copy has `hul` *está*
- `biꝭ` *acá* / `buꝭ` *quiere* - read: *quiere* at 2R.14, 3L.21, 3L.48, 3L.54, 3R.24 and 3R.25, *acá* elsewhere; checked: image, decode, transcription; the covers differ in one small stroke that the images hardly show, and the sentence decides. At 3R.24-25 two models put *querer* far above *acá*
- `van en esto` (2R.14) - read: [?quiere], as `vanesto`; checked: image, decode; three words here, one word at the other places
- `hon` (2R.26) / `han` (3R.40) - read: [?Esta]; checked: image, decode, transcription; *estar* in the first copy, *esto* in the second, and neither fits as it stands
- `hazo` (2R.47), `hato` (2R.48) / `haro` (3R.57, 3R.58) - read: [?escándalo], [?Eso]; checked: image, decode, transcription; the second copy has one cover at both places, the first has two that differ in one letter
- `tararium` (3L.12) / `tarun` (4L.18) - read: *primero*; checked: image, decode, transcription; "sin que vea primero al Emperador"
- `delportug?` (3L.16) / `delportugo` (4L.21), `datuu` (3L.11) / `datun?` (4L.17), `tramanazo?` (3L.17, 4L.22) - read: open, [?meses], [?puerto]; checked: image, decode, transcription; the last letters are not clear
- `[y]a` (3L.4) / `ya` (4L.10) - read: *ya*, in clear; checked: image, decode, transcription; a patch covers the first letter of the first copy
- the other places where the two copies differ (`scripts/copies.py list`) - read: the first copy, and the word of the second in square brackets where the first skips it ("con [los] de Nápoles", 3L.1); checked: image, decode, transcription; small words, endings and spellings
- in the second copy only: `R?` (4L.7), a struck word that cannot be read (3R.48) - read: not used, the text follows the first copy; checked: image, decode, transcription
- small words that the writer skipped: `gra` (2R.4, 3R.9), `tir` (3L.8), `labar` (4R.63) - read: *deve*, *parte*, *vezes*, with [que], [dezir], [dar], [a] supplied beside them, and [?vezes] with a mark, because it does not suit the sentence; checked: image, decode, transcription; the covers are clear
- clear covers whose word does not fit, page 1 to 2R - read: `quir` *mire* as [?mande] (1.19), `hul graciosa quesoꝭ` as [?escribir] [?graciosamente] (2L.11), `quipo` *memoria* as [?mayor] (2L.24), `golosaꝭ` *despacho* as [?despacha] (2L.36), `cinta` as [?vuestra señoría] (2L.37), `ogi` *le* as [?lo] (2R.4), `liꝭ` *gran* as [?gran] (2R.29), `xan` *saber* as [?sale] (2R.34); checked: image, decode, transcription; the signs are clear, and the second copy has the same two at 2R.29 and 2R.34
- clear covers whose word does not fit, 3L to 3R - read: `mur` *hallar* as [?hablar] (3L.1), `xpobalazo` as [?ser] (3L.12), *ara* in clear as [?era] (3L.27), `mjrjco` *hablo* as [?hablar] (3L.29), `tabel` *pasa* as [?príncipe] (3L.59), `O S` as [?o] [?y] (3R.2), `galuan` as [?dél] (3R.4), `torcon` *para* as [?porque] (3R.29), `hiꝭ` + *braban* as [?enbiavan] (3R.30), `han` *esto* as [?en] and `tex` *proveer* as [?pueda] (3R.35); checked: image, decode, transcription; the signs are clear. `tabel` is *pasar* at its other places, but the sentence and the models ask for the prince of Portugal
- clear covers whose word does not fit, 4L to 4R - read: `ogil p~d` *lo do* as [?lodo] (4L.33), `fan SR` *con él* + -n as [?conocen] (4L.44), `bal SR` as [?quieren] (4R.7), `zaꝭ` *remedio* as [?remedia] (4R.10), `4` *a* as [?a] (4R.28), `vadillo gan 4` *que di(go) a* as [?queda] (4R.38), `tol ogi` *parece le* as [?parécele] (4R.39), `azebo` as [?tener] (4R.50), `retora` as [?ninguna] (4R.57), `hex` *ella* as [?estos] (4R.64); checked: image, decode; the signs are clear
- `hex` (3L.59) - read: [?ella]; checked: image, decode; the sentence does not say who she is
- `oydo` *las* (1.7, 2L.6, 3R.34) - read: l[o]s, l[e]s, l[o]s; checked: image, decode; the cover is clear
- `mr` *-r* (1.45, 1.47, 4R.64) - read: mano[s], dello[s], manera[s]; checked: image, decode; the small sign is clear, and the word needs -s
- nine words of the page that the reading leaves out - read: {-de} at the turn of the page (1.51/2L.1), {-a} (2L.22, 3L.23), {-porque le pesaba mucho dello}, written twice (3L.28), {-y} (4L.35); checked: image, decode, transcription; the second copy has neither the `4` of 3L.23 nor the words repeated at 3L.28
- `hase fruto` (3L.7) - read: [?este] correo; checked: image, decode; two covers written together, in a part that the second copy skips
- two or three pieces of one word: `bal-` + `hur` (1.13), `mor` + run 12 (1.48), `tiber ban` (2R.15), `xpobalico aj` and `bota` + TO (4L.37), `con` + `xb²uja` (4L.48), `gi? 4` (4R.43), `bri mr` (4R.64) - read: [?quien], [?hablaDO], [?<tiber>]van, [?sea] and *alTO*, con[?<xb²uja>], [?<gi>]a, [?qualesquier]; checked: image, decode; the hyphen of `bal-` is on the page
- words without their end or their beginning, all shown with letters in square brackets, for example `tabel` (1.6), `obo` (2R.36), `huꝭ` (4R.5, 4R.7), `vadillo` (4R.38) - read: pasa[do], lla[ma], es[o], que[dan]; checked: image, decode, transcription; the covers are clear and the writer left off the rest
- `fuidor?` (3R.31) / `fuedor?` (4R.34), `fran?` (3R.10) - read: [?concertado], [?concertar], [?con] [?él]; checked: image, decode; the first two are taken as one cover, the third as `fan`
- `xposane?` (3R.25), `xposabe?` (3R.30) - read: [?sea], open; checked: image, decode; perhaps one cover: only the letter n or b differs, and the edge of the paper is worn at 3R.30
- `xafo` (3L.37), `hiñ` (3L.37, 4L.45), `hra` (2R.3) - read: [?servidor], *esto*, *en*; checked: image, decode; not misread forms of `xaffo` or `hiꝭ`
- rare covers on a stain, a fold or the edge, pages 1 to 3L: `elcahimo?` (1.38), `obolp?ꝭ` (2L.6), `quijritoꝭ?` (2L.9), `ffiban?` (2L.50), `leonorina?` (2R.10), `vor?` (3L.48) - read: [?basta], [?livianamente], [?mayordomo], open, [?governado], [?abráçala]; checked: image, decode; one letter of each is not sure
- rare covers on a stain, a fold or the edge, 3R: `g?` (3R.1), `m?` (3R.5), `pordequien?` (3R.11), `?ateꝭ` (3R.13), `jugando?` (3R.14), `tanꝭ?` (3R.15), `ffernal?` (3R.20), `trapo?` (3R.27), `fen?` (3R.33) - read: open, [?ni], open, [?gracia], [?fue], [?provisión], [?carta], [?pide], [?contradicción]; checked: image, decode; one letter of each is not sure
- rare covers on a stain, a fold or the edge, 4L and 4R: `bocaran?` (4L.40), `lacrenda?` (4L.43), `gentiꝭ?` (4L.49), `x?` (4L.59), `?coꝭ` (4R.8), `juan_ao?` (4R.21), `gi?` (4R.43), `tasquo?` (4R.58) - read: open, [?grave], open, the ending of *servicios*, open, [?favor], open, [?pensó]; checked: image, decode; one letter of each is not sure
- `xard` (4L.35) - read: open; checked: image, decode; the signs are clear. Perhaps *quexan* ("se quexan de tenerles allá las cartas")
- *han* in clear or `han` *esto* (2R.43, 3L.6, 4L.36, 4L.45) - read: *han* in clear, as [?han] at 2R.43; checked: image, decode, transcription; the three letters are the same, and the cover stands at 50 other places. The sentence decides: "que han de seguir su consejo", "que proveer han en esto", "quién lo han de negociar". At 2R.43, "cómo se han con él", it is only probable
- words in clear: *ternan?* (1.40), *xutoridad* (2L.20), *quidieron* (2L.30), *ai* (2L.49), *sentimio* (2R.35), *obedezrexen* (2R.42), *determase* (2R.43), *ora* (3L.19, 3L.52, 4R.41), *dadoꝭ* (3R.19), *direc* (4L.48), *al* (4R.40) - read: [?ternán], autoridad, quisieron, ha[n], sentimiento, obedeciesen, determ[in]ase, era, (escon)didos, diré, a; checked: image, decode, transcription; the first has a blurred letter, the others are slips of the writer or letters that look alike in this hand
- `galga` (1.19) - read: [?diga]; checked: image, decode, transcription; a cover on one place, before 1 January 2027 in the evening given as a word in clear
- torn corner (4R.9-13), loose scrap with *[.]ancos* (4R.8, 4R.12-13) - read: lost, and the scrap is not used; checked: image, decode; a scrap of paper lies on the sheet out of its place
- blots (1.18, 4R.23) - read: *devía*, and nothing at 4R.23; checked: image, decode; no sign can be made out under them
- struck out by the writer: `toribio` (4L.17), `hal` (4R.4), `nuncio fui hotineda` (4R.15), `tap?` (4R.22) - read: left out; checked: image, decode; a line runs through them
- graphic runs 8, 11, 12, 22, 28, 49, 52, 53, 70, 71 - read: see [SIGNS.md](SIGNS.md), Slips and Runs still open; checked: image, decode; slips of the writer, shortened words, blots, or a name not identified

## Remaining gaps

- 43 covers with no value, 53 words of the reading; 39 of them stand on one place - blocker: open-codes; the sentence allows more than one word. `deudo` and `aldabon` are persons
- Among them eight numbers (`dela_pendola`, `delacaperuza`, `delgado`, `delpapel`, `delportug`, `delqui`, `deltintero`, `deltoro`) - blocker: open-codes; a number cannot be told from the sentence, and the order of the covers does not give it
- 113 covers with a probable value, 105 of them on one place, the sign doubts, and the words that do not suit their sentence: 194 doubtful words in all - blocker: open-codes; there is no second letter to test them
- About 28 words at the torn corner of 4R - blocker: needs-physical-access; the loose scrap may belong there
- 27 words supplied, 37 with letters supplied - blocker: open-codes; the writer skips and repeats small words, and nothing on the page stands for what he skipped
- Run 12 (1.48) - blocker: illegible; three of its five signs are blotted
- Run 28 (EVURÇ, 2R.2) - blocker: workable; the signs are clear, the place is not identified (avenue 6)

## Escalation

- [x] siblings: no other letter in this code in the catalogue. The project's sweep of PARES titles (`research/pares_ags/hits.jsonl`, October 2026, 2,027 records for *cifra*, *cifrada*, *en cifra* and the like) has 14 records of the Frías archive; 3954500 is the only one addressed to a Villena or a Téllez and the only early one, the others with a date are of 1581 and later. PARES opened in a browser on 1 January 2027, records only. FRIAS,C.128 holds D.1 to D.19 (D.12 and D.13 gave no record, and D.20 to D.38 none either): apart from this letter they are of 1407 to 1452, or undated and of that time. The Villena series of private letters (71 records), letters with the royal house (51) and the undetermined series (13) name no other letter in cipher, and no other letter of a García to them. The documents themselves were not read
- [x] clear-pages: no decipherment on the five images
- [x] known-keys: no key of cover words in the repository. The Spanish keys of the time replace letters, syllables and names by signs
- [x] print: the catalogue vetting of 2 November 2026 (DECODE, Tomokiyo, Lasry, Galende Díaz) and web searches of 31 December found no reading and no mention of the letter
- [x] key-rebuild: the key was rebuilt from the text
- [ ] retry: the open covers after a second letter is found, or with better images

## Open avenues

1. A second letter. "Primera de xx[ij]" and "cartas en cifras" say that there were more. The records of FRIAS,C.128 and of the three Villena series of letters name none (1 January 2027). Left: the papers of Alonso Téllez Girón and of his house (Puebla de Montalbán), and mixed bundles whose records give no single letters, such as VILLENA,C.2,D.5 (1463-1740).
2. The key itself may be among the papers of the Villena family.
3. `deudo` and `aldabon`: compare with the letters of López de Ayala, the reports in AGS, Estado, 496, and Argensola's *Anales* (1630), which lists the Spaniards at this court (book I, ch. XVI). For Guelders and the French embassy of early April (3L.13-16: the numbers `dela_pendola` and `delportug`, and `azina`) the papers of Margaret of Austria may give the figures.
4. The hand: compare with a letter of don García de Padilla.
5. A better photograph of the whole letter, and of image 4, right, with the scrap lifted.
6. EVURÇ, the place where the king was expected to meet the Emperor. The signs are clear: E, two signs that stand for B, V or U, R, and Ç. So it may be *EBURÇ*, the end of a name in *-burg*. The likeliest is Luxembourg, *Lucenburc* in Fuensalida's letters and *lucenburque* in one of López de Ayala: on 12 July 1516 the king, "por no se detener", sent the Count Palatine to take possession of it (Calendar, Spain, Supplement, no. 27). But then the first letters of the name are missing, and no source seen names the place of a meeting (Letters and Papers, vol. 2, nos. 1669-1835; Calendar, Spain, vol. 2, nos. 244-254).
