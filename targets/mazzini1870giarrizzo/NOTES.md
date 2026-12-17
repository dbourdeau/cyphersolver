# Catalogue 11035, 11038, 11041, 11042, 11050: five cipher letters of Giuseppe Mazzini to Alfonso Giarrizzo, 1870

Status: 61 of 68 cipher words read with nothing supplied (7 holes); 285 of 299 cipher numbers give the reading's
letter exactly (docs/_replay.py). Four letters are read (two with no hole, two by the short-text floor); 11041 is read in
part (5 holes in 28 words, all misprints or slips). Mazzini's bare code numbers for people and places are a separate
code with no key and are left out of the count (Remaining gaps).

## What it is

Alfonso Giarrizzo, of Messina, was Mazzini's link with the republican network in Sicily and Calabria in 1870, the year
Mazzini planned to start a rising in the south (see targets/mazzini1870 for his letters to Sara Nathan). These five letters
(February to July 1870) survive only in copies made by Aurelio Saffi; the Edizione Nazionale (vol. LXXXIX, 1940) prints the
cipher numbers without decipherment. The enciphered words carry the plan: the rising should spread to all the secondary
towns, needs two months, the bands in Calabria, a rising in the centre or the north as the signal ("agite": act), Reggio
and Cosenza, a congress, and Mazzini's warning that the rising of a people must not depend on a fixed day.

| letter | date | cipher words | holes | state |
|---|---|---|---|---|
| 11035 | [Genova], 9 febbraio [1870] | 2 | 0 | read |
| 11038 | [Genova], 26 aprile 1870 | 12 | 0 | read |
| 11041 | [Genova], 21 maggio [1870] | 28 | 5 | read in part |
| 11042 | [Genova], 2 giugno [1870] | 17 | 1 | read (floor) |
| 11050 | [Genova, .... luglio 1870] | 9 | 1 | read (floor) |

## The system and the key

Mazzini's verse book cipher (as in mazzini1870 and mazzini1859_lugano): a Roman numeral names a line of a poem, each Arabic
number a letter of that line, counted over letters only. The line holds until the next Roman numeral.

The key is named by Mazzini himself. On 27 June 1870 (vol. LXXXIX p. 255, letter VMMMMCCXXVIII) he scolds Giarrizzo for
forgetting it: "Oltre il Dizionario [...] avevamo fissato pel di piú il « Sparse le treccie morbide, » etc.
dell'Ermengarda." That is the chorus for Ermengarda in Manzoni's tragedy Adelchi, Act IV, first stanza, six lines
(KEY_TEXTS.md, key.tsv). Two details of Mazzini's copy are fixed by the groups, not by us:
- Line I is spelled "trecce" (Manzoni's spelling): I.15 = m in "mia"; Mazzini's "treccie" in the p. 255 letter would make it e.
- Line VI starts "Guardo", not Manzoni's "Sguardo": six groups need VI.1 = g, VI.6 = o, VI.12 = n (goccia, noi, giorn.,
  congr., un, luog.). With "Sguardo" 50 of the 59 checkable words still read, but those nine do not (control.py).

The "Dizionario" of the same letter is the number code: bare numbers such as 19., 20., 44. stand for places or people
(11035 says so: "che chiameremo d'ora innanzi 70.").

## Transcription doubts

All groups are transcribed from the printed edition (archive.org scrittieditiedin89mazz, page images at 1600 px), printed
type. The doubts are numbers that do not give the word the context requires, numbers that sit next to a group, and the
names. Each misprint is a hole in the count; none was changed to make the word.

