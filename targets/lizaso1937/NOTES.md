# lizaso1937: telegrams between the Basque Government and its London delegation, January-July 1937

**Status: read in part.** 226 telegrams and slips of one file in one dictionary code are written out in Spanish as sent and in English, with every hole and every value that rests on context marked; 220 of them contain code groups (six are in clear). Fifteen more telegrams, of 16-27 July 1937, are in a second code whose dictionary was photographed only as far as its first page: they are transcribed and not read (see Remaining gaps). The file holds 241 in all.

| Part | Code groups | Read without context values | Read with context values |
|---|---|---|---|
| images 1-70 (Jan-Apr 1937, 65 items) | 3,126 | 3,010 = 96.3% | 3,089 = 98.8% |
| images 71-274 (Apr-Jul 1937, 161 telegrams) | 11,580 | 11,046 = 95.4% | 11,399 = 98.4% |
| all, July code apart | 14,706 | 14,056 = 95.6% | 14,488 = 98.5% |
| July code (15 telegrams) | 878 | 0 | 0 |

`python3 count.py` makes this table from `groups.tsv`; `python3 count.py --per` writes `count_per_telegram.tsv`. A group is a code group of the telegram (clear words are not counted). "Without context" counts the dictionary entry counted on the page image, the grammar sheet, the two-letter table of the key file, the number table, the decipherer's pencil corrections of 1937 where they are clear, and the values that passed a frozen test. "With context" adds values chosen by sense. Our corrections of a group (47 in all) are never counted as read.

## Source
- Telegrams: Archivo Histórico de Euskadi (AHE), Gobierno Vasco, Presidencia, Delegaciones, Londres (José Ignacio de Lizaso), legajo 256-01; images 001_01033_00001-00274 on the archive's portal Badator (record 3429129). Most are Cable and Wireless forms received in London (office, number, word count, day and hour handed in at Bilbao, hour received, often the decipherer's pencil bars between groups); the outgoing ones are typed copies kept by the delegation.
- Key: AHE legajo 271-03 (Badator images 001_01059): a Spanish-English pocket dictionary with its pages renumbered in ink (the code book itself), the typed grammar sheet "685" (image 00013), the two-letter slide strip with its worked example "Antecede a cada grupo el nº 2; 20183-23265-23518=22900 EUZKADI" (images 00264-00265), a number table and a notebook of rules. The same legajo shows two more books, each photographed only to its first page: a blue cloth pocket volume marked in pencil "Euzkadi London / Clave 'Triunfo'", first page headed "DICCIONARIO ESPAÑOL-ALEMÁN", ink page 151, German in Gothic type, A to Abarcadura (images 00255-00259), with its sheet of names, grammar pages and letter table (images 00266-00268); and a Garnier Spanish-English pocket dictionary, first page inked 204, with a slip "Londres con: París, Bayona, Barcelona" (images 00260-00263).
- Images are not reproduced here. The AHE's reproduction form for private use ("SOLICITUD REPRODUCCION PRIVADA", euskadi.eus, copy saved 22 Dec 2026) says: "Se autoriza la reproducción para uso privado", and any other use of the images needs the prior written permission of the Dirección del Sistema de Archivo. We cite image numbers only; transcriptions, readings and translations are ours.

## How the cipher works
A five-figure group is a dictionary entry: the first three figures are the ink page number, the last two the entry on that page, counted down the page. Groups 685NN are the typed grammar sheet: 68501-68506 the persons (yo, usted, él, nosotros, vosotros, ellos) put before a verb in the present, 68507-68512 the "pasado próximo" (yo he ido, he comprado), 68513-68518 the "pasado lejano" (fui, compré), 68519-68524 the future, then the imperatives, the participle (68529), a mark that is the gerund or the plural (68530), the plural (68531) and EUZKADI (68532). A group 2AABB spells two letters from the slide strip in the key file, three two-figure numbers for each letter (00 = nothing). A group 1MMNN with MM = NN + 9 is entry NN of a numbered list of names and offices that is not in the file. Numbers are sent as letters, R followed by the notebook's number table reversed (A = 0 ... J = 1, with fraction letters for decimals): the reversal is ours, inferred from numbers the telegrams repeat in clear. Clear words are mixed in. The clerk often takes the nearest headword (Ancianidad for ancianos, Mentado as the suffix -mente).

