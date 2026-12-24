# La Touche and Le Mercier de La Rivière to the minister, Martinique, 12 June 1761 (ANOM C8 A 64 f° 1)

Status: read in part (strict word count 206 of 410 cipher words, 50.2%, 24 Dec 2026, after a second glossed letter in the same code, Beauharnais 2 Oct 1759, C8 A 62 image 0345, was found in the ANOM image sweep; before it 186 of 409, 45.5%; the earlier 92.2% was code tokens read as sense, 27 Oct 2026; key recovered from adjacent plaintext; write-up mercier1761.html, 27 Oct 2026)

Unsolved Catalogue no. 542 (research/central_archives sweep, Oct 2026).

## Document

- Archives nationales d'outre-mer, COL C8 A 64 f° 1 (Correspondance à l'arrivée, Martinique). Digitised:
  ark:/61561/zn401b233uu, five images FRANOM23_C8A_064_0001-0005 (FranceArchives component
  a6723569c4eb8c23ca454a7927a681687ae15cdf). Images are served behind an Anubis proof-of-work page; they open in
  a normal browser. Not downloaded into the repository.
- *Duplicata*, "à la Martinique ce 12 juin 1761", "Mrs de la Touche et de la Rivière" to "Monseigneur": Nicolas René
  Berryer, secretary of state for the Navy (Nov 1758 to Oct 1761; Choiseul took the Navy in October 1761). The
  cipher names "M. le Duc de Choiseul" as the minister who had promised provisions. Signed Levassor de La Touche (governor general of the Windward
  Islands) and De La Rivière (intendant). FranceArchives gives the date range as 1762 (the volume's date); the
  letter itself is dated 12 June 1761.
- Clerk's notes at the top left: "Mr Accaron ... 29 avril ..." (unsure) and **"déchiffrée et remise à M. Accaron par
  M. Villain"**: the bureau deciphered it on arrival and gave the decipherment to Accaron (premier commis of the
  colonies bureau). That decipherment is not filed with the letter, and the inventory says the letter "n'a pas été
  transcrite en clair".
- Content (inventory and clear passages): the British are massing forces at Dominica for an attack on Martinique;
  Belle-Île "pris ou manqué"; a second convoy from New England; provisions bought at prices fixed with the help of the
  négociant Dutasta, who waived his commission; prisoners. P.S. in clear: Sainte-Lucie well supplied; 300 prisoners of
  war held. A second hand adds that many papers relating to this letter left the same day, the duplicates were not
  ready, and this letter goes double.

## System

- Clear French letter with long enciphered runs (images 2-5): **818 code groups, 217 distinct, values 11-696**
  (measured from `groups.txt`). Groups are 2- or 3-digit numbers separated by commas, no other signs. Four groups
  are added above the line with a caret (corrections by the encipherer).
- Clear words sit inside the code: "423, D.. 614. Choiseul" (so 614 is most likely *de*: "M. le Duc de Choiseul"),
  "consommation", "Nous avons ajouté", "il est ... à croire que le public", "établi sur des faits bien calculés".
- Frequency: 674 ×65 (8%), 614 ×28, 280 ×27, 114 ×23, 321 ×21, 541 ×18. Repeats: "114 491 280 674" ×4,
  "128 234 125 328" ×3, "255 541 160" ×2, "357 529 535 (636) 469 200 674" ×2, "16 478" ×3.
- Reading: a numerical nomenclator of ~700 entries, almost certainly two-part (disordered), syllables plus words,
  like the printed Navy form used for Martinique in 1765 (below).

## Key material looked for

- **1765 Martinique key, ANOM C8 A 67 f° 178** ("Chiffre utilisé pour les correspondances avec M. d'Ennery", with its
  clef; ark:/61561/zn401jdcfjgj, images 0280-0283). Printed two-part syllabic nomenclator, values 1-~800, numbers
  filled in by hand. **Does not fit**: there 614 = voisins, 674 = trou, de = 428, and values run past 700 (ab 743,
  cha 742, dre 755), while this letter's 818 groups never exceed 696. Partial transcription of its deciphering table in
  `key1765_ennery.tsv` (vocabulary for a solver).