- 11035 g01 `IV.14.12.17.6.7.9.II.8.IV.2.` - read: castelai; checked: page image p. 6 (leaf = page + 13); a name; not identified.
- 11035 g02 `I.13.3.II.3.6., etc.` - read: calf.; checked: page image p. 6 (leaf = page + 13); a name, abbreviated; not identified.
- 11038 g08 `II.1.2.3.` - read: sul; checked: page image p. 113-114 (leaf = page + 13); printed '19.II.1.2.3.'; 19 is a code number used alone elsewhere in the letter, not part of the group.
- 11038 g12 `II.14.III.14.15.11.12.I.1.II.1., etc.` - read: promess.; checked: page image p. 113-114 (leaf = page + 13); printed with spaces: 'II. 14. III. 14.15.11.12.I.1.II.1.'.
- 11041 g03 `2.4.8.11.IV.13., etc.` - read: pre[s]en.; checked: page image p. 189-190 (leaf = page + 13); line I carried over; key gives preen, the s is not given.
- 11041 g06 `IV.6.5.12.10.4.14.16.1.4., etc.` - read: trabo[c]ca[n]do; checked: page image p. 189-190 (leaf = page + 13); key gives trabocado; two letters not given.
- 11041 g16 `3.2.1.IV.14.7.13.6.5., etc.` - read: [nel] centr.; checked: page image p. 189-190 (leaf = page + 13); as printed 3.2.1 goes on with line IV (= mid); III. is missing before it (III.3.2.1 = nel, as in the group after next).
- 11041 g17 `V.3.12.14.5.` - read: [agite]; checked: page image p. 189-190 (leaf = page + 13); key gives aote; 12 printed where 1.2 is needed (V.3.1.2.14.5 = agite, twice in this letter).
- 11041 g24 `VI.6.7.1.15.4., etc.` - read: [agir.]; checked: page image p. 189-190 (leaf = page + 13); key gives ocgir; context 'dovrebbero agir[e]'; not read.
- 11041 g26 `6.7.III.5.4.17.` - read: elati; checked: page image p. 189-190 (leaf = page + 13); line I carried over; a surname, not identified.
- 11042 g07 `II.1.V.1.V.2.6.12.` - read: #####; checked: page image p. 212-213 (leaf = page + 13); key gives sgilo; not read.
- 11042 g08 `IV.1.12.` - read: da; checked: page image p. 212-213 (leaf = page + 13); printed 'IV.1.12.?' (question mark of the sentence).
- 11042 g12 `I.2.3.4.9., etc.` - read: part.; checked: page image p. 212-213 (leaf = page + 13); printed '19.I.2.3.4.9.'; 19 is a code number (also '19.7.' earlier in the letter).
- 11050 g01 `III.18.19.8., etc.` - read: ###.; checked: page image p. 326-327 (leaf = page + 13); key gives dap., an abbreviation not identified.
- 11050 g04 `I.12.16.III.3.4., etc.` - read: cont.; checked: page image p. 326-327 (leaf = page + 13); printed '19.I.12.16.III.3.4.'; 19 is a code number.
- Two readers: Claude's image transcription and the Gemini agent's (made separately) agree group for group in all five
  letters. No blind sheet: the text is clean print, not handwriting.
- none other.

## Remaining gaps

- Each hole above - blocker: needs-physical-access. Saffi's copies in the Museo del Risorgimento, Rome, would show whether
  the slip is the copyist's or the printer's.
- The bare code numbers (5., 7., 19., 20., 44., 55., 70., 71., and the letters B., D., Del., T.) - blocker: open-codes. No
  list of Mazzini's numbers for 1870 has been found.
- Not in this target: 11036 (to Aristide Salvatori) uses a further key - blocker: no-key-material.

## Counting

Cipher words = the groups as printed, split where one run covers two words (11041 "[nel] centr.", 11042 "a decisione"): 68.
A word Mazzini abbreviated (", etc.") is read when every number gives the letter he wrote; 34 of the 68 are such
abbreviations. Treating every abbreviation as a hole would give 27 of 68 read.

## Checks

- `python3 replay.py --write`; `python3 docs/_replay.py mazzini1870giarrizzo --check`: reproduces (every difference marked).
- `python3 control.py`: 59/59 checkable words with the key; 2000 line-wise shuffles: mean 0.05, max 2.
- `docs/_check_profile.py`: valid. `docs/_check_terms.py`: 0. `docs/_check_reading.py`: last line in the PR.

## Who

William L. L. Williams V (williamsv) directed the work. The Gemini agent (Google) found the key named in Mazzini's letters
and made the first transcriptions. Anthropic Claude Opus 5.5 (lead) checked the key letter and every group on the page
images and wrote this folder.
