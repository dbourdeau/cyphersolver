# escobedo1869div3b: thirteen more letters of the 3rd Division to General Mariano Escobedo, December 1868 to June 1869 (catalogue 13034)

Status: read in part, open avenues (474 of 508 cipher words sure for both readers, 93.3%, with the letter of 8 June counted once)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

The class and state are our proposal, for the maintainers to set.

The key is not new. It is the 25-letter key of `targets/escobedo1869div3` (Feng-Yi (Hamilton) Wang, PR #4714), recovered
earlier and left unpublished by Daniel Bourdeau, and `key.tsv` here is an exact copy of that file. This folder adds the
transcription, the decryption, a reading and a translation of nineteen pages of the same three volumes that PR #4714 lists
as not transcribed, or does not name.

## Why a separate folder
The letters share the key and belong with `targets/escobedo1869div3`. That profile is classed "read", and the text check
(`docs/_texts.py`) refuses any new entry there that has no reviewer's grade or stands under 95%. Its texts, class and
share were not ours to change, so nothing in it is touched. The maintainers may prefer to merge the two folders.

## Pages and strict count
One word per row of `words.tsv`. A word is sure only when both readers have it sure and identical. Where their classes
differ, the more cautious one counts. A word on which they differ is a hole. Letters, words and holes:

| letter | pages | numbers | cipher words | sure | share | probable | supplied | unresolved | readers differ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | vol. 2 p. 131 | 52 | 9 | 9 | 100% | 0 | 0 | 0 | 0 |
| 2 | vol. 3 p. 50 | 106 | 17 | 16 | 94.1% | 0 | 1 | 0 | 0 |
| 3 | vol. 3 p. 53 | 90 | 15 | 15 | 100% | 0 | 0 | 0 | 0 |
| 4 | vol. 3 pp. 81-82 | 269 | 63 | 60 | 95.2% | 0 | 3 | 0 | 0 |
| 5 | vol. 3 pp. 168-169 | 242 | 55 | 52 | 94.5% | 2 | 1 | 0 | 0 |
| 6 | vol. 3 p. 171 | 292 | 72 | 70 | 97.2% | 1 | 1 | 0 | 0 |
| 7 | vol. 3 p. 289 | 244 | 49 | 48 | 98.0% | 0 | 1 | 0 | 0 |
| 8 | vol. 3 p. 303 | 44 | 7 | 7 | 100% | 0 | 0 | 0 | 0 |
| 9 | vol. 3 pp. 325-326 (8 June) | 468 | 102 | 88 | 86.3% | 1 | 10 | 0 | 3 |
| 10 | vol. 4 p. 48 | 127 | 27 | 26 | 96.3% | 1 | 0 | 0 | 0 |
| 11 | vol. 4 pp. 53-54 | 150 | 34 | 32 | 94.1% | 1 | 1 | 0 | 0 |
| 12 | vol. 4 p. 164 | 137 | 36 | 34 | 94.4% | 0 | 1 | 1 | 0 |
| 13 | vol. 4 p. 167 | 107 | 22 | 17 | 77.3% | 1 | 3 | 1 | 0 |
| **total** | | **2,328** | **508** | **474** | **93.3%** | 7 | 22 | 2 | 3 |
| 9b (control) | vol. 4 pp. 45-46 (8 June, second copy) | 469 | 101 | 91 | 90.1% | 2 | 7 | 0 | 1 |

With both copies of 8 June counted: 565 of 609 (92.8%). Read bar, on the count alone: letters 1, 3, 4, 6, 7, 8 and 10 are
at 95% or more. Letters 2, 11 and 12 have fewer than 40 words and one or two holes, so the floor for short texts
applies. These ten letters are read. Letters 5, 9 and 13 are under the bar and are read in part.

Vol. 3 p. 169 and vol. 4 p. 46 are not in catalogue entry 13034. They carry the end of letters 5 and 9b. The entry does
list vol. 3 p. 290: our two copyists found no cipher on it. Vol. 3 pp. 327-328 are second photographs of pp. 326 and 325.

## What each letter says
Names are as written on the page. We have not identified people or places.

1. Teodoro Corella leaves the next day for La Concepción. He sends to Tancasneque so that the sick go to Tampico, and he is heading for El Cojo.
2. López writes of tightening the line of the forces and laying waste the country. The enemy has caused the ranches to be left deserted, and there will soon be neither maize nor fodder. He calls the ranches dens of bandits, says that Croix no longer exists, and that the five corpses left hanging have frightened the bandits. Our copy does not have the start of the first sentence, so it does not show whether the laying waste is an order, a plan or a report.
3. Juan López has decided to stay near Victoria and to watch what the enemy may try. He expects no answer by this route.
4. Juan N. Cortina marches by night to help San Carlos, where the enemy must be fighting the force there. The town has risen for the rebels. He will bring back the infantry company and leaves Colonel Quintanilla on the line under Colonel Cabañas.
5. The writer asks for part of Mariano Garcia's force. He will march on Jimenez, and to La Marina if necessary, once the force sent is at Jimenez. He sends fifty men after the party of Valdez.
6. Cortina's paymaster was to fetch the funds with Mariano Garcia's cavalry. The horses are worn out and fodder is scarce in the city, so the force sent to Colonel Cabañas will take that post instead, and the paymaster will collect the funds there.
7. Juan López reports that Gregorio Cortina and Ramon Barberena are going to Mexico for the state government. They will ask that the state's forces be independent of Escobedo and that the state receive thirty thousand pesos a month. He expects nothing of it but an outing for the commissioners.
8. P. Martínez passes on news from Colonel Lopez: Aureliano has appeared by Mesillas and should by then have joined Cuesta.
9. Juan López warns Escobedo about Cortina. Someone near Cortina writes that he claims to be satisfied but believes that the government, or Escobedo, wants to be rid of him, and explains why he did not attack Canales at Camargo. López is told that Cortina holds Escobedo's letters. He also reports quarrels between Corella and Calleja.
10. Juan López has only 180 fit men because of the season's illness. He knows nothing of General Rocha or of Corella.
11. Displeasure with Garza grows by the day and may end in disorder. The garrison is down to a third through illness. About Cortina, some say that it is Escobedo who distrusts him, others General Rocha.
12. Cortina moves that night in the direction he was given. The enemy is again near La Vuelta and demands maize, beans and sugar from San José.
13. The enemy is growing and is everywhere, and the writer's side seems rather on the defensive. He leaves the next day for the sierra where Cuesta is, with 50 (?) horse of the Carabineros.

Letter 3 may be the end of the letter on vol. 3 p. 52, and letter 10 the end of the one on vol. 4 p. 47, both in
`targets/escobedo1869div3`. That is deduced from the page order only. The year of letter 7 is not on the page.

## How it was done
1. Two copyists (A and B) copied the numbers from the images without seeing each other's work. They agree on 2,703 of 2,715 (99.6%), second photographs left out. The two pages found later were copied by two others (C and E): 80 of 82.
2. The criterion, the scripts and the controls were hashed before the measurement, which was run once.
3. A first reader read the text with the key and looked again at doubtful places on the images. A second reader worked only from the agreed numbers and the key, with no image and no sight of the first reading, and froze his list before any comparison.
4. The two lists were compared word by word (`words.tsv`), without images and without settling any difference.

Copyists and readers are AI agents (Claude). They are not fully independent: the copyists are of the same model, and they
saw the second photographs of the 8 June sheet along with the first. No person has checked the copy or the reading.

## Measurement
Share of decoded letters covered by Spanish words of the repository's lexicon, on the agreed numbers with every
disagreement counted against the key. Threshold fixed beforehand: at least 0.85, and at least 0.30 above the best of 200
random permutations of the key's letters.

- All pages together: **0.918 against 0.497** for the best control.
- 16 of the 17 measured pages pass. **Vol. 3 p. 82 misses the threshold** (0.286 above the best control, 0.30 needed), and **vol. 4 p. 54 passes only just** (0.300).
- Vol. 3 p. 169 and vol. 4 p. 46 were found after the single measurement and were not measured.
- The 17 pages include both copies of 8 June. The table is in `verification/README.md`; `verification/remeasure.py` repeats it.

## The letter of 8 June: the two copies compared
They differ in ten numbers. Where one is hidden, or gives no word, the other usually shows what is missing. The words stay
holes in the copy concerned.

| place | vol. 3 pp. 325-326 | vol. 4 pp. 45-46 |
|---|---|---|
| *mas* | last number hidden | 98 |
| after *deshacerse del* | **62** 28 45, *y en* | **66** 28 45, *gen* |
| *lo* | 52 | hidden |
| *acompaño* | hidden | 11 |
| *el* (*bravo*) | 89, no value | 39 |
| *canales* | 45 | 44, *cacales* |
| *fuerza* | 11 left out | 11 |
| *cartas* | copies differ (24, 21) | 21 |
| *usted* (second) | 28 | hidden |
| *inconcecuencias* | 42, no value | 44 |

Only the second row changes the sense. It is **not settled**: it would take another look at the images. Both copies share
21 in *mi*, 42 in *confianza*, 24 in *tal*, 47 in *Cortina* and 66 before *Calleja*, so these slips come from the text that was copied.

## Transcription doubts
- **Vol. 3 p. 81 l. 8, vol. 4 p. 164 l. 16, vol. 4 p. 167 l. 10** - read: `deb[e]`, `sobr[e]`, `no[s]otros`; checked: decode; the number lies wholly under a plain coloured square in the archive's file. All three are holes.
- **Vol. 3 p. 81 l. 14, vol. 3 p. 168 l. 18** - read: `consig[o]`, `[p]laza`, `[m]i`; checked: image (first reader), decode; one figure of two shows beside a coloured square.
- **Vol. 3 p. 169 l. 1** - read: `[d]e`, `{baratillos}`; checked: image (first reader), decode; first number 8 and an almost effaced figure. The last number of *baratillos* is 98 for copy C and 9 with an open 8 or 5 for copy E: `transcription.txt` has 98.
- **Vol. 3 p. 171 l. 12** - read: `{y}`; checked: image (first reader), decode; the line is cut by a fold, 62 or 52.
- **Vol. 3 p. 325 l. 10, vol. 4 p. 45 l. 12** - read: `[y?] [en?]` against `{gen}`; checked: decode; not settled.
- **Vol. 3 p. 325 l. 29, vol. 4 p. 45 l. 32** - read: `[y?]`; checked: decode; 66 (*g*) in both copies. One reader takes it for a slip for 62 (*y*), the other for an initial.
- **Vol. 4 p. 48 l. 3** - read: `{enfermedad}`; checked: image (first reader), decode; last number 88 or 80, its top hidden.
- **Vol. 4 p. 53 l. 19** - read: `contr[a]`; checked: image (first reader), decode; 21 written over, 11 possible.
- **Vol. 4 p. 54 l. 8** - read: `{plaza}`; checked: image (first reader), decode; one copyist has a struck 11 after the first number, the other has nothing.
- **Vol. 4 p. 164 l. 19** - read: `{r.}`; checked: decode; 88 followed by a point, perhaps an abbreviation.
- **Vol. 4 p. 167 l. 23** - read: `{50}`; checked: decode; 50 has no value in the key and may be the plain figure 50.
- **Left out by the writer** - read: `dej[a]do`, `esp[r]esados`, `mens[u]ales`, `fuerz[a]`, `ah[o]ra`, `l[a]`; checked: decode; one number is missing in each.

## Remaining gaps
- The 34 holes above (letters 1 to 13). Blocker: hidden numbers cannot be read on the archive's files; the others need a person to look at the images.
- The clear text around the cipher is copied in part only and has not been copied a second time.

## Escalation
- [x] siblings: the letters of the same correspondence in `targets/escobedo1869div3`, same key.
- [x] clear-pages: the clear text around each passage was copied in part and used as context.
- [x] known-keys: the key of PR #4714, applied unchanged.
- [x] print: no printed text of these letters is known (PR #4714 and the vetting of entry 13034); not searched again here.
- [ ] key-rebuild: not needed, the key is complete for these letters.
- [ ] retry: a person has not looked at the 34 holes on the images.

## Images
Memórica México, PDF files of the Archivo Histórico de la SEDENA, linked with their SHA-256 in `sources.tsv`. No image is stored here.