One line of the cable of 29 April 1937 (T059), as received:

| Group | Key | Reading |
|---|---|---|
| 39125 | p. 391, entry 25: Ayer | ayer |
| 22312 20108 22813 22435 | letter strip: GU ER NI CA | GUERNICA |
| 68702 | p. 687, entry 02: Hoy | hoy |
| 22335 20318 24900 43118 | GA LD A + p. 431, entry 18: Cano | GALDÁCANO |
| 68530 69803 | gerund + Incendiar | incendiando |
| 80622 | Parte | parte |
| 84609 | p. 846, entry 09: Prurito | [pueblo]: 84619 Pueblo is one figure off; our correction, not counted |

"Ayer Guernica, hoy Galdácano, incendiando parte [pueblo]": yesterday Guernica, today Galdácano, setting fire to part of the [town].

## Files
- `transcription_1937-MM.txt`: the groups as on the forms, by month; `transcription_1937-07_second_code.txt` for July.
- `decryption_1937-MM.txt`: the key's output group by group, unedited, with marks for the class of each value.
- `reading_1937-MM.md`: Spanish as the code gives it. `translation_1937-MM.md`: English, same holes, with notes.
- `telegrams.tsv`: one row per telegram (date, form, from, to, counts, gist). `groups.tsv`: every group with its value and class. `key_values_used.tsv`: every value used. `count.py`.
- Marks: plain = key or tested value; `word*` = context; `[?]` = one unread group; `[NN]` = unread list entry NN; `[word]` = ours (supplied or corrected, never counted); CAPITALS = spelled or in clear.