- Sibling letters from La Touche and La Rivière, Feb-July 1761 (C8 A 63 ff. 1, 2, 6, 9, 17; C8 A 64 ff. 1, 4): none
  is described as ciphered. C8 A 64 f° 4 (17 July 1761) checked: clear. Volumes C8 A 63 and 64 not yet swept
  image by image for other cipher pages.
- **Lead, not online: Archives nationales MAR/G/178**, "Chiffres employés dans les dépêches aux diverses colonies,
  1741-1776": keys used with Froger de l'Éguille (1758), Law de Lauriston (1766), Nozières (Guadeloupe, 1771), and a
  printed Traité du chiffre (1776). The 1761 Windward Islands key may be there or be the 1758 one. Needs a reading
  room visit.
- The decipherment made by Villain for Accaron would have gone into the bureau's files (C8 A, C8 B, or the
  ministry's working papers); not found in the online inventory.

## Key from the sibling letter (27 Oct 2026)

- **ANOM C8 A 63 f° 208** (ark:/61561/zn401g8z62m, images 0374-0375): Le Mercier de La Rivière to the minister
  (Berryer), no. 178, Martinique 21 August 1761, "(chiffrée)" in the inventory. Same code as the target, with a
  **contemporary decipherment written above each code line**. Its 19 clear|code pairs are in `sibling178_pairs.txt`.
- Aligning those pairs gave about 110 values (`key1761.tsv`, each with confidence A/B/C and its evidence).
  Anchors: "Saint Eustache" = 371 201 674 361 313 (three times); 614 = de (so the Choiseul crib holds); 423 = le
  ("423 D.. 614 Choiseul" = le Duc de Choiseul); 674 = s. The code mixes letters (s, r, m, p, n, b, d…), syllables
  (ma, che, ro, te, ment, tion…) and whole words (notre, avec, pour, colonie, farines, vivres, dans…).
- Applied to the target this values 67% of the tokens at once. Context in the target then gave more, each from
  repeated phrases: 491 vo ("nous avons", "nous devons", 7 times), 340 so + 667 tion ("consommation", 4 times; the
  word also stands in clear), 234 i + 306 an ("soixante", "croire"), 357 é + 535 ant ("étant venus", twice),
  31 di + 15 ge ("diligence"), 128 mo + 54 g + 337 mon ("Monseigneur" twice, "moitié" 4 times), 259 cu
  ("spéculation", "calculer"), 482 ar ("arriver", twice), 123 cha ("de change", twice), and others.
- **Final pass (27 Oct): 771 of 818 valued (94.3%), 754 read as sense (92.2%).** The measurement now accepts elided
  l' d' n' s' … only before a vowel, and a declared list of words missing from the corpus sample or spelled as in the
  letter (see `measure_sense.py`).
- Retry round (27 Oct): 761 of 818 valued (93.0%), 709 read as sense (86.7%, earlier measurement). Earlier figures follow.
- **Measured before the retry (27 Oct, after three context rounds): 729 of 818 tokens valued (89.1%, `apply_key.py`); 667 of 818
  read as sense (81.5%, `measure_sense.py`: each decoded run is segmented into dictionary words; a token counts
  only if every character it yields falls inside a word).** Corrections made on the way: 541 is u, not eu; 552 is
  lettre, not vision; 496 is su, not suis (the sibling alignment had these wrong). Working text in
  `reading_draft.txt`, line by line in `reading_lines.txt`, failing groups in `sense_measure.txt`.
