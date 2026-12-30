# Jean de La Croix de Chevrières to Henri IV, Turin, 6 May 1607

*Note of 24 December 2026 (recounted 30 December 2026 under PR #4889): the main files have the reading of 23 December. By the clerk's glosses alone, 150 of 170 cipher groups (88.2%, 20 open) are spelled; with the clear leaf f. 62 (recounted in `clear_words_2026-12-30.tsv` and `recount.py --check`), 164 of 170 cipher groups (96.5%, 6 open; 162 of 170 = 95.3% without the two one-letter slips M04.04 and M11.06) count as read, keeping the 150 key-alone count side by side. The text from here to the section on the clear slip describes the state of 11 December 2026, whose files are in `main_20261211/`. See the last two sections.*

30 December 2026: state set to read by the rule of issue #4889 (words given by a clear copy of the same message count). 164 of 170 cipher groups with the clear leaf f. 62. The leaf paraphrases in places.

The closing passage attributes an unidentified matter to a design concerning Geneva (*l’attribue au dessein de Genève*). On the verso, La Croix names Léopold, speaks of his marriage, and writes that the Marquis of Castillon has spoken for someone. The proposed spouse remains unidentified. [Recto, canvas 536](https://gallica.bnf.fr/ark:/12148/btv1b90573494/f536.item) · [Verso, canvas 535](https://gallica.bnf.fr/ark:/12148/btv1b90573494/f535.item)

The reading covers 85 of 171 cipher groups. These groups can represent word parts, words or phrases. The count excludes all 22 stretches of ordinary script. It includes only groups with both a determinate key value and a defensible reading in context. The French retains the manuscript divisions. For example, *de Italie* reads *d’Italie*. Italics identify clear script, including expressions that may themselves be cover names. The marks in the English have the same scope. [French reading](reading_fr.md) · [English translation](translation_en.md) · [Group-by-group evidence](decryption.tsv)

## Manuscript and edition

Bibliothèque nationale de France, Département des Manuscrits, Français 16913. Read the two faces in reverse film order. The folio number 37 on canvas 536 appears reversed through the paper on 535, suggesting f. 37r–v. The canvas numbers are the secure references. The edition cited in catalogue 2916 should be Moriz Ritter, *Die Union und Heinrich IV.*, volume II of *Briefe und Acten zur Geschichte des Dreißigjährigen Krieges* (1874), note 1 to no. 294, p. 554. No. 294 prints extracts from the **11 May** dispatch. Its note summarizes the clear text of **6 May** and describes the cipher ending as unresolved. [Ritter, pp. 553–554](https://archive.org/details/briefeundactenz00kommgoog/page/554/mode/1up)

## Key and checks

The clerk wrote contemporary French above the cipher in the dispatch signed 11 May. Aligning those words supplies letter values, numerical syllables and jargon terms. References in the key give the Gallica canvas followed by a numbered alignment. Of the 240 gloss rows, 187 come from the 11 May manuscript, including later comparisons, 49 from the 13 May letter (refs 518.*) and four from the 7 June letter (refs 500.* and 501.*). Ritter’s extracts help identify the dispatch. His print and its manuscript count as one witness. In the target transcription, spaces divide signs and vertical bars divide groups. An equals sign introduces ordinary writing, an at sign introduces a jargon word, and a question mark marks a doubtful sign. The labels bar, d and dd distinguish an overbar, one point and two points. REP repeats the preceding letter. [Transcription](transcription.tsv) · [Key](key.tsv) · [Clerk’s glosses](glosses.tsv) · [Manuscript example](https://gallica.bnf.fr/ark:/12148/btv1b90573494/f528.item)

The original key predicted 28 of 78 aligned gloss groups exactly on a separately signed 13 May dispatch. It predicted *Genève* correctly and gave *verre* for *Verrue*. Bare 14 and 20 sometimes have different readings in that letter. Some words had been mentioned in earlier research notes. Excluding the potentially exposed groups gives 21 of 63 exact. The predictions were fixed locally with no public timestamp. This test stays frozen as it was run. [All predictions against the clerk](may13.tsv) · [May 13 manuscript](https://gallica.bnf.fr/ark:/12148/btv1b90573494/f518.item)

After the test, the 13 May glosses were added to the key. Of the 69 cipher groups on 13 May that carry a gloss, 49 align sign by sign. Twelve contain a doubtful sign and eight spell the word differently from the gloss (*gents* for *gens*, *come* for *comme*); these twenty stay out. The added groups give values to four labels that do not occur in the 6 May ending: 16 *estre*, 22 *remis*, and two word signs for *que* and *pour*. They also give a second value to eight signs: 14 *et*, 20 *vous*, 6dd *qui*, C *a*, G *q*, I *a* or *p*, K *r* or *u*, LL *n*. The replay keeps the 11 May value for these signs and declares the 13 May value as an alternative (`POLYPHONY` in [replay.py](replay.py)). Some of the differences may come from signs that look alike and were given one label on 13 May; the 13 May image has not been rechecked for them. Of the 85 groups read, 24 contain one of the eight signs. Their readings use the 11 May value and fit their sentence. The count stays at 85 of 171.

A second reader independently transcribed the two target faces and checked sixteen gloss alignments on the other dispatch. The independent copy uses visual labels of its own. A question mark marks a doubtful sign, an overbar is written as an underscore, and PW marks a word in ordinary-looking script. [Independent transcription](independent_transcription.tsv) · [Independent gloss checks](independent_glosses.tsv) Three instances of free-standing q glossed *le* support the readings *par-le*, *pour le* and *le projet*. Seven groups entered the count, and the ambiguous B10.07 left it. On canvas 527 the clerk’s *marquis de Castillon* straddles two cipher lines. On 535 the whole surname is on one line. [Clerk’s comparison](https://gallica.bnf.fr/ark:/12148/btv1b90573494/f527.item)

## Transcription doubts

- B10.07 (avoine or avane) - read: left open, no reading counted; checked: image, decode; the glosses give *Infante* for the first spelling and *argent* for the second, and the image admits both, so the strict reading leaves a gap.
- B05.04 (esabelle) - read: left open between Spain and Spaniards; checked: image, decode; the clerk uses *esabelle* for both, and either gives supporters of the Spanish side in the Grisons. The English leaves the choice open.
- B08.03 (Léopold) - read: *Léopold* if the first sign is read as *le*; checked: image, decode; the unambiguous spelling at M05 is included in the count, this one is not.
- B06.05 and M09.03 (dotted 3) - read: *contre* and *continue* as suggestions only; checked: image, decode; a comparison with *consommation* on canvas 531 suggests them, and the dots remain uncertain, so neither is counted.
- M04.06 (etamu) - read: *etamu*, the unit of the sum left open; checked: image, decode; it resembles *etamu*, glossed *écus* on canvas 529 after the first count. The amount before *mil* is unread, and the strict edition leaves the monetary unit open.
- M08 (Fornement) and M02 (vrte) - read: *Fornement* as an uncertain ordinary-script word, *vrte* unexpanded; checked: image, decode (ordinary script, nothing to decode); neither counts as a decipherment.

## Remaining gaps

Since 24 December 2026 six groups are not read:

- B04.03, B04.10, M02.08, M04.04 and M11.06 - blocker: too-short; each group occurs once, so a slip of the writer and a wrong sign cannot be told apart, and the value of 15 is not settled
- M03.11 (marks at the end of the line) - blocker: illegible; perhaps a filler, and the clear leaf has nothing that must stand there

The rest of this section is the state of 11 December 2026.

The line and group identifiers in the decryption locate every uncredited group. The 86 groups left open fall into four kinds.

- Groups with no key value (50: 25 single codes or signs and 25 letter groups with at least one unvalued sign; the commonest unvalued signs are the overlined tall s (7 occurrences), 1 with two points (6), the large E (4), S (4) and 20 with two points (3)) - blocker: no-key-material; no key or glossed passage gives these signs a value. S and 20dd carry two different glosses on 11 May; the others are glossed nowhere in the 11 May, 13 May or 7 June letters, or are doubtful readings of a sign (five). B11.02 (overlined tall s with the crossed eta) has the whole-group gloss *qu'il* on 7 June, which does not say what the overlined tall s gives alone, so it stays uncredited because both its neighbours are unread. The only key in the volume is Gueffier's of 1610 (see Escalation).
- Jargon words with no value: *esabelle* (twice) and *ocara* (once) - blocker: no-key-material; the clerk glosses *esabelle* both as *Espagne* and as *Espagnols*, *ocara* is not glossed, and no list of La Croix's jargon is known.
- Groups with key values that are not credited (33) - blocker: too-short; most are short words (*a*, *de*, *la*, *en*, *au*, *pour*, *par*) standing between unread groups, so there is no sentence to check them in. Four give strings that are not French words as transcribed (*ncy*, *leslepion*, *qopold*, *speue*), one gives *louee* in an unread clause, and three rest on a doubtful label (*avoine* or *avane*, *etamu*) or on a title (19, *le roi d'Espagne*) whose clause is unread. They will be credited only when their neighbours are read.
- Cover names in ordinary script (*le mousquet*, *plombier*, *la plate forme*, *de la poste*, the months *juillet*, *octobre*, *novembre*, and *l'aulne*) - blocker: no-key-material; they are not glossed in the 11 May or 13 May letters or in the glossed passages of 7 June, and the jargon list at ff. 69v-70r is a different jargon. One should not infer a wedding date from a month cover name.

## Escalation

- [x] siblings: the letter of 7 June 1607 and the dispatch of 13 May were worked into the key; the letters of 25 May were seen at overview resolution (below). This is Ritter no. 295 (“Ms. fr. 16913 n. 13”), on canvases 502 to 496, signed and dated *ce 7 juing* on 496, with the address on 495. Ritter prints extracts of the clear text and does not mention cipher. It has three short cipher passages with the clerk's French above them: one line on canvas 501 and two passages on canvas 500. They were transcribed at native resolution, group by group. The clerk glosses 16 groups. Three glosses agree with values already in the key: *a S. Jehan* is *Madame*, the overbarred P is *pour*, and *amana* is *l'alliance*. They were added to the key as further occurrences. One glosses the two-sign group of B11.02 (overlined tall s, crossed eta) as *qu'il*; it was added as a whole group, like *consommation* on 11 May (see Remaining gaps). The other twelve were not added. Over 20 and 19 the clerk writes *aux autres*, and over 14 and LL *qui*, which conflict with the 11 May values (*avec*, *le roi d'Espagne*, *son* or *et*, *m*). Over the dotted 3 he wrote only two points, and over 93 he struck out his word. The remaining letter groups were not matched sign by sign to the 11 May labels. The letter adds no credited group. [Glossed groups of 7 June](june7.tsv) · [Canvas 501](https://gallica.bnf.fr/ark:/12148/btv1b90573494/f501.item) · [Canvas 500](https://gallica.bnf.fr/ark:/12148/btv1b90573494/f500.item) These are two letters of 25 May (canvases 508–507 and 504 to the King, 510 to a minister), seen at overview resolution. No glossed cipher was noticed on 508 and 507. These were added to the key (see Key and checks). They give no new value to any sign of the 6 May ending.
- [x] clear-pages: a clear copy of the passage was found on f. 62 (views 486 and 485) on 23 Dec 2026, see the last section. Before that: the catalogue description of fr. 16913 lists no clear copy or decipherment leaf near the dispatch, only Gueffier's key; the decipherments in the volume are the clerk's interlinear French on the other dispatches (siblings), and no page of the volume was found to be a decipherment of the 6 May ending.
- [x] known-keys: The catalogue description of fr. 16913 (BnF Archives et manuscrits) lists one key: “Chiffres ou jargon de Mr Gueffier (f. 69)”. It occupies ff. 69v–71r. Folio 69r (canvas 472) and f. 70v (canvas 469) are blank except for endorsements. The jargon list fills f. 69v and f. 70r (canvases 471 and 470). It gives persons and places (the pope, cardinals, princes, French courtiers, towns) against ordinary nouns with an article and saints' names; the pope is *l'estoille*, where the 11 May clerk glosses *le printemps*. Folio 71r (canvas 468) is a large folded sheet with the cipher table: an alphabet of about 23 letters with three or four signs each (numerals, letters and invented shapes), then about 170 numbered titles, persons, places, words and syllables, some numbers with an overbar or two points. The slip folded over its head is endorsed with the year 1610 beside a word hidden by the fold, and *cotté 11*. Its values are not La Croix's: in this table the overbarred 14 is *Bourg en Bresse*, *sa* and *sy* are 22 and 24, and Milan and Savoie have numbers (44 and 18), while the 11 May clerk glosses the overbarred 14 as *le comte* and 11 and 12 as *sa* and *si*, and La Croix writes Milan and Savoie as jargon words (*moyan*, *ast*). The table and the list are Gueffier's, for his embassy from August 1610, and neither was applied. In the BnF Archives et manuscrits search for *chiffres* (2,629 records), the index entry for La Croix (Saint-Vallier) occurs on one record, this volume. Cryptiana's pages on the ciphers of Henri IV and Louis XIII do not mention La Croix. [Canvas 471](https://gallica.bnf.fr/ark:/12148/btv1b90573494/f471.item) · [Canvas 470](https://gallica.bnf.fr/ark:/12148/btv1b90573494/f470.item) · [Canvas 468](https://gallica.bnf.fr/ark:/12148/btv1b90573494/f468.item)
- [x] print: the catalogue, the Ritter and Philippson volumes, Gallica's royal *Lettres missives*, Google Books and Zenodo were searched by correspondent, shelfmark and date; no decipherment of these two faces was found (details below).
- [x] key-rebuild: the 13 May and 7 June glosses were added to the key (see Key and checks); they give no new value to a sign of the 6 May ending. No annealing or bracketing was run for the 50 groups with no value: each unvalued sign occurs at most 7 times and none has a gloss, and whether context scoring could fix any of them was not tested.
- [x] retry: every group was re-checked against the extended key by `replay.py` after the 13 May and 7 June additions; the count stays at 85 of 171 and no unread group gained a value.

The catalogue, the Ritter and Philippson volumes, Gallica’s royal *Lettres missives*, Google Books and Zenodo were searched by correspondent, shelfmark and date. The Zenodo search included the Shobrook and Prizmic author records. DECODE, Tomokiyo's list of unsolved ciphers and Lasry's list were searched at catalogue vetting (15–16 Nov 2026) with no match, and our own search of the Tomokiyo and Lasry lists and Cryptiana's Henri IV pages found none. Philippson cites the dispatch and discusses the Geneva negotiations. No earlier decipherment of these two faces was located. A manuscript copy or unindexed edition could change that finding. [Ritter](https://archive.org/details/briefeundactenz00kommgoog/page/554/mode/1up) · [Philippson](https://archive.org/details/11414777bsb)

Craig Vander Galien directed the work and takes responsibility for this contribution. AI tools (Codex, Claude and Gemini) transcribed and deciphered the text and aligned the glosses. The BnF manifest credits the Département des Manuscrits and gives the No Copyright – Non-Commercial Use Only rights statement. This edition links the public images. [BnF manifest](https://openapi.bnf.fr/iiif/presentation/v3/ark:/12148/btv1b90573494/manifest.json)

## Clear slip on f. 62 and check of 23 December 2026

**A clear copy of this passage is in the same volume.** A small leaf numbered 21 and f. 62 (Gallica views [f486](https://gallica.bnf.fr/ark:/12148/btv1b90573494/f486.item), recto, and [f485](https://gallica.bnf.fr/ark:/12148/btv1b90573494/f485.item), verso) gives the cipher ending of 6 May in clear French, from *Le Comte de fuentes ne desarme point* to *le filz aysné du Duc de Mantoue*. It names nobody as its writer and has no date; the hand looks like an office hand of the time. It follows the cipher in order, solves the cover names, and paraphrases in places. The Escalation line "clear-pages" above, which found no such leaf, is therefore out of date. We do not know whether anyone has noticed or printed the leaf before. [Our line-by-line copy](verification_kubafracek/slip_f62.txt)

**Order of work.** Both cipher pages were first copied from the images by shape, before the files of this folder were opened (only the names in the sign column of `key.tsv` and the header of `transcription.tsv` had been seen). The copy has the SHA-256 `0d2c61aaa5f7deca74128f11cfecca3b18358b31d1b539a906a1c3c03b6bef45`. Then the glosses on views 501, 518 and 526–532 were read again for signs without a value, and the slip was found last. This order rests on our own record. The gloss values were not written to a file before the slip was seen, so the slip is not a blind test of them.

**Signs.** After mapping the two sets of labels, 420 of 446 signs are equal (94.2%), and 24 places differ. The image supports the blind copy in most of them and the main file in one (*l'attribue*, B03.04); four stay open. Two corrections matter for words: the t-h ligature (c) in B06.09 and B10.03, which gives *l'eslection* and *sceue* where the main file has *leslepion* and *speue*. [Differences and decisions](verification_kubafracek/differences.tsv)

**New values from the clerk's glosses:** the overlined tall s *qui*, S with comma *les*, dotted 1 *ce*, dotted 14 *et*, dotted 15 *est*, dotted 16 *estre*, dotted 11 *da*, dotted 3 *con*, dotted 20 *faire*, 10 *se*, overlined 10 *la République de Venise*, the large E *s*. In the ordinary script, *le fresne* (B02, printed above as *la frescheur*) is Fuentes, *le mousquet* the Archduke, and *la poiste* (B08) the Queen of Spain. [Values and places](verification_kubafracek/new_values.tsv)

**From the slip alone:** the sign of B02.05 and B04.02 *mais*, dotted 2 *c'est* (both places fit), 26 *car*, 19 *tient*, *ocara* *opinion*, *fasara* *frère*, B10.07 *advis*, and the cover names *plombier* (the grand seigneur), *la plateforme* (the Empire), *juillet* (the Duke of Savoy), *octobre* and *novembre* (his eldest and second daughters), *fourniment* (the Emperor), *cafaru* (*conclusion*; 530.29 has *cafara*, *confédérés*) and *l'aulne* (the eldest son of the Duke of Mantua).

**Count.** Of 170 groups (M09.06 is the ordinary word *on* and is left out), 150 are spelled by values from the glosses, 14 need at least one value from the slip, and 6 are not read (B04.03, B04.10, M02.08, M03.11, M04.04, M11.06). Of the 150, 144 agree with the slip and 6 have no matching word there. The agreement with the slip was judged group by group by us; `check_v2.py` checks the spelling and the counts. A sign with competing glosses may take any of its attested values. As a control, 95.4% of the 628 letters of these groups are found in order in the slip, against a mean of 52.1% and a best of 57.1% for 1,000 keys with shuffled values. For the groups that were open in the main file the figures are 96.4%, 76.0% and 81.9%. The second control has fewer letters and mostly short words, and it is the weaker one. [Groups](verification_kubafracek/groups_v2_checked.tsv) · [Reading and translation](verification_kubafracek/reading_v2.md)

**Four of the 85 strict readings change:** B02.08 and B11.08 *forces*, not *frais* (the word is *fagara*, and its glosses on views 529 and 527 read *forces*); B08.04 *frère*, not *forces* (*fasara*); M02.05 *pays*, not *Espagnols* (*pabila*). Of the other 81, 78 agree with the slip and three have no matching word there (B10.01, B10.02, B11.09).

**Still unsure.** B11.10 spells *souspeson* (*soupçon*), but the slip has *les trouppes dudit conte de fuentes* at that place. The number 15 seems to be *sent* in *naissent* and does not fit B04.10, where the slip has *amoindrist*. In B09.06 the letter has *parce que* and the slip a short word, perhaps *car*. In B10.02 the letter has *si tost* and the slip *toute(?)*. The slip was read by us only, and no palaeographer has checked it.

The main files, the count of 85 of 171 and the review grade are unchanged, because `replay.py` is tied to them. Whether to move to the new count is left to the maintainers. If they do, the reading rests partly on a contemporary clear copy.

Work of Jakub Frąckiewicz (KubaFracek) with Claude (Anthropic) through Claude Code. It builds on the transcription, key and gloss table directed by Craig Vander Galien. Checks: `python verification_kubafracek/compare.py` and `python verification_kubafracek/check_v2.py`.

## Main files moved to the new reading, 24 December 2026

The maintainers asked for this in the review of pull request 3440. The corrections come from `verification_kubafracek/`. The signs, readings and values are those of the section above; what is new here is their place in the main files.

**Count.** 150 of 170 cipher groups (88.2%) are spelled by values from the clerk's glosses alone. This is the share in `profile.json`. With the clear leaf f. 62 it is 164 of 170 (96.5%). 6 groups are not read: B04.03, B04.10, M02.08, M03.11, M04.04, M11.06. `python replay.py` counts these from `decryption.tsv`.

**The 14 words that rest on the leaf** stand in braces in [decryption.tsv](decryption.tsv), [reading_fr.md](reading_fr.md) and [translation_en.md](translation_en.md): B02.05 mais, B02.11 naissent, B03.02 discours, B04.02 mais, B07.06 ha, B07.12 opinion, B07.13 que, B08.04 frere, B09.05 c’est, B10.07 advis, M01.03 dehors, M02.03 car, M03.09 tient, M11.01 c’est. In [key.tsv](key.tsv) their values have the grade *clear leaf f. 62 only*, no glosses, and refs that begin with `leaf:`. The English marks 13 places, because *ha* (B07.06) has no word of its own there. The 14 words are left out of `validation.tsv`, and `replay.tsv` lists each of these words as marked or as a sign with no value.

**Limits.** The gloss values were not written to a file before the leaf was seen, so the leaf is no blind test of them. Of the 150 groups, 50 contain a sign with competing glosses. The replay now takes the commonest value of such a sign (before, a sign whose 11 May glosses disagreed had no value). One group needs another attested value: B08.03 *Léopold*, where the free-standing q is *le* and not *q* (`CHOICE` in `replay.py`). 14 keeps the value *et* from two places of the 13 May letter (518.I.07, 518.K.06), which were not looked at again. The meanings of the cover names in brackets in the French are not counted groups; apart from Fuentes, the Archduke and the Queen of Spain they too rest on the leaf.

**Signs left as they were.** B08.03 (last sign), B09.02, M03.11 and M05.03 are open in `differences.tsv` and keep the signs of 11 December. M07.02 keeps `Gq`, where `differences.tsv` prefers a crossed eta: *marquis* needs q there, and `groups_v2.tsv` kept it too. None of these changes a reading.

**The earlier files.** The transcription, key, group table, French and English of 11 December 2026 are kept unchanged in `main_20261211/`. `compare.py` and `check_v2.py` now read the transcription and key there, and give the same figures as before. `may13.tsv`, `june7.tsv` and the frozen test of 28 in 78 are unchanged. `june7.tsv` still has the group of 501.02 as first seen.

**Statistical test.** `_validate.py` was run again on the 150 groups and passes. It scores 386 signs of 72 types at -1.940 per letter, against -3.598 for random keys (z 7.7) and at best -2.239 for keys refitted to shuffled text (z 10.9). On 11 December it scored 236 signs of 56 types at -1.933, against -3.763 (z 6.9) and -2.119 (z 6.3).

**The French text** is the one of `reading_v2.md`, letter for letter. `replay.py` checks it against the groups. It departs from the signs in the places listed under `SPELLING`: three elisions (B05.03, B09.09, M01.05), *l'eslection* for *leslecion* (B06.09), *escus* for *écus* (M04.06), *ville* for *vtre* (M02.12) and *foulle* for *foule* (M04.13).

**Credit.** The solution is Craig Vander Galien's: the transcription, the key and the gloss table that he directed are the base of every file here. Corrections: Jakub Frąckiewicz (KubaFracek) with Claude (Anthropic) through Claude Code. No palaeographer has checked the leaf or the new glosses.

### Changed lines

Signs and clear words in `transcription.tsv` (32 places; the same lines change in `decryption.tsv` and `validation.tsv`):

| Group | Before | Now | Reason |
|---|---|---|---|
| B02.01 | `=cependant_la_frescheur` | `=cependant_le_fresne` | image: *le fresne* |
| B02.03 | `6d Eplus Y FF LLx R` | `6dd Eplus Y FF LLx R` | two points on the image |
| B02.06 | `BigE ?R K FF X Iplus D` | `BigE Rtail K FF X Iplus D` | looped a, not R |
| B02.08 | `@fagnea` | `@fagara` | the word is *fagara* |
| B02.09 | `6d` | `6dd` | two points on the image |
| B03.02 | `TallS I E ?H K Cplus FF Eplus` | `TallS I E tt= k Cplus FF Eplus` | double t with bars and a letter k |
| B03.07 | `6d` | `6dd` | two points on the image |
| B04.02 | `Rcomma` | `Rdot` | same sign as B02.05 |
| B05.03 | `6d` | `6dd` | two points on the image |
| B06.09 | `Mplus R E Mplus R H I Mbar` | `Mplus R E Mplus R K I Mbar` | t-h ligature (K), not H |
| B06.10 | `6d` | `6dd` | two points on the image |
| B08.05 | `=de_la_poste` | `=de_la_poiste` | image: *poiste* |
| B09.03 | `SS Y nbar Y N TallS` | `SS Y nbar Y N 1dd` | 1 with two points |
| B09.04 | `Rlongbar` | `Rbar` | same sign as Rbar |
| B10.03 | `E H R Cplus Rhash` | `BigE K R Cplus Rhash` | E and t-h ligature (K), not E and H |
| B10.07 | `@avoine` | `@anauu` | the word is *anauu* |
| B11.02 | `TallSbar Iplus` | `TallSbar Mplus` | low m with crossed tail; the tail is not certain |
| B11.06 | `6d` | `6dd` | two points on the image |
| B11.08 | `@fagnea` | `@fagara` | the word is *fagara* |
| M01.01 | `=daultre` | `=demeurer` | image: *demeurer* |
| M02.02 | `6dd ?11dd N Eplus` | `6dd 11dd N Eplus` | the sign is clear |
| M02.05 | `@padda` | `@pabila` | the word is *pabila* |
| M02.08 | `Gqplus C H F E` | `Iplus C H F E` | crossed eta; the group stays unread |
| M02.12 | `=vrte` | `=vtre` | image: *vtre*; on view 529 the clerk writes *villes* and *ville* over the same word |
| M04.13 | `(none)` | `=oultre_la_foule` | words in the margin, with a mark that puts them after M04.08; given at the line end so that no id moves |
| M06.07 | `=le_mois_doctobre_advise_quen_haye` | `=le_mois_doctobre_encore_que_on_haye` | image: *encore que on haye* |
| M07.01 | `=aussi_venant_que_le` | `=aussi_opinion_que_le` | image: *aussi opinion que le* |
| M08.01 | `=Fornement_et_jeune_gentilhomme_qui_est` | `=fourniment_et_quung_gentilhomme_qui_est` | image: *fourniment et qu’ung gentilhomme* |
| M08.05 | `hash` | `11` | number 11 |
| M09.06 | `O Y` | `=on_croit_que_on_attend_la_cafaru` | ordinary word *on*, not cipher: it belongs to the clear stretch that follows, which moves from M09.07 to M09.06; there the image has *la cafaru* |
| M10.03 | `=du_mois_doctobre_qui_est_fera` | `=du_mois_doctobre_qui_est_fort` | image: *qui est fort* |
| M11.08 | `1dd Mplus Cplus ?Lam` | `1dd Mplus Cplus A` | crossed y sign, not lambda |

Readings in `decryption.tsv` that were strict and change:

| Group | Before | Now |
|---|---|---|
| B02.08 | frais | forces (strict) |
| B08.04 | forces | {frere} (leaf) |
| B11.08 | frais | forces (strict) |
| M02.05 | Espagnols | pays (strict) |

Groups in `decryption.tsv` that were open and are now read from gloss values (66): B02.06 s’acroit; B02.09 de; B03.03 qui; B04.08 qui; B04.09 a; B05.01 les; B05.04 Espagne; B05.07 qui; B06.01 qui; B06.02 a; B06.05 contre; B06.06 la Republicque de Venize; B06.07 qui; B06.08 a; B06.09 l’eslecion; B06.10 de; B07.01 a; B07.02 la; B07.03 diette; B07.09 faire; B07.10 avec; B07.14 ce; B07.15 sera; B08.01 pour; B08.03 Léopold; B09.03 d’aparance; B09.04 que; B09.06 parce que; B10.03 sceue; B10.05 Espagne; B11.01 ce; B11.02 qu’il; B11.03 aura; B11.04 a; B11.05 faire; B11.10 souspeson; M01.02 au; M02.01 au; M02.02 dedans; M02.04 le; M02.06 en; M02.07 est; M02.10 et; M02.11 la; M03.01 qui; M03.02 veoid; M03.03 et; M03.04 dict; M03.08 on; M03.10 la; M04.01 despence; M04.02 estre; M04.06 écus; M04.09 ce; M04.10 la; M04.11 ha; M04.12 esté dict; M05.01 par; M08.05 sa; M09.02 en; M09.03 continue; M10.04 louee; M11.03 pour; M11.07 faire; M11.08 celuy; M11.10 avec.

Groups that were open and are now read with the leaf (13): B02.05 mais; B02.11 naissent; B03.02 discours; B04.02 mais; B07.06 ha; B07.12 opinion; B07.13 que; B09.05 c’est; B10.07 advis; M01.03 dehors; M02.03 car; M03.09 tient; M11.01 c’est.

Rows of `glosses.tsv` corrected (6; `key.tsv` is built from this file):

| Ref | Before | Now |
|---|---|---|
| 530.30 | `@fasara` = forces | `@fagara` = forces |
| 529.09 | `@fagnea` = frais | `@fagara` = forces |
| 527.09 | `@fagnea` = frais | `@fagara` = forces |
| 518.F.02 | `14` = et | `14dd` = et |
| 518.I.03 | `16` = estre | `16dd` = estre |
| 501.02 | `TallSbar Iplus` = qu'il | `TallSbar Mplus` = qui l |

Rows added to `glosses.tsv` (15, of now 255), each with its place in the note column: 518.N.01, 518.N.02, 526.N.01, 528.N.01, 528.N.02, 529.N.01, 529.N.02, 530.N.01, 530.N.02, 530.N.03, 530.N.04, 531.N.01, 531.N.02, 531.N.03, 532.N.01.

Rows of `key.tsv` (40):

| Sign | Value | Row | Grade | Refs |
|---|---|---|---|---|
| `10` | se | new | from 10E = ses with E = s | 528.56, 530.07, 530.21, 530.23, 530.31, 530.32, 527.05 |
| `10bar` | la Republicque de Venize | new | twice | 529.N.01, 532.N.01 |
| `11dd` | da | new | single | 528.N.02 |
| `14` | et | changed | twice; competing values | 2 occurrences, was 3 |
| `14dd` | et | new | repeated (3+) | 518.F.02, 530.N.02, 530.N.03 |
| `15` | sent | new | clear leaf f. 62 only | leaf:B02.11 |
| `15dd` | est | new | single | 518.N.02 |
| `16` | estre | removed |  | 518.I.03 |
| `16dd` | estre | new | single | 518.I.03 |
| `19` | tient | new | clear leaf f. 62 only; the glosses give another value | leaf:M03.09 |
| `1dd` | ce | new | twice | 526.N.01, 530.N.01 |
| `20dd` | faire | changed | repeated (3+); competing values | 3 occurrences, was 1 |
| `26` | car | new | clear leaf f. 62 only | leaf:M02.03 |
| `2dd` | cest | new | clear leaf f. 62 only | leaf:B09.05, M11.01 |
| `3dd` | con | new | single | 531.N.03 |
| `6dd` | que | new | clear leaf f. 62 only; the glosses give another value | leaf:B07.13 |
| `@anauu` | advis | new | clear leaf f. 62 only | leaf:B10.07 |
| `@fagara` | forces | new | repeated (3+) | 530.30, 529.09, 527.09 |
| `@fagnea` | frais | removed |  | 529.09, 527.09 |
| `@fasara` | forces | removed |  | 530.30 |
| `@fasara` | frere | new | clear leaf f. 62 only | leaf:B08.04 |
| `@ocara` | opinion | new | clear leaf f. 62 only | leaf:B07.12 |
| `BigE` | s | new | same letter as E | 518, 527, 530 |
| `E` | s | changed | repeated (3+) | 23 occurrences, was 22 |
| `Gq` | le | new | q as a word or word beginning; the free-standing q of Gqcomma | 528.35, 528.41, 528.46 |
| `Gqbar` | or | new | clear leaf f. 62 only | leaf:M01.03 |
| `I` | i | changed | repeated (3+); competing values | 26 occurrences, was 25 |
| `Mplus` | l | changed | twice | 2 occurrences, was 1 |
| `N` | n | changed | repeated (3+) | 29 occurrences, was 28 |
| `Oplus` | h | new | clear leaf f. 62 only | leaf:B07.06 |
| `Rdot` | mais | new | clear leaf f. 62 only | leaf:B02.05, B04.02 |
| `Rtail` | a | new | same shape as Y (mariage, Madame, Naples) | 518, 531 |
| `T` | t | changed | repeated (3+) | 18 occurrences, was 17 |
| `TallS` | d | new | clear leaf f. 62 only | leaf:B03.02 |
| `TallSbar` | qui | new | repeated (3+) | 501.02, 518.N.01, 528.N.01 |
| `TallSbar Iplus` | qu'il | removed |  | 501.02 |
| `TallScomma` | les | new | twice | 531.N.01, 531.N.02 |
| `X` | o | changed | repeated (3+) | 27 occurrences, was 26 |
| `k` | o | new | clear leaf f. 62 only | leaf:B03.02 |
| `tt=` | c | new | clear leaf f. 62 only | leaf:B03.02 |

Other files: `replay.py` (leaf state, commonest value, checks of the French and English, new counts), `replay.json`, `replay.tsv` and `validation.tsv` (rebuilt), `reading_fr.md` and `translation_en.md` (replaced), `profile.json` (count, gaps, summary, length, prior solution, statistical test, one new step). The review grade in `profile.json` was given to the reading of 11 December and is left as it is, for the maintainers to renew.

## Clear-copy recount (30 December 2026)

Under the clear-copy rule (PR #4889 / #4993), [clear_words_2026-12-30.tsv](clear_words_2026-12-30.tsv) and [recount.py](recount.py) recount all 20 non-strict cipher groups against the contemporary clear leaf on f. 62 (`verification_kubafracek/slip_f62.txt`, found and transcribed by Jakub Frąckiewicz / KubaFracek in PRs #3440 and #3519). No transcription, key, decryption, `state`, or `reading_review` is changed.

| Basis | Groups read | Open | Share |
|---|---:|---:|---:|
| By the clerk's glosses alone (`decryption.tsv` `status=strict`) | 150 / 170 | 20 | 88.2% |
| With clear leaf f. 62 (`clear_words_2026-12-30.tsv`, reviewed) | **164 / 170** | **6** | **96.5%** |
| Without the two 1-letter cipher slips (`M04.04` *six*, `M11.06` *temps*) | 162 / 170 | 8 | 95.3% |

- **Counted (+14):** 12 non-conflicting `leaf` groups (`B02.05` *mais*, `B02.11` *naissent*, `B03.02` *discours*, `B04.02` *mais*, `B07.06` *ha*/*a*, `B07.12` *opinion*, `B08.04` *frere*, `B09.05` *c’est*, `B10.07` *advis*, `M01.03` *dehors*, `M02.03` *car*, `M11.01` *c’est*) plus 2 one-letter cipher slips standing verbatim at their slots on f. 62 (`M04.04` `siy` -> *six*, `M11.06` `semps` -> *temps*).
- **Kept open (6):** `B07.13` (`6dd`, glossed *de* five times on 11 May and *qui* on 13 May) and `M03.09` (`19`, glossed *le roi d'Espagne* on 11 May) are withheld because they contradict `glosses.tsv`; `B04.03` (`ncy` vs *elles(?)*), `B04.10` (`main+15` vs *amoindrist*), `M02.08` (`iuprs` vs *fort*), and `M03.11` (line-end marks absent from f. 62) stay open.
- **Limits and maintainer question:** the scans of f. 62 (Gallica views 486 and 485) were **not** checked on the scan for this recount; the recount relies on `verification_kubafracek/slip_f62.txt`. On the 150 strict gloss-read groups, f. 62 agrees on 141 (94.0%) and departs in wording at 9 places (including *les trouppes dudit conte de fuentes* for *le souspeson* and *amoindrist* for *a [main-15]*), so whether f. 62 qualifies as a clear copy under #4889 is left to the maintainers. Run `python3 targets/lacroix1607/recount.py --check`.
