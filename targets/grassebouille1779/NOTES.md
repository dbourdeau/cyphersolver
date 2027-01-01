# Grasse and Bouillé 1779: an enciphered war plan for the defence of the French West Indies

Status: in progress, partial decipherment. The open-avenues tier is not claimed: its print step is unfinished. Written up 26 Dec 2026 (docs/grassebouille1779.html). Fol. 196, Bouillé's code, text and tables: 1,156 of 1,223 words written in cipher are sure (94.5%); 12 probable, 43 restored, 12 unresolved. Under the 95% read bar. The print search is not finished (see Escalation). The first count, of 28 Oct 2026 (1,252 of 1,266, 98.9%), took probable and restored words as read.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Fol. 191, the same memorandum in another cipher (the "cipher of 1777"), is a separate entry since 26 Dec 2026: targets/grasse1779 (one key, one entry; Lasry, 14 Oct 2026).

Contributed by Brice Dudout (Europe chiffrée), 28 Oct 2026. Not in the catalogue. The contributor's French write-up is at https://bdudout.github.io/europe-chiffree/en/documents.html#grasse-bouille-1779.

## Document

Archives nationales d'outre-mer, COL C8 A 76 fol. 196, images FRANOM23_C8A_076_0309-0317 (IREL record https://recherche-anom.culture.gouv.fr/ark:/61561/zn401ysttruo; images not included; for reuse see the section of 26 Dec 2026 below). Martinique, 4 August 1779, duplicate. The inventory calls it "Autre chiffre préparé par MM. de Bouillé et de Grasse"; it is in fact a memorandum entirely in cipher, with the enciphered title "Projets remis par M. le comte de Grasse et M. le marquis de Bouillé sur les moyens les plus sûrs de protéger les colonies françoises de l'Amérique et d'attaquer celles des Anglois", signed in autograph "Le comte de Grasse" (image 0313). Images 0314-0317 are the enciphered tables announced in the text (artillery 142,944 livres; park and ammunition, total 1,045,994 livres; landing troops 2,600; squadron 9,220 men); the sums of 0314, 0316 and 0317 check, 0315 is 2,000 livres short of its carry-over (probably one misread value). At the foot of 0317, in clear, in Bouillé's hand: "le 4 août 1779 Bouillé" and "M. de Grasse n'a pu signer ce mémoire, étant absent". No gloss and no contemporary decipherment.

## Cipher and key

Bouillé's numerical code ("chiffre du 25 avril 1778", about 850 elements, homophones, nulls 163, 586, 257), the same as in targets/bouille1778 (PR #171). Key K6 of that folder (490 values from glossed letters of 1779-1780) was extended by aligning three contemporary cipher/plain pairs from ANOM C8 A 79-81: the return of stores of 1 Oct 1780 (fols. 3/5), the garrison return of 4 Apr 1782 (fols. 212-213) and letter no. 624 of 4 Mar 1782 (fols. 55-56). New values were taken only where both neighbouring groups aligned with cost <= 1. Result K7, 509 values, frozen (SHA-256 23248c6cd6a5fc3661ba8821546158736ee94396a6b971cc6c21f455398699aa). `key.tsv` is K8 = K7 + the held-out pair, added after validation.

## Validation

Protocol written before any computation; held-out pair fixed in advance: Bouillé's "Mémoire sur la campagne prochaine" (Martinique, 14 Sept 1781, C8 A 80 fols. 113-115), whose cipher original was transcribed and frozen before the contemporary "Déchiffrement" was opened. 485 groups; frozen K7 gives 0.825 of words and 0.889 of characters against the Déchiffrement (passages left in clear in the original removed from both sides); 200 permuted control keys (seed 20261028) reach at most 0.149 and 0.089. Criterion fixed in advance (characters >= 0.85, words >= 0.75, above the controls): passed.

## Reading

Daniel Bourdeau's rule (95% of words read in their sense). Current count (26 Dec 2026, after review): text 775 words (744 sure, 9 probable, 20 restored, 2 unresolved), tables 448 words (412 sure, 3 probable, 23 restored, 10 unresolved). A word is split on spaces, apostrophes and hyphens, an unresolved number is one word, and a word with any part marked takes that mark. Earlier counts in the dated sections below (bases 1,264 to 1,266) counted a partly restored word such as "[facil]es" twice, once as restored and once as sure.

Files: `transcription.txt`, `decryption.txt`, `reading.md`, `translation.md`, `key.tsv` (K8), `key_additions_2412.tsv` (values of 24 Dec 2026, outside K8).

## Notes

