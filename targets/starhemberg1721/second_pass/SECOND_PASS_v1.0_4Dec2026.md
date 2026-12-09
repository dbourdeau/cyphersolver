# Starhemberg to Riva 1720-21: declared second pass (v1.0, 4 Dec 2026)

Status: SECOND PASS, not the figure of record. The frozen transcriptions, `key.tsv` (K21), `units.tsv` and
`counts.txt` upstream are unchanged. Each rule below needs the maintainer's acceptance before any figure built on it
can replace the record. Made by Claude (Anthropic) for Malcolm McBratney, from the upstream files fetched by plain GET
on 4 Dec 2026 and the full-resolution Estense images (record ids: `IDS_v1.0_4Dec2026.md`).

## Key rules (each needs acceptance)

| rule | statement | evidence | units it changes |
|---|---|---|---|
| R1 | The double stroke `"` after a group doubles that consonant. | Period glosses: 6 of 9 glossed words with the mark show the double letter (permissione, arrivato, sotto, fosse, raggionamenti, condotta); 2 show a single letter (esempi, the unfinished "e vel"); 1 gives another form (potra). The words need the double in every place (ziffere, spesso, essempi, quelli, vantaggi, parecchio, permissione, arrivato, sotto, fosse, raggionamenti, condotta, toccante; also potrebbe, where upstream counts 11" as "not in the key"). | 13 marks: 2 + 3 + 8 (counts.txt "doubling mark") |
| R2 | 20 has a second value, q (e stays). | Period gloss "qui" over 20 5 3 (1v.L1). Table order: 20 is the tenth consonant of the run b c d f g l m n p q from 11 and the second vowel of the tens 10 20 30 40 50. Context decides each 20: q before 5/50 (u) in qui, quelli; e elsewhere (verso, essempi, tenore, Re, parte, corte, Conte, sere). | 17r.L5:5, 17r.L6:11, 1r.L18:4, 1v.L1:1 |
| R3 | Code values given by a period gloss apply where the same code stands without a gloss: 89 che, 80 quest-, 108 Hoffman, 11 b. | Glosses (CODE_VALUES_v1.0): 89 three times, 80 twice (questo, questa), 108 once, 11 once (Borosini). Same cipher, same writer, same correspondence. | 17r.L5:10, 17r.L8:1, 1v.L8:6, 1r.L20:12 |
| R4 | 24 = z (t in -tione/-tia spellings). | Gloss "nazione" (1v.L12, z) beside "notitia" and "divot." (t); 24 is the last consonant of the run (z). | 13v.L2:5 ("ziffere"; downgraded upstream) |
| R5 | The cross `+` = h. | By sense: "non hà suo parecchio in tutta Europa" (has no equal in all Europe); parecchio from Latin pariculus (equal); h has no place in the run b c d f g l m n p q r s t z. One occurrence; the archaic sense "equal" is from memory of the Crusca, not checked here. | 1r.L12:9 (`#` upstream) |
| R6 | Transcription doubts settled at full scale (one reader). | 1r.L16:4 is a clear 21; 1r.L18:13 is 22 (retraced); 1v.L2:8 is 63. Also seen: 1r.L19:10 is 2 (not 21: a writer's slip, the word stays open); 1v.L1:11 is 236. | changes no word count |

The list of unit resolutions is `pass2_units_v1.0_4Dec2026.tsv`. R1 applies to every unit marked `doubling_mark=yes` in upstream `units.tsv`.

## Emendations (every one; none counts as read)

| letter | place | as written | read as | why | counted |
|---|---|---|---|---|---|
| 31 May | 17r.L6:12 | 23 (t) | u | acquistati wants u after q | hole |
| 31 May | 17r.L3:9 | 12 (c) | (stray) | divotione; the word is given by the gloss "divot.e" | read by gloss |
| 31 May | 17r.L1:4-7 | 22 2 21 20 : | Ser[enissimo] | writer's abbreviation with colon; gloss "sēre" | read by gloss |
| 14 Jun | 1r.L16:3-4 | 21 21 | r | "perrmissione"; gloss "permissione" | read by gloss |
| 14 Jun | 1r.L19:10 | 2 | r (21) | servi[r]ò | hole |
| 14 Jun | 1v.L3:8-9 | 4 40 (o o) | o | Sap[o]orin, one o too many for Saint-Saphorin | hole |
| 14 Jun | 1v.L17:1-2 | 13 16 (d l) | d[e]l | letter supplied | hole |

## Second-pass readings (asterisks = cipher; [..] = open or supplied; clear text as upstream)

21 Dec 1720 (13v): *Lei continui* di *scrivermi in ziffere spesso.*

31 May 1721 (17r): ... Nel resto *suo Ser[enissimo] Duca fa* bene *di continuare* la sua *divotion[e] verso l'August[a] Casa d'Austria*, tanto più che *gli essempi* mostrano che *quelli che* sono *stati fedeli* à quella hanno *ac[q][u]istati* grandissimi *vantaggi*. Al mio arrivo le potrò dir di più sopra *questo punto*. Fra tanto sono ...

14 Jun 1721 (1r-1v, cipher passages only, in order): *Borosini* ... *il tenore* e non hà *suo parecchio* in tutta Europa ... *nel nome del Re o* al meno della compagnia ... *permissione* ... *scrivermi* ... *che io* faccia *qui [59] [9]ropositione*. Quanto *a me* servi*[r]ò* volontieri il detto *sig. il tenore Borosini* ... dar*mi* ... *qui arrivato [236] un certo signore Colman et star sotto il St. Sap[o]orin*. M'è venuto in *pensieri che questo potrebbe essere il* figliuolo *di [62] Hoffman* ... *nome* ... *notitia sincera* ... *lo fosse* ... *al sig. Hoffman* ... *darmi parte di* tutti *li ragionamenti* tanto *della corte* quanto *della nazione che si fan*no sopra la *condotta di questa corte toccan*te *il sig. Cnigt*, e come l'un e l'altro *ne [85]tento* ... *d[e]l Conte [301]*.

## Counts

Rerun from the target folder: `python3 second_pass/count_words.py units.tsv second_pass/words_v1.0_4Dec2026.tsv second_pass/pass2_units_v1.0_4Dec2026.tsv second_pass/COUNTS_WORDS_v1.0_4Dec2026.txt` (standard library; it also checks that the 426 units of `units.tsv` fall in exactly one word each).

In cipher words (script `count_words.py`, output `COUNTS_WORDS_v1.0_4Dec2026.txt`):

| letter | words | W0: record in words | W1: second pass | bar | verdict W1 |
|---|---|---|---|---|---|
| 21 Dec 1720 | 6 | 4 read, 2 holes (4 + 2 = 6) | 6 read, 0 holes | under 40 words: at most 2 holes | READ (W0 already meets it) |
| 31 May 1721 | 21 | 16 read, 5 holes (16 + 5 = 21) = 76.19% | 20 read, 1 hole (20 + 1 = 21) = 95.24% | under 40 words: at most 2 holes | READ |
| 14 Jun 1721 | 80 | 66 read, 14 holes (66 + 14 = 80) = 82.50% | 71 read, 9 holes (71 + 9 = 80) = 88.75% | need ceil(0.95 x 80) = 76 | not read: short by 76 - 71 = 5 |

Sensitivity (which rules each verdict needs):
- 21 Dec: none. W0 has 2 holes (ziffere, spesso), within the floor of 2.
- 31 May: needs R1 and R3. Without R1: holes acquistati + quelli + vantaggi = 3 > 2, not read. Without R3: acquistati + che + questo = 3 > 2, not read. Without R2 alone: acquistati + quelli = 2, still read.
- 14 Jun: no rule set reaches 76. Without R5: 70/80. Counting [62] as a null (no word): 71/79, need ceil(75.05) = 76, still short by 5. Splitting [85] and "tento" into two words: 71/81, need ceil(76.95) = 77, short by 6.

What keeps 14 Jun under the bar: six codes with no gloss and no value (59, 9, 236, 62, 85, 301) and three writer's slips (servi[r]ò, Sap[o]orin, d[e]l). Reading it needs 5 of these 9. Candidates by sense only (not counted): 301 = Starhemberg (signature), 85 = con (contento), 59 9 = la p (la propositione), 236 = da Londra or similar. These are scattered codes with no key material in reach: Lindgren 2016 (paywalled) may quote the Borosini passage; no key sheet is known.
