# CoMMA medieval manuscripts: search for lost and unpublished Latin texts (28-29 Dec 2026)

Status: no lost text found; two leads awaiting replies: Troyes 862 (sermon apparently by Stephen Langton) and Albi MS 100 (four apparently unpublished texts). Not a cipher search; no leads for the catalogue.

All seven files of `comma-project/comma-jsonl` (Hugging Face, CC-BY 4.0; 32,763 records, 19.3 billion characters of
machine-read text, main text and margins) were searched for 36 passages of lost or mostly lost works that later authors
quote: Cicero (Hortensius, De re publica, Consolatio, Limon), Sallust's Histories, Livy, Ennius, Lucilius, Varro, Seneca,
Theophrastus, Suetonius, Petronius and others (`scripts/frags.py`).

## Result

1,257 places in 573 manuscripts (`hits.jsonl`, `counts.txt`). Almost all are copies of the author known to quote the
passage. Matches with unusual surroundings were read in the machine text (`unusual_groups.txt`): each is a second author
quoting the line, a florilegium, a commentary, or a chance match. None is the lost work itself.

| Manuscript | Passage | Surroundings |
|---|---|---|
| BnF Latin 17884, 7748, 14751 and two others | Sallust, Histories 1 | commentary on Cicero's rhetoric, probably Marius Victorinus; quotes a second Sallust fragment beside it |
| BnF Latin 5834, 8580 | Cicero, "vera lex" | 15th-c. preface praising a collection of Venetian laws |
| BnF Latin 6206 | Cicero, Consolatio | 16th-c. work that answers Cicero ("O inane ac insulsum verbum") |
| BnF Latin 17283; Munich Clm 10383 | Cicero, Consolatio | the same 16th-c. humanist note on a proverb about escaping a fire, in both |
| BnF Latin 7574A, 7580; 7965, 16237 | Cinna, Zmyrna | 15th-c. word list; commentary on the Georgics |
| BnF Latin 14117 | Ennius on Fabius | 15th-c. text praising King Louis |
| BnF Latin 12947 | Ennius on Fabius | 15th-c. defence of Bessarion |
| BnF Latin 4876, margin | Seneca, De superstitione | marginal note with the next sentence of the fragment, as in City of God 6.11 |
| BnF Français 69 | Seneca, De superstitione | French text that cites City of God 6 for it |

Authors and works in the last column are inferred from the machine text, not from catalogues.

## Method and checks

- `m.py` strips spelling variants, abbreviation signs, m, n, h and word breaks, finds shared five-letter runs, and scores
  the best alignment (0-100, kept from 68). `follow.py` runs it; `sift.py` and `report.py` group matches by the letters around them.
- Fragments corrupted by script: 100% found at 10% wrong letters, 99.5% at 20%, 93% at 30%. Real pages will do worse.
- The same passages with their words shuffled gave 27 matches in the whole corpus, all from two short verse lines and
  none above 73. Matches of short lines under 74 are therefore weak.
- Four Vulgate passages were used as a positive check.

## Limits

- No page image was seen.
- The fragments were typed from memory, not from an edition. Check the wording before citing one.
- Only known passages can be found. A copy of a lost work that lacks these passages is not found.
- Livy on Cicero and Asinius Pollio (both from Seneca, Suasoriae 6) had no match at all.
- Weak Ennius and Petronius matches were sampled (about one in six), not all read. Large groups were not read one by one.
- Not tried: lost Old French works.

## Stage two: readable Latin with no second copy

CoMMA's 21,201 mainly Latin or bilingual manuscripts were compared with each other in 2.64 million blocks of 4,000
cleaned letters (`stage2/fp.py`: 18-letter runs, one in 16 kept). A block is "single" when no other manuscript shares
more than two sampled runs with it. `rank.py` scores readability and classical style with letter models; `cand.py`
lists stretches of three or more readable single blocks (`stage2/runs.jsonl`).

| | |
|---|---|
| Single blocks | 488,293 |
| Single and readable | 47,616 |
| Stretches | 5,532 in 2,044 manuscripts; 841 in 419 manuscripts dated before 1200 |
| Control: readable blocks after the openings of 20 famous works wrongly called single | 0-6% by work |

