# Grasse and Bouillé 1779: an enciphered war plan for the defence of the French West Indies

Status: in progress. Not yet written up: fol. 191 (code M, key_codeM_K6.tsv) is a different cipher from fol. 196 and must be split into its own folder first (one key per entry, Lasry 14 Oct 2026). Read (Brice Dudout, 28 Oct 2026; fol. 196, Bouillé's code, text and tables: 1,252 of 1,266 words read in their sense, 1,194 certain, 12 probable, 46 restored, 14 unresolved; fol. 191, cipher of 1777, text and tables: 1299 of 1326 words read in their sense, 1243 certain, 36 probable, 20 restored, 27 unresolved; Daniel Bourdeau's 95% rule).

Contributed by Brice Dudout (Europe chiffrée), 28 Oct 2026. Not in the catalogue. Write-up prepared for https://bdudout.github.io/europe-chiffree/en/documents.html#grasse-bouille-1779 (published).

## Document

Archives nationales d'outre-mer, COL C8 A 76 fol. 196, images FRANOM23_C8A_076_0309-0317 (IREL record https://recherche-anom.culture.gouv.fr/ark:/61561/zn401ysttruo; images not included, no reuse licence found). Martinique, 4 August 1779, duplicate. The inventory calls it "Autre chiffre préparé par MM. de Bouillé et de Grasse"; it is in fact a memorandum entirely in cipher, with the enciphered title "Projets remis par M. le comte de Grasse et M. le marquis de Bouillé sur les moyens les plus sûrs de protéger les colonies françoises de l'Amérique et d'attaquer celles des Anglois", signed in autograph "Le comte de Grasse" (image 0313). Images 0314-0317 are the enciphered tables announced in the text (artillery 142,944 livres; park and ammunition, total 1,045,994 livres; landing troops 2,600; squadron 9,220 men); the sums of 0314, 0316 and 0317 check, 0315 is 2,000 livres short of its carry-over (probably one misread value). At the foot of 0317, in clear, in Bouillé's hand: "le 4 août 1779 Bouillé" and "M. de Grasse n'a pu signer ce mémoire, étant absent". No gloss and no contemporary decipherment.

## Cipher and key

Bouillé's numerical code ("chiffre du 25 avril 1778", about 850 elements, homophones, nulls 163, 586, 257), the same as in targets/bouille1778 (PR #171). Key K6 of that folder (490 values from glossed letters of 1779-1780) was extended by aligning three contemporary cipher/plain pairs from ANOM C8 A 79-81: the return of stores of 1 Oct 1780 (fols. 3/5), the garrison return of 4 Apr 1782 (fols. 212-213) and letter no. 624 of 4 Mar 1782 (fols. 55-56). New values were taken only where both neighbouring groups aligned with cost <= 1. Result K7, 509 values, frozen (SHA-256 23248c6cd6a5fc3661ba8821546158736ee94396a6b971cc6c21f455398699aa). `key.tsv` is K8 = K7 + the held-out pair, added after validation.

## Validation

Protocol written before any computation; held-out pair fixed in advance: Bouillé's "Mémoire sur la campagne prochaine" (Martinique, 14 Sept 1781, C8 A 80 fols. 113-115), whose cipher original was transcribed and frozen before the contemporary "Déchiffrement" was opened. 485 groups; frozen K7 gives 0.825 of words and 0.889 of characters against the Déchiffrement (passages left in clear in the original removed from both sides); 200 permuted control keys (seed 20261028) reach at most 0.149 and 0.089. Criterion fixed in advance (characters >= 0.85, words >= 0.75, above the controls): passed.

## Reading

First published decipherment, to our knowledge. Daniel Bourdeau's rule (95% of words read in their sense): text 794 words (760 certain, 9 probable, 21 restored, 4 unresolved; 99.5%; 759/9/22/4 until 16 Dec 2026), tables 472 words (435 certain, 3 probable, 24 restored, 10 unresolved; 97.9%); together 1,266 words, 1,195 certain (94.4%), 12 probable (0.9%), 45 restored (3.6%), 14 unresolved (1.1%) -> 98.9%. Since 24 Dec 2026: 1,199 certain of 1,264 (94.9%), last section.

Files: `transcription.txt`, `decryption.txt`, `reading.md`, `translation.md`, `key.tsv` (K8), `key_additions_2412.tsv` (values of 24 Dec 2026, outside K8).

## Notes

