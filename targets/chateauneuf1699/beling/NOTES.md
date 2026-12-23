# Châteauneuf to Louis XIV, Adrianople, 3 and 15 June 1693: two intercepted despatches in the code of 1690

**A second reading.** Brice Dudout published these two letters first, in PR #3091 of 22 December 2026 (`targets/chateauneuf1699/na11691/`). The first reading in this repository is his. Ours was made separately, before we saw his, and is filed beside it. The two counts divide the text into words differently (his 612, ours 550), so they cannot be set side by side as percentages.

**What it adds to #3091:** the numbers 405, 406 and 407 cancel the group before them. The key of #3091 has them as mute. See "The cancelling signs" below.

Status: read in part (15 June read, 223 of 232 cipher words; 3 June 279 of 318)

Pierre-Antoine de Castagnères, marquis de Châteauneuf, was the French ambassador to the Ottoman court. In June 1693 he was at Adrianople (Edirne) working against a peace between the Turks and the Emperor. These two despatches to Louis XIV were caught on the way, and copies went from Vienna to the States General at The Hague. The passages that mattered most are in a numeric code. The Dutch register has the numbers, but no decipherment.

**What is new.** We read 502 of the 550 cipher words (91.3%). The King's office in Paris read both originals in 1693. An extract of 15 June was printed from that decipherment in 1886; it covers 118 of our cipher words. We found the other 432 printed nowhere, and we read 386 of them.

| | Cipher words | Read | Holes | Share |
|---|---|---|---|---|
| 3 June 1693 | 318 | 279 | 39 | 87.7% |
| 15 June 1693 | 232 | 223 | 9 | 96.1% |
| both | 550 | 502 | 48 | 91.3% |
| of these, in the extract printed in 1886 | 118 | 116 | 2 | 98.3% |
| of these, printed nowhere that we found | 432 | 386 | 46 | 89.4% |

3 June stays under the 95% bar. More code values could not lift it over: in 24 of its 39 holes the copy itself has a wrong, missing or extra group.

**What the 96.1% of 15 June rests on.** 221 words are needed for 95%, so two may fail before the letter drops under the bar. Without the cancelling rule (below) it would be 213 of 232 (91.8%). With values from outside and from the print only, it is 217 (93.5%). The weakest word is *arrivé*: its 180, *ri*, stands once and comes from the print, and may be the copyist's 108 turned round.

## What the letters say

