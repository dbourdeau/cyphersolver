# Munich to the Bavarian envoy in Paris, April 1756 (BayHStA, Gesandtschaft Paris 15): key rebuilt from four private letters deciphered at the time, and tested

Status: already solved at the time. The four letters are **already known in clear**, from the text written between their lines in 1756; nothing is deciphered here. What is new is the **key** of a second code used between Munich and Paris, tested on a letter kept out: **58 of 64**. The letters are not signed on the pages copied, and the writer is not identified.

Contributed by Brice Dudout, with Claude agents. No person has checked the copies against the images.

## Documents

Bayerisches Hauptstaatsarchiv (BayHStA), München, **Gesandtschaft Paris 15**: https://www.gda.bayern.de/mets/d4060b56-9711-4cf0-a911-7c01ebaa6c78 . No image is copied here.

| Images | Letter | Numbers | Clear text |
|---|---|---|---|
| 29, 30 both pages, 31, 32 | Munich, 13 April 1756, received 26, answered 29 | 263 | between the lines |
| 50, 51 both pages, 52 left | Munich, 19 April 1756, received 27, answered 29 | 380 | between the lines |
| 52 right, 53 left | Munich, 21 April 1756, received 28, answered 29 | 91 | between the lines |
| 58, 59 both pages, 60 | Munich, 23 April 1756, received 1 May, answered 3 (day doubtful) | 201 | between the lines |

Dates come from the log of the agent who took the images, not from our copies, which cover only the lines with numbers.

**Who writes.** Not Count Preysing, as our notes to `preysing1762` said before: the writer has just come back *de chez Le Comte De Preysing qui m'a rendu toutes vos lettres pour minutter les ordres* (52 right), and *Mr De Preysing m'envoye un Canevas pour sa lettre* which he must *mettre en chiffre* (59 right). He speaks to the Elector, drafts and enciphers Preysing's orders, and writes on his own account to the envoy, *mon cher amj*. Two details may help to name him: he has just bought *une petite Terre* that had belonged to *feu Général Vaxenstein* (53 left, name doubtful), and a man at Ratisbon has written that he *faisoit les affaires et etois L'agent de La Cour de france à La Cour De Baviere* (58).

**What they say.** The letters turn on four changes made at Munich to a treaty with France. The writer reports agreement to give up all four in the end sooner than break off; the envoy is still to press them, the fourth above all. Seinsheim is to notice nothing. The writer also complains of a cabal, of a marriage plan revived by Vienna, and of the talk at Ratisbon against him, which the chevalier de Folard is asked to stop. This summary rests on the clear text of the time alone; the treaty was not looked up.

## The cipher

Numbers from 2 to 939: words (541 *négociation*, 794 *toujours*), syllables (505 *ment*, 112 *ca*), letters (722 and 723 *s*, 450 *l*), several numbers for the commonest words (*de* 190, 191; *et* 277, 279). From 897 on, what has a value is names, and once *quatre*: 914 *M. de Folard*, 936 *le Comte de Seinsheim*.

**The code is in alphabetical order**, up to 862: 3 *a*, 188 *dans*, 258 *en*, 323 *France*, 453 *laisser*, 541 *négociation*, 636 *pour*, 794 *toujours*, 838 *vous*. i, j and y count as one letter, u and v too. On the key of the test, 99.5% of the pairs of grade A values are in order (at most 60.6% in 500 shuffles). This was seen after the test and was not part of the rule. The two agents who made the key of the test had not been told and do not mention it. The few values out of order are probably badly cut or read by the first decipherer in his own way: 175 *la* in *la Cour* (its place is between *ci* and *da*, so *cour*), 41 *a*, 741 *les*, 397 *le*.

`key.tsv`: 133 values of grade A, 127 of grade B. It is not the code of `preysing1762`, whose numbers are in no order: of 99 numbers with a value in both, none has the same.

## Test

Protocol and program were hashed before any copy, copies and key before the measure (local hashes only). The letter of 23 April was kept out by its image numbers, fixed beforehand. Two agents, without any key and without that letter, shared the clear text of the other three among the numbers; the key keeps the places where both agree.

