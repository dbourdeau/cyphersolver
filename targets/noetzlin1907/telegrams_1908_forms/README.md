# The telegram forms of 1908, compared with the decode lists

Edouard Noetzlin, Paris, to José Y. Limantour, 2 January to 30 July 1908 (CEHM-Carso, CDLIV.2a.1908.18.2; catalogue 1457). Forms copied and matched with the typed lists of the time by tox5tox5, with Claude, issue #4337, 26 December 2026 (CC BY 4.0). The telegrams were deciphered at the time; no code was broken here.

- [forms.txt](forms.txt): the words of the forms, by image
- [telegrams.tsv](telegrams.tsv): which images are the form and which the list
- `python align.py --check`: compares the forms with the code column of `../lists_1908_raw.tsv`; [alignment.tsv](alignment.tsv) has every difference
- [texts.md](texts.md): the ten forms that have no list

## Why it matters

`../key_1908.tsv` was made from the typed lists alone. The forms are the telegrams as they were received. 59 telegrams have both: **3,784 of the 3,981 words on the forms (0.951) are the same word in the list.** The contributor's own script gives 3,779 of 3,976 (0.950); the two divide a few words differently. So the lists are a faithful copy, and the key can be trusted as a record of what the office deciphered.

## The differences

Most are one-letter slips on one side. The others:
- Form 38 (no. 181, 11 January) is a correction to no. 158: "dans depeche lisez pernicieux appiece biere fierceness peroraison acarus etcoetera". The list of no. 158 has the corrected text.
- The lists leave words out: `aux gigues cidessus posees` (form 174), `premiers chocs isard` (form 12), `calendes est ce que` (form 270), `bidon suis greffe` (form 274), `bidon` (form 254). **`bidon` is *Confidentiel*:** the key has it from five lists (images 60, 183, 296, 300 and 303). So the telegram no. 133 begins "Confidentiel. Suis informé", which its list does not say.
- In a few places the list has the clear word in the code column: `chiffres` for *bahuts*, `serait` for *dompterait*, `vous` for *magdaleon*.
- Form 270 has `sondez` where the list has *dondez*, "Vous savez". The form is clear: the list has the slip.

## New value

`altesse` = *amplement*. Form 298 (no. 121, 30 July 1908) has the clear of the time written under the code: "Ai plaisir de vous annoncer que souscription amplement couverte." Seen on the scan in the review. It is not in `key_1908.tsv`, which is frozen.

## What was checked

Scans opened in the review: images 183, 270 and 298. Two words of 270 were corrected (*sondez*, *depende*). The other images were not compared, and no person has checked them. The pairing of some forms with their lists rests on number, date and wording.

Images: `https://visor.cehm.org.mx/assets/docx/fondos/jzd/CDLIV/2a/1908/18/2/CDLIV.2a.1908.18.2.<image, 4 digits>.jpg`, linked, not copied.

## By telegram

Telegram, words on the form, words in the list, equal words.

```
T01	75	75	73
T03	83	83	79
T05	123	119	111
T08	49	49	48
T12	25	25	25
T13	50	50	48
T15	48	48	42
T17	26	28	26
T18	67	67	66
T20	64	64	59
T22	37	37	37
T23	24	24	24
T25	28	28	28
T26	106	106	105
T29	66	66	63
T30	13	13	12
T31	170	169	159
T33	249	249	241
T35	79	78	70
T37	90	92	84
T39	30	30	28
T41	26	26	25
T42	75	75	74
T44	15	15	14
T45	34	34	32
T47	19	19	18
T49	20	20	18
T51	117	117	113
T52	18	18	16
T53	11	11	11
T54	130	129	126
T55	28	29	26
T57	261	257	246
T58	25	24	23
T59	32	32	30
T60	261	259	250
T61	166	168	160
T62	74	74	71
T64	69	69	63
T65	19	19	19
T67	54	54	53
T69	179	179	174
T71	13	13	12
T72	144	144	140
T74	9	9	8
T79	21	20	19
T80	72	71	67
T82	9	9	8
T83	44	45	43
T85	111	111	102
T86	64	60	56
T88	51	47	46
T89	57	57	53
T92	24	24	23
T95	42	42	41
T98	44	44	43
T100	24	24	23
T101	22	22	20
T102	95	95	90
```