- **3 June.** A council of 14 May decided to put off the answer to the ambassadors of England and Holland, who offered to mediate a peace. Châteauneuf presses the Kaymakam (the Grand Vizier's deputy) to have them sent away from Adrianople: as long as they stay, people will think that they bring better offers, and the troops of Asia will not march. The Grand Vizier tells him that he will send all three away after Bairam (the place is a hole, surely Constantinople). In code he also reports that the Sultan's sister, probably the wife of the Grand Vizier, backed a move against the chief eunuch, and that Count Thököly has gout. He learned from the Reis Efendi and from the Kadiasker of Rumelia that the two Dutch envoys had proposed a separate peace with the Emperor (the two words *par* are holes).
- **15 June.** He has told the ministers that Louis XIV's ambassador at Venice will work for a separate peace between the Turks and Venice. He explains how his letters for Poland travel. He argues that Heemskerck, the Dutch mediator who had come from Vienna, should be sent to Constantinople and not back to Vienna.

Full texts: `reading/` (French, in the code's own spelling) and `translation/` (English).

## How the cipher works

It is the code that Louis XIV and Châteauneuf used in 1690, and Châteauneuf still used it in 1699 (`chateauneuf1699`). It is not the code of `chateauneuf1691`. Each number stands for a letter, a syllable or a word.

- **Letters**, 2 to about 70, two numbers each, in alphabetical order: 2 and 3 a, 5 and 6 b, 8 and 9 c, 11 and 12 d, and so on. A few have more (50 and 51 r, 53 and 54 s, 56 and 57 t, 59 and 60 u).
- **Syllables**, in steps of ten: 104 ga, 114 ge, 124 gi, 134 go. The same with 192 da, 202 de, 212 di, 222 do, 232 du.
- **Words**, set between the syllables: 121 ambassade, 154 grand, 202 de, 235 leur, 290 moufti, 317 Pologne, 338 traité.
- **Signs without a sound.** 401 to 404 are pauses. 410 opens and 420 closes a run of nulls.
- **Signs that cancel: 405, 406 and 407 strike out the group just before them.** See below.

One line worked through (15 June, scan 0245 left), after the clear words "Ce qui":

| 375 | 406 | 3 | 60 | 354 | 403 | 114 | 146 | 232 | 98 | 27 | 54 | 317? | 405 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (?) | cancels 375 | a | u | ju | pause | ge | ment | du | re | i | s | (Pologne) | cancels 317 |

*au jugement du reis*, "in the judgment of the Reis". The clear text goes on: "les obligeroit sans doutte de faire de plus grands efforts". Without the cancelling rule the line ends in "Pologne" and makes no sense.

### The cancelling signs

**The device was known.** French codes of these years had numbers that cancel a neighbour. S. Tomokiyo describes them in the codes of BnF fr. 6204 ("annulantes", some for the number before, some for the number after; Cryptiana, page "louisxiv"). The Grand Chiffre of 1691 has one, group 27, "Annule le groupe précédent" (`feuquieres/grand_chiffre_1691.tsv`). The notes on `chateauneuf1691` suspect such signs in another code of the same ambassador. **For this code we found it published nowhere.** Tomokiyo leaves 405 to 407 without a value and says that some of the numbers he could not identify may be nulls. We too had them as plain nulls at first.

We noticed in the 1693 letters that the group before them is always in the way, and then tested the idea on the royal letters of 1690, which are in the same code.

- **1690:** all 11 places read well without the group before the sign (`control/cancel_1690.tsv`). Four of them are fixed by print, because the drafts of these letters were published: *porter diligemment des* [406] *à Andrinople* is "porter diligemment à Andrinople" in the draft.
- **1693:** 20 of 21 places (`control/cancel_1693.tsv`). The exception is *mois* on 3 June, 106 26 405 54, where the *i* is needed. We count that word as a hole.
- **Chance:** an independent checker struck out the group at 1,000 random places. The text stayed good at about 9% of them.
- **1699:** the period glosses that Brice Dudout copied from f. 148v (`../na11691/glosses_166PO-A-6.md`) have the sign twice, and both fit (found at the review of 22 Dec 2026): 56 118 59 99 59? 405 is glossed *trouvé*, with the last 59 cancelled, and 18 405 108 53 stands for *ris*, with 18 cancelled. If more of CADN 166PO/A/6 is transcribed, 405 to 407 are the first thing to look at there.

The rule also explains why "Transylvanie" (388) seemed to stand after "au contraire" on 15 June. It would mend the published plain text of 1690 in two places, "Lors" before "je ne suis pas moins content" and the filled-in words before "un traité".

409 follows a group in the same way once (3 June, 213 409). It does not occur in the 1690 letters, so we do not count on it.

## Where the values come from

`key.tsv` gives the source of every value. The count climbs in three steps:

| Values used | Words read of 550 |
|---|---|
| Only from outside these letters: the letters of 1690, the glosses of 1699 | 452 |
| and from the extract of 15 June printed in 1886 (12 values) | 480 |
| and from two or more separate contexts (6) or from the layout of the table (5) | 502 |

- **1690.** S. Tomokiyo published values in 2015, from John Wallis's decipherment of a royal despatch of 1693. In 2026 Daniel Glenn Walker completed the two letters of 1690 that Rycaut had printed in cipher (both on Cryptiana). We took nine more values from those letters after we had seen the 1693 text: 36 m, 77 nt, 79 il, 121 ambassade, 159 votre, 207 pu, 260 grand seigneur, 266 ni, 323 fait. Each is fixed by its place in the letters of 1690.
- **Two or more contexts.** 107 oient, 126 majesté, 143 empire, 156 ministre, 364 informe, 384 jour. Each stands at least twice in different sentences and fits every time. *Votre 126* stands three times.
- **Layout.** With values from outside only, 38 single letters and 64 syllables fall where the pattern puts them (`python control/layout.py`). One published value does not: 244 as *app*. Its cell is *hi*. In the letters of 1690 it is part of *apprehender*, and there it is most likely 2 and 44, *a* and *p*, run together. We give 244 no proved value. *Ma*, 355, stands outside the row for m. So the pattern can be trusted for five empty cells that also fit their word: 21 g, 69 z, 134 go, 354 ju, 357 quo.
- **Not counted.** Six values that stand only once (75, 153, 231, 297, 304, 371), and 244, are in `key.tsv` as guesses. The words that need them are holes.

A word counts as read only if the key spells it in full. Accents, capitals, apostrophes, i/j/y, u/v and doubled letters are left aside. An article or pronoun with an apostrophe is one word with the next (*l'autre*, *qu'il*); before clear text it stands alone. Where the copyist's slip is plain, the word is still a hole.

## Test against the print of 1886

The rule was written down first (`control/heldout/PLAN.txt`). The key was built from outside sources and frozen before the print was fetched. Of 229 groups with a value, 211 (92.1%) give exactly the letters that Hurmuzaki prints. With the values shuffled among the groups, 50 runs give 6.5% on average and 10.5% at best. Most of the 18 misses are places where copy and print differ in wording (*fort avancé*, *feu monsieur d'Esneval*). The test used the first form of the key, before the cancelling rule and the later values.

The repository's own test (`docs/_validate.py`) gives **pass**: the reading scores -2.213 a letter, the best of 200 random keys -3.422, the best key fitted to the shuffled text -2.533 (run again on 22 Dec 2026, after one sign was marked doubtful).

## What was happening

**The war.** The Turks were at war with the Emperor, Poland and Venice; the terms brought to them in 1692 name all three (Rycaut, *History of the Turks*, 1700, p. 498). The Emperor was at the same time one of the princes "en ligue contre votre Majesté", as the letter of 15 June calls the enemies of France. Rycaut says that the French ambassador kept the war going with presents to the military men, while the English and the Dutch worked for a peace (p. 497). The letters show the rest of his plan: a separate peace with Poland or Venice, which would leave the Emperor alone.

**The mediators.** Rycaut (pp. 497-502) prints letters from the English embassy at Adrianople. Coenraad van Heemskerck came down the Danube and was at Belgrade in October 1692. Jacobus Colyer, the Dutch ambassador, joined him on 6 January, and William Paget, the English ambassador, on the last day of the month. They were heard in state on 14 March. A few days later the Grand Vizier left office, and Mustafa Pasha took his place, so that everything had to begin again.

**The same council from the other side.** Rycaut also prints the Latin letter that Heemskerck and Colyer wrote to the Emperor. About a fortnight before, they say, the Vizier, the Kaymakam, the Kadiasker of Rumelia and others had met about the peace. The answer was put off until the Vizier had spoken with the Tartar Khan; Paget was to go to Constantinople. That is very probably the council of Châteauneuf's letter of 3 June, with the same decision; their letter does not give the day. They mention the head of Ali Pasha, brought from Rhodes, which is in Châteauneuf's clear text too. They write that the Prince of Moldavia is about to leave for Jassy; the courier of 15 June travels to Jassy.

**What came of it.** Rycaut says that Heemskerck was given leave to go back to Vienna, but that the French held it up by calling him "an Instrument, and Spye of the Emperor". The Dutch envoy in Vienna, Hamel Bruynincx, had news from Constantinople of 1 August that the Vizier had kept Heemskerck at Adrianople under a guard of janissaries, because the French had made him suspect (same Dutch volume, scan 0249, from the archive's machine-read text). So Châteauneuf's work had some effect.

**How the letters were caught.** The headings of both copies say that the letter went by a small ship (*tartane*) and was intercepted by one of the Spanish governors in Sicily (scans 0244 and 0246). Bruynincx sent the copies from Vienna on 12 September 1693; they were received on 24 September (scan 0244; the archive's machine-read text has 22). He writes that the French ambassador seems so well informed about Heemskerck's business that the loyalty of Heemskerck's interpreter is under suspicion, and that he will warn him.

**Names.** Tekeli is Count Thököly, who was with the Turks at Belgrade in 1692 (Rycaut, p. 498). D'Esneval was the French envoy at Warsaw; Châteauneuf wrote to him by way of Moldavia (Hurmuzaki, Supplement I, vol. 1, no. CDLI, 8 February 1693). His death is reported on 3 June. Later letters to Polignac in Poland are in the same volume (no. CDLXVI). The Reis is the Reis Efendi, the Porte's chief secretary. The "grand chancellier" of 15 June is probably the same man: the argument is the grand chancellor's, and it is weighed "au jugement du reis". This is not proved.

## Who read it before

- **Paris, 1693.** The King's office deciphered both received originals. They are in the Affaires étrangères, Correspondance politique, Turquie, vol. 24, about ff. 298-312. We have not seen them.
- **Hurmuzaki, *Documente privitoare la istoria Românilor*, Supplement I, vol. 1 (Bucharest 1886), no. CDLVII, p. 310,** prints the passage of 15 June on Poland from the deciphered original. Vol. XVI (1912), nos. DCLX and DCLXII, prints two short clear passages of these letters.
- **The code:** John Wallis read royal letters in it in 1693. Tomokiyo thinks that John Davys deciphered the letters of 1690 about 1701; his work is not known. S. Tomokiyo (2015) and Daniel Glenn Walker (2026) worked on the letters of 1690. Youngwoo Yoon aligned a despatch of 1699 with its period gloss (`chateauneuf1699`). We do not know whether Wallis saw these two letters.
- **The Hague:** no decipherment found in the volume. We searched its machine-read text, and did not read it page by page.

**Searched, nothing found:** the full text of books on archive.org (general searches, and inside the Historical Manuscripts Commission's *Finch Papers*, vol. V, which has Wallis's correspondence of 1693); the manuscripts catalogue of the Bibliothèque nationale de France; Hurmuzaki vol. V part 1. **Not searched:** Gallica; Hurmuzaki vol. V part 2; the Wallis papers (British Library Add MS 32499 and the Bodleian Library); the embassy's own papers in Nantes for 1693 (CADN, 166PO/A).

## Transcription doubts

Two agents transcribed the 1,378 groups from the scans, the second without seeing the first transcription or any reading (`second_reading/`). They agree on 1,368. The differences were settled on the image where possible.

- 278 (3 June, 0247 left) - read: 278 or 228; checked: image, decode, transcription; in *repetay*, a hole.
- 132 (3 June, 0247 left) - read: 132 or 134; checked: image, decode, transcription; inside a run of nulls, no matter.
- 256 (3 June, 0248 left) - read: 256 or 296; checked: image, decode, transcription; in *on ne doive*, a hole.
- 35 (3 June, 0248 left) - read: 35, at the edge of the page; checked: image, decode, transcription; in *femme*, a hole.
- 317 (3 June, 0248 right) - read: 317, 337 or 357; checked: image, decode, transcription; a stroke from the line above crosses it. *Pologne* is a hole.
- 6 (15 June, 0244 right, line 7, after 185 98 207) - read: 6 or 60; checked: image, decode, transcription; the 6 is clear. After it stands a solid blot, raised above the line, where the other groups have a small point. It is about four times as large as a usual point here and smaller than an open 0. It may be a 0 filled with ink, or one struck out. Our two readers wrote 6, both readers of #3091 wrote 60. *Republique* needs 6; we decided on the sign alone, so the word is a hole (22 Dec 2026; it was counted before).
- 317 (15 June, 0245 left) - read: 317 or 307; checked: image, decode, transcription; cancelled by 405, no matter.
- 147 and 213 in *dispositions* (15 June, 0244 right) - read: as written; checked: image, decode, transcription; the copyist's slips for 197 and 212, a hole.
- 169 in *par*, twice (3 June, 0248 left) - read: as written; checked: image, decode, transcription; the copyist's slip for 167, both holes.
- 317 and 148 (15 June, 0244 right) - read: 317 *Pologne* and 148 *rendre*; checked: image, decode, transcription; the second reader had 337 and 128. Settled by a reader who knew the values. The print of 1886 has both words.
- 59 (15 June, 0245 right) - read: 59; checked: image, decode, transcription; written close to 99. The first reader had a doubt, the second none. *Peuvent* is counted as read.
- 95 in *discours* and 312 in *cadileskjer* (3 June, 0248 left) - read: as written; checked: image, decode, transcription; the copyist's slips for 59 and 212, both holes.

**A slip that explains itself.** On 15 June the copy has 314. 651. 93. 15. With the points moved, 314. 65. 193. 15 is *j'ay esté*, which the sentence wants. The digits are right and the points wrong. We leave both words as holes.

**Two dates.** On 3 June the cipher has *le 30* and *le 14 de l'autre mois*. By the key, 30 is k and 14 is e. They are surely plain day numbers: the clear opening of the same letter dates the council "le 14 de l'autre mois", and the letters of 1690 write 40 for itself in "40 mille écus". Both are holes all the same.

## Remaining gaps

All 48 holes are listed one by one, with the reason, in `words.tsv`.

- 3 June: words in which the copy has a wrong, missing or extra group (24) - blocker: needs-physical-access; the key is not in doubt here, the copyist's numbers are. The received original with its decipherment (Affaires étrangères, Correspondance politique, Turquie 24) would settle them.
- 3 June: words resting on a group without a proved value (9) - blocker: no-key-material; 123, 153, 297, 300, 304, 371 and 409 stand once or have no value. More glossed despatches in this code (CADN 166PO/A/6, 1699) or the original would settle them.
- 3 June: doubtful signs 278, 256, 35 and 317 (4 words) - blocker: illegible; blots and a crossing stroke on the only copy we know. The original would settle them.
- 3 June: 14 and 30 in the two dates (2 words) - blocker: no-key-material; no document says how this code wrote numbers. The original would settle them.
- 15 June: *republique*, one doubtful sign, 6 or 60 (1 word) - blocker: illegible; a blot after the 6 on the only copy we know. The original would settle it.
- 15 June: eight words - blocker: needs-physical-access; six have the copyist's slips or left-out groups, and 244 and 75 have no proved value. *Moldavie* and *envoyé* stand in the print of 1886. The original would settle the rest.

## Escalation

- [x] siblings: every open code looked up in the letters of 1690 and the glosses of 1699
- [x] clear-pages: the volume's machine-read text searched for a decipherment; none
- [x] known-keys: the code of 1690 fits; the code of `chateauneuf1691` does not
- [x] print: Hurmuzaki, Rycaut, *Finch Papers* V; only the extract of 1886 found
- [x] key-rebuild: values added from print, contexts and layout; the cancelling signs found
- [x] retry: every hole gone through again with the new key and the cancelling rule

## How it was checked

- Transcription, reading and count were made by AI agents (claude-opus-5-5 and claude-opus-5-6).
- An agent that had not built the first reading checked it on 21 December 2026: it transcribed eight lines blind (69 of 70 groups the same), recounted with its own script, and listed 16 defects. All were mended. The cancelling rule, the later values and the new count came after that check.
- A second agent that had built none of it checked the package on 22 December 2026. It rebuilt the 11 places of 1690 from the published cipher text, tried other explanations of 405 to 407 (plain nulls; cancelling the group after; cancelling two groups) and found that none fits, confirmed the 20 later values, copied eight more lines (90 of 90 groups the same), compared every clear passage in `reading/` with the image, and recounted. Its corrections are in this text.
- `python decode.py --check` rebuilds the decryptions, readings and counts and compares them with the files. It fails if a word counted as read is not spelt by the key.

## Files

- `ct/` the two letters: groups line by line, clear text in braces
- `key.tsv` value, source and grade of every group (C from outside or print, I from contexts or layout, M a guess that is not counted)
- `words.tsv` the groups cut into words; for each hole the reason
- `decode.py`, `decryption/`, `reading/`, `translation/`, `counts.tsv`
- `control/` the cancelling signs in 1690 and 1693, the layout test, the test against the print (`heldout/`: plan, first key, first transcription, print, script)
- `second_reading/` the blind transcription
- `validation.tsv` the pairs for the repository's statistical test

## Source and rights

Nationaal Archief, The Hague, 1.01.02 (Staten-Generaal), inv. 11691, scans 0244-0249: https://www.nationaalarchief.nl/onderzoeken/archief/1.01.02/invnr/11691/file/NL-HaNA_1.01.02_11691_0244

The scans came from the archive's open online image service, without an account or an order. We did not note the archive's terms of use, and no scan is copied here. The extract of 1886 is out of copyright. Rycaut was read in the machine-read text of the archive.org copy `india.history.resource.84761`. The letters of 1690 were read on S. Tomokiyo's site Cryptiana (http://cryptiana.web.fc2.com/, page "louisxiv2").
