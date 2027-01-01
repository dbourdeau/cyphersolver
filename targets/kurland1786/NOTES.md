# Courland Masonic correspondence for Duke Karl, 1786 and 1790-1791: two French letters in the key "No 2 Clée pour Déchiffrer" (Riksarkivet K 376)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Stockholm, Riksarkivet, *Kungliga arkiv, Hertig Karl d.y.*, SE/RA/710003/03/010/K 376 (image series A0073771, Public
Domain Mark), images 00018-00036, wrapped by G. A. Reuterholm as "N:o 68. Den Hemliga Correspondencen med de Curländska
F. Bröderne, angående Hertig Carls Election til Hertig därsammastädes" (his transcription):

| what | images | notes |
|---|---|---|
| key "No 2 Clée pour Déchiffrer" | 00032-00033 | 879 three-digit entries 121-999, French |
| letter 1, 25 Dec 1786, de Dörper to General Baron P. L. von der Pahlen (extract) | 00030R-00031R | 460 active groups (451 in his file plus the 9-group heading added here), part glossed; Duke Karl's decipherment on 00027-00028 |
| letter 2, 1790-91 (his dating), to Duke Karl as "mon Grand Maître" | 00029R, 00030L upside down | 165 active groups, glosses begun by Duke Karl, never finished |

**Contributed by Viktor Kvant (GitHub Precatio, with AI agents), issue #1558, 9 Dec 2026**, Zenodo 10.5281/zenodo.25002864
(downloaded 9 Dec 2026, SHA256SUMS checked; PDF report not copied). Files in `contributor_kvant/`.

## Checked here (round 28, 9 Dec 2026)

- Key replay: `nyckel_kurland_1786.tsv` (his adjudicated column) applied to `kurland_1786_1791_lines.tsv` reproduces his
  raw decode on every line, 616 active groups, none without a value. The only differences are three punctuation codes
  (point, virgule, *Novalinia* = new paragraph) that his raw column writes as signs. Struck groups (marked `~`) are left
  out, as he does; letter 2 opens with two struck lines (21 groups, P_01-P_02).
- His slip finding in letter 1 (122 *Dixhuit* where the sense wants 121 *Stockholm*, and Duke Karl first writing "18" on
  00027) is his record; the images were not opened here.
- His counts: letter 1, 252/252 words (with Duke Karl's decipherment); letter 2, 96 sure, 4 probable, 3 holes of 103
  words (93.2% sure), so letter 2 stands under the read bar as he counts it.

## Round 30 (10 Dec 2026): his reading files (PR #1610) and the images

Files: `contributor_kvant/r29_2026-12-09/` (reading_letter1_1786.tsv, reading_letter2_1790_91.tsv, README_r29.md, SHA256SUMS).

- **Replay.** Both reading files give, group by group, the active groups of his line file in order (451 for letter 1, 165
  for letter 2; struck groups left out as before).
- **Images opened here** (A0073771, 00027-00031). Duke Karl's decipherment on 00027-00028 covers the whole of letter 1, from
  "point de nouvaleurs Baron ami" to "Votre reponse bientot", including the passage the writer struck on R_09-R_10 and
  "quelques mois" on L_10. It gives the words where the writer's groups spell something else: *veniez* (deliym),
  *gracieux* (grcieu), *légat*, *prétexte*, *moindre*, *gâteroit*, *couverts*, *clair*, *créditives*, *serviteur* (892
  Service), and *Stockholm* written over a struck "18" where the cipher has 122 *Dixhuit*. By the 19 Nov rule these words
  are read from the plain text beside them (122 for 121 is a whole-word group, so the one-digit rule would not apply).
- **Correction to the transcription.** The heading of letter 1 on 00030R, `771 825 558 795 659 650 472. 346 581.` (point de
  no va le ur s Baron Ami; Duke Karl: "point de nouvaleurs Baron ami"), is not in his file. Added as line H_01 of
  `transcription.txt` (our copy; his file is unchanged): 9 groups, 5 words.
- **Letter 2 on the image.** P_03-P_08 on 00029R agree with his transcription except one group: on P_07, after 268, the image
  has **379**, not 879 *avec* (enlarged, an open 3 like those of 328 and 366). 379 is drawn in the key (00032) as a dash with
  no value. The sense wants *avec*; 879 is one digit away, but a whole-word group does not qualify for the one-digit rule,
  so *avec* is a hole; corrected in `transcription.txt`. P_08 ends with 622 *Royal* and 00030L (upside down) begins 730
  *ba*, so the first syllable of *Ambassadeur* is not written. The upside-down lines of 00030L were not checked group by group. Duke Karl glossed some groups (*faisant*
  under 759, *au*, *de*, *que* on P_08) and stopped.
- **Count (19 Nov rule).** Letter 1: 234 cipher words, all read (from the key, and from Duke Karl's decipherment where the
  writer slipped). Letter 2: 93 cipher words, 5 holes ([avec] on P_07, [au] [de] [que] on P_08, whose sense is not clear, and
  [Am]bassadeur): 88 read, **0.946**, under the bar: letter 2 is read in part. In all 322 of 327. His count of 89 of 93
  (95.7%) rests on the transcription's 879. His file normalises some of the writer's forms (toujour to toujours, au to aux, les
  Diplome, les Circonstance, Sentiment, favoriables, saisisssez); `reading_letter2.txt` keeps them as the key gives them,
  since they are the writer's French, not gaps in the decipherment. Counted instead as holes, letter 2 would stand at 81 of
  93 (0.871); we do not count them so.
- *J'avois faisant quitté* (P_03-P_04) is what the key gives (639 *J'avois*, 759 *faisant*, also glossed *faisant* by Duke
  Karl); the French is a foreigner's and the words are counted as read.

