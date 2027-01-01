# lizaso1937: telegrams between the Basque Government and its London delegation, January-July 1937

**Status: read.** Since 30 December 2026 14,487 of 14,706 code groups (98.5%), every month at 98% or more, with the printed list of names and the second letter alphabet of the time (last section; the tables and tests before it are those of 23 December). 226 telegrams and slips of one file in one dictionary code are written out in Spanish as sent and in English, with every hole and every value that rests on context marked; 220 of them contain code groups (six are in clear). Fifteen more telegrams of the same file, of 16-27 July 1937, are in a second code on another dictionary; they have their own folder, [`../lizaso1937b/`](../lizaso1937b/NOTES.md) (decoded, not read), and are in no count here. The file holds 241 in all.

| Part | Code groups | Read without tested or context values | Read without context values | Read with context values |
|---|---|---|---|---|
| images 1-70 (Jan-Apr 1937, 65 items) | 3,126 | 2,958 = 94.6% | 3,010 = 96.3% | 3,089 = 98.8% |
| images 71-274 (Apr-Jul 1937, 161 telegrams) | 11,580 | 10,758 = 92.9% | 11,046 = 95.4% | 11,399 = 98.4% |
| **all** | **14,706** | **13,716 = 93.3%** | **14,056 = 95.6%** | **14,488 = 98.5%** |
| January | 342 | 332 = 97.1% | 337 = 98.5% | 341 = 99.7% |
| February | 1,207 | 1,132 = 93.8% | 1,141 = 94.5% | 1,191 = 98.7% |
| March | 1,090 | 1,026 = 94.1% | 1,054 = 96.7% | 1,075 = 98.6% |
| April | 959 | 917 = 95.6% | 936 = 97.6% | 944 = 98.4% |
| May | 2,161 | 2,014 = 93.2% | 2,068 = 95.7% | 2,117 = 98.0% |
| June | 5,612 | 5,244 = 93.4% | 5,375 = 95.8% | 5,542 = 98.8% |
| July | 3,335 | 3,051 = 91.5% | 3,145 = 94.3% | 3,278 = 98.3% |

The main count is the one without context values. It includes 340 groups whose value we added and then tested (220 numbers of the list of names, test B below; 120 places of 89330 = se, test C). The column before it leaves those 340 out: they count as not read there.

`python3 count.py` makes this table from `groups.tsv`; `python3 count.py --per` also writes `count_per_telegram.tsv`. A group is a code group of the telegram (clear words are not counted). "Without context" counts the dictionary entry counted on the page image, the grammar sheet, the two-letter table of the key file, the number table, the decipherer's pencil corrections of 1937 where they are clear, and the values that passed a frozen test. "With context" adds values chosen by sense. Our corrections of a group (47 in all) are never counted as read.

## Source
- Telegrams: Archivo Histórico de Euskadi (AHE), Gobierno Vasco, Presidencia, Delegaciones, Londres (José Ignacio de Lizaso), legajo 256-01; images 001_01033_00001-00274 on the archive's portal Badator (record 3429129). Most are Cable and Wireless forms received in London (office, number, word count, day and hour handed in at Bilbao, hour received, often the decipherer's pencil bars between groups); the outgoing ones are typed copies kept by the delegation.
- Key: AHE legajo 271-03 (Badator images 001_01059): a Spanish-English pocket dictionary with its pages renumbered in ink (the code book itself), the typed grammar sheet "685" (image 00013), the two-letter slide strip with its worked example "Antecede a cada grupo el nº 2; 20183-23265-23518=22900 EUZKADI" (images 00264-00265), a number table and a notebook of rules. The same legajo shows two more books, each photographed only to its first page: a Spanish-German pocket dictionary marked "Euzkadi London / Clave 'Triunfo'", the book of the second code, with its key sheets (images 00255-00259 and 00266-00268; see `../lizaso1937b/`); and a Garnier Spanish-English pocket dictionary, first page inked 204, with a slip "Londres con: París, Bayona, Barcelona" (images 00260-00263).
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
- `transcription_1937-MM.txt`: the groups as on the forms, by month.
- `decryption_1937-MM.txt`: the key's output group by group, unedited, with marks for the class of each value.
- `reading_1937-MM.md`: Spanish as the code gives it. `translation_1937-MM.md`: English, same holes, with notes.
- `telegrams.tsv`: one row per telegram; T214-T227 and T229 are in `../lizaso1937b/`, under the same numbers (date, form, from, to, counts, gist). `groups.tsv`: every group with its value and class. `key_values_used.tsv`: every value used. `count.py`.
- Marks: plain = key or tested value; `word*` = context; `[?]` = one unread group; `[NN]` = unread list entry NN; `[word]` = ours (supplied or corrected, never counted); CAPITALS = spelled or in clear.

