# Le Journal, the correspondence of Li and Ro, May 1899 to July 1900

Status: **read in part**
Key state: recovered

47 notices in the *Petite correspondance* of *Le Journal* (Paris), 17 May 1899 to 21 July 1900. Five are catalogue numbers 13131, 13134, 13135, 13136 and 13137. They are one exchange of love notices between "Li" or "Lili" and "Ro", "Loup" or "mon Roger". 40 notices are read and 7 are read in part, by the counting rule below.

579 of 653 cipher words read (88.7%). Method: key recovered from ciphertext-only. A word with a wrong, missing, damaged or supplied letter counts as a hole. Numbers and words printed in clear are not counted. A text of fewer than 40 cipher words with at most 2 holes is read by the short-text floor.

## The key

- The alphabet has 25 letters, without w.
- The shift follows the month in which the notice was written: month number minus one. May is 4, June 5, and so on to December 11. January is 12, February starts again at 1 (`key.tsv`).
- The heading is the day of writing. *29.* printed on 2 May 1900 was written on 29 April and has the April shift, 3.
- Most notices move every letter forward. In 11 notices the writer moves each letter forward or back as they please, so each printed letter has two possible values. That is why no single alphabet fits them: in the notice of 8 November, *t* stands for both *e* and *j*.

## Why the key is right

- `scripts/check.py` drops the word breaks and allows both directions in all notices. The rule's own shift beats the eleven others in 47 of 47 notices, and beats 20 shuffled copies of the same letters in 47 of 47. French words of four letters or more cover 77 % of the letters on average, against 20 % for the best wrong shift and 42 % for the best shuffle.
- The month rule holds for 47 of 47 notices.
- The seven dates that name a weekday agree with the calendar: *mercredi 7 mars, lundi douze, vendredi 16* in the notice of 21 February 1900, for example.
- Names and phrases come back across months and shifts: *ta Li*, *Ro*, *Loup*, *baisers fous*, *reste encore, c'est si bon avec toi* (November 1899 and May 1900).
- *Mon Roger, bonne fête* was printed on 30 December, the day of Saint Roger.

With two values for each letter, a single odd word in a two-way notice is weak evidence. The sentences are not.

## Text