About 125 of the 841 early stretches were skimmed in the machine text, no page images. The top ones include texts known
to rest on one medieval manuscript: Lactantius De mortibus persecutorum (BnF Latin 2627), Arnobius (Latin 1661; Brussels
has a transcript), William of Apulia (Avranches 162). From memory, not checked: Tertullian Ad nationes (Latin 1622),
Marius Victor's Alethia (Latin 7558), the acts of the Carthage conference of 411 (Latin 1546). Also placed: the Formosus
dialogue (Latin 2450, in Geschichtsquellen), and from memory Arnulf of Lisieux against Gerard of Angouleme (Latin 14193)
and the Regensburg account of the relics of St Denis (Clm 17142). No unknown text has been identified, and most
stretches had not been identified at this point.

### Match against printed Latin (29 Dec 2026)

Library: `AncientLanguages/Latin-CC-170M` (Hugging Face, 1.35 GB, 7,819 works, a copy of Corpus Corporum). It holds
dictionary forms, not the original wording, so `stage2/stem.py` compares runs of three long words by their first four
cleaned letters and counts how many fall in one 500-word window of one work. Best block 15 or more, or a third of blocks at 8 or more: known; 8 or more:
weak; below 8: none.

| | Known | Weak | None |
|---|---|---|---|
| All 5,532 stretches | 1,256 | 1,277 | 2,999 (1,415 shelfmarks) |
| 841 before 1200 | 412 | 161 | 268 (186 manuscripts) |

Control: 239 stretches following famous passages of Cicero, Caesar, Livy and Lucan; 214 reached 8 and 202 reached 15,
so about one known text in ten is missed even when the library holds it. No random-text null was run.

All 268 early unmatched excerpts were skimmed in machine text (`unmatched_before_1200.md`) and 27 read at more length. No unknown text identified.
The library lacks well-known works: Waltharius (Latin 8488A) is in the "none" group. Identified by catalogue or edition: Walther of Speyer's
Life of St Christopher (Clm 14798), Stephen of Pisa and Antioch's Liber Mamonis (Cambrai 930, only manuscript,
ed. Grupe 2019), a verse life of St Arnulf attributed to Letselinus of Crepy (Latin 10851), a verse passion of St Lucy
(Latin 989). The rest are mostly saints' lives, sermons, Bible commentary and charters, not individually identified.
The 2,731 unmatched stretches from 1200 on, or undated, were sifted later: see "Sift of the later stretches" below.

### Catalogue look-up of the 186 early manuscripts (29 Dec 2026)

Descriptions found for 182 (`stage2/catalogue_titles.json`; BnF Archives et manuscrits, IRHT Arca, Munich, Bodleian). Not
found: Laon 468, Arsenal 237, Valenciennes 390 and 413. Titles describe the whole manuscript; stretches were not placed folio
by folio, except for the ones named here. Biblissima's data and portal sites sit behind a bot check and were not used; Gallica refused 65
manifest requests (403), covered by the BnF catalogue instead.

Settled: Latin 3823 is a collection of sermons and extracts by Herve of Villepreux. The Bible poem in Latin 1956 (ff. 86-109) is the
Liber prefigurationum Christi et Ecclesie and Liber de gratia Novi Testamenti, ed. Dinkova-Bruun 2007 (CCCM 195). Clm 14159 holds the
only copy of the Dialogus de laudibus sanctae crucis. Latin 15015 ff. 200-223 belongs with the texts around the Liber de orbe
ascribed to Masha'allah, cited in a 2009 AHDLMA article.

**Best candidate for an unpublished text: Albi, Mediatheque Pierre-Amalric, MS 100, from f. 1.** Heading, read on the page image:
"Incipit antitheton id est contrapositio decem plagarum Egipti et decem mandatorum legis". 486 hexameters (first given as about
570 from the machine text, which counted glosses), with a prologue and a closing prayer for the author, apparently complete; begins "Egipti plagas, legis mandata decemque /
Dicere, Christe, mihi celebrando carmine dona". The union catalogue lists it without an author ("Carmen de septem plagis Aegypti,
de decem mandatis legis", 11th c.; IRHT says 12th c.). No second copy among the CoMMA manuscripts, no match in the library, no
edition found by five web searches. NOT checked: Walther's Initia, Mirabile, the 1985 Toulouse thesis of C.-L. Drhoulin cited by the
catalogue, or a specialist. It is a catalogued poem, not a lost one. The theme is common (pseudo-Augustine
sermon; Peter Damian, De decem Aegypti plagis atque decalogo).

