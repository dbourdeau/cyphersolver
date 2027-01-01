# Vaudreuil to the minister (Berryer), four cipher letters in his 1757 table, Montréal, Apr 1759 and Aug 1760

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

The four letters were written in Montréal. The April 1759 letters (catalogue 1388–1390) reach the project's word threshold, at 0.996, 0.987 and 0.988. Vaudreuil's report of 13 August 1760 (1391) is **read in part**, at 0.930 after the 12 December word recount. Across the four letters 7,534 of 7,631 numerical groups give sense as written. The group counts follow the review of 11 December 2026.

## The merge (24 Nov 2026)

One key, one target: the maintainers decided on 24 Nov 2026 that the three April 1759 letters, which had targets of their own
(`vaudreuil1759a`, `vaudreuil1759b`, `vaudreuil1759c`; catalogue 1388-1390), belong here, since all four are in Vaudreuil's 1757
table. Their folders were moved whole with `git mv` (as for the Sabran and Mâcon merges) to `cat1388/`, `cat1389/` and `cat1390/`;
each keeps its transcription, decode, reading, translation, reading notes, tools, key copy, worklog and Brice Dudout's second
reading (`dudout/`). Their former NOTES are kept as `cat1388/notes_former_vaudreuil1759a.md`, `cat1389/notes_former_vaudreuil1759b.md`
and `cat1390/notes_former_vaudreuil1759c.md`; their profiles are merged into `profile.json` (documents B, C, D; their solution steps
prefixed with the catalogue number) and removed. The old folder names had no pages, so no stub page is needed.

| Doc | Cat. | Date | Shelfmark (ANOM COL) | LAC images | Groups | Unread groups | Words (README measure) | Holes | read_share | State |
|---|---|---|---|---|---|---|---|---|---|---|
| B | 1388 | 8 Apr 1759 | C11A 104 ff.54-66 | e000874955-67 (13) | 3632 | 0 | 2054 | 8 | 0.996 | read |
| C | 1389 | 10 Apr 1759 | C11A 104 ff.68-72 | e000874969-73 (5) | 1221 | 1 legible + 8 supplied | 707 | 9 | 0.987 | read |
| D | 1390 | 16 Apr 1759 | C11A 104 ff.75-76 | e000874976-77 (2) | 354 | 0 | 237 | 3 | 0.988 | read |
| A | 1391 | 13 Aug 1760 | C11A 105 ff.147-152 | e000875753-58 (6) | 2424 | 18 legible + 46 gutter | 1359 (body) | 102 | 0.930 | read in part |

The word measures are `research/reading_audit/v10_relabel.measure_text` on each `reading.md`, recounted from the files on 12 Dec 2026
(see "Digit corrections applied and the readings remade" below; the figures of 24 Nov 2026 and 14 Nov 2026 are in the sections that give them). The 1759 figures recorded on 5 Nov 2026 (99.4%, 99.2%, 99.4%) were shares of groups.
The three 1759 letters: 1388 reports on the winter and the defence plan (famine, the census of the three governments, the four
points to defend, the plan to fight at Québec, requests for battalions, munitions and provisions); 1389 sends Montcalm's letter of
27 February and complains that his opinions have gone round the colony; 1390 asks that the munitionnaire's correspondents replace
captured ships, that freight be paid in Canada, and for a supplement of provisions. Readings: `cat1388/reading.md`, `cat1389/reading.md`,
`cat1390/reading.md`, English in each `reading_en.md`, corrections, supplied and unread groups in each `reading_notes.md`.

## Reading reviews (24 Nov 2026)

The four reading reviews of 5 Nov 2026 were signed by the model that made the readings. They are replaced by the integration
review of 24 Nov 2026 (an AI agent, for the maintainers; not a person, and not the author): each reading read as French sentences
against its decode file; grade A for all four (coherent, holes scattered); cat. 1390 f.75r compared with its image. The notes in
`profile.json` say what was and was not done.

## Printed excerpts found (24 Nov 2026)