## What was happening
Every statement here comes from the telegrams unless a source is named.
- The Basque Government of José Antonio Aguirre kept a delegation in London from the first months of the war, led by José Ignacio de Lizaso, a wealthy San Sebastián man sent because he spoke English ("adinerado donostiarra ... debido a que sabía hablar inglés": J. C. Jiménez de Aberásturi, "Irujo en Londres", *Vasconia* 32, 2002, p. 101). The delegation worked from the Spanish Embassy (forms addressed c/o 24 Belgrave Square; "Spanish Embassy. Official Account"), beside Ambassador Pablo de Azcárate (list 13, "AZKARATE Embajador", T058).
- January-March 1937: propaganda (Steer of *The Times*, Noel-Baker, the Wright press firm, Catholic periodicals, Aguirre's speech and Cardinal Gomá's letter, T007, T014, T067), money troubles of the delegation (T008, T017), the Banco de Bilbao's branches abroad (T013, T048, T081, T084, T089), searchlights, generators, binoculars and aircraft for Bilbao's defence (T001-T003, T023, T028, T040-T043), Irish contacts (Peadar O'Donnell, Dulanty; the telegram of 29 January, b1-T6 in `telegrams.tsv`, and T014), the Non-Intervention Committee (T045), and on 26 February a request from Lord Redesdale's family about Jessica Mitford, who had gone to Bilbao with Esmond Romilly (T024).
- April-June 1937: the blockade of Bilbao (the Thorpehall, T055; the Seven Seas Spray "broke the blockade", T097), tankers for the petroleum monopoly CAMPSA (García, Captain Gobeo), food, coal and ore shipments and charters (Gamboa, Marina Civil, Blázquez, Sota), Guernica and Galdácano (T059), the plan of Leah Manning for 4,000 children (T062; her papers, Carlisle Archive Centre DROB, Accn H15988, transcribed by Gerald Hoare, basquechildren.org), the evacuated children in England, typhoid among them (T109; typhoid at the camp was raised in the House of Commons from 7 June 1937, Hansard), Guernica pamphlets in English and Basque (T121), ships sent to Leningrad (T112, T116, T120), and a band of txistularis for the children (T138).
- From 8 July 1937 the cables come from Santander (T190): Bilbao had fallen and the government had moved west (Bilbao fell on 19 June 1937 by the standard histories; the date is not in the file and was not checked here). Santander used the first code until at least 18 July (T228); the second code (`../lizaso1937b/`) appears from 16 July (T229), so the two overlap.

## Who read this before us
- The recipients in 1937: the delegation's decipherer drew pencil bars between groups on most received forms, corrected groups in pencil (T062: 85318 to 85328 Rapidez, 93022 to 93032 Tiempo; also T149 and T155, and a less clear mark on T147, counted as context), circled a slip in T057 and left a grey pencil decipherment on T036. Ink entry numbers in the dictionary are the clerks'.
- The substance of several telegrams was public in 1937: the request for naval protection of the evacuation (Eden in the Commons, 3 May 1937, Hansard vol. 323), the raids on Guernica and Galdácano (*The Times*, 30 April 1937), typhoid among the children (Hansard, 7 and 10 June 1937), Manning's plan (her papers).
- We have found no printed text of any telegram and no earlier decipherment of the file. Not seen: Gregorio Arrien, *¡Salvad a los niños!* (Sabino Arana Fundazioa, 2014, 902 pp., now an e-book), which used the London delegation's papers and may quote these cables; G. L. Steer, *The Tree of Gernika* (1938); Southworth beyond snippets; Aguirre's report to the Republic; the Basque papers *Euzkadi*, *Eguna*, *Euzko Deya*; British and French diplomatic documents; Azcárate's memoirs; Legarreta; the Trades Union Congress memoranda of interviews with Lizaso, May 1937 (Modern Records Centre, Warwick; catalogue records only). Say nothing is "first" until Arrien has been seen.
- Our own earlier work: merge v2 of 5 December 2026 (images 1-70, not posted) is the base of the January-April readings, updated here with the values of 22 December.

## Tests, and their weak spots
Frozen before any group of images 71-274 was decoded (`FROZEN_TEST.md`, sha256 and an RFC 3161 timestamp in the working folder), each run once.
- A. The 1MMNN groups are one numbered list with MM = NN + 9: 549 of 593 groups (92.6%); pass mark 90%. The test ran on all of images 71-274, before we knew that some of the telegrams there use a second code: 37 of the 44 misses are groups of the fifteen telegrams now in `../lizaso1937b/`, where the rule does not apply. Without them it is 549 of 556 (98.7%). Weak spot: it tests the form of the numbers, not their values.
- B. Values of twelve list numbers, judged blind from the masked sentences by an agent that had not seen the table: 9 of 10 testable numbers agree (pass mark 70%). París (69) was missed (the judge chose Londres), so [69] stays a hole everywhere. Weak spots: the judge saw the other masked numbers as blanks in the same window, so neighbouring blanks were visible; and a word repeated in the window (the same name or office in a twin cable) could be recognised. The judge was an AI agent judging by sense: this is not a key sheet. Independent support for the list's alphabetical order: the key sheet of the second code (legajo 271-03, images 00267-00268; `../lizaso1937b/key.tsv`) lists the same names in the same order.
- C. 89330 = se (page 893 is missing): 97 of 98 places (pass mark 80%). Same weak spots as B.
- E. The two-letter table, rebuilt from the telegrams before the test: rank 1,000 of 1,000 against permuted tables; 94.6% of the held-out letter groups covered outside images 256-270 (93.5% with them; most of those images are in the second code). The table is also in the key file (the slide strip, images 00264-00265), which the second check found after the tests: it agrees with all 64 cells of the rebuilt table and with the 12 cells we had filled by sense, so the letter groups are counted as read by the key.
- F. No clear copy of a coded telegram was found in the held-out images, so no dictionary lookup could be checked against a clear text. The only checks of that kind are the 1937 decipherer's two pencil corrections, which agree with our dictionary, and the clerks' ink entry numbers.
- T141-T234 were written out by a second agent under the same rules, T059-T140 and the first part by the first; both passed a script that checks that every unread group has its hole and every context value its star.
- An independent agent copied T057, T059, T061 and T062 blind (476 groups, no difference) and looked up every group of T059 and T062 on the page images (no wrong lookup); its fixes are applied.

## Transcription doubts
- groups with a figure lost in a punch hole or unprinted (marked `_` in `groups.tsv`) - read: open, unless the run makes the figure certain in kind (a two-letter group: _4868 = 24868 ON in THURSTON, _5731 = 25731 CH in CHAMBERY, _1605 = 21605 OA in OAKGROVD; _8524 in T060 from the twin cable T061); checked: image, decode, transcription; those are context, starred, and not counted.
- the 47 groups corrected by us (named in the notes of each telegram and in `groups.tsv`, class `ours`) - read: a neighbouring entry, or one figure off; checked: image, decode, transcription; an independent check looked at all 47 on the image: in 46 the tape, typed copy or handwritten sheet has the figures as we copied them, so the slip is in the telegram as sent, received or drafted. The 1937 reader ringed 73112 in T057 and pencilled a 4 above 84611 in T159.
- 68324 (T158, image 211R; one of the 47) - read: 68324; checked: image, decode, transcription; the second figure is written over (8, 9 or 2; if 2, it is 62324 Evacuación as sent); undecided.
- 88820 (T176) - read: 53820 Desconcertar ("noticias desconcertantes"); checked: image, decode, transcription; a 5 and a 3 are written over the first two figures, seen by two agents.
- overtyped or retouched figures on the typed copies - read: as listed in the notes of each telegram; checked: image, decode, transcription; letter groups typed over with X and struck groups are not counted.

## AHE 0001/027940 f. 29, received at Bayonne on 1 February 1937

Three passes by Brice Dudout, with AI agents, on one telegram in this code: `dudout/f29` (#5693), `dudout/f29b` (#5699) and `dudout/f29c` (#5729). The last one gives the state: 16 of 21 words by the key alone. f. 28 is probably its clear text, but the test fixed beforehand was not met. Decoded, not read; not in the counts above.

## Remaining gaps

Since 30 December 2026 (219 groups are not counted: 80 by context, 47 corrected, 92 open):
- Five dictionary pages and most of the sixth (474, 476, 684, 686, 892, 893) - blocker: no-key-material; 89330 *se* and 89321 *satisfacer* on page 893 are settled.
- Slips, lost figures, ten groups 1xxxx that do not fit the list, and letter groups that give no word (ZTWCTQEZ, ZTAGKRHD, ZJHTXNDA and others) - blocker: needs-physical-access; only another copy of the telegrams would settle them.

As they stood on 23 December 2026:
650 of the 14,706 code groups are not counted as read: 432 have a value by context only, 47 are corrected by us, 171 are open.
- **The numbered list of names** is not in the file: 296 groups have a value by context ([24] Lizaso, [14] Gamboa, [17] Hacienda, [18] Industria, [26] Marina Civil and others) and 88 are holes or do not fit the list's form ([69], [71], [50], [10], [11], [12] and others) - blocker: no-key-material; the list itself.
- **Six dictionary pages are not in the scan:** 474 and 476 (Condigno to Congregación), 684 and 686 (Homicida to Hotel), 892 and 893 (Salvo to Seca), where the alphabet breaks. Their words are open (13 groups) or context - blocker: no-key-material; those pages, or another copy of the same pocket dictionary. The clerk's ink numbers skip elsewhere without a break in the alphabet (481, 648-649, and past 985, the last page).
- **The second letter alphabet** of February 1937 (CAMPSA, GARCIA, BLIX, LORD REDESDALE ...) is not in the key file; rebuilt from context, starred. A few letter groups are in an alphabet we cannot read (ZTWCTQEZ, ZTAGKRHD, ZJHTXNDA and others) - blocker: no-key-material; the table for these groups.
- **Slips and lost figures:** the 47 groups we corrected, 16 groups on ink numbers no page carries, 22 whose entry runs past the last entry of its page, and the groups with a figure lost - blocker: needs-physical-access; the forms show them as copied, and only another copy of the telegrams (Bilbao's, say) would settle them; none is in the file.

Context, not reading gaps: the first sheets of T040 and T140 are missing from the file. A few dictionary words fit nothing and are left as sent (Risco, Lazo, Gamella, Pocero, Mulato and others, each noted). Arrien 2014 and the other works listed above were not seen.

## Escalation
- [x] siblings: the whole file was gone through (images 1-274, 241 telegrams and slips); the fifteen in the second code are in `../lizaso1937b/`.
- [x] clear-pages: no clear copy of a coded telegram was found; the pencil decipherment on T036 and the pencil corrections of 1937 were used where they are clear.
- [x] known-keys: the code book itself, sheet 685, the letter strip and the number table of legajo 271-03; the two other books there are photographed only to their first page.
- [x] print: Hansard, *The Times* and Manning's papers give the substance of several telegrams, none prints one; the works not seen are listed under "Who read this before us".
- [x] key-rebuild: the list of names rebuilt from the telegrams and tested (test B), 89330 = se (test C), the letter table (test E, then found in the key file).
- [x] retry: January-April read again with the values of 22 December 2026; all 47 corrected groups looked at again on the image.

## 30 December 2026: the printed list, the second alphabet, two clear copies (issue #5428, Craig Vander Galien)

Craig Vander Galien found what the notes above call missing, in the same legajo 271-03, after the last image used here (268):

- Images 281-282: "Entidades y personas con su equivalencia de clave" and "Poblaciones y su equivalencia en clave", 85 typed names and four in pencil,
  stamped "Gabinete Criptográfico, Presidencia". This is the 1MMNN list: [list_1MMNN.tsv](vandergalien_2026-12/list_1MMNN.tsv). Mikel García Larragan had published the first
  page of it on 22 October 2026 (post CDXXVI of his blog, as cited in the issue).
- Image 287: "Modificaciones a la clave desde primero febrero 1937", with the second letter alphabet (first letter Z), the reversed number table, and the new
  use of 68530, 68531 and 68532: [key_second_alphabet.tsv](vandergalien_2026-12/key_second_alphabet.tsv). Image 288 is the letter of 17 February 1937, signed Ángel de Gondra,
  that sends the list to London.
- Two radiograms of January 1937 in the same code, from Bayonne, that lie next to their clear copies: AHE 0001/027940, images 9-10 (*No se comprometen*:
  89330 = *se*) and 0001/027942, images 42-43 (*debemos satisfacer*: 89321 = *satisfacer*).

The contributor sent the list with its image numbers and the two pairs, and did not count the London telegrams again. The review did (an AI agent): it copied both
sheets from the public images, looked at both clear copies, and ran the sheets over `groups.tsv` ([recount.py](vandergalien_2026-12/recount.py), [result](vandergalien_2026-12/recount.txt),
[every changed group](vandergalien_2026-12/recount_changes.tsv)). Not one of the names found by context or test goes against the sheets. Of the 52 letter groups that had been read by
context with the rebuilt alphabet, the sheet gives 51; the other, ZXKQWZEWAM in T027, comes out as *iroscope*. One open group is new: ZTWCJWC in T083 is LONDON.

| month | code groups | read | share | before |
|---|---|---|---|---|
| January | 342 | 342 | 100% | 98.5% |
| February | 1,207 | 1,183 | 98.0% | 94.5% |
| March | 1,090 | 1,072 | 98.3% | 96.7% |
| April | 959 | 944 | 98.4% | 97.6% |
| May | 2,161 | 2,130 | 98.6% | 95.7% |
| June | 5,612 | 5,544 | 98.8% | 95.8% |
| July | 3,335 | 3,272 | 98.1% | 94.3% |
| **all** | **14,706** | **14,487** | **98.5%** | 95.6% |

By single telegram 201 of 220 are at 95% or more, 13 are short with one or two holes, and six are at 87 to 94%: T018, T085, T154, T155, T192, T193.
In the readings and translations the names now stand in place of the bare numbers, marked °: 78 open groups in all. Paris (17869), which test B had missed, is on
the list. `groups.tsv`, `count.py`, the decryption files and the notes under each telegram are unchanged.

**One more text: catalogue 4568.** The radiogram that Bilbao sent to Bayonne, received on 25 and 26 March 1937 (AHE 0001/027943, image 3), is in this code:
[groups](vandergalien_2026-12/transcription_4568.txt), [words](vandergalien_2026-12/words_4568.tsv), [reading](vandergalien_2026-12/reading_4568.md), [English](vandergalien_2026-12/translation_4568.md). "Tan pronto reciban alcanfo[r]
de París embarquen en [?motores] a ésta." 16 of 18 groups and 10 of 12 words are exact, with two holes: read by the rule for short texts. The sheet has a clear
report below it: sixteen boxes of camphor were shipped to Bilbao that day in the *Txindor*.

No person has checked the images or the texts.
