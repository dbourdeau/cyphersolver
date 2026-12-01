# Bouillé to the minister, Martinique, 29 Mar 1780, no. 398 (ANOM COL C8 A 79 ff.57-59v)

Status: read (from the modern archivist's translation, images 0085 and 0088; K8 checked on it).

Brice Dudout with AI agents (Claude Opus 5.5), 23 Nov 2026. Images:
Archives nationales d'outre-mer (France), COL C8 A 79, IREL FRANOM23_C8A_079_0079-0087 (free reuse, ANOM decision
2018-1, with credit); not in this folder. Same code as targets/bouille1778, martinique1778, grassebouille1779
(Bouillé's "chiffre du 25 avril 1778"); one key, one entry: Daniel may fold this into grassebouille1779.

Decision (Daniel Bourdeau, 1 Dec 2026): not folded into grassebouille1779. This letter gets its own page
(docs/bouille1780.html) because it is a separate letter with its own measurement and profile; the page is
cross-linked from and to the pages of the other targets of Bouillé's code of 25 April 1778 (grassebouille1779,
bouille1778, martinique1778). Written up 1 Dec 2026.

## Prior work
Two cipher passages (f.58v, 166 groups; f.59, 197 groups; corrected 1 Dec 2026: 157 and 206, counted by line in cipher.txt, total 363 unchanged). Image 0085 is a **modern archivist's translation**
("Traduction des passages chiffrés", sheet headed Ministère d'État - Affaires culturelles), as for no. 415 (f.70,
image 0106) used in grassebouille1779. Not in the catalogue or targets (checked 23 Nov 2026). Print not searched.

## Test (protocol hashed before any computation: PREREG_fr.md, SHA-256 bfff864f...)
- Key: K8 of targets/grassebouille1779 (`key.tsv`, SHA-256 6dbabfcd...), unchanged; nulls 163, 586, 257 empty.
- Portion: both passages, 363 groups, vs the modern translation; both hashed before the run.
- Files: the reference text is `validation/reference.txt` (our transcription of the translation sheet, image 0085;
  "Archives nationales d'outre-mer (France), COL C8 A 79, Traduction des passages chiffrés", free reuse under ANOM
  decision 2018-1, which covers the documents of the series, this sheet included). `validation/SHA256.txt` is the
  hash list frozen before the run, with our working names: `chiffre.txt` = `cipher.txt`, `mesure.py` = `measure.py`,
  `../cle/key_K8_grassebouille1779.tsv` = `targets/grassebouille1779/key.tsv`; all four hashes match the files in the
  repository. Rerun: `python3 measure.py ../grassebouille1779/key.tsv cipher.txt validation/reference.txt`.
- **Result: 0.9483 characters; best of 200 shuffled keys 0.2550 (mean 0.157) → pass.** Words 206/232 (88.8%).
- K8 values the run suggests (not applied): 137 (in "rentrer"), 111 (objecté), 835 (eau), 92 (besoins), 702
  (craignent), 425 (sorte), 591 (différence), 571 (désire), 728 (glorieuses), 296 (aucune).

## Content
After news that 2,000-2,500 British troops had reached St Lucia and Vaughan and Prescott were come to besiege St
Vincent and Grenada, Bouillé asked Guichen for three ships to carry the 2,000 embarked men and take St Kitts at once;
Guichen refused, his squadron short of water. The British at St Lucia now fear a siege; Bouillé will supply the
southern islands then cruise with the squadron and 3,000 men; "nous avons manqué un coup superbe qui pouvoit
terminer la guerre". Guichen's instructions forbid risking the fleet or keeping any island.
Correction (1 Dec 2026, claims review): the archivist's text asks Guichen "de me donner trois vaisseaux et de
prendre les deux mille hommes embarqués sur les transports" (three ships, and to take the 2,000 embarked men), not
ships to carry them; and the instructions forbid him "de ne pas se compromettre" (to compromise himself), not
expressly to risk the fleet.

## Postscript of 11 April (f.59v-60; translated on the second modern sheet, image 0088; read with K8 after the test, before that sheet was seen)
`P.S. du 11 avril` 250 278 503 391 361 178 88 103 402 636 / 101 651 361 331 339 776 44 44 641 304 191 251 727 841 516
→ "L'escadre par{t} après-de[main] jeudi au nombre de vingt-deux vaisseaux ; j'ai embarqué tro[is …]".
{part}: 503 = par (K8) + 391 (t?); [main]: 361 178 decode "de bien", read "demain" by sense (11 Apr 1780 was a
Tuesday, so "après-demain jeudi" = 13 Apr, the day Guichen's fleet sailed from Fort-Royal before the battle of
Martinique, 17 Apr 1780). The postscript continues on f.60. Image 0088 (fetched 23 Nov 2026, after the PR was opened) is a second modern translation sheet, "Traduction du P.S. chiffré f° 59 v° et 60": it gives the whole postscript in clear (3,000 men for landing and 1,500 as extra crew; Rodney at St Lucia with 22 ships; Bouillé on the Couronne; Barbados and Tobago; the Saint-Domingue convoy under the Fier and the Boudeuse). Our K8 reading of the opening agrees with it, including the restored "après-demain". The postscript is therefore not new.

Write-up note (1 Dec 2026): 391 is "après" in K8 (it is also the "d'après" at the head of f.58v), so the decode of the
postscript is "l'escadre par après de bien jeudi"; the t of "part" is not enciphered and is restored by sense, not
supplied by 391. `reading_ps.md` gives the reading on that basis; `decryption.txt` is the K8 decode of all lines.

## Transcription doubts
- 105* (f.59, line b11) - read: 105; checked: decode, transcription (the archivist's text); marked * by the
  transcriber. In "de quelques heures" (361 160 811 105 705 817) K8 gives 105 = "roient" where the sense needs "u":
  a misread figure or an encipherer's slip; the image was not re-examined at write-up (not in the folder). Open.
- 391 (f.59v, p01) - read: 391 = après; checked: decode, transcription (the archivist's sheet 0088 reads
  "après-demain"); the image was not re-examined at write-up.
- 361 178 (f.59v, p01) - read: as written, decoding "de bien"; read "demain" by sense; checked: decode, sheet 0088.
  An encipherer's slip or a misread figure; the image was not re-examined at write-up. Open.

## Remaining gaps
- postscript continuation on f.60 (IREL image after 0087) and the second modern sheet (image 0088) - not transcribed
  in this folder; the content is known from sheet 0088 (Brice Dudout's notes above). The images are not in the folder,
  and recherche-anom.culture.gouv.fr was refused by the write-up session's network (1 Dec 2026).
- 10 groups with no value in K8 on f.58v-59 (137, 111, 835, 92, 702, 425, 591, 571, 728, 296) and 306 - their words
  are given by the archivist's text; values suggested by the run, not applied to the frozen key.

## Escalation
- [x] siblings: the letter's own leaves ff.57-59v and the translation sheets 0085 and 0088 opened (Brice Dudout,
  23 Nov 2026); sibling letters of the code read in grassebouille1779, bouille1778, martinique1778
- [x] clear-pages: sheets 0085 and 0088 are modern decipherments of the cipher passages and postscript
- [x] known-keys: K8 (grassebouille1779) applied unchanged; K6 and the 507-group key cover the same code
- [n/a] print: not searched; the letter is read from the archivist's sheets and K8, nothing in print is needed
- [n/a] key-rebuild: the frozen K8 is not to be changed for this measurement; suggested values listed above
- [n/a] retry: no unread words remain in the passages; the archivist's text covers all of them
