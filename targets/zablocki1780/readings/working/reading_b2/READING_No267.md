# Reading of No 267 (Bernard Zabłocki, Berlin, 3 Jul 1792)

PRIVATE working paper. Nothing sent, posted or filed. Version 1.0, 3 Dec 2026.

Source: cipher despatch in AGAD, Zbiór Popielów 14, as transcribed in `<workdir>/zablocki1780/stamp_read_b2_part2/CIPHER_No267.txt` and decoded in `<workdir>/zablocki1780/stamp_decode_b2_part1/DECODE_No267.txt` with key v6.3 (`key_v6_3.tsv`). No clear copy of this despatch is known to this project; this is a first reading. The key was recovered by AI tools and no person has checked each group by hand; the same holds for this reading. No outside source was consulted for it.

**How to read the text.** Plain words rest on key values of status S or P. A word followed by ° contains one group read with a tentative (T) key value (°° = two). `<word?|code>` is a guess for a group that has no key value or is doubtful in the transcription: it is not a reading. `<word??|code>` is a guess from the sentence where the key's alphabetical order only roughly agrees. `<word?|Tcode>` replaces a T value that breaks the sense. `[code]` is a group left open; `[?code]` a doubtful group left open. «x» is a decoded value kept as it stands because it gives no word; ‡ marks an S/P value that breaks the sense (listed in the notes). Letters in square brackets, as in mora[le], are supplied by the editor. `{…}` is clear text in the original that was not transcribed. Spelling follows the key (étoit, tems, connoissance). Capitals and accents on names are editorial.

## 1. French text

`[s361R]` en confirmant la nouvelle, que j'ai mandée dernièrement à Mr Kiciński°, dans le moment que la poste étoit déjà sur son départ que le Roi a conféré le gouverne°ment des Pais d'Anspach et de Bareith au Prince de <Wurtemberg?|1752>; il me faut° observer maintenant que ce n'est pas le Prince Louis° — comme je l'ai dit alors — mais le père de celui-ci, que le Roi a <nommé?|?328> pour ce poste avec la pension annuelle de huit° mille écus et c'est depuis ce tems-là, qu'il a pris de nouveau l'<uniforme?|1555> des <Lieutenants?|268> Généraux° des armée<-s?|?1230> de <Prusse?|?878>, car c'est avec ce rang°, qu'il avoit quitté l'an [3447] le service militaire° Prussien; comme il «dernier»‡ partir un de ces jours, on suppose que d'abord avec l'«eut»° de ce poste, il prendra aussi au nom du Roi l'hommage des Pais, dont le gouverne°ment lui est confié, en attendant son ép‡ouse doit passer ici l'<hiver?|23> chez° <Madame?|?324> la Princesse Ferdinand et comme depuis avant-hier la `[s362L]` Landgrave douairière de Hesse° est arrivée ici pour faire vi°site à la maison Ferdinand, les trois Princesses sœurs se trouvent réunies‡ pour quelque tems. ¶ le tems du départ du Roi reste toujours fixé au 10° de ce mois‡, l'arrivée des premiers régimens Prussiens à Coblence <selon?|1272> la route de leur marche doit avoir lieu aujourd'hui.

## 2. English translation

Same gaps and the same tags as the French; the word inside a tag is the English for the guess. T marks (°) are not repeated in the English.

In confirming the news which I lately sent to Mr Kiciński, at the moment when the post was already on the point of leaving, that the King has conferred the government of the lands of Anspach and Bayreuth on the Prince of <Württemberg?|1752>, I must now observe that it is not Prince Louis, as I then said, but the father of the latter, whom the King has <named?|?328> to this post with the yearly pension of eight thousand écus; and it is since that time that he has again taken the <uniform?|1555> of the <Lieutenant?|268> Generals of the armie<-s?|?1230> of <Prussia?|?878>, for it is with that rank that he had left the Prussian military service in the year [3447]. As he «dernier» [sense: is to] leave one of these days, it is supposed that at once, with the «eut» [sense: taking up] of this post, he will also receive in the King's name the homage of the lands whose government is entrusted to him. Meanwhile his wife is to spend the <winter?|23> here with <Madame?|?324> the Princess Ferdinand, and as since the day before yesterday the dowager Landgravine of Hesse has arrived here to visit the house of Ferdinand, the three Princesses, sisters, are together for some time. ¶ The time of the King's departure remains fixed for the 10th of this month; the arrival of the first Prussian regiments at Coblentz, <according to?|1272> the route of their march, is to take place today.

## 3. Counts

Counted by `build.py` from the transcription, the key and the tagged text; the first two lines were checked against `COVERAGE.tsv` of the decode and agree.

