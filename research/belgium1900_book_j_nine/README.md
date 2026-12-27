# Belgian legation, Peking 1900: nine more telegrams in book J, looked up in Sittler's dictionary of 1879

Following the two telegrams to Jadot read in `research/belgium1900_sittler_reading/` (#4260), we looked up the other nine telegrams that George Lasry assigns to "book J": four to the engineer Jean Jadot and five to the Belgian consulates, which use the same book with 2500 added to every unit. Three are read in full, two in part, three read as French but fail the frequency control on their own, and one is not read.

## Credit and sources

- **George Lasry**, The WWI Cipher Repository: transcriptions, cut into units, separation of the Belgian books (J, L, B), the additive 2500 for the consulates, and the first values. His pages: [531](https://www.ww1ciphers.com/message/paaa-rz201-18497-img531), [532](https://www.ww1ciphers.com/message/paaa-rz201-18497-img532), [539](https://www.ww1ciphers.com/message/paaa-rz201-18497-img539), [541](https://www.ww1ciphers.com/message/paaa-rz201-18497-img541), [542](https://www.ww1ciphers.com/message/paaa-rz201-18497-img542), [545](https://www.ww1ciphers.com/message/paaa-rz201-18497-img545), [547](https://www.ww1ciphers.com/message/paaa-rz201-18497-img547), [552](https://www.ww1ciphers.com/message/paaa-rz201-18497-img552), [553](https://www.ww1ciphers.com/message/paaa-rz201-18497-img553). Originals: Politisches Archiv des Auswärtigen Amts, RZ 201/18497. We worked from his transcriptions and have not seen the originals. **His transcriptions are linked, not copied.**
- **The book:** F.-J. Sittler, *Dictionnaire abréviatif chiffré*, 4th edition, 1879 (Google Books `lFZ9RQuvWCMC`).

## Method

Unchanged from #4260: unit AABB = table AA + 1, line BB; for the consulates, 2500 is taken off first (mod 10000). New here: the places come from the machine-read text layer of the scan, not from a hand copy. Pages and tables were matched on 59 tables of the earlier hand copy (page = table + 7 up to table 9, + 9 after). Thirteen places are blank or illegible in that text; three were read by eye on the page image (marked in `book_places.tsv`).

## Readings

Square brackets: what we supplied (small words, endings) or a unit not read. *Italics*: our translation.

**29 May 1900, to Jadot, Hankow (531), read**
> Tout le personnel de Chang-Hsi-Tien vient de rentrer ici sain et sauf. J'apprends à l'instant de source italienne [que] tous [les] Européens de Paoting partent ce soir pour Tientsin par [le] fleuve.

*All the staff of Chang-Hsi-Tien has just come back here safe and sound. I learn this moment from an Italian source [that] all [the] Europeans of Paoting leave tonight for Tientsin by [the] river.*

**30 May 1900, to Jadot (532), read**
> Tout a été détruit à Chang Hsintien d'après Bouillard. Il faudra six mois pour rétablir [le] trafic.

*Everything has been destroyed at Chang Hsintien, according to Bouillard. It will take six months to restore [the] traffic.*

**4 June 1900, to the consul in Tientsin (545), read**
> Urgent et strictement confidentiel. Est-ce que [le] vice-roi a été prévenu [de l']envoi [de] Co-sa-que[s], et [l']a approuvé ?

*Urgent and strictly confidential. Has [the] viceroy been told of [the] dispatch [of] Cossacks, and has he approved [it]?* "Cosaque" is spelt with three syllable entries (co, sa, que).

**9 June 1900, to the consul in Tientsin (552), read in part**
> Avez-vous des nouvelles de Bail[…] ? Est-ce qu'il reste quelque espoir à ce sujet ?

*Have you news of Bail[…]? Is there any hope left on this?* 6144 is a spelling entry whose letter we could not fix. On 8 June Joostens had learnt that "un Belge, Balliau, manque" (#4260).

**2 June 1900, to Jadot (542), first sheet only, read in part**
> Tous [les] Européens partis de Paoting [6368 8380 3055 6000] Tientsin ce soir, excepté Ossent, Madame Astier et deux Italiens, dont je constate avec profonde émotion qu'on est [0411] nouvelle[s]. [Les] Boxeurs les ont attaqués jeudi dernier et poursuivis pendant deux jours. [Le] Ministre de France et [5774] harcel[…]

*All [the] Europeans who left Paoting [...] Tientsin tonight, except Ossent, Madame Astier and two Italians, of whom I note with deep emotion that one is [without?] news. [The] Boxers attacked them last Thursday and pursued them for two days. [The] French Minister and [...]* Five units do not fit as printed (8380 *Saint-Cloud*, 3055 *élancer*, 0411 *ancienneté*, 6000 and 5774 blank). Jeudi dernier = 31 May, the day Otto Ossent was killed according to the INHA notice cited in #4260.

**Read as French, but the frequency control fails for the telegram alone (not confirmed)**
- 31 May, to Jadot (539): *Protestation énergique adressée [9484] dès [la] première heure, renouvelée aujourd'hui. [3312] incessamment arrivée ici [des] détachements étrangers. C'est [la] seule chance de voir rétablir [l']ordre.* Two blanks; control 10 of 200.
- 9 June, to the consul in Hankow (553): *Rumeur grave malheureusement confirmée. Dégâts [2170] considérables. Quatre personne[s, dont l'] ingénieur en chef [de la] construction, considéré[es] comme perdu[es]. Tel est [l']exacte vérité, mais je crois que [7061] de ne pas répandre le bruit dans la crainte d'effrayer [le] personnel [de la] section sud.* Three units open; control 4 of 200.
- 6 June, to Cartier, consulate in Shanghai (547, short): *Confidentiel. [2417] informer consul général [1234] belge est envoyé prochainement Co-re[e?]*. Control 31 of 200.

**2 June 1900, to the consul in Hankow (541), not read.** The first sentences read (*Tâcher de gagner du temps. [2171] est en route pour [4429]. Je désire qu'il examine situation sur [6752] avec vous. Télégraphiez si crédit…*), the second half does not make sentences as printed.

## Measure

Protocol written and hashed (locally) after the transcriptions were opened and before any lookup. Score: mean log10 frequency of the printed words in the French *Livre jaune* on China, 1899-1900, against 100 readings with shifted lines and 100 with neighbouring tables, as in #4260. Units already valued by George Lasry (0001, 2206, 3379, 6963) are left out.

| | All nine | 531 | 532 | 539 | 541 | 542 | 545 | 547 | 552 | 553 |
|---|---|---|---|---|---|---|---|---|---|---|
| Score, this reading | 1.034 | 1.618 | 1.464 | 1.024 | 1.055 | 1.521 | 1.660 | 0.772 | 1.639 | 1.057 |
| Best of 200 controls | 0.912 | 1.196 | 1.402 | 1.323 | 1.043 | 1.199 | 1.650 | 1.319 | 1.560 | 1.206 |
| Controls at or above | 0 | 0 | 0 | 10 | 0 | 0 | 0 | 31 | 0 | 4 |

Sense, judged by us (units outside the four values that fit a connected sentence): 531 19/19, 532 11/11, 545 16/16, 552 9/10, 542 about 33/38, 539 21/23, 553 26/29, 541 about half. "Read" needs 95% and a passing control; "read in part" 60%.

## Reservations

- Sense was judged by the reader, who knew the reading; only the score is computed.
- The machine text of the scan was not proofread; some places may sit one line off (542 is the likeliest case). Blank lines and the 00 lines were not looked up by eye except where marked.
- The places were looked up by an AI agent. Nobody has collated them against the printed page.
- Book B (eight telegrams to Brussels, weekday key) and book L (the long telegram of 30 May) were not tried here. Added 27 Dec 2026: Book B is the same dictionary, disguised, and is read in part in `targets/joostens1900/` (PR #4418). Its telegrams suggest, as probable, *Tsungli Yamen* for 9484 (image 539) and the Peking-Hankow railway or its company for 2170 (image 553).