## What was happening
Every statement here comes from the telegrams unless a source is named.
- The Basque Government of José Antonio Aguirre kept a delegation in London from the first months of the war, led by José Ignacio de Lizaso, a wealthy San Sebastián man sent because he spoke English ("adinerado donostiarra ... debido a que sabía hablar inglés": J. C. Jiménez de Aberásturi, "Irujo en Londres", *Vasconia* 32, 2002, p. 101). The delegation worked from the Spanish Embassy (forms addressed c/o 24 Belgrave Square; "Spanish Embassy. Official Account"), beside Ambassador Pablo de Azcárate (list 13, "AZKARATE Embajador", T058).
- January-March 1937: propaganda (Steer of *The Times*, Noel-Baker, the Wright press firm, Catholic periodicals, Aguirre's speech and Cardinal Gomá's letter, T007, T014, T067), money troubles of the delegation (T008, T017), the Banco de Bilbao's branches abroad (T013, T048, T081, T084, T089), searchlights, generators, binoculars and aircraft for Bilbao's defence (T001-T003, T023, T028, T040-T043), Irish contacts (Peadar O'Donnell, Dulanty; the telegram of 29 January, b1-T6 in `telegrams.tsv`, and T014), the Non-Intervention Committee (T045), and on 26 February a request from Lord Redesdale's family about Jessica Mitford, who had gone to Bilbao with Esmond Romilly (T024).
- April-June 1937: the blockade of Bilbao (the Thorpehall, T055; the Seven Seas Spray "broke the blockade", T097), tankers for the petroleum monopoly CAMPSA (García, Captain Gobeo), food, coal and ore shipments and charters (Gamboa, Marina Civil, Blázquez, Sota), Guernica and Galdácano (T059), the plan of Leah Manning for 4,000 children (T062; her papers, Carlisle Archive Centre DROB, Accn H15988, transcribed by Gerald Hoare, basquechildren.org), the evacuated children in England, typhoid among them (T109; typhoid at the camp was raised in the House of Commons from 7 June 1937, Hansard), Guernica pamphlets in English and Basque (T121), ships sent to Leningrad (T112, T116, T120), and a band of txistularis for the children (T138).
- From 8 July 1937 the forms are headed Santander (T190): Bilbao had fallen and the government had moved west (Bilbao fell on 19 June 1937 by the standard histories; the date is not in the file and was not checked here). Santander used the first code until at least 18 July (T228) and the second code from 16 July (T229): the two overlap.

## Who read this before us
- The recipients in 1937: the delegation's decipherer drew pencil bars between groups on most received forms, corrected groups in pencil (T062: 85318 to 85328 Rapidez, 93022 to 93032 Tiempo; also T149 and T155, and a less clear mark on T147, counted as context), circled a slip in T057 and left a grey pencil decipherment on T036. Ink entry numbers in the dictionary are the clerks'.
- The substance of several telegrams was public in 1937: the request for naval protection of the evacuation (Eden in the Commons, 3 May 1937, Hansard vol. 323), the raids on Guernica and Galdácano (*The Times*, 30 April 1937), typhoid among the children (Hansard, 7 and 10 June 1937), Manning's plan (her papers).
- We have found no printed text of any telegram and no earlier decipherment of the file. Not seen: Gregorio Arrien, *¡Salvad a los niños!* (Sabino Arana Fundazioa, 2014, 902 pp., now an e-book), which used the London delegation's papers and may quote these cables; G. L. Steer, *The Tree of Gernika* (1938); Southworth beyond snippets; Aguirre's report to the Republic; the Basque papers *Euzkadi*, *Eguna*, *Euzko Deya*; British and French diplomatic documents; Azcárate's memoirs; Legarreta; the Trades Union Congress memoranda of interviews with Lizaso, May 1937 (Modern Records Centre, Warwick; catalogue records only). Say nothing is "first" until Arrien has been seen.
- Our own earlier work: merge v2 of 5 December 2026 (images 1-70, not posted) is the base of the January-April readings, updated here with the values of 22 December.

## Tests, and their weak spots
Frozen before any group of images 71-274 was decoded (`FROZEN_TEST.md`, sha256 and an RFC 3161 timestamp in the working folder), each run once.
- A. The 1MMNN groups are one numbered list with MM = NN + 9: 549 of 593 groups (92.6%; 98.0% outside the July images); pass mark 90%. Weak spot: it tests the form of the numbers, not their values.
- B. Values of twelve list numbers, judged blind from the masked sentences by an agent that had not seen the table: 9 of 10 testable numbers agree (pass mark 70%). París (69) was missed (the judge chose Londres), so [69] stays a hole everywhere. Weak spots: the judge saw the other masked numbers as blanks in the same window, so neighbouring blanks were visible; and a word repeated in the window (the same name or office in a twin cable) could be recognised. The judge was an AI agent judging by sense: this is not a key sheet. Independent support for the list's alphabetical order: the July key sheet (legajo 271-03, images 00267-00268) lists the same names in the same order.
- C. 89330 = se (page 893 is missing): 97 of 98 places (pass mark 80%). Same weak spots as B.
- E. The two-letter table, rebuilt from the telegrams before the test: rank 1,000 of 1,000 against permuted tables; 94.6% of the held-out letter groups covered outside July. The table is also in the key file (the slide strip, images 00264-00265), which the second check found after the tests: it agrees with all 64 cells of the rebuilt table and with the 12 cells we had filled by sense, so the letter groups are counted as read by the key.
- F. No clear copy of a coded telegram was found in the held-out images, so no dictionary lookup could be checked against a clear text. The only checks of that kind are the 1937 decipherer's two pencil corrections, which agree with our dictionary, and the clerks' ink entry numbers.
- T141-T234 were written out by a second agent under the same rules, T059-T140 and the first part by the first; both passed a script that checks that every unread group has its hole and every context value its star.
- An independent agent copied T057, T059, T061 and T062 blind (476 groups, no difference) and looked up every group of T059 and T062 on the page images (no wrong lookup); its fixes are applied.

## Transcription doubts
- Groups with a figure lost in a punch hole or unprinted are open, unless the run makes the figure certain in kind (a two-letter group: _4868 = 24868 ON in THURSTON, _5731 = 25731 CH in CHAMBERY, _1605 = 21605 OA in OAKGROVD; _8524 in T060 from the twin cable T061): these are context, starred.
- 47 groups are corrected by us, each named in the notes of its telegram and in `groups.tsv` (class `ours`): a neighbouring entry or one figure off. An independent check looked at all 47 on the image: in 46 the tape, typed copy or handwritten sheet has the figures as we copied them, so the slip is in the telegram as sent, received or drafted. One is undecided: T158, image 211R, 68324, whose second figure is written over (8, 9 or 2; if 2, it is 62324 Evacuación as sent). The 1937 reader ringed 73112 in T057 and pencilled a 4 above 84611 in T159.
- T176: the group copied 88820 is rewritten on the sheet, a 5 and a 3 over the first two figures: 53820 Desconcertar ("noticias desconcertantes"), seen by two agents.
- Overtyped or retouched figures on the typed copies are listed in the notes of each telegram; letter groups typed over with X and struck groups are not counted.

## Remaining gaps
- **The July telegrams (T214-T227, T229; 878 groups, 16-27 July 1937, from Santander).** They use a second book code, "Clave Triunfo": a Spanish-German pocket dictionary renumbered in ink from page 151, with a sheet of names, grammar pages and a letter table (legajo 271-03, images 00255-00259 and 00266-00268). Only the book's cover, flyleaf and first page were photographed, so ordinary words cannot be looked up. The book is Arthur Enenkel's *Diccionario español-alemán y alemán-español* (Paris, Garnier Hermanos): its first page is the same setting of type as page 1 of the 1891 printing scanned by Google Books from a Harvard copy (id hv4aAAAAYAAJ, free full view), line for line, with the same column ends; the 1937 copy is a later printing from the same plates (its half-title has ALEMÁN with an accent, the 1891 one ALEMAN). So the July telegrams can be read from that scan once the inked page numbering (151 = printed page 1) is written down and tested on the telegrams; that work has not been done here. Blocker until then: our own work, with the caveat that later printings may differ from 1891 in places.
- **Six dictionary pages are not in the scan:** 474 and 476 (Condigno to Congregación), 684 and 686 (Homicida to Hotel), 892 and 893 (Salvo to Seca), where the alphabet breaks. Their words are open or context (13 groups open). Blocker: those pages, or another copy of the same pocket dictionary. The clerk's ink numbers skip elsewhere without a break in the alphabet (481, 648-649, and past 985, the last page): groups on such numbers (16) and groups whose entry runs past the last entry of its page (22) are slips or another use, not missing pages; they are open.
- **The numbered list of names** is not in the file: list numbers not tested are context ([24] Lizaso, [14] Gamboa, [17] Hacienda, [18] Industria, [26] Marina Civil and others) or holes ([69], [71], [50], [10], [11], [12] and others). Blocker: the list itself.
- **The second letter alphabet** of February 1937 (CAMPSA, GARCIA, BLIX, LORD REDESDALE ...) is not in the key file; rebuilt from context, starred.
- Letter groups in an alphabet we cannot read (ZTWCTQEZ, ZTAGKRHD, ZJHTXNDA and others), and a few dictionary words that fit nothing and are left as sent (Risco, Lazo, Gamella, Pocero, Mulato and others, each noted).
- First sheets missing for T040 and T140.
- Prior work: Arrien 2014 and the other works listed above not seen.