- Draft reading, opening of the cipher: "Les vaisseaux espagnols que vous nous aviés annoncé, Monseigneur, n'étant
  venus, les secours en vivres promis par M. le Duc de Choiseul ne nous étant point venus, nous n'avons de vivres ni
  en [408] ni [451] dans la colonie que pour la consommation courante … Dans cette position nous avons [c…] de … de
  Saint Eustache de nous faire passer en toute diligence trois mille barils de farines et douze cent barils de beuf;
  la farine à soixante livres le baril, le beuf à cent livres le baril." Later: "il est à croire que le public payera
  l'un et l'autre plus cher, à moins qu'il ne survienne en [339] une révolution …", "si nous ne sommes [534]s qu'en
  Décembre il faudra fournir à la consommation …", "nous devons croire que nous le serons vigoureusement",
  "nous aurons alors au moins dix [315] … à nourrir", "la longueur d'un siège", "moitié en lettres de change et
  moitié argent ou denrées", "ce n'est pas un petit travail", "nous croyons, Monseigneur, qu'il serait superflu de
  plaider auprès de vous l'[110] et l'exactitude sur les payemens de lettres de change; vous en sentez [403]nement
  toute la [154]."
- Also legible: the provisioning from Saint Eustache ("…nous avons [c-?] de … de Saint Eustache de nous faire
  passer en toute diligence trois [437] … de farines…"), prices ("la farine à soixante livres le baril, le bœuf à
  [424] livres le baril"), consumption ("calculer les consommations"), payment "moitié en provisions … moitié …
  soit en denrées soit en argent", "lettres de change", and an appeal to the minister ("nous croyons, Monseigneur, …
  plaider auprès de vous … l'exactitude sur les payements…").

## Ciphertext-only attack (26-27 Oct 2026)

- `solve.py`: simulated annealing over the map code group -> unit of the 1765 Navy form (all 800 entries
  transcribed in `key1765_ennery.tsv`, 791 distinct units), one unit per group. Score: shared `fr-modern` LM (order 5,
  no spaces) over the whole letter stream with the clear passages in place, plus a unit prior from segmenting
  fr-gutenberg; optionally a word-segmentation score (`wordscore.py`).
- **Control fails.** Held-out French of 1757 (d'Affry despatches, `targets/affry1757/corpus_fr.txt`) was segmented into
  the same units and enciphered in the letter's exact shape: 818 tokens, 218 types (letter 818, 217).
  - Character model plus prior, 1M iterations: 7.7% and 8.9% of tokens correct.
  - Adding the word score ×3: 7.3% and 4.8% correct.
  - In every run the key the solver found scored higher than the true key. The objective cannot tell the true text
    from French-looking word salad at this length with ~790 candidate units. This is not a search problem.
- The same solver on the letter gives word salad, with 614 = "es" against the Choiseul crib. Since the solver
  fails its control, that output means nothing (`run_letter_1.txt`, kept for the record).
- Conclusion: a vocabulary-free or proxy-vocabulary ciphertext-only break of a ~700-entry two-part code is out of reach
  with 818 tokens. A reading needs key material: the 1761 key itself, a deciphered sibling, or the ministry's clear
  minutes.

## Prior art

Web search (26 Oct 2026: shelfmark, correspondents, date, "chiffre" + Martinique 1761) found no published
decipherment. Not on DECODE. Not on cryptiana.

## Key replay (1 Dec 2026)

`replay.py` lets `python docs/_replay.py mercier1761` apply key1761.tsv to `transcription.txt` (apply_key.py's rule: one
value per group, a '?' group open) and compare it with `decipherment.txt`. The letter is one run, because the line
breaks of decipherment.txt do not follow the cipher lines. Clear text is left out on both sides, since decipherment.txt
shortens the long clear passages with '…'. 356 of 384 words of the reading are the key's output (92.7%). The other 28
differed with no mark: doubled consonants the cipher writes once (*mi[ll]e*, *parei[l]le*, *bari[l]s*), endings
supplied (*baril[s]*, *lation[s]*, *moin[s]*, *ri[en]*), corrections (*puissen[t]* for *puissend*, *te[z]*, *aupr[è]s* for
*aupris*, *[t]rois* for *rrois*, *à [de]mi* for *a a mi*) and letters the reading leaves out (*farin[e]* for the key's
*farines*, *livr[e]* for *livres*). 22 brackets were added to `decipherment.txt` and three existing ones widened to cover
the difference (*el[le]* to *[elle]*, *t[r]ois* to *[t]rois*, *que[nce?]* to *con[séquence?]*). No word changed, and the
replay now finds every difference marked. `reading.txt` (the prose version) is not bracketed. Note: the header's
"spelling as enciphered" example *longeur* is printed *longueur* in the text; it is now *long[u]eur*.

## Remaining gaps

Counted by the strict word count of 24 Dec 2026 after the 1759 sibling (`strict_count.py`, 410 cipher words, 204 holes;
the reading "l'[100]ce[511]" is now two words, "l'ennemi ce[511]"):

- 99 words resting on values taken from context in this letter (source `L` in key1761.tsv: 491 vo, 340 so, 667 tion, 306 an, 357 é, 535 ant, 128 mo, 54 g, 87 d, 634 ra, 315 mille, 534 attaqué ...) - blocker: no-key-material; each value is consistent over the letter's repeats, but a context value is a hole under the 19 Nov 2026 rule; both glossed letters in this code (C8 A 63 f° 208, 1761; C8 A 62 image 0345, 1759) are used in full; the script sweep of C8 A 61-64 found no third (anom_sweep_2026-12-24.txt), and about three quarters of those images (678 of about 2,648 served), the verso of the 1759 letter (image 0346) among them, are not served to scripts (IIIF 404; the original-file route is behind ANOM's proof-of-work page and needs a browser); MAR/G/178 and COL B 113/114 offline
- 39 word codes with no value (45 groups, 33 of them used once; 41 words): 408/451 ("ni en [408] ni [451] dans la colonie"), 339 and 75 ("en [339] une révolution … qui nous arrive en [75]"), 511 ("l'ennemi ce[511] est à notre porte"), 183, 403, 154, 110, 138, 413, 459, 638, 82, 173, 199, 245, 223, 600, 267, 670, 161, 462, 317, 404, 195, 516, 180, 685, 232, 336, 44, 449, 264, 327, 439, 523, 345, 480 - blocker: no-key-material; only 199 occurs in a glossed letter (the 1761 one, sibling178_pairs.txt, in a stretch the gloss does not align); none occurs in the 1759 letter; most occur once here, each in a context that admits several words (retried 24 Dec 2026; a fill from context would stay a hole under the strict rule); the 1761 key is not online
- 36 words with a C-grade value or a [?] mark (C values 441, 273, 145, 463, 525, 657, 394, 581, 588, 542, 664, 430, 30, 515, 509, 85, 330, 527, 20, 146, 675, 88, 540, 392, 122, 160) - blocker: no-key-material; no occurrence in the two glossed letters to confirm them (515 doi and 85 secours have other homophones there: 369 doi, 409 secours)
- 28 words with a letter supplied or corrected (single consonants the cipher writes once, endings, "moin[s] qu'il" now that 642 is known to be qu'il, and two encipherer slips checked on the image: "à r-ro-i-s livres", 321 where t is meant, and "nous [16]frons", offrons) - blocker: no-key-material; the groups are clear but the cipher spells or writes otherwise; marked in decipherment.txt
- 142 (er): the 1759 gloss "espérer" (466 17 142) would make it "rer", against "proposer à" and "milliers" here; left as a context value - blocker: no-key-material
- The 1761 key itself, COL B 113/114, MAR/G/178 - blocker: needs-physical-access; not digitised

## Escalation

- [x] siblings: the seven 1761 joint letters listed; C8 A 64 f° 4 opened (clear); inventory search of C8 A 62-65 found C8 A 63 f° 208 with interlinear decipherment, transcribed and aligned. Image sweep by script (24 Dec 2026, this project) of C8 A 61, 62, 63 and 64: every image the IIIF server serves (109, 140, 258 and 171) checked on contact sheets; found Beauharnais 2 Oct 1759 (C8 A 62 image 0345) glossed in the same code, transcribed and aligned (sibling1759_pairs.txt); the rest of the images need a browser.
- [x] clear-pages: the clear passages of the letter (images 1-5, P.S.) checked: the letter's own clear text, not a decipherment; the margin note says the decipherment went to Accaron and is not filed here.
- [x] known-keys (24 Dec 2026): every key table in the repository compared with the 97 sibling-attested values (champigny1744's 1744 Windward Islands code, kerlerec1759, tremais1759, vaudreuil1760, montcalm1757w/1758b/1758i, d'Ennery 1765 and all other targets): best 2 of 20, chance; none is this code.
- [x] known-keys: 1765 Martinique key (C8 A 67 f° 178) tested and ruled out (614 = voisins, values to 800); no other colonial key of 1755-1765 online; MAR/G/178 (1758/1766/1771 keys) offline.
- [x] print: web search on shelfmark, correspondents, date and "chiffre" + Martinique 1761; FranceArchives; nothing printed.
- [x] key-rebuild: key rebuilt from the sibling's interlinear decipherment (~110 values) and extended from context in three rounds with kwic.py (89.1% valued, 81.5% sense measured); ciphertext-only annealing tried first and failed its control.
- [x] retry (24 Dec 2026, this project): every open single-use group retried in context; none forced to one word, none entered (a context value would be a hole under the strict rule).
- [x] retry: the three odd spots re-checked on the images (two encipherer slips, one confirmed); every open group dumped with kwic.py and retried in context; 22 values added; re-measured 93.0% valued, 86.7% sense; a final pass added attaqué/mille/voi and C-grade values: 94.3% valued, 92.2% sense. Single-occurrence word codes remain, not filled to avoid guesses.

## Brice Dudout: recount by the source of each value (issue #2512, 16 Dec 2026)

A recount, not a measurement and not a change of the reading. read_share 0.922 = 754 of 818 code groups read as sense
(measure_sense.py); 771 of 818 groups have a value. Counted by where each value comes from (key1761.tsv: source `s` =
the interlinear decipherment of C8 A 63 f° 208, `L` = context in this letter):

| tier | groups | occurrences | cumulative |
|---|---|---|---|
| sure (gloss of the time, conf. A or B, nothing against it) | 74 | 494 | 494/818 = 0.604 |
| context only, conf. A | 24 | 119 | 613/818 = 0.749 |
| context only, conf. B | 49 | 105 | 718/818 = 0.878 |
| single context, conf. C | 31 | 53 | 771/818 = 0.943 |
| open | 40 | 47 | 818/818 |

Two occurrences in the decipherment required: 415/818 = 0.507. By words (his own segmentation, indicative): 208 sure
words = 0.493. Five values rest less firmly on the sibling than their grade says (438 b, 496 su, 541 u, 125 ti, 514
pe), and one occurrence "553?" (img3 l1); all six give the words of the reading and are counted probable in this
recount. Check at review: 818 tokens and about 770 valued groups reproduce from transcription.txt and key1761.tsv; the
sure tier comes out at about 520 occurrences before his six demotions, so the order of magnitude holds.

What it means for the read bar: the 19 Nov 2026 rule counts a code value taken from context as a hole, so the strict
share of this letter is near 0.60 of groups (0.49 of words, indicative), not 0.922. The class (read in part) does not
change; the figure of record is not changed here (maintainer decision). Not done: the image sweep of C8 A 63 (831
images) and C8 A 64 (601) for further glossed letters; FranceArchives answers scripts with a cookie redirect and the
ANOM images sit behind a proof-of-work page.

## Brice Dudout: d'Ennery 1765 key corrected (credit added 4 Nov 2026)

Brice Dudout transcribed the d'Ennery key (`key1765_ennery.tsv`) independently from both ANOM C8 A 67 f. 178 tables
(enciphering table 0280, deciphering table 0282) on 29 Oct 2026. 770 of 800 values agree; 7 values were corrected and
confirmed on the enciphering table (413 leur, 535 ba, 89 xu, 235 ol, 349 i, 679 e, 652 préten), with the place name
786 Larcher. The corrections were applied to the TSV here on 29 Oct (see the solution log). He also validated the same
table on d'Ennery's glossed letter of 16 Nov 1770 (C8 A 69 f. 354): 0.924 characters and 0.823 words, against 200
shuffled keys at most 0.322 and 0.210. Note: `research/dudout_2026-10-29/martinique1765-note.txt`. Credited `dudout`,
role "key corrected". The ANOM images were used for study only and are not copied here.

## Escalation pass by this project (24 Dec 2026)

Goal set: push the reading past the 95% read bar. Result: not possible from the evidence reachable here; the figure of
record is corrected downwards by the strict word rule instead.

- **Strict recount (new `strict_count.py`).** The key is applied to `transcription.txt` in group order and its letters
  aligned (difflib) with the cipher words of `decipherment.txt`, clear text left out. A word is read only when every
  group under it is A/B from the sibling's interlinear decipherment (source `s` or `s+L`) and nothing is marked on it.
  409 cipher words: **186 sure (0.455)**; 115 rest on a context-only value (cumulative 0.736); 37 C-grade or [?]
  (0.826); 29 with a supplied or corrected letter (0.897); 42 with an unvalued group. This agrees with Brice Dudout's
  indicative 208 sure words (0.493, issue #2512), which counted C-grade and marked words less strictly. The 92.2% of
  27 Oct was code tokens read as sense (`measure_sense.py`), not words, and counted context values as read.
  `fraction_read` and `read_share` are now 0.455; the class stays read in part (every gap blocked from outside).
- **New key material.** No repository key table matches (see Escalation). The sibling gives nothing more: no
  context-only group occurs in it. The image-by-image sweep of C8 A 63 (831 images) and C8 A 64 (601) for further
  glossed letters could not be run: the ANOM and FranceArchives hosts are refused by this environment's network
  (francearchives.gouv.fr, recherche-anom.culture.gouv.fr, anom.archivesnationales.culture.gouv.fr,
  www.siv.archives-nationales.culture.gouv.fr), and the images need a browser (proof-of-work page). DECODE
  (de-crypt.org) redirects a script to its records list (login); Gallica answers 403. `known.py` on Martinique and
  C8 A finds no other glossed letter of 1755-1765 in the catalogue or the leads.
- **Ceiling.** Even with every context and C value confirmed by a future glossed letter, the strict share would be
  338/409 = 0.826 before the supplied letters and open codes; passing 0.95 needs the 1761 key or several more glossed
  letters of the same code. Next steps: browser sweep of C8 A 63-64 and C8 A 65 for "(chiffrée)" letters with
  interlinear decipherments; MAR/G/178 and COL B 113/114 in the reading room.

## Escalation pass by this project, second run (24 Dec 2026): ANOM image sweep and the 1759 sibling

- **Script route to the ANOM images.** The item manifest (`https://recherche-anom.culture.gouv.fr/ark:/61561/<id>/manifest`)
  and the IIIF image server (`/iiif/MINISTERES/SEM/C8/C8_A/C8A_0NN//FRANOM23_C8A_0NN_NNNN.jpg/<region>/<size>/0/default.jpg`)
  answer a script with no Anubis page; everything else on recherche-anom (search, viewer, `/archive/download`) and
  francearchives.gouv.fr (cookie redirect) needs a browser. robots.txt asks a 5 s crawl delay, which was kept (one
  request at a time). About three quarters of the images (all but 678 of about 2,648) return 404 from the image server ("can't write cache"): those need
  a browser. historiamexicana.colmex.mx is behind a Cloudflare bot check (needs a browser; not tried here).
- **Sweep.** 221-px thumbnails of every served image of C8 A 61 (1756-1758; 109 served), C8 A 62 (1759; 140 of about
  700), C8 A 63 (258 of about 716) and C8 A 64 (171 of about 606), checked on contact sheets for code lines; image lists
  in `anom_sweep_2026-12-24.txt`. C8 A 61 has no cipher page among them; C8 A 63 and 64 hold no cipher page among the served images other than the known sibling (63, images 0374-0375) and the
  target (64, images 0001-0005).
- **Found: C8 A 62 image 0345 (f° 192), Beauharnais, governor general, to the minister, "Martinique 2 8bre 1759".** A
  clear paragraph, then eight code lines with a contemporary decipherment written above each in a second hand.
  Transcription and alignment in `sibling1759_pairs.txt`. It is the same code: 29 of the 31 groups it shares with the
  sibling-attested values agree (614 de, 674 s, 458 la, 490 est, 286 je, 423 le, 218 que, 569 les, 591 vous, 602
  partie, 272 na, 125 ti, 143 on ...), so the code was the governor's code of the Windward Islands from 1759 at the
  latest, not a 1761 issue. The verso (image 0346) carries more code lines (they show through) but is not served:
  needs a browser.
- **What it changes.** Twelve context-only values are now attested by a gloss of the time (source `L+b` in
  key1761.tsv): 389 si, 378 no, 234 i, 482 ar, 51 lo, 123 cha, 15 ge, 294 do, 437 mi, 409 secour, 159 cé, 642 qu'il.
  Two corrections: 576 is *des*, not *nos* (the gloss reads "partie des habitans"; the three places in the reading
  become "à des [459]s de Saint Eustache", "des spéculations", "à [327] des [264]s"), and 642 is *qu'il*, not
  *s qu'il* (so "moin[s] qu'il" is now marked). New: 100 *ennemi* ("si l'ennemi"), which gives "l'ennemi ce[511] est
  à notre porte"; its other occurrence ("pro[?]ennemis[?]") stays doubtful. 142 is left unconfirmed (see Remaining gaps).
  Strict word count: **206 of 410 cipher words sure (0.502)**, from 186 of 409 (0.455); context 99, doubtful 36,
  supplied 28, open 41. `docs/_replay.py mercier1761`: reproduces, every difference marked.
- **Held-out test.** The 1759 letter is fresh material that the key was not built from: of the groups it shares with
  the key's sibling-attested (`s`) values (31), 29 agree; the two that do not are the second 466 in "m'envoyez" (the gloss does not fit *es*: a slip or a misreading) and "280 52?" for "n'ont" (last digit unclear; 520 is *ment*); of the fourteen context values it covers, eleven agree as they stood,
  642 agrees once its s is dropped, 576 was wrong (*nos*; the gloss gives *des*), and 142 is unsettled (the gloss would make it *rer*). The key file has been extended after that comparison (576, 642, 100), so those three are not covered by it.
- **Still short of the read bar.** Passing 0.95 needs the 1761 key or several more glossed letters; the next step is a
  browser sweep of the unserved images of C8 A 61-64 (Beauharnais 1757-1761 and La Touche/La Rivière 1761), the verso
  of the 1759 letter first.

## Maintainer decisions, 24 Dec 2026

Daniel Bourdeau delegated these decisions to the session on 20 Dec 2026 and asked that no one be contacted.
- The strict word count is the figure of record: 186 of 409 cipher words (0.455) (206 of 410, 0.502, after the 1759 sibling), replacing 92.2% of tokens.
  Brice Dudout's note had left this change to the maintainer; it follows the README word rule.
- Claims review of the page (24 Dec 2026) applied: lede, the C-grade example list (193 is graded B in
  key1761.tsv; it stays in the list of 37 above only if it carries a [?] mark in the reading), the history of
  Dominica and Martinique cut back to what the sources carry, "physiocrat" cut, "almost certainly" two-part,
  the bills of exchange, the unread word before "à nourir", the two word segmentations (384 and 409), the
  sibling value counts, the A/B grade in the rule, the glance box, the [?] in the hero quote, the sibling
  summary, and Dudout's recount of 16 Dec named on the page.