Anonymous or untitled in the descriptions, not followed up: sermons in Latin 1207 (11th c., Orleans link), Latin 1596, Latin
18096, NAL 294 and Troyes 503; Psalm commentaries in Angers 50, Lamballe 4 and Latin 544; Apocalypse commentary in Latin 16300; De divinis
officiis in Latin 13219; miscellanies Troyes 6, 433, 1317 and 1507, Orleans 116, Soissons 116.

### Albi 100 transcribed (29 Dec 2026)

`albi100/albi100_antitheton.txt`: 486 verses, 11 more on an inserted slip (ff. 8 + 11), 140 glosses, 17 marginal notes, read from the
IRHT page images in the browser. A first working transcription by Claude; no palaeographer or Latinist has checked it.

- Checks: all verses but one (61, written sideways in the margin) have their line in the CoMMA machine text, and no verse line there is
  left over (mean similarity 0.93; not independent, the machine text was in view while reading). Hexameter test: 487 of 497 pass; 61 of 497
  lines of shuffled words pass. Of the 10 failures 2 are true faults of the text as written (336, 342), 411 is cropped by the binder, the rest scan by hand.
  The test caught one misreading (243, a gloss taken into the verse).
- Revision in progress: ff. 7r, 10v, 12r and the slip have verses struck out and replaced by new metrical wording (314, 315, 320, 452, 474, S6).
  This looks like the author's own working copy, or a copy corrected under the author. A hypothesis from the images, not a palaeographer's finding.
- 373-376 attack people who say the Old and New Law have different givers. That is a dualist doctrine, of interest at 12th-c. Albi,
  but it is also an old commonplace against Marcion and the Manichees.
- The author addresses "fratres" (479) and asks for prayers (484-486); no name found.
- Prior art: none of 19 phrases from the three texts turns up in another CoMMA manuscript beyond stock wording (`albi100/src/probe.py`), and web searches found no edition
  or study. Still NOT checked: Walther's Initia, Mirabile, the 1985 Toulouse thesis, Connolly and Krochalis on the Albi scribe Sicardus (Manuscripta 24, 1980).

### The texts after the poem, ff. 12v-18v, transcribed (29 Dec 2026)

`albi100/albi100_hilary.txt` (125 verses, 43 glosses, 5 margin notes) and `albi100/albi100_concordia.txt` (prose treatise, then 48 untitled verses).
Same method and limits as the poem.

- Hilary verses, ff. 12v-14v. Verses 1-58: how to read an author, from Hilary, De Trinitate ("Huc usque de Hilario"). Verses 59-125: usage, natural meaning,
  metaphor (quotes Horace, Ars poetica 47-48), the six fallacies of contradiction as in Boethius ("Manlius", glossed "Boecius"), and kinds of modality.
  Closes with a list of ten things to watch for in reading. One verse is struck out and replaced (after 98).
- De concordia expositorum, ff. 14v-18r. Written because "brothers" asked why the Fathers seem to disagree. Rule: commentators may differ if faith and charity are kept.
  Worked case: did Judas take communion (Augustine yes, Hilary no). Then the duties of the commentator, the historian, the prophet and the moral writer. Sedulius on the
  risen Christ appearing first to his mother: perhaps from "the Gospel of the Hebrews", or a private revelation.
- Date: it cites "Iuo Carnotensis episcopus" and quotes his Prologue ("Quisquis ergo ecclesiasticus doctor ... ad regnum caritatis cuncta"), so it was written
  after that Prologue (Ivo was bishop of Chartres from 1090; the Prologue is usually put in the 1090s, date not checked here). Latest date: the manuscript itself
  (12th c. by the catalogue). Abelard's Sic et Non treats the same problem; he is not named, and no dependence either way was tested.
