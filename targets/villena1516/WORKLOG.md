# Work log: villena1516 (catalogue 845)

The steps were made on 31 December 2026 and 1 January 2027 (local time, Spain) by Claude Opus 5.6 in Claude Code, on a lead of Brice Dudout (28 October 2026). Steps that failed are kept. File names in `code` are scripts; those that decided something are in `scripts/`. The figures are those of the hour; the present ones are in [NOTES.md](NOTES.md).

## 31 December 2026

| time | kind | what | result |
|---|---|---|---|
| 03:33 | access | The five images of PARES 3954500 fetched and cut into strips of a few lines. | worked |
| 03:44-04:06 | transcription | First transcription from the strips, page by page. | partial: replaced at 08:30 |
| 04:13-04:18 | statistics | Tokens, types, pairs, followers. The commonest cover words behave like *que*, *de*, *y*: a code of whole words, not of letters or syllables. | worked |
| 04:30-05:50 | solver | Eight versions of a program that deals out Castilian words to the cover words by hill climbing and annealing, with the project's `es-gutenberg` text as model. | failed: no reading |
| 06:12-08:05 | solver | Seven tests of the annealing on made-up texts with the same model. | failed: no setting solves them |
| 08:28 | statistics | A long passage found twice: 3R.40-4L.33 repeats 2R.26-3L.29, with the same cover words. | worked |
| 08:30 | transcription | The whole letter transcribed again, with the two copies side by side. | worked |
| 08:32-08:38 | access | Period corpus: letters of Cardinal Cisneros and of his secretaries, of Gómez de Fuensalida, of Cortés, documents of the house of Alba, chronicles of the Gran Capitán, Bernáldez, five volumes of the Memorial Histórico Español, IMPACT-es texts. Spelling levelled; word trigram model. | worked |
| 08:39-08:45 | control | Matched control: held-out letters of the corpus enciphered here in the same system (4,900 tokens, whole words, two or three covers for the frequent ones, 8 % of the tokens damaged). In two texts the best three or four chains of six give back 72-79 % of the tokens; the others stay in false tables. | worked |
| 08:43 | solver | First blind run on the letter, 12 chains, no crib. 67.5 % of its tokens and 27 of the 40 commonest covers already have the value of the final key. | worked |
| 09:00-09:51 | solver | Runs with the sure values held fixed; tables of posteriors for the other covers; rare covers ranked with a language model. | worked |
| 10:03-10:24 | hypothesis | The graphic signs are letters with homophones, used for names and for a few words; the 75 runs solved from the sentences around them and from each other. | worked |
| 13:35 | transcription | Table of the signs, checked on contact sheets by letter. | worked |
| 13:37 | reading | First full draft. | partial |
| 14:07-14:25 | hypothesis | The initial of a cover tells the initial of the plain word (KEY.md). 162 of the 207 values fixed before this was noticed have the commonest initial of their class (78 %); dealt out at random, 47 ± 3. | worked |
| 15:27 | solver | Rare covers ranked inside their initial with a language model of 7B parameters. | worked |
| 15:38-15:57 | reading | Names, words in clear, audit of the covers: each hidden at some of its places and ranked there. | worked |
| 15:52-17:11 | literature search | Letters and Papers of Henry VIII for April 1516, the Calendar of State Papers, Spain, and J. M. Carretero Zamora's article on Charles's court in Flanders, opened after the first draft. They confirm events of the letter (NOTES.md). `guzputaro` = Diego comes from the article. | worked |
| 16:06-16:22 | solver | A second model (40B) as second judge. | worked |
| 16:30-17:13 | reading | Marks for doubtful and supplied words; words split over two covers; values that stand on one place judged again. | worked |
| 17:20-17:41 | transcription | Covers that look alike tested against each other place by place; the second copy used as a witness; coherence pass. | worked |
| 17:47 | reading | Address on the outside of the last sheet: "Para el señor marques de Villena / o don Alonso Te Lles su hermano". | worked |
| 17:53-18:20 | control | A third judge (70B). The three together on 120 words hidden in a memorial written at Brussels in March 1516 and printed in 1875: of 45 words given with p of .9 or more, 41 are right. | worked |
| 18:13-18:35 | transcription | Doubtful signs looked at again on the images; the corrections are in NOTES.md, Transcription doubts. | worked |
| 18:24-18:45 | control | Blind test of 474 places without the initial-letter rule. The best of 16,664 words is the value of the key at 92 of 200 places of values with three places or more (97 fit the rule, by chance 18), at 33 of 81 with two places, at 47 of 81 with one place and at 8 of 80 doubtful ones. | worked |
| 18:36 | literature search | Don García de Padilla found at Brussels in 1516 in the printed letters of López de Ayala. | partial: a candidate for the writer, not proved |
| 18:41 | reading | English translation, first draft. | worked |
| 18:46-19:00 | control | 85 weak covers tested on all their places together with two models (`scripts/joint_test.tsv`). For 65 the value of the key comes first; the others were corrected, marked, or kept for the reasons given in NOTES.md. | worked |
| 19:05-19:14 | reading | Marks set again from these tests; stricter rule for abbreviations and endings. | worked |
| 19:15-19:22 | transcription | The 75 runs of graphic signs reviewed one by one on the images. Runs 70-72 read LNIDO de VA{+R}GAS, after the article was known. | worked |
| 19:25-19:28 | reading | The words beside Vargas tested again; English brought in line with the Spanish; first count with the project's own program. | worked |
| 19:30-19:34 | literature search | The bishop of Badajoz's memorial (8 March 1516), Carretero's second appendix, Argensola's *Anales*. Don García de Padilla "vino acá" before the letter. | partial |
| 19:36-19:45 | reading | Table of the graphic signs written. `tabel` tested as *príncipe*, which the sentence at 3L.59 asks for; not adopted, because the cover is *pasar* elsewhere. *Hablé* for *habló* at 4R.39. | partial |
| 19:46-19:53 | literature search | Palermo, March 1516: C. Trasselli's history, the Dizionario Biografico and the Calendar, Spain, vol. 2 (ambassador in Milan). | worked |
| 19:53-19:57 | literature search | Letters and Papers for March 1516: the bishop of Elna's arrival, King Ferdinand's funeral at Brussels, Diego de Valdes. The dates contradict *tres* for `dela_mesa`; the value is now [?quinze]. | worked |
| 19:57-19:59 | sibling key | Neighbours of FRIAS,C.128,D.17 looked for in PARES. The site, which had given the images in the morning, now refused scripts (403), and no browser was connected; the copies held by search engines show no other cipher of this file. | failed |
| 20:00-20:08 | verification | Notes written. Every quotation and count in them checked against the files: two quotations, the place of run 28 and four counts corrected. | worked |
| 20:14-20:25 | verification | Solver, control and tests made runnable from the files of this folder. The word model comes out identical. `blind_run.py` on the transcription of that hour, 12 chains, no crib: 66.9 % of the tokens as in the key. | worked |
| 20:26-20:30 | verification | The project's checkers (`_check_reading.py`, `_check_profile.py`) run on the folder. | worked |
| 20:27-20:29 | verification | Two reviews by other models asked for: a blind transcription of 20 lines drawn at random, and a critical reading of the folder. The service had no quota left, so neither was made. | failed |
| 20:30-20:55 | reading | The output of the key compared with the reading word by word. Some fifty places changed or marked. The sense changes at 2R.4 and 2R.15 (the Emperor), 3L.2 (*mejor negocio … que esta*), 3L.8 (*deve [dar] parte*), 3R.9-10 (it is Chièvres who sends word to `aldabon`), 3R.24, 4L.40, 4R.20, 4R.38 and 4R.63. Words of the page that the reading leaves out are now shown. Share by the project's count 94.8 -> 94.4 %. | worked |
| 20:43-20:46 | solver | The covers beside these places ranked again with two models: `?ateꝭ` = gracia and `xposane` = sea are now probable; `mur` at 3L.1 is asked to be *hablar*; `pordequien`, `bocaran` and `xposabe` stay open. | partial |
| 20:47 | transcription | 3L.4 begins with the end of *ya*, half covered by a patch, not with the sign `4`. | worked |
| 20:52-20:54 | solver | Two ways of cutting six sentences scored with the 7B and the 70B model. One cut changed (3R.9). | worked |
| 20:52-21:08 | verification | The 70B model read the finished text three words at a time (1,623 groups). The least likely groups were looked at again on the page; most are names, words in clear or places already marked. | worked |
| 21:00-21:03 | hypothesis | `gan` tested as *dar* at its 13 places, because of "diga acá aviso". Not adopted (NOTES.md, Values kept). | failed |
| 21:03-21:07 | literature search | A place for EVURÇ (2R.2), where the king is to meet the Emperor. The five signs are clear. Letters and Papers for March and April 1516 name no such place. | failed |
| 21:08-21:15 | transcription | Look-alike covers compared on large crops: `biꝭ` and `buꝭ` at 45 places, `bal` and `bil`, `mr` and `m`. At 3R.24-25 the word is `buꝭ` *quiere*, not `biꝭ` *acá*. | worked |
| 21:11-21:18 | reading | Eight places mended after the scan: 2R.26, 3L.27, 3L.37, 3L.41, 3R.24-25, 4L.35, 4L.47, 4R.50. The ambassador "no quería defenderlas". Two open covers have a probable value (`antorcha` tiempo, `Retoꝭ` ninguna). Share by the project's count 94.4 -> 94.5 %. | worked |
| 21:18-21:24 | verification | The 25 supplied words looked at for a misread cover: none. `rule_test.py`, `blind_test.py` and `decode.py` run again: same results. Notes and profile brought up to date. | worked |
| 21:24-21:28 | literature search | EVURÇ again. Luxembourg is the likeliest place: in July 1516 the king sent the Count Palatine to take possession of it "por no se detener". The first letters of the name would be missing, so the word stays marked. The bishop of Badajoz (8 March 1516) also writes that the Emperor will want to see his grandson. | partial |
| 21:28-21:29 | hypothesis | `quartago` and `quartillo` have the initial of words in m-: *monseñor de Xevres* and *madama Leonor*, as letters of the time call them. This speaks for [?Madama] at 3L.48. One place, so it stays marked. | partial |