- Content. A month after the capture of Grenada, Grasse and Bouillé propose a small mobile squadron (8 ships of the line, 4 frigates, 2 corvettes, 3 storeships, 2,500-2,600 men, artillery, six months' provisions) to leave France by the end of October, based at Martinique: it would guard the Windward Islands in the winter season and strike the British elsewhere (Leeward Islands, New England, Florida with St Augustine and Pensacola, the Newfoundland banks and fishery), serving the Spanish ally; Bouillé to command on land, Grasse at sea.
- Probable words {x}, with justification (the key gives a near form, the sense requires the word): {opérer} (234, learned on "l'opi·nion", gives "opi·é·rer"); {donc}; {octobre} ("oc·m·bre"); {composition} ("co·m·ser·si·tion"); {contre} (294 = "contraire"; corrected 16 Dec 2026, it was written 396); {opérera} (234, as {opérer}; sure until 16 Dec 2026); {profitant} (762 "xtant", learned on "hôpi·taux tant"); {connoissance} ("con·267·is·sa·n·ce"; 267 is elsewhere "la Martinique"); {garantir} ("donn·ran·ti·r").
- Words restored [x], with justification: [po]uvant (336, "ne ‹336›u·vant être toutes défendues"); [détail]lés (574, "des états ‹574›·lés"); [Flo]ride (168, next to Saint-Augustin and Pensacola); [ban]c de Terre-Neuve (76); [abon]dance (324, "une ‹324›·da·n·ce inattendue"); [mouvemens] twice (534: "des forces et des ‹534› de l'ennemi", "les ‹534› inattendus"); [im]proviste (667); su[b]sister (481); [prochain]e (603, "la nouvelle de la ‹603›·e arrivée"); Bouil[l]é (785); [armes] (word left out by the encipherer: "rendre à nos l'éclat qu'elles ont perdu").
- Unresolved: 445, 209 ("que les forces soient ‹445›es de ‹209› à pouvoir…"), 401 ("faire partir d'‹401›"), 246.806 and 540.276 ("les ‹…› ‹…›es"), 501, 258 ("si les ‹501› sont ‹258›ables"), 51 ("plus ‹51›es à remuer"), 176 ("un ‹176› dans l'exécution"), 102.449.162 ("dès qu'elle aura …"), 375 ("par ses ‹375›s dans les îles angloises"), 363 ("nos ‹363›es").
- Prior work: IREL gives no summary; no decipherment on the images or neighbouring pieces; nothing in this repository; web search negative (28 Oct 2026). A plain copy might survive among Bouillé's papers or in Marine B4 (Archives nationales); not checked.

## The same plan in the "cipher of 1777": ANOM COL C8 A 76 fol. 191 (31 March 1779) — isologue

Added by Brice Dudout, 28 Oct 2026.

Fol. 191 (images FRANOM23_C8A_076_0300-0308; IREL https://recherche-anom.culture.gouv.fr/ark:/61561/zn401eyzzxyw; images not included, no reuse licence found) is the duplicate of 31 March 1779 of the same memorandum, in another code: the margin reads "Chiffre de 1777 — La Martinique" and "C'est le duplicata du projet de MM. de Grasse et de Bouillé". Fol. 196 (4 August 1779) is the same text re-enciphered in Bouillé's code. The two keys share no value, so the pair is an isologue: plain text identical apart from small edits ("Projet remis à la cour par" / "Projets remis par"; "des entreprises des Anglois" / "des entreprises angloises"). Fol. 191 also keeps the returns announced in the text: troops (2,600), siege and field artillery with weights in clear (sums 142,464; 669,094; 1,034,494 pounds, all exact), and the composition of the squadron (17 vessels, 9,330 men, numbers spelled out in cipher; A + B = C and C × ships = D check on every row).

Key ("cipher of 1777", code M, about 850 groups; 688 = de, 656 = le, 508 = s): K2, 267 values learned only from the minister's dispatches glossed at the time (C8 A 77 fol. 31, 20 March 1778, images 0049-0051; fol. 43, image 0072); K4 = K2 + 81 values from the numbers and sums of the tables of fol. 191, each attested at least twice; K6 = K4 + 56 values from aligning fol. 191 with the reading of fol. 196 (certain words only), and one correction (119 = "o"). 404 values, frozen before the test (SHA-256 f6b50eea74d91b08d45fb64ea1588da24f7e90be256674e5f8960c32ac15a1b2): key_codeM_K6.tsv.

Validation on a held-out text fixed in advance: last glossed page of the dispatch of 20 March 1778 (fol. 31, image 0052, 71 groups), never used for learning. K6: words 88.7%, characters 87.2%; 200 control keys (permutations, seed 20261028) at most 2.8% and 18.5%; criterion (both ≥ 85%, above controls) passed. Caveats: third test on the same page (K2 77.5/70.8 and K4 85.9/79.0 failed and are recorded); three values that make it pass (370 "mu", 788 "ac", 670 "circonstances") were already known to the analyst from the two earlier tests; they were admitted only because they align with certain words of fol. 196, but without them the words score would be about 84.5%, below the threshold. Four numbers of the test page (314, 837, 315, 678) are still missing from the table.

Files: f191_codeM_transcription.txt, f191_codeM_reading.txt ({x} probable, [x] restored by sense, ‹n› unresolved, one word per number), key_codeM_K6.tsv. Justification of every probable and restored word: see the French write-up (section "Le même projet en « chiffre de 1777 »").

- Isologue. ANOM C8 A 76 fol. 191 (31 March 1779) is the same memorandum in another cipher (the minister's "chiffre de 1777"), read separately. It supplies seven words left open in our text: [placé]es de [manière] (445, 209), [Europe] (401), qui ser[oient] [attaqu]ées (540, 276), [vents] / [favor]ables (501, 258), [facil]es (51), [intelligence]s (375), [allié]s (363). The August tables are revised: 64-gun ships (fol. 191: 60), corvettes 195 men (200), storeships 300 (400), total 9,220 (9,330).
- Tables, words restored [x]: Obu[si]ers (308), Af[fû]ts (90), [Cra]pauds (702), [car]touches x3 (441), [lan]ces (532), [bri]coles / [bri]sées (562), [Fer] (567), [Ob]us x2 (111), [fusil] x2 (559), gar[go]usses x2 (154), [Poudre] (686), [Bro]uettes (253), [bataillons] (714.389), [compagnie]s (521), [tonneaux] (9), trois [cent] septante (omitted; 260 + 110 = 370). Probable: {mortiers}, {signaux}, {livres}. Unresolved: 504 x3 (heading of the quantity column), 818, 410 x2, 410.358.50, 733.

## Read share over cipher words only, sure words only (18 Nov 2026)

Rule applied as written in PR #728 (owner's decision of 16 Nov 2026, README Conventions "The read share counts cipher words only"): the share is counted over the words written in cipher, sure words only; a word marked probable {x}, restored [x] or unresolved ‹x›, or carrying one such letter, is a hole; holes are counted by words.

From the reading's own count for fol. 196 (Bouillé's code, text and tables): 1,266 cipher words, 1,194 certain, 12
probable, 46 restored, 14 unresolved (1,195 / 12 / 45 / 14 after 16 Dec 2026, section below). Sure words only: **1,194 of 1,266 = 94.3%** (text 759 of 794, 95.6%; tables 435
of 472, 92.2%): class **read -> read in part** (was 98.9%). Main cause: the 46 restored words, most in the tables.
Fol. 191 (code M) is not counted here. No image re-read. `research/reading_audit/v10_relabel.py` (PR #728 branch) does not reproduce this count: it does not treat {x} or ‹x› as holes, and this reading declares no cipher or clear markup.

## 16 Dec 2026: recount update, net +1 (issue #2511, Brice Dudout)

Part A, applied (glossed evidence; the glosses are in `targets/martinique1778/pairs1779_f144_p3.txt` and
`key_bouille.tsv`):
- 501 = "occasions", sure. Group 501 in "si les 501 sont 258ables" (image 0311, line 5) had been restored as [vents].
  Bouillé's letter no. 372 (ANOM COL C8 A 78 fol. 144, image 0242, line 22 of the pairs file) glosses 501 as
  "occasions" ("si les circonstances et les occasions que nous cherch..."). One glossed occurrence; the sense fits:
  "si les occasions sont [favor]ables". This replaces a wrong restored word.
- {avantageux} becomes sure: 396 is glossed "avant" in the same letter (image 0245, line 10, "a reparu avant hier")
  and "retard" (image 0240); avant + a·ge + u·x (718, 590, 103, 91) gives "avantageux", "retard" gives nothing.
- "elle opérera" (groups 234.162.705.801) moves from sure to probable: it rests on 234 = "opi", as {opérer} does,
  and 234 has no gloss.
- Correction of the note above: {contre} is 294 ("contraire", glossed once, fol. 144 image 0235), not 396.

Count, sure words only: before 1,194 of 1,266 = 0.943 (text 759/794, tables 435/472); after **1,195 of 1,266 =
0.944** (text 760/794, tables 435/472); 12 probable, 45 restored, 14 unresolved. 1,203 are needed for 95%. Not a
measurement: no new key, values applied to a text already seen.

Part B, not counted (maintainer decision pending): 22 restored words (12 in the text, 10 in the tables) are read,
unbracketed, in the other cipher of the same memorandum (fol. 191, code M, key K6) from groups learned on other words,
at the same place of the same sentence or table row: pouvant, placées, manière, Europe, attaquées, favorables, banc,
abondance, improviste, subsister, Bouillé, alliés; Obusiers, Affûts, lances, bricoles, brisées, Obus x2, fusil x2,
bataillons. If accepted: 1,217 of 1,266 = 0.961 (text 772/794, tables 445/472). Reservations: K6 was validated with
stated reservations, the two readings are by the same hand, and the provenance of each K6 value was not re-read. The
same question decides damas1787's 90 = fût (issue #2507). The group-by-group list is in the contributor's RECOMPTE.md
(not in this folder).

Other points of the same note: [armes] (313, line 18) and "trois [cent] septante" (317, W05) are words the encipherer
left out, so arguably outside the cipher words (denominator 1,264: 0.9454); not applied. In `bouille1778`, 481 is read
"sans" by sense while here 481 = b (subsister, plomb): to check. The fol. 191 line "si les [vents] ‹147› sont
favorables" should follow 501 = occasions; not changed here. Not treated: 14 restored artillery words in the tables
with no glossed sister letter; AN Marine B4 195 (period key) not consulted.

## Sibling letter with its own page (1 Dec 2026)
Bouillé's letter no. 398 of 29 March 1780 (ANOM COL C8 A 79 ff. 57-59v), checked with this folder's K8 unchanged
(0.9483 of characters against its modern archivist's translation), is targets/bouille1780 with its own page,
docs/bouille1780.html: Daniel Bourdeau decided on 1 Dec 2026 not to fold it in here, as a separate letter with its own
measurement and profile. When this target is written up, its page links bouille1780.html (and bouille1778.html,
martinique1778.html), as bouille1780.html links this folder.

## 24 Dec 2026: 534 and 401 from clear text of the time; still under 95%

Brice Dudout, with Claude agents. Two letters of 1782 in Bouillé's code, already used for damas1787 (831 = Tabago), have
their clear text of the time beside them and give two numbers left open here:

| number | cipher | clear of the time | words here |
|---|---|---|---|
| 534 = mouvement(s) | ANOM COL C8 A 81 f. 105 (image 0180): `607.817.534.361.250.35` and `503.270.534` | f. 107 (0184): "les mouvemens de L'Ennemi", "par ce mouvement" | mouvemens, twice (0311 l. 25, 0312 l. 8) |
| 401 = Europe | C8 A 81 f. 97 v. (0168): `655.17.271.162.110.401` | f. 99 v. (0171): "la grande armée d'Europe" | d'Europe (0310 l. 6) |

*décapée* (0312 l. 20, `361.102.449.162`) needs no new value: K8 already prints "de ca pé e" in `decryption.txt` (361 = de/dé,
102 = ca, 449 = pé, 162 = e, all glossed). The reading had dropped 361 and left the other three numbers open, as three
words. *Décaper*, of a ship, is an old sea term, to pass a cape or leave a bay (Dictionnaire de l'Académie, 9th ed.): "dès
qu'elle aura décapée, on détachera une corvette". The final e is as written.

Count, sure words only: before 1,195 of 1,266 = 94.4%. With 534 and 401: 1,198 of 1,266 = 94.6%. With *décapée*, one word
in place of three: **1,199 of 1,264 = 94.9%** (text 764 of 792, tables 435 of 472); 12 probable, 42 restored, 11
unresolved. **The 95% bar is not reached**: it needs 1,201 of 1,264. Still read in part. The base of 1,266 is the count of
28 Oct 2026, not recounted here.

Not counted:
- *{profitant}* (832.803.762): stays probable. 762 = tant is accepted in damas1787, but the alignment reader below could not
  settle 803 in "de me fixer" (`361.240.803.408.666`): 408 has the value "nous" in K8, which does not fit there. K8 does have
  803 = fi from glosses.
- Six words that rest on **modern** transcriptions only (author and date not known), listed in `key_additions_2412.tsv`:
  *cartouches* three times (441 = car), *détaillés* and *détail* (574 = détail), *haut* (818, "affûts à haut rouage"). They stay
  marked in `reading.md`. If the maintainer gives them full weight: 1,205 of 1,264 = 95.3%. The bar is passed only that way.

How it was checked: rule written and hashed before any answer (SHA-256 dbb5a33137bf36ad553d7155e71f5c653ebfe650df66b515f801bd14ef1f61b0,
local, not timestamped outside). Three fresh Claude Sonnet agents, one pass each: one copied the numbers from crops, one
the French, neither with key or question; the third, given the numbers, the known values and the clear, with the open
groups masked, said what each stands for. The number reader agrees with `transcription.txt` on all 244 other groups
compared on these leaves, and read every open number as transcribed (one
neighbour on f. 105 was given as "175?"; it is 173 on the image, and 173 was given to the third reader). The third gave mouvemens, mouvement, Europe, détail
and haut as certain, car as likely, 803 as undecidable. The preparation and the count are by a Claude Opus 5.6 agent that
knew the proposals. Model readings; no person has read these passages. No `reading_review` is changed.

The images (ANOM IREL) carry no licence and are not included.