- Verses on the two great commandments, ff. 18r-18v, no heading, not in the old contents list as far as seen: "Plus aliquid, lector, quam que pre diximus istis / Inuestigari mandatis
  posse memento": a supplement that points back to a discussion of commandments, probably the plague poem.
- One author for all four is likely: "stulti dum se reputant sapientes" in the poem (357) and the Hilary verses (28); the line ending "qui corde et corde locuntur" (312 and 119);
  Hilary's maxim "Omnis intelligentia dictorum ex causis est assumenda dicendi" in the verses' margin and in the treatise; the back-reference above. No name anywhere in ff. 1-18.
- F. 19r starts a separate prose piece on Acts 12 (Peter in prison), then Naaman; not transcribed, authorship not examined.
- Checks: 384 machine-text lines looked for in the transcription; 6 match poorly, each looked at: 5 are garbled machine readings of lines that are there and
  1 is a string of initials expanded in the transcription (`src/compare2.py`). Hexameters: 120 of 125 and 47 of 48 pass; 1 failure in each is a cut verse. Shuffled words: 13 of 125, 7 of 48.
- Copies: 9 phrases of the author's own prose and verse occur in no other CoMMA manuscript (stock fragments aside); as a control the Ivo and Augustine quotations
  occur in dozens (`src/probe2.py`; the control also finds the Albi manuscript). Web searches found no edition or mention of the title.
- Lost: about one line each at the top of ff. 17r, 17v and 18r and one verse end on f. 18v, cut by the binder.

### Albi 100: literature check in scanned books (29 Dec 2026)

No edition, study or second copy of any of the four texts found. Apparently unpublished; not proved.

- **Albi library's own bibliography for ms. 100** (cecilia.mediatheques.grand-albigeois.fr, Ms-100.pdf, dated June 2016): one item only, C.-L. Drhoulin, Recherche sur
  les manuscrits enlumines des XIe et XIIe siecles de la bibliotheque municipale d'Albi, maitrise in art history, Toulouse-Le Mirail, 1985, pp. 171-172 (copy at
  Albi, 387 C.A. Fo). Two pages in a thesis on decoration. Not seen.
- The library and the 1849 union catalogue call the manuscript only "Carmen de septem plagis Aegypti, de decem mandatis legis": the Hilary verses, the De concordia
  expositorum and the commandment verses are not mentioned.
- Google Books, phrases from the poem, the Hilary verses and the treatise, the poem's heading and the title "De concordia expositorum": nothing but the catalogue entry.
- Connolly and Krochalis on the scribe Sicardus (Manuscripta 24, 1980, 106-113): seen through snippets and through a 1996 survey that cites it, which
  names other Albi manuscripts (an evangeliary, MS 13; a ritual, MS 3), not MS 100. The article itself was not read through.
- Walther, Initia carminum, in Google Books: no hit for the openings, but the search is unreliable (it also missed no. 14595, "Prima rubens unda", which is in the book). INCONCLUSIVE.
- Not to be confused with the common mnemonic "Prima rubens unda" (Walther 14595, Hildebert).
- STILL NOT CHECKED: Walther on paper, Mirabile / In principio, Drhoulin pp. 171-172, Stegmuller's Repertorium biblicum.
- The user has already emailed about this manuscript (to a specialist, noted 29 Dec 2026); reply pending.

### Sift of the later stretches, 1200 on or undated (29 Dec 2026)