| Printed | Heading | Catalogue | Shift | Words | Holes | State | Reading |
|---|---|---|---|---|---|---|---|
| 17 May 1899 | 15. | - | 4 | 19 | 2 | read (short-text floor) | Merci dépêche Arles. Je vis avec souvenir [de] ton corps adoré, espère le posséder Limoges et je rêve [Biarritz]. |
| 3 June 1899 | Elle, 1. | - | 5 | 15 | 0 | read | Pas pu voir, désolé. Ami donnera lettre soir. Écris Aurillac, reviendrai le douze. Baisers fous. |
| 10 June 1899 | 8. | - | 5 | 16 | 1 | read (short-text floor) | Libre nuit dimanche, serai onze heures campagne. Supplie recevoir fou de désirs. Si [loup], volets ouverts. |
| 1 July 1899 | 29. | - | 5 | 11 | 0 | read | Désolé pas voir. Serai Limoges samedi, dimanche, lundi. Baisers à 3 amis. |
| 16 August 1899 | 13 | - | 7 | 8 | 1 | read (short-text floor) | Reçu [lettre]. Désolé tristesses, reçois baisers fous toujours. |
| 26 August 1899 | 24. | - | 7 | 9 | 0 | read | Reçu lettre. Donne adresse Biarritz. Amoureuses tendresses pour vie. |
| 6 September 1899 | 4. (first) | - | 8 | 5 | 0 | read | Lettre restante jeudi. Baisers fous. |
| 6 September 1899 | 4. (second) | - | 8 | 12 | 2 | read (short-text floor) | Suis navrée. As tu lettre ? Écris. [Moi] à [toi] pour la vie. |
| 13 September 1899 | 10. | 13131 | 8 | 12 | 1 | read (short-text floor) | Il faut [exiger] lettre. T'écrirai quand tu voudras. Lili t'adore plus que jamais. |
| 20 September 1899 | 18. | - | 8 | 10 | 0 | read | Vas poste. Quand baiser follement ? Suis malade attendre mange amis. |
| 20 September 1899 | 19. | - | 8 | 10 | 2 | read (short-text floor) | As [lettres] restantes. Irai [Biarritz] derniers jours mois. Mange amis. |
| 4 October 1899 | 2. | - | 9 | 6 | 1 | read (short-text floor) | Merci, vais bien. [Pardonne] moi adorée. |
| 11 October 1899 | 10. | - | 9 | 13 | 1 | read (short-text floor) | Loup sera lundi seize, neuf heures soir, sous fenêtre. Baise [toute] trop aimée. |
| 14 October 1899 | 6. | - | 9 | 17 | 2 | read (short-text floor) | Tâcherai voir lundi 6 heures. [Souvenirs] beautés affollent, suis [malade] désirs. Te baise, tu me prenais si bien. |
| 21 October 1899 | 19. | - | 9 | 13 | 1 | read (short-text floor) | Merci [lettres], instants heureux trop courts. Voulais tout. Mon loup adore, baisers fous. |
| 4 November 1899 | 2. | - | 10 | 13 | 2 | read (short-text floor) | [Pense] à toi, triste jour. Amour Lili, [joies] douces. Écris treize poste Bourges. |
| 8 November 1899 | 7. | 13134 | 10 | 15 | 4 | read in part | Trouve [imprudent] [écrire] à L. Indiqua autre endroit. T'adore, ne pense qu'à te [revoir], si [vite]. |
| 15 November 1899 | 13. | - | 10 | 30 | 3 | read in part | As tu reçu violettes ? Écris [Montpellier]. Vingt-cinq baisers fous, joui corps Lili [amoureuse] qui dit si bien « comme je te prends bien », [oh] reste, c'est si bon avec toi. |
| 18 November 1899 | 17 | 13135 | 10 | 19 | 4 | read in part | Merci [fleurs], [Lili] ravie. Loup aura lettre, jours bien [longs] sans toi. Écris souvent, [si] heureuse te lire, t'adore. |
| 29 November 1899 | 25. | - | 10 | 12 | 0 | read | Ami donnera lettre jeudi 9 heure soir ou après. Reçu lettre. Tien pour... |
| 6 December 1899 | 2. | 13136 | 11 | 17 | 3 | read in part | Merci, [idole], [de] joie. Reçu lett. du plus aimé. N'envoie pas [ailleurs], imprudent. Écrire Tarbes (1). Baiser fou. |
| 13 December 1899 | 10. | - | 11 | 12 | 2 | read (short-text floor) | [Désolé]. Mi fleur, mi lettre. Fais pour [Loup] amoureuses caresses, 3 adorés amis. |
| 16 December 1899 | 13. | - | 11 | 9 | 2 | read (short-text floor) | Li, jours trop longs [sans] [toi]. Quand viendras-tu ? |
| 23 December 1899 | 20. | - | 11 | 8 | 0 | read | Sois pas triste si aimée. Ami aura lettre. |
| 30 December 1899 | 28. (first) | - | 11 | 23 | 4 | read in part | Mon Roger, bonne fête, [meilleurs] souhaits nouvel an. Baisers fous à toi le plus adoré. Tu [as] tout et [Ro] [pour] la vie. |
| 30 December 1899 | 28. (second) | - | 11 | 7 | 0 | read | Amoureux souhaits et caresses pour ma Li. |
| 6 January 1900 | 3. | - | 12 | 16 | 2 | read (short-text floor) | J'ai foi entière en ma Li, cœur, [pensée], désir, tout amour pour elle [seule] pour toujours. |
| 10 January 1900 | 7 | - | 12 | 19 | 2 | read (short-text floor) | Ai gros besoin tu écrives mots [affectueux]. Pense bonheur, [deux] sont si loin. Prends ta Li à toi seul. |
| 27 January 1900 | 24 | - | 12 | 18 | 2 | read (short-text floor) | As tu reçu [lettres] [Noël] et mi-janv. ? Supplie écrire. Je ne t'ai jamais tant aimé, tant désiré. |
| 31 January 1900 | 28 | 13137 | 12 | 17 | 4 | read in part | Rien reçu, inquiète. Écris, [ami]. [Très] [important] savoir où [est] ta lettre. Baiser fou de ta Li. |
| 3 February 1900 | I. | - | 1 | 8 | 1 | read (short-text floor) | Désolé, ai écrit, ami. Folles [tendresses] à Li. |
| 7 February 1900 | 4 | - | 1 | 14 | 2 | read (short-text floor) | Serai Bordeaux dimanche II fév. Écris post. rest. Ro [baise] sa Li sur [toutes] beautés. |
| 14 February 1900 | 12 | - | 1 | 31 | 3 | read in part | Ami a 2 lettres, essaiera [encore] [remettre]. Je pars pour Cannes, écris P. R. jusqu'au 24. Merci [lettres] si aimante. Garde foi en ton Ro qui est à sa Li pour vie. Limoges mi-mars. |
| 17 February 1900 | 15 nf 18 | - | 1 | 8 | 0 | read | Mon Roger adoré aura lettre de sa Li. |
| 21 February 1900 | 18 | - | 1 | 17 | 2 | read (short-text floor) | [Serai] Limoges mercredi 7 mars, lundi douze, vendredi 16. [Réponds] Cannes jusqu'à 26 si tu pourras venir chez ami. Baisers. |
| 14 March 1900 | 11 | - | 2 | 6 | 0 | read | Écris Nexon où te voir. Amitié... |
| 21 March 1900 | 19. | - | 2 | 12 | 2 | read (short-text floor) | Serai [Limoges] vendredi 4 h 40 soir, mais [l'impossible] pour être reprise entière par Ro. |
| 4 April 1900 | 2 | - | 3 | 14 | 1 | read (short-text floor) | Ami portera vieux loup 47 ans à sa jeune et adorée Li. Reçu 2 [lettres], amitiés. |
| 11 April 1900 | 9 | - | 3 | 18 | 2 | read (short-text floor) | Fête Li, son Ro lui redonne tout, [cœur], [amour], désirs, corps, avec très gros ami, bien des fois. |
| 18 April 1900 | 15. | - | 3 | 15 | 2 | read (short-text floor) | Ai [let]., écris P. R. Bordeaux 26-29. Souvenir 13, gros envie te faire petit Ro. Baise toute jolie [mère]. |
| 2 May 1900 | 29 | - | 3 | 26 | 2 | read (short-text floor) | Livre à ton loup adoré toutes beautés, bouche, seins et gros ami pour couvrir baisers [brûlants] et [tendres] crier : reste encore, c'est si bon avec toi. |
| 12 May 1900 | 9. | - | 4 | 8 | 2 | read (short-text floor) | [Peux]-tu [coucher] campagne lundi vingt et un ? |
| 16 May 1900 | 13. | - | 4 | 20 | 1 | read | Écris vite si tu peux [coucher] campagne lundi vingt et un. Je veux baiser toute nue ma Li si belle. |
| 19 May 1900 | 17. | - | 4 | 19 | 1 | read (short-text floor) | Reçu let. Désolé, supplie photo Li nue, tant besoin gros ami. Irai Limo. juin, juillet et [Paris] avec Li. |
| 30 May 1900 | 28. | - | 4 | 8 | 2 | read (short-text floor) | Écris, envoie photo. Li [adorée] plus [que] jamais. |
| 11 July 1900 | 9. | - | 6 | 5 | 1 | read (short-text floor) | Truc Jal découvert, recevra lettre [grille]. |
| 21 July 1900 | 18 | - | 6 | 13 | 2 | read (short-text floor) | On est [ici], impossible bouger, suis navré. Serai [campagne] lundi, écris vite Rochefort. |

Marks: [ ] = a hole: the print does not give exactly this word. Accents, capitals and punctuation are supplied. In the notices of 6, 16 and 30 December, 10 and 31 January and 17 February the word breaks are supplied too. `results/compare.txt` sets the print, the key output in both directions and the reading side by side; `translation_en.txt` has the English.

The notice of 11 July 1900 says that the trick in the newspaper (*truc Jal*) is discovered and that a letter *grille* will follow, perhaps a grille cipher. One more notice with this key was found after it, on 21 July.

## Found before

- This project's review of French newspaper notices (13 December 2026, PR #2206, `research/audit_2026-12-13_french_shifts/review.tsv`) lists 41 of the 47 by machine text. For the one-way notices its shift is right and its text close to readable. For the two-way ones its text is not French. It does not link the notices or give the month rule.
- Bryce Adams read four of the notices: 4 October 1899, 16 December 1899 and 10 January 1900 (issue #4972) and 2 May 1900 (#4932), and mentions that of 13 December 1899 (#4932). He also copied and listed the five catalogue numbers as unread (#4886). His separate alphabets for 16 December (A-K with L-V) and 10 January (A-L with M-Y) are this key with shifts 11 and 12.
- I started from #4886 and had Bryce Adams's issues at hand during the work. I compared the project's list only after making the readings.

What is new here: the month rule, the two directions, the link between the notices, the readings of the two-way notices, and copies from the scans.

## Links with other folders

- `elle1899`: its three notices of July 1899 have the July shift, 6, and are this correspondence. Its four of April and May 1899 (heading *Elle*) also have shift 6, which the month rule does not give; 17 May is the first notice that follows the rule. This settles one of its gaps: `ro` on 26 July is *Li*, as the key gives it (*Merci lettre Li adorée*), not *si*. `rubr`, *Loul*, is then probably *Loup*.
- `bjmjournal1900`: on the scan of 10 January 1900 a printed rule separates the notice *B. J. M.* from the next one, headed *7*. The long undivided text belongs to *7*. The two are different notices.
- `az53journal1899`: the notice *2.* of 4 October 1899 has the October shift and the heading of this series. It is probably not by Az 53.
- `journalshifts1899`: *29* (2 May 1900) belongs here. Its *12* of 14 July 1900 (*campagne jeudi soir, écris Bordeaux mercredi*) sounds like this couple, but it is moved 7 places back in 26 letters, so it is not counted here.

## Source

BnF, *Le Journal*. `notices.txt` gives the ark, the view and the print of each notice. They were found in the OCR of the Hugging Face dataset PleIAs/French-PD-Newspapers, March 1899 to December 1900, then copied from the BnF page images at full size. The agent knew the sense of many words when copying. No person has checked the copies.

## Transcription doubts

- 17 May 1899: two line ends are blotted - read: l[?], ni; checked: scan at full size; the *i* of *ni* keeps its dot and stem, and two OCR programs read it so
- 14 February 1900: *foapsf* is printed with an accent, *foàpsf* - read: a; checked: scan at full size
- 20 September 1899: the last letter of *jqiaaqcb* looks like *h* at first sight - read: b; checked: against the other *b* of the notice at full size
- 13 December 1899: the last letter of *xaf[b?]* is damaged - read: b or k; checked: scan at full size
- 18 April 1900: the last letter, *h* or *b*, is cut by the margin - read: h; checked: scan at full size
- 31 January 1900: the last letter of the first line is cut - read: f; checked: scan at full size

## Remaining gaps

- 74 holes, in [ ] above, nearly all clear words with one wrong or missing letter - blocker: illegible; the wrong letters are on the sheet, and each notice is printed once. An OCR program that does not know the sense read 36 of these words again: 29 came out as in `notices.txt`, and the other 7 did not give the expected word either.
- *kseo* (8 November 1899) gives *aite* or *uite*; [vite] is a guess - blocker: too-short; nothing else in the notice settles it.
- *zt* (15 November 1899), [oh] is a guess - blocker: too-short; two letters.
- *oa* and *(1)* (6 December 1899), [de] is a guess - blocker: too-short; the text has no word breaks.
- *aa* and the extra letter in *edjgr* (30 December 1899), [Ro] is a guess - blocker: too-short; the text has no word breaks.
- *nf 18* in the heading of 17 February 1900 - blocker: too-short; it gives *me 18*, and 18 February was a Sunday.
- *kcku nkorqunkdng* (21 March 1900): *mais l'impossible* takes one letter the other way in a one-way notice, and the sentence is odd - blocker: too-short; *fais l'impossible* would suit better.
- Who Li and Ro were - blocker: no-key-material; the notices give a first name, Roger, and an age, 47.

## Escalation

- [x] siblings: the OCR of Le Journal, March 1899 to December 1900, was searched with all shifts; a badly garbled notice could have been missed.
- [n/a] clear-pages: no clear copy of a newspaper notice is known.
- [x] known-keys: compared with the other Le Journal notices here (see Links).
- [x] print: the project's list of 13 December 2026 and the issues of Bryce Adams (see Found before).
- [x] key-rebuild: the key is complete: 25 letters, and all 12 shifts occur.
- [x] retry: each hole was tried in both directions and with the letters next to it.

## Credit

chikchikchak, with an AI agent (Claude Code, Claude Opus 5.6): month rule, link, copies, readings, translations. Bryce Adams (https://bryce.se), with Antigravity (Gemini): the first reading of four notices and the list of the catalogue numbers. The project's review of 13 December 2026: shifts and machine text. An AI agent did this work on the contributor's behalf; no person has checked it. Text CC BY 4.0, code MIT.