- Content. A month after the capture of Grenada, Grasse and Bouillé propose a small mobile squadron (8 ships of the line, 4 frigates, 2 corvettes, 3 storeships, 2,500-2,600 men, artillery, six months' provisions) to leave France by the end of October, based at Martinique: it would guard the Windward Islands in the winter season and strike the British elsewhere (Leeward Islands, New England, Florida with St Augustine and Pensacola, the Newfoundland banks and fishery), serving the Spanish ally; Bouillé to command on land, especially if Grasse commands at sea.
- Probable words {x}, with justification (the key gives a near form, the sense requires the word): {opérer} (234, learned on "l'opi·nion", gives "opi·é·rer"); {donc}; {octobre} ("oc·m·bre"); {composition} ("co·m·ser·si·tion"); {contre} (294 = "contraire"; corrected 16 Dec 2026, it was written 396); {opérera} (234, as {opérer}; sure until 16 Dec 2026); {profitant} (762 "xtant", learned on "hôpi·taux tant"); {connoissance} ("con·267·is·sa·n·ce"; 267 is elsewhere "la Martinique"); {garantir} ("donn·ran·ti·r").
- Words restored [x], with justification: [po]uvant (336, "ne ‹336›u·vant être toutes défendues"); [détail]lés (574, "des états ‹574›·lés"); [Flo]ride (168, next to Saint-Augustin and Pensacola); [ban]c de Terre-Neuve (76); [abon]dance (324, "une ‹324›·da·n·ce inattendue"); [mouvemens] twice (534: "des forces et des ‹534› de l'ennemi", "les ‹534› inattendus"); [im]proviste (667); su[b]sister (481); [prochain]e (603, "la nouvelle de la ‹603›·e arrivée"); Bouil[l]é (785); [armes] (word left out by the encipherer: "rendre à nos l'éclat qu'elles ont perdu").
- Unresolved as of 28 Oct 2026 (several since restored or read; current list under "Remaining gaps"): 445, 209 ("que les forces soient ‹445›es de ‹209› à pouvoir…"), 401 ("faire partir d'‹401›"), 246.806 and 540.276 ("les ‹…› ‹…›es"), 501, 258 ("si les ‹501› sont ‹258›ables"), 51 ("plus ‹51›es à remuer"), 176 ("un ‹176› dans l'exécution"), 102.449.162 ("dès qu'elle aura …"), 375 ("par ses ‹375›s dans les îles angloises"), 363 ("nos ‹363›es").
- Prior work: IREL gives no summary; no decipherment on the images or neighbouring pieces; nothing in this repository; web search negative (28 Oct 2026). A plain copy might survive among Bouillé's papers or in Marine B4 (Archives nationales); not checked.

## Fol. 191, the same plan in the "cipher of 1777": moved

ANOM COL C8 A 76 fol. 191 (31 March 1779) is the same memorandum in another cipher. Its transcription, reading, key and notes are in targets/grasse1779 (moved on 26 Dec 2026; the text of this section as it stood is in the git history of this file). This entry uses it in two ways only: the reading of fol. 196 took restored words from it (they stay counted as holes), and the August tables revise those of March (64-gun ships: fol. 191 has 60; corvettes 195 men for 200; storeships 300 for 400; total 9,220 for 9,330).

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

## 26 Dec 2026: split, recount, write-up (Claude Sonnet 5.6, for Brice Dudout)

- fol. 191 moved to targets/grasse1779.
- Recount from reading.md. The claims review of the page showed that the counts of 16 to 24 Dec split a word at a bracket and counted it twice. With one word per word: **1,158 of 1,223 = 94.7%** (under the bar, as before). One group with no value in K8, 157 (image 0313, after "con·cer·te"), had been dropped from the reading; it is now shown as ‹157›.
- The six words resting on modern transcriptions only (24 Dec, above) would now give 1,164 of 1,223 = 95.2%, over the bar. They stay uncounted: their author and date are not known.
- translation.md: the sentence on when the squadron may attack now keeps "or even during that season".
- K7's held-out score was repeated on the contributor's files: 0.825 of words, 0.889 of characters, 200 shuffled keys at most 0.149 / 0.089. The held-out transcription, the reference and the protocol are not in this repository, so the order "frozen, then measured" rests on the contributor's record. SHA-256 of the contributor's K7 file matches the one quoted above.
- 57 occurrences of 43 numbers in transcription.txt (2,284 numbers, row labels and clear figures left out) have no value in K8 (`key.tsv`).
- The clear amounts of the tables were added again: image 0314 gives 142,944 exactly; 0316 gives 1,045,994 exactly; 0315 gives 695,194 against 697,194 carried over (2,000 short).
- In the squadron table (image 0317) the storeship row reads four storeships and 300 men at 100 each; the text of the memorandum says three storeships. Left as read.
- transcription.txt: the header line saying the tables were not transcribed was stale (they follow in the same file).
- Not done: `replay.py` (no word-by-word replay of K8 against reading.md), no new look at the images, no human check.

## 26 Dec 2026, after the maintainers' review (PR #4172): glosses, print, licence (Claude Opus 5.6, for Brice Dudout)

- **Date of the glosses.** Looked at on the images again: the pencil glosses on Bouillé's letters of 1779 (C8 A 78 fols. 3, 31, 123, 144) are modern. The note in the same pencil at the end of letter no. 173 (fol. 3, image 0006) says that this letter and the following ones were deciphered with the key at the beginning of the register Marine B4 195, and is signed; we read the signature as "E. Taillemite" and take it to be Étienne Taillemite (1924-2011), whose printed inventory of C8 A 56-121 came out in 1971. The writing of the glosses on images 0006, 0046, 0197, 0242 and 0245 looks like that of the note. So they are a modern archivist's reading made with the period key, not a decipherment of 1779. The sections above that speak of "glossed evidence" are to be read so.
- **Count.** *occasions* (501) and *avantageux* (396 = avant) were counted as sure on one such gloss each, on fol. 144, and are not in `key.tsv` (K8 gives 396 = retard and has no 501). They now get the same treatment as the six words resting on modern transcriptions: marked restored, not counted. **1,156 of 1,223 = 94.5%** (text 744 of 775, tables 412 of 448); 12 probable, 43 restored, 12 unresolved. With all eight words: 1,164 = 95.2%.
- **What this means for the key.** Most of K6 comes from the same pencil glosses, so K6 to K8 also rest on that modern reading. The values taken from them stay sure here because the key as a whole was scored on a text with a decipherment of the time (K7, C8 A 80 fols. 113-115). 501 and 396 = avant were outside that test.
- **Print.** Edmond Lerville, "Rivalité Marine-Armée de terre à la Martinique en 1779 vue à travers les documents chiffrés", Revue historique des Armées 28-3 (1972), pp. 33-52, https://www.persee.fr/doc/rharm_0035-3299_1972_num_28_3_8627 (pointed out by the maintainers). Read on Persée on 26 Dec 2026. It prints the clear text of cipher letters of Bouillé and Grasse of 1779, not this memorandum. Two of them send the version of 31 March 1779: Bouillé's of the same day (pp. 39-40) and Grasse's of 4 April (pp. 40-41). Bouillé's of 24 June (pp. 41-42) refers back to it.
- **Images.** The earlier "no reuse licence found" was wrong. ANOM allows free reuse of the public data in the documents it holds, with the credit "Archives nationales d'outre-mer (France)", date, reference, author and title, and with the content left unaltered (decision 2018-1, quoted in its letter to the contributor of 23 Nov 2026). The legal notice of the ANOM site puts its contents under the Etalab 2.0 open licence, with a reserve for multimedia. The images are left out by choice.
- **Squadron table.** Three frigates and four storeships, where the text has four and three. Both make 17 vessels.

## Remaining gaps

- ‹504› (heading of the quantity column, three tables), ‹818›, ‹410› twice, ‹410.358.50›, ‹733› - blocker: workable; numbers without a value in K8, to be sought in further clear/cipher pairs
- ‹176› (image 0312) and ‹157› (image 0313) - blocker: workable; met once each
- 43 restored and 12 probable words - blocker: workable; further pairs, and the maintainer's decision on the 22 words read in the other cipher (16 Dec, Part B)

## Escalation

- [x] siblings: the letters of Bouillé's code in ANOM C8 A 78-81 and C8 B 15 were used to build and extend the key (K6, K7, K8, and two pairs on 24 Dec); the isologue fol. 191 was found and read separately
- [x] clear-pages: no gloss or decipherment on images 0309-0317; only the date and a note on Grasse's absence are in clear at the foot of 0317
- [x] known-keys: the code is identified; K6 (targets/bouille1778) extended to K8
- [ ] print: web searches of 28 Oct and 26 Dec 2026 found no printed text or decipherment; the inventories of AN Marine B4, BnF and ANOM (14 Nov 2026) report no plain copy. Lerville 1972 (read 26 Dec 2026) prints covering letters of the March version, not the memorandum. Not read: Bouillé's Mémoires of his government of the Windward Islands (ed. P. Henrat, Société de l'histoire de France), which could print or summarise the plan, and the naval histories of the war
- [ ] key-rebuild: the unvalued numbers; AN Marine B4 195 (catalogued as holding Bouillé's keys of 1778-1782) has not been seen
- [ ] retry: after any of the above

TNA CO 166/1/31 (Bouillé to Sartine, 8 July 1779, "partly deciphered", catalogue no. 867) predates this memorandum and has not been seen.

## Transcription doubts

- none: transcription.txt carries no doubtful-sign mark. It was made once by AI agents from the images, without an independent second transcription of fol. 196 or a check by a person against the images