Outcome: **read with known key**, partial (letter 1, 234 of 234 words, read; letter 2, 88 of 93, 0.946, read in part; every
open piece is blocked from outside, see Remaining gaps). Written up as
`docs/kurland1786.html`.

## Verification by Brice Dudout (issue #2523, 16 Dec 2026)

Letter 2, image 00029, lines P_03-P_08 (68 groups), transcribed from the image with the key read first (partly
blind: the duke's interlinear text is on the image and was used only to settle differences): 61/68 groups agree raw,
and 5 of the 7 differences go to the repository's reading on the duke's words. Open: P_06 #14, 481 (Fircks) or 487
(F): the last digit is 7 or 1, there is no gloss, and the sense ("au Préfet Fircks") favours 481. P_05 #5 is 328
(Suède) with an overwritten last digit, and the duke wrote "li" under it (528): "contre Suède" makes sense, "li"
does not. He confirms 379 on P_07 (an open 3). Kvant's `contributor_kvant/kurland_1786_1791_lines.tsv` still has
879 there; it is his submitted file (hashed in `SHA256SUMS.txt`) and is left as filed. No key value changed.

## Remaining gaps

- letter 2, P_08: "toujour [au] [de] [que] Royal": three key words whose sense here is not clear - blocker: illegible; the groups are clear on the image and given by the key (Duke Karl glossed them too); the writer's French is obscure; no second copy and no decipherment of the time for letter 2
- letter 2, U_01: "[Am]bassadeur", the first syllable not written at the page turn - blocker: no-key-material; P_08 ends with 622, 00030L begins 730 ba
- letter 2, P_07: "de concert [avec] Bruggen", where the image has 379, a dash in the key - blocker: no-key-material; 879 avec is one digit away, but a whole-word group does not qualify for the one-digit rule

## Escalation

- [x] siblings: Duke Karl's decipherment of letter 1 (00027-00028), opened here; the clear passage on 00029L.
- [x] clear-pages: 00027-00028 and 00029L, as above.
- [x] known-keys: the key No 2 is in the file and replays.
- [n/a] print: the letters' content is not needed for the reading; an edition of the Courland election papers was not looked for.
- [n/a] key-rebuild: the key is the period key; every active group has a value except 379 on letter 2 P_07, which the key draws as a dash (no value to rebuild: the sense wants 879 avec).
- [x] retry: the P_08 holes and P_07 looked at on the image (groups clear; 379 found where 879 was transcribed) and the
  neighbouring key entries; no one-digit change gives better sense on P_08.

## Transcription doubts

- 379 (letter 2, 00029R line P_07, after 268) - read: 379; checked: image (enlarged, open 3), decode (379 a dash in the key, 00032), transcription (his 879); the sense wants 879 avec; kept as 379 and the word counted as a hole

- key entries (30 of 879 differ between his two readers) - read: his adjudicated column; checked: image (00032, entry 379), decode (every entry the letters use gives sense or is confirmed by Duke Karl's text), transcription (two readers)
- active cipher groups (10 of 627 differ) - read: adjudicated; checked: image (letter 2 P_03-P_08 and the turn to 00030L, letter 1 heading), decode (letter 1 against Duke Karl's text, letter 2 by sense), transcription (two readers)
- 122 (letter 1, 00031L line 8) - read: 122; checked: image (Duke Karl's struck "18" on 00027), decode, transcription; a writer's slip for 121 Stockholm, read from Duke Karl's decipherment
- 771 825 558 795 659 650 472 346 581 (letter 1 heading, 00030R) - read: as given; checked: image, decode (Duke Karl "point de nouvaleurs Baron ami"); 825, not 323, on the enlarged image

## Credits

Viktor Kvant (Precatio), with AI agents: found the file; transcription of the key and both letters; decode of letter 2 in
full; the slip in letter 1; reading files of both letters (PR #1610); translations. Duke Karl's decipherment of letter 1
on 00027-00028 is the plain text of the time.

## Sources

- Riksarkivet A0073771, images 00018-00036: `https://lbiiif.riksarkivet.se/arkis!A0073771_00029/full/max/0/default.jpg`
- Viktor Kvant, *Secret Courland Masonic Ciphers to Duke Karl and General Baron von der Pahlen (1786-1791)*, Zenodo,
  9 Dec 2026, doi:10.5281/zenodo.25002864.
- Issue #1558: https://github.com/dbourdeau/cyphersolver/issues/1558