2,731 stretches in 1,229 manuscripts. They were ranked by script, not all read: 60 verse-like stretches, the top 130 prose
manuscripts and 220 medieval-leaning ones were looked at as one-line excerpts, about 25 read at more length, and catalogue
entries fetched for 66 (`stage2/late_catalogue_records.txt`). The remaining manuscripts were not looked at. Most items looked
up are known authors (Ubertino of Casale, Gerson, Leontius Pilatus' Iliad, Simon of Tournai, Richer of Senones, Alain Chartier)
or named 15th-century court poets.

**Best find: Troyes 862, ff. 84v-89r, a sermon by Stephen Langton not named as his in the manuscript.** `troyes862/`.
Heading only "In passione domini", text "Sub umbra illius quem desideraveram sedi" (Song 2:3).
- Speaker: "dominus archiepiscopus", with "coepiscopos meos", in a city whose news spreads "per totam Angliam", explaining why the
  interdict is not yet lifted and that he gave the king time to pay. This can only be Langton. The city is probably London
  ("in lond' et in anglia" earlier in the sermon); it is not named as the place of preaching.
- Date (inferred): the Vexilla regis was sung "yesterday at vespers" and the matins chant is "Hodie si vocem", which gives Passion
  Sunday; the only Lent with Langton in England during the interdict is 1214, so 16 March 1214 (Easter 30 March).
- The reporter also records a heckler's objection and the archbishop's answer.
- The next sermon (f. 89r) is the known one of 25 Aug 1213, headed with his name; edited by Lacombe (Cath. Hist. Rev. 15) and
  Roberts (1980). Powicke (1928, p. 169) lists three Langton sermons in this manuscript and not this one.
- **Literature check (29 Dec 2026): the sermon is catalogued, but as anonymous; no attribution to Langton found.**
  - Schneyer, Repertorium, volume of anonymous sermons, libraries O to Z (1969), p. 642, Troyes 862 no. 5: same theme, opening words and
    ending as ours, no author given. Nos. 6 and 7, the next two sermons, he gives to Langton (nos. 169, 186). Seen in Google Books snippets.
  - Lacombe, Cath. Hist. Rev. 15 (1930) 408-20 (read as archive.org machine text, introduction and part of the edition): edits only the
    25 Aug 1213 sermon; the passages read do not mention ours. No full-text hit for "sub umbra illius" in the issue.
  - Roberts, thesis (1966, archive.org machine text, searched): lists three Langton sermons in Troyes 862, not ours, and says that apart from
    the August 1213 sermon none of those the chroniclers say he preached in England appears to survive. OCR is poor.
  - Powicke (1928, p. 169): the same three.
  - NOT SEEN: Roberts's 1968 book in full, her 1980 edition, Clarke on the interdict (2007), Bataillon et al. (2010), Vincent.
  - So: known to exist, apparently not recognised as Langton's. No second copy in CoMMA.
- **Transcribed whole (29 Dec 2026):** `langton_sub_umbra_illius.md` has the Latin, a working English translation and notes on doubtful
  readings, about 4,270 words, read from the page images (Gallica views 164-173). Built by `make.py` from `latin.txt` and `english.txt`.
  `check.py` compares the Latin with the machine text: no line missing, remaining differences are expansions and scribal deletions.
  One reader only; no specialist has checked it. The Bede quotation in par. 17 was not traced.
- New dating support from the full text: par. 8 says "in hac quadragesima" (this Lent), and Good Friday and Easter are still ahead (par. 18).
- `sub_umbra_illius_machine_text.txt` is the uncorrected machine text; `interdict_passage.txt` is the earlier extract, superseded.

**Already known, found again: Latin 14758, ff. 91 on, Liber Regum in about 3,800 machine-text lines of verse** for a bishop of
Chartres. Prologue and lines 1-214 printed by F. Stella (2002, identified from the title only); studied by M. Paccara,
Umanistica Digitale 23 (2026), who dates it before 1170/1180. The prologue says the poet had already versified Maccabees for the
same bishop and finished this in four and a half months at the urging of an archdeacon Robert. No copy of the Maccabees poem was
found in CoMMA, on phrases of the prologue only; its text is unknown, so that is a weak test.

**Smaller leads, not checked in print:**
- Private collection CP 344 (Christie's, Hauck sale, lot 89), Life of St Severinus of Bordeaux: a rewriter's prologue on the
  seven arts, saying he worked from torn and dusty old leaves. The sale catalogue names the text; its edition status was not found.
- Sees, Archives diocesaines, Ms. 22: vision and miracles of St Romanus of Rouen, from a collection of saints' lives.
- Latin 11341: moral hexameters on drink and dice, probably from the catalogued "Speculum prelatorum".
- Latin 15157: consolation to a community by a travelling author, in a Rievaulx-linked miscellany.