- Groups in cipher: 302. Punctuation and paragraph marks: 18. Word groups: 302 - 18 = **284**.
- Check: S 206 + P 54 + T 14 + no key value 6 + doubtful in the transcription 4 = 284 (= 284).
- Read from S/P key values: 206 + 54 = **260** of 284 = 91.5%. Of these, 4 place(s) in the French text carry ‡ (value breaks the sense; a place can cover more than one group).
- T (tentative) values used: **14** of 284 = 4.9%. Kept as decoded (°): 14. Replaced by a guess (`|T…` tags): 0. 14 + 0 = 14.
- Gaps (no key value or doubtful): 6 + 4 = **10** of 284 = 3.5%.
  - Bounded guesses, key order and sentence agree (B): 5.
  - Sentence guesses, key order only approximate (W, shown with ??): 0.
  - Doubtful groups where the key value of the digits as read fits (D): 3.
  - Doubtful groups read with one digit changed (D2): 1.
  - Guesses in all: 5 + 0 + 3 + 1 = **9**.
  - Left open: 1 in the sentence + 0 opening/closing groups = **1**.
  - Check: 9 + 1 = 10 (= 10).
- None of the 9 guesses is counted as read. Read on S/P alone: 260/284 = 91.5%. With T: 274/284 = 96.5%. If every guess were right: 283/284 = 99.6%.
- This is not the project's "read" bar: that needs a measured share of tokens read as sense, which was not measured here.

### Guesses and their bounds (B, W, D2)

Neighbours are taken from `key_v6_3.tsv` in code order (H to Y run from 1 to about 1776; A to G from 1806 to about 3334; numbers above 3400). T neighbours can themselves be wrong, so the nearest S/P neighbours are given too.

| group | guess | class | times | nearest valued code below | nearest valued code above | nearest S/P below | nearest S/P above | remark |
|---|---|---|---|---|---|---|---|---|
| 1752 | Wurtemberg | B | 1 | 1745 vrai (T) | 1755 -wski (P) | 1737 W- (P) | 1755 -wski (P) |  |
| ?328 | nommé | D2 | 1 | 327 Majesté (S) | 330 non (T) | 327 Majesté (S) | 360 mainten- (S) | first digit 3 or 5: 528 = nomme (S) |
| 1555 | uniforme | B | 1 | 1554 uni- (T) | 1556 unique- (T) | 1552 -u- (P) | 1557 un (S) |  |
| 268 | Lieutenants | B | 1 | 267a Liè- (P) | 270b lig- (T) | 267a Liè- (P) | 276 loin (P) |  |
| 23 | hiver | B | 1 | 22 hier (S) | 24 Hollande (P) | 22 hier (S) | 24 Hollande (P) |  |
| 1272 | selon | B | 1 | 1268 Seigneur (T) | 1273 semaine (P) | 1267 séjour (P) | 1273 semaine (P) | also No 260 in batch 1 |

### Doubtful groups taken at the key value of the digits as read (D)

| group (digits as read) | key value used | key status | times | remark |
|---|---|---|---|---|
| ?1230 | -s | S (-s) | 1 |  |
| ?878 | Prusse | S (Prusse) | 1 |  |
| ?324 | Madame | T (Madame) | 1 | key value is T |

### Groups left open

| group | class | times | remark |
|---|---|---|---|
| 3447 | open | 1 | a number above quarante (3434a): the year |

## 4. Notes

**What the text says (people, places, events).**
- A correction. Zabłocki had written to Mr Kiciński that the King of Prussia had given the government of the lands of Anspach and Bareith to the Prince of Wurtemberg (bounded guess). It is not Prince Louis but his father, named to the post with a yearly pension of eight thousand écus (number is a T value). Since then the father has again put on the uniform of a Prussian Lieutenant General, the rank with which he left the Prussian service in the year [number not read].
- He is to leave shortly and is expected to receive the homage of those lands in the King's name. His wife will spend the winter with Princess Ferdinand; the dowager Landgravine of Hesse arrived the day before yesterday, so the three Princesses, sisters, are together.
- New paragraph: the King's departure stays fixed for the 10th (T value). The first Prussian regiments are due at Coblence today.
- The rest of the despatch is in clear and was not transcribed (first words in the transcription header: "Je n'ai rien à mander aujourd'hui, qui puisse avoir rapport à Nos Affaires").

**Places where the decode looks wrong (candidates for key review).**
- 2802 "dernier" (S), s361R12: "comme il 2802 partir" wants *doit* (2852); one digit apart.
- 3013 "-em-" (P), s361R15: "son -em- ou -se" = *épouse* (3015 ép-).
- 3154 "eut" (T), s361R13: "avec l'3154 de ce poste" wants a noun (taking up, entry).
- 432 "ministre" (S), s362L05: "de ce ministre" wants *mois* (452).
- 1201c "réussi-" (P) + -ni -s, s362L03: *réunies*.
- 251d "langage" with d under it + -d- gra- -ve: *Landgrave*; the catchword repeats 251d.
- 2383 "cher-" (T), s361R15: *chez* (also Nos 268, 270).
- 328: doubtful first digit, read as 528 nomme.
- 3447 (no value): a number above 3434a, the year in which the father left the Prussian service.