## 1 January 2027

| time | kind | what | result |
|---|---|---|---|
| 00:57-01:00 | access | No claim, pull request or folder for catalogue 845 found. Claim filed (issue #5880). | worked |
| 00:58-01:01 | verification | Three reviews asked of gpt-6.3-astra: a blind transcription, the reading with its marks, and the notes. It declined all three. | failed |
| 00:59-01:40 | verification | The same model compared the English with the Spanish sentence by sentence: 54 places corrected. | worked |
| 01:53-02:00 | verification | Blind transcription by Claude Fable 5.2 in a session of its own: 20 lines drawn at random, enlarged, with the list of the covers and nothing else. 218 of 295 words the same (74 %), 204 of the 237 that it gave without a doubt (86 %). All 77 differences looked at again on the enlarged page: one slip of ours (3R.53), two places now doubtful (2R.14, 3R.14), one word in clear (2R.43). | worked |
| 01:53-02:09 | verification | Review of the reading and the marks by Claude Fable 5.2 in another session, without the images: grade B, a list of passages that make no sense, words of the reading that the key does not give and that had no mark, six values of one or two places that are only probable. | worked |
| 01:53-02:05 | verification | Review of the notes, the figures and the sources by Claude Fable 5.2 in a third session: two different counts side by side, figures with no script, statements that the sources do not have (Palermo, Naples, Vargas). | worked |
| 02:09-02:38 | transcription | Every point of the reviews looked at on the enlarged page, in the transcription, the key and the reading. Some 55 places corrected, for example 1.18 *está allí*, 2R.21 *pesarles ía*, 3L.27-28 (a sentence that the writer wrote twice), 4R.3 *deservidores*, 4R.47. | worked |
| 02:24-02:41 | reading | Stricter marks: every word with a letter supplied, every word that does not suit its sentence and every value that stands on one place without a good reason is now a hole. `tabel` at 3L.59 is [?príncipe]. Share by the project's count 94.5 -> 92.9 %. | worked |
| 02:30-02:41 | verification | Lists and programs for what the notes say: `forms.tsv` (words in another form than the key), `copies.py` (the two copies), `marks.py` (holes by kind; the same total as the project's program), `rule_test.py` with a second set of 97 values that were only probable when the order was noticed: 54 fit it, 7 ± 3 at random. | worked |
| 02:41 | sibling key | The project's sweep of PARES titles (`research/pares_ags/hits.jsonl`): 14 records of the Frías archive, none of them another letter of this kind. The neighbours of the shelfmark still not opened. | partial |
| 02:42-02:44 | literature search | The passages behind the table of sources read again. The conditions of use of the images looked for: the legal notice of the Ministry of Culture allows reuse with the source named; no notice on PARES itself could be read. | partial |
| 02:49 | solver | `blind_run.py` again, on the corrected transcription: the best of twelve chains has 72.7 % of the tokens as in the key, and 32 of the 40 commonest covers. | worked |
| 02:59-03:02 | literature search | `atalejo` (3L.13, 3L.15): the reading reviewer had proposed the duke of Guelders from the sentence alone. Letters and Papers for 25 March - 18 April 1516 tell that he takes the king's subjects prisoners, that his men have armed a ship, and that he has entered Friesland with 2,500 foot. The value is now [?Gueldres], and still a hole. The date of the French embassy (`delportug`) was not found. | partial |
| 03:03-03:05 | verification | Second pass of the reading review by Claude Fable 5.2, on the corrected text: grade B again, ten places that still give no sense, eight more words that need a mark. | worked |
| 03:04 | control | `blind_run.py` on the same cover words in a random order, six orders with two chains each: best score −30,950, against −26,630 for the order of the page. | worked |
| 02:58-03:16 | control | The project's letter test (`docs/_validate.py`): verdict *underdetermined* for the reading (−1.953 per letter) and *underdetermined* for a made-up one. A test on letters cannot judge a code of whole words. | partial |
| 03:06-03:08 | reading | The eight words marked, and two words in clear whose mark had been lost in printing (1.40 *ternán*, 3L.27 *era*). Share by the project's count 92.9 -> 92.7 %. | worked |
| 02:47-03:20 | verification | Notes, profile and this log brought up to date; quotations checked against the reading; the project's checkers run. | worked |
| later the same day | sibling key | PARES opened in a browser. The records of FRIAS,C.128 (D.1 to D.38) and of the three Villena series of letters (71, 51 and 13 records) name no second letter in cipher. | failed |
| later the same day | literature search | The record of the letter in PARES states the conditions of use: images of public-domain documents may be used without prior permission if the Ministry of Culture and the source are named. | worked |
| evening | verification | The four passages that the maintainers named at the merge of PR #5899 (2L.11-22, 3L.5-12, 3R.1-5, 4R.1-8): every cover compared again, enlarged, with clear examples of the same cover. No cover of the first copy changed. | worked |
| evening | transcription | 4L.17, second copy: a struck `toribio` and `SR` after `xaffo` had been left out. The second copy too has *sin que vea primero al Emperador*. | worked |
| evening | literature search | The phrases of these passages looked for in the texts behind the word model. "Andavan en hablas con la Princesa" stands in a letter of Fuensalida (Brussels, 22 November 1500), and *deservidores* at 64 places. | worked |
| evening | hypothesis | Another word looked for from the order of the initials and the sentence for the covers that still block these passages (`josepe`, `hitze`, `juan_gꝭ`, `datuu`, `?coꝭ`). None fits well enough, and they stay as they were. | failed |
| evening | reading | *puede* at 2L.12 and *escriben* at 3L.7; *hablas* (3L.5) and *deservidores* (4R.3) without a mark; two sentences cut in another way (3L.7, 3L.10). | worked |
| evening | literature search | The advice of 3R.1-5, that Chièvres take one of the greatest offices of Castile, compared with what came later: he was *contador mayor* from 1517 (Wikipedia). The biography of the Real Academia de la Historia could not be opened. | partial |
| evening | verification | The project's key replay (`docs/_replay.py`) tried, with an adapter by Qwen (local model). It has no class for a listed form of another length, so 227 words stay as unmarked differences; the adapter is not kept. Its list was compared with forms.tsv and the page: all 131 rows stand at their place, and two words given as clear text hold a cover. | partial |
| evening | reading | `galga` (1.19) is a cover, not *diga* in clear: now [?diga]. `adelicado` (4R.31) is *a* and the cover `delicado` *dos*. 4,336 of 4,677 words. | worked |
| evening | transcription | Letters of seven words in clear mended on the enlarged page (1.35, 2L.35, 3L.4, 3R.24, 3R.25, 4L.57, 4R.22). Eight more slips of the writer in words in clear listed in NOTES.md. The two copies of the repeated passage now agree in 846 signs, and 28 places differ. | worked |