| | In place | Best of 5,000 permuted keys | Required |
|---|---|---|---|
| grade A, two letters or more | **58 of 64 (0.906)** | 0.359 | 0.80, 25 places, 0.30 above the control |
| grades A and B (no criterion) | 81 of 98 (0.827) | 0.255 (1,000 keys) | |

Measured once; the other copy of the clear text gives the same 58 of 64. "In place" means that the values can be laid in order on the clear text, each within one line of its own; this is a looser test than number by number.

`key.tsv` adds the letter of 23 April after the test and has no score of its own. The two agents who shared out that letter did notice the alphabetical order and used it for some cuts, so the order is no independent support for values seen only there.

## Copies

Two blind copies of the numbers: 900 of 936 alike and without a doubtful figure (0.962), one contrary, 35 doubtful. An earlier pair of copies from images 900 pixels wide agreed on 518 of 930 (0.557), under the bar set for trying a key; that attempt stopped there and is told in `preysing1762`, `verification/suite-paris20/`. Clear text: two blind copies.

The images are screen captures. How they were taken, from the log of the agent who took them: page by page in Brice Dudout's own Chrome, one tab, by moving through the viewer and capturing the screen (1568 x 678 pixels, one to three bands a page), no script and no curl, on 24 December 2026, after reading robots.txt (none found) and the conditions of use of gda.bayern.de (CC0 or Public Domain Mark). The present work made no request to that site.

## Limits

- All copyists are Claude agents; blind copies by the same model are not fully independent.
- Only lines with numbers were copied: whole lines in clear are missing from `reading/`, marked [...] where the sentence jumps.
- `reading/` was put in order by one agent from the two copies; it did not see the images. Names marked [?] are doubtful: Vaxenstein, Fekenbak, La Lande or Lunde, Reen, Stateler or Stalder.
- *Capauter* (image 50) is probably *capaciter*, which its numbers spell (112 *ca*, 599 *pa*, 139 *ci*, 784 *ter*); left as copied.
- 115 of the 375 different numbers have no value, 31 of them because a figure is doubtful.
- The coordinator had seen one band of image 51 before the copies, and no page of the letter kept out; he made no copy and no key.
- Protocol, programs and copies are in French.

## Prior art (24 Dec 2026)

This repository, open pull requests and issues: nothing on these letters. Two web queries on Paris 15 and Paris 20, made earlier the same day: nothing. No new web search was made for this folder. DECODE was not searched again; an earlier public search gave nothing for "Eyck" and one record for "Preysing", R8003 ("Haslang, Preysing &c.", British Library, Add MS 32270 f. 189), a key from 1 to 1000. **Compared: a different key**, none of 60 numbers with a value in both agrees; our copy of that table covers only part of it. `key.tsv` was also compared with every key file of the repository: the best have 7 of 20 and 28 of 140 values in common, short words only. Printed editions, biographies and Cryptiana were not searched.

## Remaining gaps

- 115 numbers without a value - blocker: workable; more letters of the same code with clear text stand on images 162-164, 177-179, 220, 221 and 224-226 (July and August 1756), not copied yet.
- Images 61-63 (24 April 1756, another hand) - blocker: not-attempted; code not compared.
- Image 30 right, line 13, and image 53 left, line 6: four numbers each without clear text above - blocker: too-short; given undeciphered.
- The name of the writer - blocker: not-attempted; the lines in clear and the biographies were not searched.

## Escalation

- [x] siblings: `preysing1762` (1761-1762) compared, another code; the letters of July and August 1756 listed above.
- [x] clear-pages: text between the lines on every page copied.
- [x] known-keys: DECODE R8003 and the keys of this repository compared.
- [ ] print: see "Prior art"; printed editions not searched.
- [x] key-rebuild: the letter of 23 April added after the test.

## Files

`transcription/`, `decryption/` (key applied, nothing corrected), `reading/` (clear text of the time, with English translations), `key.tsv`, `verification/` (protocol, hashes, copies, programs, `MESURE-M4-k2.txt` the result that counts, `ORDRE.txt` the alphabetical order).