Francis Parkman, *Montcalm and Wolfe* (Boston 1884), vol. 2, ch. 23 "The Brink of Ruin" (archive.org `montcalmwolfe03park`),
translates passages of Vaudreuil's letters to the minister:
- "Vaudreuil au Ministre, 8 Avril, 1759": the census of a little more than 13,000 effective men (cat. 1388 gives 6356 + 5455 + 1313 =
  13,124), and a long translated passage ("If the English attack Quebec, I shall always hold myself free to go thither myself with
  most of the troops ... give battle ... again and again ... the slightest change in my arrangements would have the most unfortunate
  consequences") that is cat. 1388 f.62r-62v as read here. His other quotation under the same date ("infamous conduct and indecent
  talk ... ask for his recall") is not in cat. 1388 and must come from another letter of that day.
- "Vaudreuil au Ministre, 10 Avril, 1759": "the people are alarmed and would lose courage if my firmness did not rekindle their zeal
  to serve the King", the end of cat. 1389 f.69r as read here.
So a clear or deciphered text of 1388 and 1389 was read by Parkman in the Paris archives; only excerpts in English are in print.
Found after the readings, not used for them; recorded in `profile.json` as `prior_solution: partial`. The agreement is an outside
check of both readings at those places. Nothing was found for 16 Apr 1759 or 13 Aug 1760.

Catalogue 1391. ANOM COL C11A 105 ff.147-152 (CABAC_PIAF_61062), 6 images
(LAC e000875753-e000875758, [record](https://nouvelle-france.org/eng/item/details?id=27665)).
Pierre de Rigaud de Vaudreuil de Cavagnial, governor of New France, to the minister of the Marine, written weeks before the
capitulation of Montréal (8 Sept 1760). French. 2424 number groups, 35 words in clear.

## What the document is

A whole letter in number groups, with names, titles and the closing formula in clear. Spread over f.147r-152r; f.152r ends with
the clear formula "Je suis avec un très profond respect, Monsieur, votre très humble et très obéissant serviteur, Vaudreuil".
It is a war report: the British fleet and Amherst's army converging on Montréal, the three French ships bound for Ristigouche
under M. Danjac, the frigate Machault (Sr Lagirauday), the goélette l'Extravagante in the baie des Chaleurs, the lack of repair supplies on Lake Champlain, a grounded corvette and an unfinished hull on Lake Ontario,
shortages of powder and provisions, Murray's circular letter to the militia captains (copy enclosed) against the paper money, the
Intendant and Lévis following Vaudreuil's example, and the request that the minister assure the King that the colony will
fall only at the last extremity. Full French reading in [reading.md](reading.md).

## System and key

A syllabary-nomenclator of 700 numbered entries (1-700): whole words, names of places and ships, syllables, single letters;
homophones for the commonest items (de 309/642, t 51, i 661, te 107, s 235). Words not in the table (names, titles, "Monseigneur")
are written in clear. Spelling is phonetic.

The key is the 1757 table of Vaudreuil, in the same volume the vetting named: ANOM COL C11E 10 ff.285-290v,
"Chiffre ou code de Montcalm et de Vaudreuil ... 1757 et 1758" (nouvelle-france.org 15213, LAC e001295267-76). The 10 images hold two
tables for Vaudreuil/the Marine (1757, two sheets) and the Montcalm table (1758), each as an alphabetical list and a
numerical list. The numerical sheet that decodes this letter is e001295274 (the second numerical sheet; the first, e001295272, does
not fit). Transcribed here in full: `key/key274.json` (700 entries; `?` marks doubtful cells) and `key/overrides.json` (51 cells whose value differs from the table as transcribed, set from the letter, each with its reason). The table was not previously connected with this letter.
Correction (1 Dec 2026): e001295272 is not a Vaudreuil sheet; targets/montcalm1758i identifies it as the Marine ministry's deciphering table for Montcalm, 1758 (code I, covering sheet e001295271), filed in the same volume as Vaudreuil's table (sheet 274).

## The reading

`reading.md` (French), `transcription.txt` (groups), `tools/decode.py` (decode), `tools/stats.py` (measure), `gaps.json` (legible groups
not read), `restored.json` (gutter-cut groups restored from the visible first digits and the sense).
Outcome method: **external key matched** (a key from the same collection, filed for the same correspondent three years earlier, not
connected with this letter, found to fit and applied; the table cells were read from the images and corrected from the letter).
Measured (`tools/stats.py`, 5 Nov 2026, third pass): of 2424 groups, 2326 (96.0%) are read from the image as written; 25 more (1.0%, total 97.0%)
are groups cut by the binding that the visible leading digit(s) and the sense fix; 26 (1.1%) are legible and unread, in 9 places; 47 (1.9%) are lost in the gutter.
These are shares of groups. The README read bar is a share of words: by that measure the letter reads at 0.933, under 0.95, so it is **read in part** (recount of 14 Nov 2026, below); every folio reads and every legible gap was tried, and what stays open is scattered groups and the binding.
Third pass: an interlinear line on f.150v belongs at a caret after "de" ("ces derniers se lassent de notre extrême indigence, il ne faut rien moins
que mes soins ..."); the duplicate group 51 that had been read there is removed; "qui[n]ze", "[Lou]isbourg" and "aie [don]né" settle three more places;
cell 2 of the table is "campagne" (the alphabetical sheet e001295269 has compagnie = 102), not "compagnie".
The historical frame is confirmed by the clear letters next to it in C11A 105 (7 and 13 Aug 1760: the Machault, the Bienfaisant and the Marquis
de Malauze with the troops, François-Gabriel d'Angeac = "M. Danjac", La Giraudais, Villemont carrying the despatches, the goélette
l'Extravagante, Bigot, Amherst).

## Read bar recount and check of PR #565 (14 Nov 2026)

Brice Dudout's verification (PR #565, `VERIFY_dudout_20261114.md`, `verify_dudout_20261114.py`) decodes `transcription.txt` from
`key/key274.json` + `key/overrides.json` alone: 2401 legible groups, none without a cell, 97.5% of the decoded letters aligned with
`reading.md`. Re-run here: same figures. He found no key correction, and one unmarked emendation: on f.152r, line 12 of the folio,
`672 672^ 51 51 | 494` decodes "me me t t / un", and the reading had "me mettroit" with no mark (494 = un is a confirmed cell). The reading
now has "me mett[roit]". The LAC image of f.152r (e000875758) was compared group by group with the transcription of the whole folio and
the first seven lines of f.151v (about 240 groups): all agree, and the inserted 672 written above the line is on the image.

He also pointed out that the recorded `read_share` 0.96 was the share of groups (2326 of 2424, `tools/stats.py`), not of words. Measured
on the reading body (ff.147r-152r) with the README rule (`research/reading_audit/v2_score.holes`: supplied, restored and unread words are
holes): 1383 words, 100 holes, **0.933**; his figure with `v10_relabel.measure` on the whole file was 0.937 (0.936 once the emendation is
marked; the whole file counts the preamble too). Under 0.95, so the class moves from read to **read in part** (profile, page and ledgers
changed the same day). The gaps below all keep an outside blocker; nothing in the reading changed except the mark.

## Gutter supplements and the f.150v.23 conjecture (Chen-Yu Chu, issue #1031; decision of 1 Dec 2026)

Chen-Yu Chu (poplolioi11), working with AI agents (Codex), proposed numeric supplements at 12 of the 47 gutter losses of
cat. 1391 and an emendation at f.150v.23, from parallel sequences in cat. 1391 itself, cat. 1388 and the glossed letters of
28 June and 29 Aug 1760 (issue #1031, 28 Nov 2026). Our check of 28 Nov 2026 (draft reply on #1031) found every position at a
gutter marker in `transcription.txt` with the flanking groups he gives, none of them in `restored.json`, and the cat. 1391
and cat. 1388 parallels where he cites them (two more in cat. 1388: 642 673 55 at f.63r.19; 445 610 535 608 235 at f.56v.20
and f.63v.22). The 28 June and 29 Aug parallels, his masked-group controls (66 of 71; 252 of 511) and the images were not
checked here.

**Decision by Daniel Bourdeau, 1 Dec 2026.** Applied by Claude (AI agent) for him:
- The twelve groups are adopted as a **bracketed supplement layer**, `supplements_1391_chu_2026-12-01.json` (position,
  what the transcription shows, group, value, reading, parallels). `transcription.txt` keeps its gutter markers;
  `restored.json` is not changed. In `reading.md` each supplied part is bracketed: suiv[re] (f.147v.6, 674), opini[â]treté
  (f.147v.11, 163), [don]né (f.147v.21, 428) and [dé]cidé (f.147v.22, 642), both already bracketed, [un]e (f.148v.12, 494),
  An[g]lois (f.148v.21, 260), [Colonie?] (f.148v.26, 55~ taken as a whole 55), force[s] (f.149v.5, 2~ as 235),
  Canadi[en]s (f.149v.10, 608), [ne] peut (f.149v.19, 328), com[p]let (f.150v.6, 527), pay[é] (f.151v.4, 471). Each word
  counts as a **hole** in the strict count. Ten of these words stood unmarked in the reading before (written from the
  sense across the gutter); they are now marked.
- f.150v.23: the written 642 473 55 ("de moyen Colonie") is read **"de [?la] Colonie"**, a marked conjecture that 473
  stands for 673 here (642 673 55 three times in this letter; 473 = moyen is a real cell, glossed "de moyens" in the
  28 June letter). The transcription keeps 473; `gaps.json` now lists only group 3 (473) there, as 642 = de reads.
  `reading_en.md`: "in the interior of [?the] Colony".
- **Recount** (`research/reading_audit/v10_relabel.measure_text` on the reading body, ff.147r-152r): 1,483 word places,
  **1,374 read, 109 holes: 0.927** (14 Nov 2026: 1,383 and 100, 0.933): ten newly marked words, less "de" at f.150v.23.
  `tools/stats.py`: 2,352 groups giving sense (2,327 as written + 25 restored), 25 legible unread in 9 places (was 26),
  47 at the gutter. The letter stays **read in part**; the target's class is unchanged.
- Other gutter words may also stand unmarked in the reading where the sense crossed the binding (for example the
  restored f.149v.11 "z[èle]" reads "zèle"); they were not reviewed here. Credit: Chen-Yu Chu (`chu`, solution role, for
  the supplements and the conjecture).

## Digit corrections applied and the readings remade (6 Dec 2026)

The review round of 6 Dec 2026 applied 39 of the 40 held digit corrections (`reread_dudout_20261205.patch`; a person's choice of digit on the
LAC images, 3 of 4 hidden controls right) to the four `transcription.txt` files and regenerated the three `decode.txt`. The readings, `gaps.json`
and the measures were remade the same day, from the corrected transcriptions and the key (`key/key274.json` + `key/overrides.json`), with the
decode compared line by line against each reading at the 40 changed groups. No image was looked at again here; the digits are the person's.
Counts below are recomputed from the files (`v10_relabel.measure_text`, `tools/stats.py`).

- **cat. 1388** (26 groups): 7 groups are still unread (23 before); 16 `[?]` marks and four supplied words are gone. Read now: 589 *frontière* ("notre frontière de
  Carillon"), 51 *t* ("mettre des bornes"), 179 + 658 *sur-été* ("la sûreté de cette capitale"), 541 *doi* ("je dois naturellement me croire assuré"),
  55 *Colonie* ("pénétrer dans la Colonie"), and the ten groups of f.64r lines 3-5 now spell "toutes les moutures des moulins" (255 *mo*, 254 *nu*;
  Dudout's reading, which this letter's notes called a guess). Changed: "plus question des mêmes forces" (508), "faire entrer dans mes vues" (394),
  "il s'y maintient" (506), "cet arrangement" for *représaille* (405, f.58r), "qu'ils doivent envoyer" (541; the supplied "lèvent [pour]" goes),
  "leurs démarches sur ce lac" (235; the supplied "[et de leurs] hommes" goes), "dans cette position" (512), "rassembler dans les trois gouvernements" (512),
  "très bon printemps" (511; "[vos secours]" stays supplied) and *moindre* (255). The 84 of f.58r l.21, which the sense wanted as *mettre*, was 51 on the plates.
- **cat. 1389** (5 groups): f.70v "les voies de la douceur" is read (451 + 235; two `[?]` gone). At f.69r l.1 the group is 254 *nu* where 234 *qu* had been read,
  so "que" is no longer given and the two groups (254, 471 *e*) are marked `[?] [?]` before "malheureusement" (the old reading had dropped them without a mark).
  f.68v still has its 8 unread groups (683 *ment* is 685 *po*, which does not give the word either). Unread: 10 groups, as before.
- **cat. 1390** (3 groups): 354 *vous*, 405 *arrangement* ("de vous prévenir de cet arrangement") and 523 *risque* ("les risques sont trop grands"). Nothing is unread (2 before).
- **cat. 1391** (5 groups; 353 held): 104 *son* is read where 404 *vient* had given "viennent" (three places: "qui sont à Ristigouche", "sont maîtres de nos eaux" without the
  `[?]`, "qui sont en danger"). 194 *roit* at f.152r l.13: "me mettroit" is read as written, the bracket is gone (see the two decisions below). 19 at f.151v l.6 gives
  the cell value *donnée?* (a cell doubtful on the table); the person's word is *denrée*, so the place reads "[denrées] des habitants", one bracketed word as
  before, and `gaps.json` no longer lists its two groups (they give sense). 25 legible groups unread became 23 in 8 places.
- **Held back**: f.151v l.19 g.11, 350 against the patch's 353 (VC 8, answered "?"); `transcription.txt` keeps 350, `gaps.json` keeps f.151v.19-20 and the reading "ent[..]".

The two decisions on the bar (the 19 Nov rule: probable, corrected, supplied and unvalued are holes):
- **523 *risque*** (cat. 1390 f.75v l.20): the table cell 523 is *risque* with no override and no `?`; the group is read as written ("les risque-s s-ont trop grands" =
  "les risques sont trop grands"). Read, two holes removed.
- **194 *roit*** (cat. 1391 f.152r l.13): the table cell reads *voit?*; `key/overrides.json` sets *roit* ("seroit, auroit"), a value that holds at all 18 places where 194
  occurs in the four letters (17 besides f.152r), so it is a key value and not a value taken for this word. "me mett-roit" is read as written, bracket removed (one hole fewer). If a
  reviewer rules that an override of this kind is a value from context, the bracket returns and the letter reads 0.927.

**Measure method.** The 24 Nov 2026 counts of the three 1759 letters were taken on the whole file, so the header paragraph (its legend with `[...]` and `[?]`
and its list of clear words, about 100 words and four hole marks) was in them. The header paragraphs of the four readings now start with "Conventions:" (and
"Marks:" for the clear-words list in cat. 1391), which `v10_relabel.measure_text` leaves out, so the tool run on the committed file gives the counts below without a
slice. For cat. 1391 the body count (ff.147r-152r) is the same as before.

| Letter | words / holes / share before | after | unread groups before | after |
|---|---|---|---|---|
| cat. 1388 | 2154 / 38 / 0.983 | 2051 / 14 / 0.993 | 23 | 7 |
| cat. 1389 | 804 / 14 / 0.983 | 706 / 12 / 0.983 | 10 | 10 |
| cat. 1390 | 325 / 7 / 0.979 | 237 / 3 / 0.988 | 2 | 0 |
| cat. 1391 | 1374 / 109 / 0.927 | 1375 / 107 / 0.928 | 25 | 23 |

Groups read as written over the four letters: 2329 + 3626 + 1211 + 354 = 7520 of 7632 (0.985; 7500, 0.983 before). Class: three letters read, cat. 1391 under the bar;
the target stays **read in part**. Not checked: the other ~69 differences at the binding or of alignment (not tested on the plates), and the same 3/5 slips that may remain in
cat. 1391 outside f.152r and seven lines of f.151v.

## The two sides of the memorandum, 10 Dec 2026

On 10 April 1759 Vaudreuil describes a memorandum setting Montcalm's reflections on one side and his own replies on the other. Brice Dudout already gave this reading in [his transcription and decipherment](cat1389/dudout/reading_1389.md). Three checks establish how it belongs in the shared key and reading.

1. The 1757 numerical sheet gives **139 = autre**. Rotate the scan 90° counterclockwise and read the entry between 129 and 149. The alphabetical sheet gives the converse, *autre … 139*, between *aussi* and *aux*. An independent model reader transcribed the two entries from image crops without the letter or the proposed word. The former override *diver* came from the sense of f.149r.13, where *autres articles essentiels* also makes sense. [Numerical sheet](https://central.bac-lac.gc.ca/.item?id=e001295274&op=img&app=nf) · [Alphabetical sheet](https://central.bac-lac.gc.ca/.item?id=e001295269&op=img&app=nf)
2. The foot of f.68r has an ampersand after 389. The next page begins `642 67 139 389 123 674 685 47~ / 283 123`, giving *de l’autre mes répo[n]ses* (the last two groups spell *c-es*). A second reading of the photograph reproduced all nine complete groups. It could see the initial 4 of the gutter group and part of the following stroke. Dudout supplies 478 = *n*. The bracket stays. At the second boundary, f.68v ends in **533**, and f.69r opens **254 471 81**. The first three values across the boundary spell *con-nu-e*. Group 81 starts *malheureusement*. The two groups once printed as holes at the start of f.69r had already been translated in the previous sentence. [f.68r](https://central.bac-lac.gc.ca/.item?id=e000874969&op=img&app=nf) · [ff.68v–69r](https://central.bac-lac.gc.ca/.item?id=e000874970&op=img&app=nf)
3. The François de Lévis fonds preserves a two-column memorandum with Montcalm's reflections dated 20 March and Vaudreuil's replies dated 21 March. It is signed by Vaudreuil and catalogued as MG18-K8, vol. 14, pp. 363–373, item 2667013. Casgrain prints the headings side by side on p. 144. This corroborates the two speakers and the layout of the enclosure. The missing digit in the covering letter remains out of view. [LAC inventory, p. 99](https://data2.archives.ca/pdf/pdf001/p000000024.pdf#page=99) · [Casgrain, vol. IV, p. 144](https://archive.org/details/lettresetpices00casg/page/144/mode/2up)

All ten occurrences of **139** in the four working transcriptions are below. The position counts tokens on the manuscript line, including words written in the clear. The 16 April letter has no occurrence.

| Letter | Folio.line.group | Reading with the table value |
| --- | --- | --- |
| 8 Apr 1759 | 55r.1.5 | des autres habitants |
| 8 Apr 1759 | 55r.8.6 | sans autre matière |
| 8 Apr 1759 | 55r.17.5 | toutes autres choses |
| 8 Apr 1759 | 56r.16.5 | transports et autres besoins |
| 8 Apr 1759 | 57v.4.5 | forces et autres secours |
| 10 Apr 1759 | 68v.1.3 | de l’autre mes répo[n]ses |
| 10 Apr 1759 | 69v.9.4 | tous ses autres besoins |
| 10 Apr 1759 | 70r.21.3 | qu’autrement (234 139 683) |
| 13 Aug 1760 | 148v.17.3 | qui[n]ze autres chargés du … (the preceding sentence names ships, the cargo remains open) |
| 13 Aug 1760 | 149r.13.2 | et autres articles essentiels |

For the 10 April letter the French word measure now gives **707 read, 9 holes (98.7%)**, previously 706 read and 12 holes (98.3%). The difference also reflects explicit marking of the earlier gutter supplements and *[?loin]* for written 141 (*ob*) at f.71v.2. At the group level 1,212 of 1,221 count as read. Eight short edge groups depend on a supplied digit and one complete group (141) has a conjectural reading. The previous figure of 1,211 subtracted the ten reported unread groups without deducting the earlier gutter restorations. With the other three letter subtotals carried forward, the four-letter count is 7,521/7,632. The August letter remains partial. [April reading notes and excluded positions](cat1389/reading_notes.md)

### What the Canadian transcript reels preserve

The expected place for the 10 April letter is between two identifiable dispatches on reel C-2401, vol. 104. Transcript pp. 76–77 copy Vaudreuil's **8 April** letter about the two corvettes, whose original is f. 53. The next numbered page, p. 78, starts his **8 May** letter, whose original starts at f. 79. This sequence passes over the three cipher letters of 8, 10 and 16 April (ff. 54–66, 68–72 and 75–76). At this place in the transcript there is no second witness to the disputed *bien [loin]* on f. 71v. [8 April opening](https://heritage.canadiana.ca/view/oocihm.lac_reel_c2401/1394) · [its signature](https://heritage.canadiana.ca/view/oocihm.lac_reel_c2401/1395) · [8 May opening](https://heritage.canadiana.ca/view/oocihm.lac_reel_c2401/1396)

In vol. 105 the letter of 7 August runs from transcript p. 315 to its signature on p. 320. On the next page the heading is **13 August 1760**, but the authors are **Vaudreuil and Bigot**, writing about Barré's schooner. Their signatures appear on p. 322. Page 323 is a copy of Amherst's letter of 7 September. The joint letter is distinct from the long cipher dispatch of 13 August, which Vaudreuil signed alone. These consecutive pages supply none of its missing gutter groups. The check covers the two expected positions in the volumes. A duplicate filed elsewhere remains possible. [7 August opening](https://heritage.canadiana.ca/view/oocihm.lac_reel_c2402/618) · [its signature](https://heritage.canadiana.ca/view/oocihm.lac_reel_c2402/623) · [joint letter](https://heritage.canadiana.ca/view/oocihm.lac_reel_c2402/624) · [two signatures](https://heritage.canadiana.ca/view/oocihm.lac_reel_c2402/625) · [following letter](https://heritage.canadiana.ca/view/oocihm.lac_reel_c2402/626)

The May dispatch provides a control on the 1757 key. At p. 78, after a clear *M.*, the seven groups `383 335 51 389 302 51 514` give *bi-go-t m-écri-t du*, matching the French written below. Page 79 also shows a limitation. Above *Il augmentera même ses*, the copy reads `565 50 107 653 145 235 123`. The working table gives 50 = *flotte* and 504 = *augmen*, so restoring a final 4 would explain the gloss here. The three instances of 50 in the four target letters all read *flotte* (8 April f. 61v.13, 13 August ff. 148r.21 and 148v.7). There is no basis for changing the shared key. Which copy introduced the discrepancy is undetermined. Two readers independently transcribed the opening on p. 78 and the line above *Il augmentera même ses* on p. 79. [May cipher and gloss, p. 78](https://heritage.canadiana.ca/view/oocihm.lac_reel_c2401/1396) · [p. 79](https://heritage.canadiana.ca/view/oocihm.lac_reel_c2401/1397) · [Dudout’s key](cat1388/dudout/key.tsv)

Prabal Gupta's Undeciphered.ca entry already linked the April letter's enclosures to Casgrain and cited the March memorandum in print by 24 November. The December comparison above adds the signed memorandum's LAC inventory record and the two-way codebook and manuscript checks. [Earlier published entry](https://undeciphered.ca/ciphers/anom-vaudreuil-1759-apr10-complete/) · [24 November version](https://github.com/prabal-rje/undeciphered-canada/blob/54fd2ea0/ciphers/anom-vaudreuil-1759-apr10-complete/index.html)

## The three April 8 passages and code 161, 10 December 2026

Brice Dudout’s earlier [separate reading](cat1388/dudout/reading_1388.md) gives all three passages. Two figures he subsequently read on [blind comparison plates](REREAD_dudout_20261205.md) were hidden controls in that exercise. Both corrections were still missing from the working transcription. A fresh model reader copied the manuscript lines and checked both directions of the key. The reader had the three numbers to look up and had not been given their proposed words.

| Location | Groups | Reading |
|---|---|---|
| f.60v.5–6 | 249 509 / 471 683 | *ap-provision-e-ment*, in *le transport des approvisionement de leur armée*. The manuscript spells the noun with one *n* and gives no plural *s*. [Scan, left page](https://central.bac-lac.gc.ca/.item?id=e000874962&op=img&app=nf) |
| f.63v.9 | 453 604 235 586 | *des munition-s, artillerie*. The following written mark remains indistinct. Dudout proposes *&c.* [Scan, left page](https://central.bac-lac.gc.ca/.item?id=e000874965&op=img&app=nf) |
| f.66r.3–4 | 544 161 547 / 44 328 179 386 107 | *d’obstacle que je ne surmonte*. The numerical table and the alphabetical entry under O both give *obstacle* for 161. [Scan, right page](https://central.bac-lac.gc.ca/.item?id=e000874967&op=img&app=nf) · [Numerical key](https://central.bac-lac.gc.ca/.item?id=e001295274&op=img&app=nf) · [Alphabetical key](https://central.bac-lac.gc.ca/.item?id=e001295269&op=img&app=nf) |

The other two occurrences of 161 are in the August 13 letter. At f.151v.4, *161 235* gives *obstacles* after *pour surmonter tous*. At f.149r.7, group 8, the hand also wrote **161**. The proposed adjective *séduisantes* would require 661, the alphabet’s code for *i*. A one-digit writing error fits the passage but remains conjectural. Both figures were checked directly on the scans. The former global override of 161 to *i* hid the conflict in this word and obscured the two instances of *obstacle*. [August f.149r, right page](https://central.bac-lac.gc.ca/.item?id=e000875755&op=img&app=nf) · [August f.151v, left page](https://central.bac-lac.gc.ca/.item?id=e000875758&op=img&app=nf)

The April 8 numeric export had retained the old pair *65 1* at f.63r.5 after the manuscript transcription was corrected to a single 55, *Colonie*. Re-exporting the accepted transcription gives 3,632 numerical groups. The separate word measure yields 2,055 read words and seven holes. Those holes include editorial supplements and nonnumerical marks. Across the four letters the group count is now 7,526/7,631.

## D’Angeac’s orders and Villemont’s role, 11 December 2026

At f.147v.21 Vaudreuil writes *ordres pressans que je lui ai [don]né à cette occasion* (“urgent orders that I gave him on this occasion”). The groups are **520 235 / 65 235 431 / 547 44 516 636**. The three middle groups spell *pre-s-sans*. They recur together after *les plus* at f.59v.10 and f.60r.2 of the 8 April letter and f.69v.10 of the 10 April letter. By comparison, the 10 April letter writes *précis* as *pre-ci-s* at f.68r. The former word division *ordres précis, sans que* introduced a negation. The missing *don* across the line break remains the bracketed supplement already supported by the April letter. [August manuscript, left page](https://central.bac-lac.gc.ca/.item?id=e000875754&op=img&app=nf) · [8 April, both pages](https://central.bac-lac.gc.ca/.item?id=e000874961&op=img&app=nf) · [10 April, f.69v](https://central.bac-lac.gc.ca/.item?id=e000874971&op=img&app=nf)

Villemont had permission to carry *les premières*. The preceding sentence names the duplicates of the same despatches aboard the schooner *l’Extravagante*. The adjective agrees with *dépêches*. Groups **355 123 / 163 658** spell *premier-es / a été*. The main clause resumes immediately. The English gives “the first set of despatches”. At f.148r.13–14 the clerk then writes **364 661 653 671 / 2 661 548**. The alphabetical sheet gives *fin-i-ra*, *bateau*, and *campagne i-ci*. The proposed *finira [?sa] campagne ici* supplies only the determiner. The same page has 171 = *sa* two lines below, where the leading 1 differs visibly from the 6 of 671. Both 171 (*sa*) and 673 (*la*) are one digit away from the written number. [August manuscript, right page](https://central.bac-lac.gc.ca/.item?id=e000875754&op=img&app=nf) · [Alphabetical key](https://central.bac-lac.gc.ca/.item?id=e001295269&op=img&app=nf)

Three other readings depend on the cut edge at f.147v.

- Lines 4–5 have *navire-s* before the gutter and **447 547 235** (*lo-que-s*) after it. *Navires [b]loqués* preserves the visible plural. One complete group, 661, remains unexplained before *navires*. The British squadron had blockaded the ships at Restigouche on 22 June. The historical account supports the sense. The first letter of *bloqués* is still supplied. [Manuscript](https://central.bac-lac.gc.ca/.item?id=e000875754&op=img&app=nf) · [Parks Canada historical designation](https://www.pc.gc.ca/apps/dfhd/page_nhs_eng.aspx?id=701)
- At line 9, **104 309 341 144 653 51** gives *son-se-le-pour-ra-t*. *Son* and *pourra* follow from the key. *Zèle* is plausible, although *se-le* differs from the spelling *z-el-e* used for the same word at f.148r.13. The edge after *t* cannot distinguish the beginning of a verb from the *t* of an inverted question.
- The end of line 24 and start of line 25 give **657 6… / 661 112 494 426 235 602 17**, *au-… / i-si un instant favorable*. The working transcription sees a possible 5 after the 6. A second reader could establish only the 6. *Au[ra] [sa]isi* fits the sense and the future perfect *se sera [dé]cidé* just above. The same dispatch has *saisira* at f.148r.15 (**171 661 112 653**), *saisir l’instant favorable* at f.149r.1–2, and *saisit l’instant* at f.151r.9. The suffix also permits *choisi*. The image leaves open how many groups are hidden. The three complete groups at issue in these two partial words remain excluded from the strict count. [Manuscript, f.147v–148r](https://central.bac-lac.gc.ca/.item?id=e000875754&op=img&app=nf) · [f.149r](https://central.bac-lac.gc.ca/.item?id=e000875755&op=img&app=nf)

Brice Dudout had already proposed *pressans*, *finira {sa} campagne*, *[b]loqués* and *au[ra sa]isi*. A fresh model reader copied the figures from both faces without the proposed words. The alphabetical sheet settled two values that the reader found ambiguous on the numerical sheet, *fin* and *i*. A separate model reader assessed word division and alternatives at the gutter. The eight newly accounted-for complete groups are f.147v.4 group 6, f.147v.9 groups 4, 7 and 8, f.148r.13 groups 8–10, and f.148r.14 group 1. The August count is now 2,336/2,424 groups when the 25 contextual digit restorations are excluded, with 16 intact groups still unresolved. The project word measure gives 1,375 read words and 95 holes (93.5%). [Dudout’s earlier reading](https://github.com/bdudout/cyphersolver/blob/a38789091a82a21a99e257e664f207c6a6c6b0d5/targets/vaudreuil1759/reading_1391.md)

To find all four instances of *pressans*, run `rg -n '65 235 431' transcription.txt cat1388/transcription.txt cat1389/transcription.txt` here. Run `python tools/lines.py f148r` for the keyed Villemont passage and `python tools/stats.py` for the group counts. The latter includes the 25 contextual digit restorations in its printed “read” total.

## Detachments on the river and fighting men, 11 December 2026

At f.149v.3–7 the proposed reading is *toujours en état de [tour]ner nos détachements. S'ils [pre]noient nos petites force[s] en détail, tout le reste ne leur [co]ûteroit plus rien*. Vaudreuil describes the risk of the British outflanking the detachments and taking the small forces piecemeal. The conditional *coûteroit* follows the imperfect *prenoient*. The binding hides the rest of each supplied number. The first two restorations also came out of a second AI reader's examination of the image and table. That reader identified *prenoient* after being prompted to include two-digit codes. [Manuscript, left page](https://central.bac-lac.gc.ca/.item?id=e000875756&op=img&app=nf) · [1757 numerical table](https://central.bac-lac.gc.ca/.item?id=e001295274&op=img&app=nf)

| Folio and line | Groups across the line break | Proposed division |
| --- | --- | --- |
| 149v.3–4 | 4~ / 328 271 | [458 *tour*] + *ne-r* |
| 149v.4–5 | 6~ / 187 661 350 | [65 *pre*] + *no-i-ent* |
| 149v.5–6 | 279 2~ / 608 684 | *force* + [235 *s*] + *en détail*, previously supplied by Chen-Yu Chu |
| 149v.6–7 | 6~ / 322 107 194 | [638 *co*] + *u-te-roit*, already in the reading |

On the same page, f.149v.16–18 supports *n'[es]t pas à beaucoup près*. The comparison then breaks down. The hand gives **79 494** (*ceux un*), a lost group, then **152** (*ton*). Supplying *sur un [meilleur] ton* would require changing the visible 79 to 179 as well as filling the gutter. The comparison remains open. On the facing page **246 235** gives *leur-s* before *deux frégates*. Dudout had already read *n'est pas* and *leurs deux frégates*. [Manuscript, both pages](https://central.bac-lac.gc.ca/.item?id=e000875756&op=img&app=nf) · [Dudout’s earlier reading](https://github.com/bdudout/cyphersolver/blob/a38789091a82a21a99e257e664f207c6a6c6b0d5/targets/vaudreuil1759/reading_1391.md)

The paragraphing on f.150v distinguishes the effort to mobilize people from a comparison of army sizes. Line 11 ends *pour* followed by **4~**. Code 430 gives *les*. The short line 12 completes *faire mouvoir*. An indented line 13 opens *la plus petite des armées*, and line 14 begins *l'ennemi sera*. The combined reading gives *pour [les] faire mouvoir. La plus petite des armées [de] l'ennemi sera infiniment supérieur [à] toutes nos forces réunies*. The brackets show the three supplied links. Dudout previously proposed *[de]* and *[à]*. His *[oppo]ser* in the previous paragraph also fits the surviving **4~ / 309 271** (*[oppo]-se-r*). The 8 April letter uses **440 235 85** (*oppo-s-er*) at ff.58r.15, 61r.20 and 62r.23. Both the alphabetical sheet, between *op* and *opération*, and the numerical sheet, immediately after 430, give **440 = oppo**. The same AI reader transcribed both entries from the images. Dudout had recorded *oppo* in his key. The shared working key and the April syllable decode now use this value. [Alphabetical sheet](https://central.bac-lac.gc.ca/.item?id=e001295269&op=img&app=nf) · [Numerical sheet](https://central.bac-lac.gc.ca/.item?id=e001295274&op=img&app=nf) [Manuscript, left page](https://central.bac-lac.gc.ca/.item?id=e000875757&op=img&app=nf) · [April cipher transcription](cat1388/transcription.txt)

At f.150v.17–18 the groups after *au nombre de nos* are **21 51 686 478 235** (*ba-t-ta-n-s*). The preceding line ends at the binding, leaving room for **639** (*com*). The proposed *[com]battans* counts fighting men. The same writer used **368**, *bataillon*, twelve lines earlier. A second AI reader independently obtained *ba-t-ta-n-s* and considered *[com]battans* after being asked whether the word could begin on the previous line. The noun after *un seul* on line 16 is still missing. A stroke resembling 3 or 5 is too little evidence to decide between possible nouns. At line 20 the manuscript clearly reads **434 514 284**, *point du dessein*. Reading *point du tout* would require a different code, **224**, and would still leave the verb in the gutter on line 19. The French marks the uncertain sense of *dessein*, and the English leaves the clause incomplete. [Manuscript, left page](https://central.bac-lac.gc.ca/.item?id=e000875757&op=img&app=nf) · [Entries for 224 and 284](key/t274_part4.txt)

## The officer at Trois-Rivières and the Louisbourg transports, 11 December 2026

A campaign account in the Lévis collection identifies Dumas as the officer who followed Murray’s fleet and prepared Trois-Rivières for an attack. Murray passed the town and continued towards Montréal. This corroborates Brice Dudout’s earlier *D[umas]* at f.148v.6. The manuscript shows *M. D* at the binding. On lines 9–11 the surviving **551 328 478 132 322 51 434 444** gives *quelle ne n ve-u-t point aux*. The word division *qu’elle n’en veut point aux [T]rois Rivières* explains why Vaudreuil left Longueuil there with a small garrison. The initial *T* falls at the fold. [Manuscript, left page](https://central.bac-lac.gc.ca/.item?id=e000875755&op=img&app=nf) · [Campaign account, printed pp. 249–250, PDF pp. 244–245](https://bibnum2.banq.qc.ca/bna/numtexte/64947-11.pdf#page=244) · [Dudout’s reading](https://github.com/bdudout/cyphersolver/blob/a38789091a82a21a99e257e664f207c6a6c6b0d5/targets/vaudreuil1759/reading_1391.md)

At f.148v.16–20 Vaudreuil reports fifteen more ships. One part of their load was the remaining troops from Louisbourg. On printed p. 251 the campaign account records **seventeen transports** under Lord Rollo and **1,500 men** from the Louisbourg garrison. It dates their junction with Murray at Sorel to **18 August**, five days after Vaudreuil’s despatch. The two reports agree on the reinforcement and give different ship counts. The cipher gives **514 642 26 67~ / 352 514**, or *du de b 67… / et du*, for the other cargo. The fold cuts through the last group. Neither the *débarquement* suggested in Dudout’s reading nor a consignment of wheat can be recovered from those signs. The supplies listed on p. 249 belong to the fleet that sailed in July. [Campaign account, printed p. 251](https://bibnum2.banq.qc.ca/bna/numtexte/64947-11.pdf#page=246) · [July fleet, printed p. 249](https://bibnum2.banq.qc.ca/bna/numtexte/64947-11.pdf#page=244)

The place reported on line 20 reads **445 257 412 322 159**, literally *ca-gre-ro-u-ge*. The last digit of 159 can be seen at the fold. Two readers checked the scan. *Ca[?p] Rouge* would require **527** in place of **257**, a transposition of the first two digits. Both directions of the 1757 table distinguish *gre* (257) and *p* (527). Within these letters the 8 April f.58r.8 uses **445 527** in *capitaine*, and the August f.148r.10 uses **163 257 683** for *agrément*. The proposed place had appeared in the project reading, and Dudout had already transcribed the anomalous syllables. The corrected numerical export records the three visible digits of 159. The French now marks the conjectural *p*. [August manuscript](https://central.bac-lac.gc.ca/.item?id=e000875755&op=img&app=nf) · [Alphabetical sheet](https://central.bac-lac.gc.ca/.item?id=e001295269&op=img&app=nf) · [Numerical sheet](https://central.bac-lac.gc.ca/.item?id=e001295274&op=img&app=nf)

A line-by-line check also found five earlier manuscript corrections missing from the August numbers-only export. At f.147r.15, f.148r.19 and f.152r.10 the accepted figure is 104, at f.151v.6 it is 19, and at f.152r.13 it is 194. These are the readings adopted in December’s digit comparison. The 252 export lines now reproduce all 2,397 visible or partly visible groups, with the edge marks retained. [Earlier manuscript checks](REREAD_dudout_20261205.md) · [Numerical export](ct.txt)

The same campaign account makes a geographical discrepancy visible. At f.148r.22 Vaudreuil’s clerk wrote **St François** in clear. The next line gives **453 665 123** (*des allié-es*) before *qui sont à la sortie de ce lac*. Both key sheets assign **665** to *allié* and **95** to *isle*. On printed p. 250 the account places the attempted obstruction of Murray’s fleet among the **islands at the head of Lake Saint-Pierre**. It says the defenders fell back to the Sorel River on 8 August. This is a close parallel for the episode. Transferring its place name and its word for islands into the decipherment would require changing both the cleartext and the cipher groups. The earlier reading preserved *St François* and marked the uncertain sense of *alliées*. See the 12 December comparison below for a syllabic alternative. The source gives no explanation for the discrepancy. [August manuscript, right page](https://central.bac-lac.gc.ca/.item?id=e000875754&op=img&app=nf) · [Campaign account, printed p. 250](https://bibnum2.banq.qc.ca/bna/numtexte/64947-11.pdf#page=245)


## The appeal to the minister and the bills of exchange, 11 December 2026

At f.151v.19–21 Vaudreuil asks the minister to assure the King that the colony will give way only at the last extremity. Brice Dudout proposed *supplie*, *bien* and *assurer* in his earlier August reading. The December digit review left the first word open after a reader could not decide whether the last figure of 35_ was 0 or 3. The same governor's April and May letters supply a way to test the proposed words. [Dudout’s August reading](https://github.com/bdudout/cyphersolver/blob/a38789091a82a21a99e257e664f207c6a6c6b0d5/targets/vaudreuil1759/reading_1391.md) · [Earlier digit review](REREAD_dudout_20261205.md)

| Dispatch | What the figures show |
| --- | --- |
| 8 April 1759, ff.65v–66r | The last two lines on the left give **44 354 353 / 527 527 71 471**, then *Monseigneur* in clear. These spell *je vous su-p-p-li-e*. The first line on the right gives **642 178 322 337 271 174 608**, *de vo-u-loi-r bien en*. At the end of the next line **352** gives *et*. The April French now includes both *en* and *et*, as in Dudout’s reading. [Manuscript](https://central.bac-lac.gc.ca/.item?id=e000874967&op=img&app=nf) |
| 8 May 1759, C-2401, p. 87 | Cipher rows 14–16 give **547 44 354 353 / 527 527 71 471 642 178 / 322 337 271 174 163 235**. In the French written below, the appeal reads *que je vous suplie de vouloir bien assurer sa Majesté*. Read the two streams across line breaks. Individual words and groups can fall on different rows. This copy puts the address to the minister earlier. [Interlined copy, image 1405](https://heritage.canadiana.ca/view/oocihm.lac_reel_c2401/1405) |
| 13 August 1760, f.151v | Line 19 gives **44 354 353 5…** and line 20 begins **471**. The final 3 in 353 has the same open left edge as the 3 in 353 one line above. Line 20 ends **642 178 322 337 271 174…** with the 4 visible against the fold. Line 21 begins **235 353 674 271**, *s-su-re-r*. The parallel phrases support *su[ppli]e* and *[a]ssurer*. The surviving 5 cannot identify a particular 5xx group by itself. The missing figures stay out of the transcription. [Manuscript, left page](https://central.bac-lac.gc.ca/.item?id=e000875758&op=img&app=nf) |

The supplier paid for the inhabitants’ produce with his own bills drawn on France. On f.151v.5 the place appears in clear at the fold, transcribed *Fran[ce]*. Line 6 begins **19 235**, *denrée-s*. Entry 19 stands between *demande* and *départ* on the alphabetical sheet. This resolves the numerical table’s doubtful working transcription *donnée?* and confirms Dudout’s *denrée*. The article after *France* remains supplied. The rest of line 6 gives *qui ont eu le mo…* and line 7 begins *d-re doute*. The supplied *in* in *mo[in]dre* marks that cut. The name of the currency after *monnoye du* is still lost. [Cipher manuscript](https://central.bac-lac.gc.ca/.item?id=e000875758&op=img&app=nf) · [Alphabetical sheet, column D](https://central.bac-lac.gc.ca/.item?id=e001295269&op=img&app=nf) · [Numerical sheet, entry 19](https://central.bac-lac.gc.ca/.item?id=e001295274&op=img&app=nf)

Two circulars explain why the inhabitants doubted payment. In Montréal on 15 June 1760, Vaudreuil and Bigot told the militia captains that the 1759 bills would be paid eighteen months after peace. At Québec on 27 June, Murray answered that the royal decree promised only to examine those bills at that time. Both circulars direct that their contents be read at the church door after Mass. Their certified copies identify the exchange discussed on f.151r. They give no wording for the lost end of f.151v.7. [Murray’s reply, printed pp. 50–52](https://archive.org/details/1919v54i9p29a_1444/page/n49/mode/1up) · [Vaudreuil and Bigot’s circular, p. 52](https://archive.org/details/1919v54i9p29a_1444/page/n51/mode/1up)

Separate model readers checked the August figures, the May copy and the codebook. The August reader recognized 353 and 174 and could establish only the leading 5 in the intervening damaged group. To reproduce the keyed lines and counts, run `python tools/lines.py f151v` and `python tools/stats.py` here. Of 2,424 August groups, 2,336 now give sense without the 24 contextual digit restorations. Eighteen complete groups remain unresolved and 46 are partly or wholly lost. After the lake passages below were checked, the marked French has 1,358 read words and 101 holes (93.1%).

### Who might succumb? August f.151v.21–24

Vaudreuil asks the minister to tell the King that **if the colony succumbs, it will do so only at the last extremity**. The subject is *elle*, referring back to *la Colonie* and *la conserver*. The working transcription had 478 (*n*), leading to the reconstruction *[nous] succombons*. Dudout tentatively supplied *[je]*. The middle figure gives a way to decide between these readings. [August manuscript, f.151v, left page](https://central.bac-lac.gc.ca/.item?id=e000875758&op=img&app=nf)

- After *Sa Majesté*, the figures are **547 112 498…**, *que si elle*. The scribe’s 9 has a rounded head and a curved tail. His 7 has an angular top and a straighter descending stroke. On the preceding verso **498** refers first to the colony facing attack and later to the powder that will soon be used up. A fresh model reader transcribed 498 on the full page. A second reader given eight isolated groups read the disputed group as 498, with some doubt about the blurred final 8, and read all seven controls correctly. For a direct comparison, crop f.151v at pixels (523,755)–(557,782) on the original 1125-pixel-wide scan. On f.150v, the boxes (375,120)–(413,145) and (330,865)–(371,890) show 498 in lines 2 and 23. The boxes (243,297)–(281,323) and (465,721)–(502,747) show 478 in lines 7 and 19. Coordinates start at the top left. [Disputed group](https://central.bac-lac.gc.ca/.item?id=e000875758&op=img&app=nf) · [Comparison groups](https://central.bac-lac.gc.ca/.item?id=e000875757&op=img&app=nf)
- The next line begins **283 639 229 594**, *c-com-be ce*. The April 8 dispatch gives the same stem in full at f.60r.9–10, **353 283 639 / 229 271 306**, *su-c-com-be-r-ont*. This supports *[su]ccombe* in August and confirms Dudout’s future *succomberont* in the April French. In August, *ce* immediately follows *be*. On April 10 the phrase *qu’à la dernière extrémité* runs **234 / 163 673 421 471 106 15 274 107** at f.71r.2–3. August has the same figures on either side of the fold, with **673** (*la*) supplied in the reading. [8 April, right page](https://central.bac-lac.gc.ca/.item?id=e000874961&op=img&app=nf) · [10 April, right page](https://central.bac-lac.gc.ca/.item?id=e000874972&op=img&app=nf)
- After *du même zèle*, only an initial **5…** is visible. The opposite page starts **255 82**, *moy*. The shorter supplement *[que] moy* would fit **547**, a frequent value in this letter. The 5 alone cannot establish the length of its number or the extent of the loss. The previous French gave *[et de la même] intention* on the strength of the single-digit code 5. The French and English now keep only the bracketed comparison. [Facing pages](https://central.bac-lac.gc.ca/.item?id=e000875758&op=img&app=nf)

### What the militia lacked, and how much powder was left

At f.150v.16–20 Vaudreuil appears to be comparing the supply of muskets with the number of fighting men. The strongest evidence is a passage in his 8 April 1759 letter about draught animals. Both dispatches use *la plus part* or *la majeure partie*, followed by the people concerned and the phrase *n’en ont point du tout*. In April, **478 608 306 434 514 224** gives the whole phrase at f.55r.2. In August, the manuscript has **478 608 … / 434 514 284**. Thus *[ont]* fits the loss at the fold, and *[?tout]* requires a one-digit change from the written **284** (*dessein*) to **224** (*tout*). The April example explains the August syntax. The August transcription and key still give 284, and that group stays open in the strict count. [April manuscript, right page](https://central.bac-lac.gc.ca/.item?id=e000874956&op=img&app=nf) · [August manuscript, left page](https://central.bac-lac.gc.ca/.item?id=e000875757&op=img&app=nf)

After *un seul*, a sliver of ink at the binding is compatible with the initial 3 of **360**, *fusil*. Another transcription marked a possible 5 there. Dudout proposed *homme*; its whole-word code **285** would begin with 2. *Fusil* supplies a concrete thing the men could lack and fits the next paragraph on scarce powder. A second model reader independently proposed *fusil* after examining the fold. Lévis had told officers on 16 April 1760 that the inhabitants must bring serviceable muskets because the stores could supply nothing. That order explains the difficulty of replacing a musket, although it gives no inventory for August. The printed reading keeps *[?fusil]* conjectural. [Alphabetical key](https://central.bac-lac.gc.ca/.item?id=e001295269&op=img&app=nf) · [Lévis’s circular, 16 April 1760](https://fr.wikisource.org/wiki/Page:Lettres_du_chevalier_de_L%C3%A9vis_concernant_la_guerre_du_Canada_(1756-1760).pdf/290) · [Dudout’s August reading](https://github.com/bdudout/cyphersolver/blob/a38789091a82a21a99e257e664f207c6a6c6b0d5/targets/vaudreuil1759/reading_1391.md)

Lines 21–22 preserve **535 689… / 67 71 85 235 642 543**, *di-x… / l-li-er-s de poudre*. The descending tail of the 9 in 689 is visible. In the April letter **535 689** also gives *dix* before *mille* or *canons*. Here *dix [mi]lliers* is the shortest reconstruction. A longer figure beginning *dix-* could fit if further groups lay in the fold. No exact August stock can be inferred from the surviving groups. A *millier* in this usage weighed one thousand French livres. At lines 22–23 *intéri[eu]r* likewise crosses the fold. [August manuscript](https://central.bac-lac.gc.ca/.item?id=e000875757&op=img&app=nf) · [Contemporary definition of *millier*, 1762](https://www.dictionnaire-academie.fr/article/A4M0923)

### The colony’s circumstances, f.151v.14–18

The manuscript preserves *circonstances t…tes et plus que critiques*. The figures are **51 6… / 107 235**. Two earlier occurrences, *notre triste position* on f.150r.20–21 of this letter and *la triste situation* on f.54r.7–8 of the April letter, spell *triste* identically, **51 621 235 / 107**. The visible 6 supports the start of 621. The reconstructed plural is *t[ris]tes*. The April phrase continues *où cette Colonie se trouvoit réduite*, giving a close model for *[où] la Colonie est réduite*. Dudout previously supplied *où* and proposed *[cri]tiques* for the earlier adjective. A separate model reader arrived at *tristes* from the August image and key. [August disputed line](https://central.bac-lac.gc.ca/.item?id=e000875758&op=img&app=nf) · [August comparison, right page](https://central.bac-lac.gc.ca/.item?id=e000875756&op=img&app=nf) · [April comparison, right page](https://central.bac-lac.gc.ca/.item?id=e000874955&op=img&app=nf)

In the following two lines *je fera[i]* has **568 653** before the fold. The earlier *leur zèle pour le service du Roy* at f.149v.11–12 supports *mon zèle [pour le] service du Roy*. Only the initial 1 is clear in the last group on f.151v.17. At f.151v.18 the surviving *su-g-ge* supports *suggé[rer]*. The supplied letters in these words count as holes. To check the lines and counts, run `python tools/lines.py f150v`, `python tools/lines.py f151v` and `python tools/stats.py` from this directory.

### The two lake flotillas on 13 August

Vaudreuil still had vessels on both lakes when he wrote. On Champlain he says the small French flotilla lacked supplies for repairs. On Ontario one corvette had run aground, a second was still afloat, and a third vessel was unfinished. The earlier English rendering correctly gives the Ontario comparison as “no better.” Vaudreuil’s earlier dispatches and records from the French and British commanders help identify the ships.

| Passage | What the other sources establish |
| --- | --- |
| F.149v.18–150r.1, *la pe[ti]te marine … [pour] la réparer* | In his unciphered Champlain dispatch of 7 August (ff.142–143), Vaudreuil reports enemy vessels on the lake and an attack expected at Île aux Noix. The damaged comparison at f.149v.17–18 remains uncertain. An independent model reader copied **79 494 … / 152** (*ceux un … ton*). Reading *sur un [bon]* or *sur un [meilleur] ton* would require changing 79 to 179 (*sur*) and supplying the adjective. The clear letter gives no wording for that gap. [Cipher and folio break](https://central.bac-lac.gc.ca/.item?id=e000875756&op=img&app=nf) · [Vaudreuil, 7 August, ff.142v–143r](https://central.bac-lac.gc.ca/.item?id=e000875749&op=img&app=nf) |
| F.150r.5–8, *nos deux corvettes … leurs deux frégates* | In a separate letter of 7 August Vaudreuil tells the minister that on 22 July his two corvettes encountered two enemy frigates off Choueguen (Oswego). On the same page he calls the French pair *goélettes*. Amherst’s dispatch of 26 August names the British vessels *Onondaga* and *Mohawk*. An independent image reader checked the French terminology and distinguished the 22 July episode from the gunboats reported on 14 July. [Vaudreuil, ff.144v–145r](https://central.bac-lac.gc.ca/.item?id=e000875751&op=img&app=nf) · [22 July encounter, f.145v](https://central.bac-lac.gc.ca/.item?id=e000875752&op=img&app=nf) · [Amherst’s dispatch](https://slcha.org/wp-content/uploads/quarterly/SLCHA_Quarterly_v046_no3.pdf#page=20) |
| F.150r.8–12, the damaged corvette and the third vessel | Pouchot records that on 1 August La Force reported the *Iroquoise* aground above Pointe au Baril. After she was refloated he described a broken keel and repairs. The other corvette, *Outaouaise*, was captured on 17 August, four days after the dispatch. The governor had already reported building two corvettes in his cipher of 8 April 1759, f.58v. The 1760 dispatch itself gives no names. Robert J. Andrews traces the unfinished third hull to the vessel the British later rigged and named *Johnson*. [Pouchot, *Mémoires*, II, pp. 252–253](https://archive.org/details/mmoiressurlade02pouc/page/252/mode/2up) · [Parks Canada, Pointe au Baril](https://www.pc.gc.ca/apps/dfhd/page_nhs_eng.aspx?id=420) · [April cipher, left page](https://central.bac-lac.gc.ca/.item?id=e000874960&op=img&app=nf) · [Andrews, p. 46](https://www.cnrs-scrn.org/northern_mariner/vol14/tnm_14_3_41-%2055.pdf#page=6) |

For the cipher itself, f.149v.18–20 gives **419… / 107** (*pe…te*) and f.149v.20–21 gives **639… / 333** (*com…raison*). The middles of *pe[ti]te* and *com[pa]raison* are supplied at the fold. The **26…** after *mais même* supports the existing numerical restoration **269**, *[nous]*. At the next line end **14…** supports **144**, *[pour]*. The facing page opens with **673 674 12 85**, *la re-par-er*, before the new paragraph on Ontario. The small trace following *avons* is compatible with the initial 3 of Chen-Yu Chu’s previously proposed **328**, *[ne]*. The full group stays conjectural. Run `python tools/lines.py f149v` and `python tools/lines.py f150r` to compare the keyed groups with these proposed words.

## Remaining gaps
- groups cut by the binding at the right edge of ff.147v-151v (19 partly visible and not restored, 27 wholly lost; 12 of the 46 carry a bracketed supplement since 1 Dec 2026, counted as holes) - blocker: illegible; microfilm image, a clear copy would restore them
- f.147v.4 has 661 (*i*) before *navires*. The December 12 comparison suggests 561 (*ces*) as an emendation. At f.147v.9, groups 5–6 give *se-le* for conjectural *zèle* and group 9 is *t* before the gutter. The December 12 comparison suggests inversion in *pourra-t-[?il être]*. These four intact groups remain open - blocker: open-codes; cells confirmed on the key sheets, the words are not identified.
- f.147v.24–25: three complete groups (*au*, *i*, *si*) flank the cut edge in probable *au[ra] [sa]isi*. The omitted groups and their number remain unverified - blocker: illegible; cut by the binding, no second image or copy (the C-2402 transcript at the expected place is a different letter).
- f.148r.13 group 11 reads 671 (*bateau*) in *finira [?sa] campagne ici*. A new witness could establish the intended determiner - blocker: open-codes; 671 is *bateau* on both sheets and does not fit the phrase.
- f.148r.23 group 3 is 665. Reading *[?îles]* requires 565 before 123. See the 12 December comparison below - blocker: open-codes; the intended noun remains uncertain.
- f.148v.17 "de b l[..]" (2 groups) after "quinze autres chargés du" - blocker: open-codes; the word is not identified
- f.149r.7 group 8 is 161, *obstacle*, where *séduisantes* requires *i* (661). The manuscript gives 161. See the April 8 comparison above - blocker: open-codes; a writing slip for 661 fits the sense but stays conjectural.
- f.149v.17–18 has three intact groups, 79, 494 and 152, separated by a fold loss. The comparison still requires an emendation and a supplied word. Blocker: open-codes.
- f.150v.20 has 284 (*dessein*) in the phrase provisionally read *point du [?tout]*. At f.150v.23 the clerk wrote 473 (*moyen*) where the reading supplies *[?la]*. At f.151v.19–21 the fold still hides the middle of *su[ppli]e* and the start of *[a]ssurer* - blocker: open-codes for 284 and 473 (cells confirmed, the written groups do not give the words the sense needs); illegible for the f.151v fold (cut by the binding; microfilm only).
- cat. 1389: eight groups partly lost at the binding, including 47~ in *répo[n]ses* at f.68v.1 (see cat1389/reading_notes.md) - blocker: illegible; a second image showing the cut digits would settle these supplements
- cat. 1389 f.71v.2: 141 *ob* after *bien*, where the reading proposes *loin* (441) - blocker: open-codes; both working transcriptions give 141

## Escalation
- [x] siblings: neighbouring records of C11A 105 (ff.136-146, 153-155: clear letters of 7 and 13 Aug 1760) opened, they confirm the names and facts; the four cipher letters of the same hand and office (cat. 1388, 1389, 1390 of April 1759 and 1392 of Nov 1759, C11A 104) fetched and tested with the same table: 1390 (354 groups) decodes as French in full with it, 1389 and 1388 use the same groups (1389 sample f.68v-69v reads: "j'ai l'honneur de vous envoyer ci-joint copie de la lettre que M. le marquis de Montcalm m'écrivit ... février dernier"); 1392 (Trémais, 6 Nov 1759) does not: its numbers are a different, smaller code mixed with clear French
- [x] clear-pages: ff.142-146 (lake Champlain, movements of the enemy, 7 Aug) and the cover letters ff.153-154 (13 Aug) checked; none is a decipherment
- [x] known-keys: both numerical sheets 272 and 274 of C11E 10 tried; 274 fits and reads the letter (the third numerical sheet, e001295276, not tried)
- [x] print: web searches (FR/EN, 5 Nov) for the letter, the cipher and the correspondents, and NY Colonial Documents vol. 10 (vetting): nothing; Tomokiyo's and Lasry's pages were searched, not opened. 24 Nov 2026, all four letters: archive.org full-text search (fts) on dates and phrases found Parkman, Montcalm and Wolfe (1884) ch. 23, with translated excerpts of the 8 and 10 Apr 1759 letters that agree with cat. 1388 and 1389 (above); nothing for 16 Apr 1759 or 13 Aug 1760; Canadiana phrase search: no results. Brice Dudout's NY Col. Docs X 974-975 abstract of 7 June 1759 (10 and 16 Apr letters summarised) not re-checked. Casgrain's Lévis collection (letters to Lévis, not to the minister), the RAPQ and ANOM F3 16 (calames "Vaudreuil à Berryer lui annonçant en chiffres la perte de la colonie", probably a copy of 1391) not reached as full text: a clear copy of 1391 in F3 16 would close the gutter gaps and is the one print/copy lead left (blocker: ANOM F3 16 not found online in this pass). Correction, 1 Dec 2026: F3 16 f.115 was seen on the ANOM IREL images (23 Nov 2026, targets/vaudreuil1760b): it is not a copy of 1391 but a different cipher letter of 29 Aug 1760, which acknowledges 1391, with its period decipherment; no clear copy of 1391 was found there
- [x] key-rebuild: 51 table cells with a value set from the letter and the images (key/overrides.json); the alphabetical sheet e001295269 (rotated 90 degrees, readable at 5x) used to confirm cells 473 moyen, 152 ton, 671 bateau and to correct cell 2 (campagne)
- [x] retry: the unread groups were re-run with the corrected key and the alphabetical sheet; 9 places remain (listed above)

## Sibling letters (C11A 104, 1759) decoded with the same table

The 1757 table is Vaudreuil's working key from at least April 1759 to August 1760, not only a 1757-58 key. Transcribed in full here and decoded
with the same table and overrides (`tools/sib.py`); each reads as French. They had targets of their own from 5 to 24 Nov 2026 (`vaudreuil1759a/b/c`) and are now part of this target (`cat1388/`, `cat1389/`, `cat1390/`; see "The merge" above; `sibs/` keeps the first, uncorrected transcriptions of 5 Nov). They also served
as extra text for cell checks (452 fret, 301 trou, 133 oit, 195 vrai and 613 cas, with 367 revised to croi on 13 December).
- cat. 1388 (8 Apr 1759, ff.54-66, LAC e000874955-67, 13 images, 3637 groups): `sibs/1388.txt`, decode `sibs/1388_decode.txt`. Reports on the winter and the defence plan:
  famine and loss of draught animals, 20-25 000 men against Niagara, Fort Duquesne evacuated, Montcalm's absence, numbered requests (1o battalions, 2o munitions, 3o provisions).
- cat. 1389 (10 Apr 1759, ff.68-72, e000874969-73, 1225 groups, 32 partly cut at the gutter): `sibs/1389.txt`, decode `sibs/1389_decode.txt`. Encloses Montcalm's letter and
  reflections ("la façon de penser de M. le marquis de Montcalm a été publique ..."); Vaudreuil asks that the officers who spread such talk be sent to France.
- cat. 1390 (16 Apr 1759, ff.75-76, e000874976-77, 354 groups): `sibs/1390.txt`, decode `sibs/1390_decode.txt`. Freight of the supply ships, munitionnaire.
- cat. 1392 (Trémais, 6 Nov 1759): not this table; a different code with clear French between the groups; separate target.
The records' image lists end one short for 1388 (the 13th image, e000874967, holds ff.65v-66). The three letters have profiles and reading files of their own; they carry the same hand's 3/5 confusion, which was corrected line by line on the images in cats. 1388-1390 (see their `reading_notes.md`). The 1391 transcription has not had that line-by-line image comparison.

## Transcription doubts

What the transcriptions and reading notes themselves mark as doubtful (24 Nov 2026 summary; details in each `reading_notes.md`). Format: sign (where) - read: reading; checked: what; evidence.
- 5 written like 3 (all four letters; 26 groups in 1388-1390, e.g. 301 -> 501 ois in seven places, 353 -> 553, 393 -> 593) - read: as corrected in each `transcription.txt`; checked: image, decode; every line of the 1759 letters compared with the images on 5 Nov 2026 (solver's pass), and f.75r of 1390 re-compared on LAC e000874976 on 24 Nov 2026 (the first eleven cipher lines agree). In 1391 only f.152r and seven lines of f.151v were compared (14 Nov 2026); other 3/5 slips may remain there.
- one-digit differences from Brice Dudout's transcriptions (1388: 29 places; 1389: 15; `cat1388/dudout/compare.txt`, `cat1389/dudout/compare.txt`) - read: ours kept; checked: decode, transcription; not settled on the images (open). 5 Dec 2026 (PR #1290): 48 of the disputed single digits were re-read by a person on blind plates (`REREAD_dudout_20261205.md`, `.tsv`): 8 for `transcription.txt` (taken into `cat1388-1390/dudout/`), 40 for the dudout transcriptions (patch `reread_dudout_20261205.patch`). **Ruled 6 Dec 2026 (maintainer's delegate, for Daniel Bourdeau): 39 of the 40 applied** to the four `transcription.txt` files (each is a digit chosen on the image by a person against the two differing transcriptions, with 3 of 4 hidden controls right), and `cat1388-1390/decode.txt` regenerated. **Held back: f.151v l19 g11, 350 vs patch 353 (VC 8)**: the person answered '?'; the case rests on image analysis and a Fable (API) reading, not on a person or two independent readers, so `transcription.txt` keeps 350 (353 is a lead for `su[pplie]`). `reading.md` of the four letters, `gaps.json` and the measures were re-made the same day (section "Digit corrections applied and the readings remade" above; 523 *risque* is read, 194 *roit* is read as written, 19 is a bracketed *denrées*). VC 8 (353) and VC 14 (537) were answered '?' and settled by image analysis and a Fable (API) reading, not by a person. About 69 differences at the binding or of alignment remain untested.
- gutter-cut groups (1391: 20 partly visible not restored, 27 lost, 25 restored; 1389: 32 partly cut, 7 supplied; 1390: 2 restored) - read: restored ones from the visible digits and the sense, marked `[...]` in the readings and counted as holes; checked: image, decode; the rest cannot be seen on the microfilm.
- three written signs that are not numbers (1388 f.62v after "boulets", f.63v after "munitions ta", f.63v after "j'en fais") - read: unread, `[signe ?]`; checked: image; not counted as groups.
- figures in clear (1388 and 1389 ordinals 1o-4o, 1389 date "27") - read: figures, bracketed in the transcriptions; checked: image, decode (as cipher they gave cells 1-4 and 27, nonsense).
- groups whose image value gives no sense (1390 f.76r 389 for "seront" and 488 for "elle"; 1389 f.69r 254 *nu* for "que") - read: kept as written, the sense supplied or the group marked `[?]`, counted as a hole; checked: image, decode; the digits read 389 and 488 on the image (blind plate VC 9 of 5 Dec 2026 for 254). The 84 of 1388 f.58r, which the sense wanted as "mettre", was 51 on the plates and is read.
- doubtful table cells (`?` in `key/key274.json`; 656 illegible, set to q from the letters; 323 "pu" or "ju" unsettled) - read: 656 = q, 323 no longer occurs in cat. 1390 (f.75v is 523 *risque* since 6 Dec 2026), and is *ju* in cat. 1391; checked: image (table crop), decode; 51 cells with a value set in `key/overrides.json`, each with its reason.

Images: the LAC server answered by curl on 24 Nov 2026 (e000874976 fetched); the ANOM viewer was not needed. The other images were not re-compared in this review.

## Files

`transcription.txt`, `reading.md`, `gaps.json`, `key/key274.json`, `key/overrides.json`, `key/t274_part*.txt`, `tools/` (cell crops,
decode, stats), `WORKLOG.md`, `profile.json`; `cat1388/`, `cat1389/`, `cat1390/` for the April 1759 letters, each with `dudout/`, Brice Dudout's separate reading of that letter (PR #268, transcription, decryption, French reading, English translation; his table `cat1388/dudout/key.tsv` and its validation 0.972 against 0.185 for permuted keys, kept beside ours, not merged). Images are fetched, not stored (`img/`, `key/*.jpg`, `crops/` are git-ignored); fetch with
`curl -L "https://central.bac-lac.gc.ca/.item?id=e000875753&op=img&app=nf"` (ids e000875753-58 and e001295267-76).
Image credit: Library and Archives Canada (LAC) / Archives nationales d'outre-mer (ANOM), via New France Archives.

Count check, 14 Nov 2026 (settled): gaps.json keyed the "de moyen" gap as f150v.24, but `tools/lines.py` numbers that line f150v.23 (the file's 24th row of the folio counts a comment line), so `tools/stats.py` skipped its 2 groups and reported 24. With the key corrected to f150v.23 the tool gives 26 legible unread groups (1.1%) in the same 9 places, 2326 groups read as written and 2351 (97.0%) with the 25 restored ones. The word measure (1383 words, 100 holes, 0.933) is not changed by this: "de moyen" was already among its holes or is to be rechecked there (not recounted today).

## Maintainer review (10 Dec 2026, round 33, PR #1694 / issue #1693)

- Cherry-picked minimumnz's six commits (OpenAI Codex). Word measures recomputed with
  `research/reading_audit/v10_relabel.measure_text` on the four readings: 2,055/7 (0.997), 707/9 (0.987), 237/3 (0.988),
  1,364/102 (0.930) at the time of review. Group total 7,531/7,631 agreed with `profile.json` `fraction_read_source`.
- Key changes checked against Brice Dudout's independent table transcription (`cat1388/dudout/key.tsv`): it gives
  139 autre, 161 obstacle, 440 oppo, 458 tour, 65 pre, 638 co, 639 com, the values now used. The LAC images
  (central.bac-lac.gc.ca) are refused by this session's proxy, so the sheets and the manuscript groups were not seen in review.
- Most of the new readings had been proposed by Brice Dudout (PR #268 and his 1391 reading); the PR credits him. The
  river and army-comparison restorations ([tour]ner, [pre]noient, [com]battans, [les], [de], [à]) are supplied and counted
  as holes; *Ca[?p] Rouge* stays marked.
- Four new gap lines had lost their blocker types; added (open-codes for intact groups whose words are not identified,
  illegible for the binding at f.147v.24-25). Class unchanged: read in part (1391 under the bar from the binding and open groups).

## Maintainer review (11 Dec 2026, round 34, PR #1732 / issue #1731)

- Cherry-picked minimumnz's four commits (OpenAI Codex). Measures recomputed with `v10_relabel.measure_text`: 1391
  1,358/101 (0.931), 1388 2,057/7 (0.997), 1389 707/9, 1390 237/3, as in `profile.json`; groups 7,534/7,631.
- Checked against the key files: 353 *su*, 174 *bien*, 498 *elle*, 283 639 229 *c-com-be*, 19 *denrée* (key274.json), and in
  the 8 April transcription f.66r `642 178 322 337 271 174 608 / ... 352` (*de vouloir bien en ... et*) and f.60r
  `353 283 639 / 229 271 306` (*succomberont*). The three digit changes in `transcription.txt` and `ct.txt` (350→353, 17~→174,
  478→498) rest on the contributor's image readings: the LAC images are refused by this session's proxy.
- The f.150v/151v gap line had no blocker type; added (open-codes for 284 and 473, illegible for the fold).
- Class unchanged: read in part (1391 under the word bar); method read after matching with an external key.


## 12 December 2026 · Two readings before campagne

The 13 August despatch has **364 661 653 671 / 2 661 548** at
f.148r.13–14. The first digit of 671 has the loop seen in 661
and 653 to its left. The last is a short upright, unlike the final
3 in 653. Compare **673** in *la situation* immediately above and
**171** in *saisira* two lines below. The literal result remains
*fin-i-ra bateau / campagne i-ci*. The previous *[?sa]* changes
the first digit to give 171. Changing just the last digit to 3
instead gives **673**, *la*. Both are single-digit emendations.
[Photograph, right page](https://central.bac-lac.gc.ca/.item?id=e000875754&op=img&app=nf)
· [Alphabetical table](https://central.bac-lac.gc.ca/.item?id=e001295269&op=img&app=nf)

A letter by Vaudreuil supplies a parallel with the same verb.
On 9 May 1760, writing from Montréal to Lévis about Bougainville,
he uses *finir la campagne de Québec*. The place follows the noun,
as *ici* does in August, although *de Québec* qualifies the campaign
and *ici* can qualify the verb. He also uses *rendre sa campagne
décisive* of Montcalm on 11 July 1758. These letters support both
determiners in his usage. Neither repeats the sentence about Villemont.
[Lettres du marquis de Vaudreuil au chevalier de Lévis, CX, pp. 176–177](https://bibnum2.banq.qc.ca/bna/numtexte/64947-8.pdf#page=175)
· [XXIV, pp. 48–49](https://bibnum2.banq.qc.ca/bna/numtexte/64947-8.pdf#page=47)

The four working transcriptions contain just one complete 671.
The three other complete occurrences of 2 give *les campagnes*
(f.55v.2), *en campagne* (f.64r.19) and *cette campagne* (f.68v.5).
They supply no direct choice. The conjecture in the reading and
the open group in gaps.json remain unchanged.

Run `python tools/campagne.py` here to list the single-digit alternatives
and every exact occurrence of 671, 171, 673 and 2 with four groups of
context on each side where available. The counts include syllables
inside words. Parenthetical comments are excluded. A code followed
by a damage or correction mark is excluded from the exact counts.
The common key and overrides are applied without editorial repairs.
`python tools/stats.py` here still gives 2,360/2,424 August groups
including 24 restorations (2,336 as written), with 18 legible groups open and 46 gutter losses.

## 12 December 2026 · A possible repeated phrase at f.147v.4

Read *qui tiennent ce poste et [?ces] navires [b]loqués* with an
emendation of **661** to **561** at group 7. Ten lines later, the
same paragraph has *s'em[parer] de ces navires, vivres et munitions*.
This gives a local antecedent in the three ships already mentioned on
the recto and a second occurrence of the proposed wording on the verso.

The photograph supports the original **661**. Both sixes in line 4
have a loop, unlike the angular start of 561 in line 14. Compare
the digit 5 in the following 151 in both lines. The numerical key
puts 561 (*ces*) and 661 (*i*) in the same column and row of
successive hundreds. The layout alone does not tell us which table
the clerk used. The recto itself uses 661 as *i* in *trois*.
[August photograph, left page](https://central.bac-lac.gc.ca/.item?id=e000875754&op=img&app=nf)
· [Numerical sheet, first column](https://central.bac-lac.gc.ca/.item?id=e001295274&op=img&app=nf)

All six complete **151 235** (*navire-s*) sequences in the four
transcriptions have the following immediate predecessors.

| Date | Start of 151 235 | Preceding group | Reading |
| --- | --- | --- | --- |
| 16 April 1759 | 75r.10.4 | 453 | des |
| 16 April 1759 | 75v.13.3 | 430 | les |
| 16 April 1759 | 75v.18.7 | 561 | ces |
| 13 August 1760 | 147r.14.3 | 235 | final s of trois |
| 13 August 1760 | 147v.4.8 | 661 | i |
| 13 August 1760 | 147v.14.3 | 561 | ces |

The [April image, left page](https://central.bac-lac.gc.ca/.item?id=e000874977&op=img&app=nf)
has **642 561 151 / 235** at the line break in *le fret de ces navires*.
Those ships belong to a different report. Of the preceding groups
seen elsewhere here, only 561 is one digit away from 661. This small
comparison does not rule out a different phrase or a superfluous group.

Run `python tools/campagne.py --navires` from this folder. The script
lists one-digit alternatives and the contexts of each exact 561, 661
and 151. The transcription and key remain unchanged. The supplied
word stays in gaps.json as an unresolved group. The bracketed initial
of *bloqués* remains a separate loss.

## 12 December 2026 · A question at f.147v.9–10

The proposed reading is *mais son [?zèle] pourra-t-[?il être] à
l'épreuve de la persévérance et de l'opini[â]treté de l'ennemi… ?*
The question concerns whether d'Angeac's zeal can withstand the
enemy's persistence. The two words in the fold and the punctuation
are editorial. This does not resolve *se-le* before *pourra*.

On the [left page, line 9](https://central.bac-lac.gc.ca/.item?id=e000875754&op=img&app=nf),
the last intact groups are **144 653 51** (*pour-ra-t*). At the
binding a short top stroke and curved lower stroke resemble the 5
in 51 immediately to the left. Keep **5~**. The next line begins
**163 67 471 65 322 132** (*à l'épreuve*).

Two comparisons can be checked on [one 8 April photograph](https://central.bac-lac.gc.ca/.item?id=e000874957&op=img&app=nf).
On the left, f.55v.10 has the identical six groups after the final
*ra* of *sera*. The sentence continues with *de leur opiniâtreté*.
On the right, f.56r.8–9 ends *restera-t-il* with **653 / 51 565**.
A 5 May 1760 letter also has *être à l'épreuve* after a modal verb
in *rien ne doit être à l'épreuve de votre armée*.
[Vaudreuil to Lévis, CVIII, p. 171](https://bibnum2.banq.qc.ca/bna/numtexte/64947-8.pdf#page=170)

There is a real competitor. On 10 April the clerk wrote *pourra
tenir* as **144 653 / 107 400 271** across
[71r, last line](https://central.bac-lac.gc.ca/.item?id=e000874972&op=img&app=nf)
and [71v, first line](https://central.bac-lac.gc.ca/.item?id=e000874973&op=img&app=nf).
Even allowing different divisions, after the fixed 51 all five
exact encodings of *tenir* need 471 (*e*) or 608 (*en*) next.
Neither starts with 5.

Run `python tools/pourra.py` here. The script strips accents and
nonletters, uses the existing overrides, and tries all segmentations
of each listed phrase. For *t-il être* six of fifteen encodings
after fixing 51 fit the surviving digit. The shortest is
**51 565 69**. The same digit allows *t-il tenir*, which needs at
least four groups after 51. The subject *son [?zèle]* favors *il*
over *on*. The test assumes the digit is 5 and exact spelling.
The sequence 565 69 has no complete parallel in these four letters.
The fold prevents counting the missing groups, so the supplied
words remain conjectural and the score is unchanged.

## 12 December 2026 · A second way to write îles

At f.148r.22–23 I propose *le passage des [?îles] qui sont à la
sortie de ce lac*. The earlier comparison considered the whole-word
code 95 (*Isle*). The syllables **565 123** give *il-es* with only
one change to **665 123**. The first two digits in the photograph
both have loops. Keep **665** in the transcription and *allié* in the
key. The proposed change from 6 to 5 in the hundreds place is like
the conjecture before *navires* at f.147v.4. Neither proves the other.
[August manuscript, right page](https://central.bac-lac.gc.ca/.item?id=e000875754&op=img&app=nf)
· [Numerical key, fifth column](https://central.bac-lac.gc.ca/.item?id=e001295274&op=img&app=nf)

The [next opening, right page](https://central.bac-lac.gc.ca/.item?id=e000875755&op=img&app=nf)
shows 565 used inside *bataille* (**21 / 686 565 341**, f.149r.2–3).
On f.148r.10–11, **355 / 123** gives *premier-es*. Neither syllable
requires a new key value. Run `python tools/iles.py` here to compare
all two-group spellings, enumerate single-digit alternatives for 665
and list occurrences of 95, 565, 665 and 123. The other two-group
spelling of *îles*, **661 430**, changes four digits. The spelling
*isles* gives **95 235**. There is no intact *565 123* elsewhere in
these four transcriptions.

Four days later Vaudreuil told Lévis how difficult it was to defend
the islands and discussed evacuating those above Berthier. The
campaign account uses *au passage des îles qui sont* when describing
the attempt to stop the fleet. It names Lake Saint-Pierre. The
August 13 manuscript has *St François* in clear. Neither source
settles this discrepancy or supplies the missing certainty about
the number. The French and English keep the lake name and mark
the new noun conjectural.
[Vaudreuil to Lévis, Montréal, 17 August 1760, CXXIV, p. 207](https://bibnum2.banq.qc.ca/bna/numtexte/64947-8.pdf#page=206)
· [Relations et journaux, p. 250](https://bibnum2.banq.qc.ca/bna/numtexte/64947-11.pdf#page=245)

The August group count is unchanged. The word counter now gives
1,359 words and 102 holes after the expanded question at f.147v.9.
The tool counts the hyphenated *t* and the bracketed words differently
from the earlier *t[...]*. No cipher group was promoted.

### Bien loin and de la Colonie, 12 Dec 2026

Run `python tools/parallels.py` from this directory. It prints the position
of the middle group and the surrounding text in the four transcriptions,
including groups across line breaks. It requires exact numeric matches for
the groups being compared. A clipped 55~ does not count as 55.

The [10 April page](https://central.bac-lac.gc.ca/.item?id=e000874973&op=img&app=nf)
places *bien [?loin] de lui* at f.71v.2. The first digit of **141** lacks
the crossbar visible on the 4 immediately beside it and in the preceding
174. The other **141** works as keyed in **144 141 480 85**, *pour ob-vi-er*
([f.70v.23](https://central.bac-lac.gc.ca/.item?id=e000874972&op=img&app=nf)).
Both complete **441** groups also work as keyed, in [*au loin*, f.60r.23](https://central.bac-lac.gc.ca/.item?id=e000874961&op=img&app=nf)
and *bien loin d’avoir*, f.150v.16 (**174 441 544 657 83 271**).
Vaudreuil uses the same construction with a reproach in [his letter to
Lévis of 15 May 1760, CXV, pp. 185–186](https://bibnum2.banq.qc.ca/bna/numtexte/64947-8.pdf#page=185),
“bien loin d’avoir aucun reproche à nous faire”. This supports the syntax.
It gives no direct witness to the April wording.

The [13 August page](https://central.bac-lac.gc.ca/.item?id=e000875757&op=img&app=nf)
provides a longer parallel for *de [?la] Colonie*. Compare the left page
near the top and bottom.

| Line | Groups | Literal reading |
| --- | --- | --- |
| f.150v.2 | 642 **673** 55 498 130 | de la Colonie elle va |
| f.150v.23 | 642 **473** 55 498 309 653 | de moyen Colonie elle se-ra |

All six other complete **642 … 55** sequences have **673** in the middle,
one in each April letter and three in August. The April 8 *petits moyens*
(f.61v.3, **473 235**) confirms *moyen* independently. Both proposed
changes affect one occurrence only. The readings retain their brackets
and the literal group totals stand.

### 13 December 2026 — Québec and the April parallel for *son zèle*

Brice Dudout’s [April reading](cat1388/dudout/reading_1388.md) already
proposes *crois* and *démesurée*. The shared decoder still gave *crai*
for 367. On the [8 April spread](https://central.bac-lac.gc.ca/.item?id=e000874962&op=img&app=nf)
the last three lines of f.60v and the first of f.61r give

    145 642 312 44 367 235 174       même de Québec je croi s bien
    430 118 306 494 471 608         les Anglois ont un e en
    167 642 340 471 642 341         vie de mesure e de le
    533 547 271 76                  con que r ir

The other 367 is on the facing page, line 9. There *me* + **367 674**
requires *me croire*. The same stem with **235** gives *crois*.
The old *crains* would need an extra n. The key entry itself is hard
to read, so *croi* is a contextual expansion. The three groups
**642 340 471** spell *démesurée*, agreeing with *envie*. The old
*de mesurer et* would need an r and a conjunction. I supply *[que]*
between *bien* and *les*, where the line break has no visible group.
The English now attributes a strong desire to the English and a belief
to Vaudreuil. The word measure gives 2,054 words and eight holes.

I compared [Dudout’s table](cat1388/dudout/key.tsv) with the working
key, the [alphabetical sheet](https://central.bac-lac.gc.ca/.item?id=e001295269&op=img&app=nf)
and the [numerical sheet](https://central.bac-lac.gc.ca/.item?id=e001295274&op=img&app=nf).
The overrides now incorporate these seven of his readings. The raw
table remains available for comparison.

| Group | Working value before | Revised | Complete occurrences | Check |
|---|---|---|---:|---|
| 111 | bu | hu | 1 | *huit bataillons*, f.56r.19 |
| 168 | donc | dont | 7 | *les attaques dont ils nous menacent*, f.55r.21 |
| 367 | crai | croi | 2 | *crois*, *croire* |
| 375 | son | sou | 4 | *soutenir*, *soutenoient*, *souffrent*, *sous* |
| 404 | vient | oient | 18 | Between *oi* and *ois* under O, also visible beside 404 on the numerical sheet |
| 556 | fl | fi | 4 | *infirmes*, *suffisance*, *confiance*, *infiniment* |
| 585 | ba | ho | 2 | *Pouchot*, *exhortations* |

The two additional **556~** in the April 10 decode retain their
uncertainty marks. These corrections affect 38 complete groups, many
already understood in the French reading. They add no groups to the
August total.

The first two lines of [f.70r, 10 April](https://central.bac-lac.gc.ca/.item?id=e000874971&op=img&app=nf)
now decode *ra-ni-m-oient son z-e-le et son ar-de-u-r*. The **104 358
471 / 341** proves the phrase *son zèle* occurs in this correspondence.
All three complete April spellings use **358 471 341**. All three
complete August spellings use **358 424 471**. A fourth August example
at f.149v.11 ends in a partial group.

At [f.147v.9, 13 August](https://central.bac-lac.gc.ca/.item?id=e000875754&op=img&app=nf)
the photograph gives **104 309 341**. Of the three ways to spell
*zèle* with the working values, even the shortest takes three groups
after *son*. The only other **309 341** pairs occur together across
a word boundary and its repetition at f.148r.22 (*dépas-se le se le
lac*). Keep *son [?zèle]* and the two unresolved groups. Run
`python tools/zele.py` for the complete matches and the seven cells
in context.

### How often does another letter predict the missing group? 13 December 2026

Run `python tools/cross_letters.py` from this directory. For each
position the program searches only the other three letters. It matches
contiguous, intact numeric groups on both sides, taking at least one on
each side and trying every split of the stated total. It pools the
answers across splits and counts each position once per row. No key,
French text or restoration file enters the prediction. For a cut group
the program also reports which candidates fit the surviving prefix.

| Neighbors | Correct unique | Wrong unique | Several candidates | No match |
|---:|---:|---:|---:|---:|
| 3 | 493 | 277 | 114 | 6587 |
| 4 | 254 | 63 | 6 | 7148 |
| 5 | 139 | 14 | 0 | 7318 |
| 6 | 52 | 6 | 0 | 7413 |
| 7 | 12 | 4 | 0 | 7455 |

The denominator is 7,471 unmarked numeric positions, including those
near document ends. The controls measure agreement with the current
transcriptions. The same pair can contribute in both directions.
These are retrospective checks on known readings. The rows overlap.

Five neighbors yield just four predictions at cut or lost groups.
All agree with existing supplements. Six or seven yield none.

| Gap | Proposed group | Complete witness for the middle group | Reading |
|---|---:|---|---|
| f.75v.9.8, 33… | 337 | f.66r.1.4 and f.70r.19.1 | de vou[loi]r bien |
| f.147v.11.10 | 163 | f.55v.11.6 | opini[â]treté |
| f.149v.10.10 | 608 | f.56v.21.3 | Canadi[en]s |
| f.150v.19.10 | 306 | f.55r.2.4 | n’en [ont] point du |

The first row has a third witness with four neighbors at f.151v.20.6.
The next two reproduce Chen-Yu Chu’s proposals in issue #1031.
The last match stops at *du*, leaving the next written **284** open.

Even seven neighbors produce two pairs of false friends. In
**65 478 544 … 341 230 642 683**, f.58r.10 needs **674** in *va en
reprendre le commandement* while f.72r.10 needs **653** in *il prendra
le commandement*. At f.65v.8 and f.76r.12, *supplément aux* precedes
**474** (*vivres*) and **436** (*envois*) respectively, both followed
by **235** for the plural. The surrounding digits alone cannot settle
either choice. All four supplied readings keep their brackets.
