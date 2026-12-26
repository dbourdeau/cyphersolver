# Catalogue 11035, 11038, 11041, 11042, 11050 and four uncatalogued letters: nine cipher letters of Giuseppe Mazzini to Alfonso Giarrizzo and Antonino De Leo, 1870

Status: read in part, open avenues. One cipher word = one printed group, everywhere in this folder. 73 of 80 cipher words give the reading exactly
(7 holes); 340 of 352 cipher numbers give the reading's letter (docs/_replay.py). By letter: 11038 and 11050 read (no hole); 11042
read by the short-text floor; 11041 read in part (5 holes in 27 words, all misprints or slips); 11035 decoded, not
read (its two cipher words are names not yet identified). Four letters were added on 25 Dec 2026 (warrofua, issue #3935): three read, and
VMMMMCCLXXIII read by the short-text floor. Mazzini's bare code numbers for people and places are a
separate code with no key and are left out of the count (Remaining gaps).

## What it is

Alfonso Giarrizzo, of Messina, was Mazzini's link with the republican network in Sicily and Calabria in 1870, the year
Mazzini planned to start a rising in the south (see targets/mazzini1870 for his letters to Sara Nathan). These five letters
(February to July 1870) survive only in copies made by Aurelio Saffi; the Edizione Nazionale (vol. LXXXIX, 1940) prints the
cipher numbers without decipherment. The enciphered words carry the plan: the rising should spread to all the secondary
towns, needs two months, the bands in Calabria, a rising in the centre or the north as the signal ("agite": act), Reggio
and Cosenza, a congress, and Mazzini's warning that the rising of a people must not depend on a fixed day.

| letter | date | cipher words | holes | state |
|---|---|---|---|---|
| 11035 | [Genova], 9 febbraio [1870] | 2 | 0 | decoded, not read |
| 11038 | [Genova], 26 aprile 1870 | 12 | 0 | read |
| 11041 | [Genova], 21 maggio [1870] | 27 | 5 | read in part |
| 11042 | [Genova], 2 giugno [1870] | 16 | 1 | read (floor) |
| 11050 | [Genova, .... luglio 1870] | 9 | 0 | read |
| VMMMDCCCCLVI, to De Leo | 26 luglio [1870; the edition: 1869] | 3 | 0 | read |
| VMMMMCCXL | [Genova, .... giugno 1870] | 3 | 0 | read |
| VMMMMCCLX | [Genova], 26 luglio 1870 | 1 | 0 | read |
| VMMMMCCLXXIII, to De Leo | [Genova], 2 agosto [1870] | 7 | 1 | read (floor) |

The four letters of issue #3935 are bare rows of Malcolm McBratney's census (88:135, 89:290, 89:334, 89:352); none is in the catalogue. Two are to Antonino De Leo, also of Messina, so the key
was shared by the Messina group, as Mazzini's letter of 1 July 1870 to the "Fratelli di Messina" says. VMMMDCCCCLVI is dated [1869] in the edition, but it speaks of the Franco-Prussian war and
the Lanza ministry and belongs to July 1870. VMMMMCCLXXIII tells how the attempt in Milan of July 1870 failed.

## The system and the key

Mazzini's verse book cipher (as in mazzini1870 and mazzini1859_lugano): a Roman numeral names a line of a poem, each Arabic
number a letter of that line, counted over letters only. The line holds until the next Roman numeral.

The key is named by Mazzini himself. On 27 June 1870 (vol. LXXXIX p. 255, letter VMMMMCCXXVIII) he scolds Giarrizzo for
forgetting it: "Oltre il Dizionario [...] avevamo fissato pel di piú il « Sparse le treccie morbide, » etc.
dell'Ermengarda." That is the chorus for Ermengarda in Manzoni's tragedy Adelchi, Act IV, first stanza, six lines
(KEY_TEXTS.md, key.tsv). The groups follow Manzoni's printed text, with one exception:
- Line I is Manzoni's "Sparsa le trecce", not the "Sparse le treccie" of Mazzini's letter: I.6 = a gives 11042 g06 sara
  (sarà) and 11041 g26 alati (the Reggio surname Alati), and I.15 = m gives "mia" (with "treccie" it would be e).
  Correction from the maintainer's review of this PR; our first version used "Sparse".
- Line VI starts "Guardo", not Manzoni's "Sguardo": six groups need VI.1 = g, VI.6 = o, VI.12 = n (goccia, noi, giorn.,
  congr., un, luog.). With "Sguardo" 51 of the 60 checkable words still read, but those nine do not (control.py). This is
  Mazzini's copy of the key (or his memory), fixed by the groups, not chosen by us.

Two more letters in the same volume name this key: p. 170 (to Osvaldo Gnocchi Viani, 14 May 1870), where Mazzini, without
the book, asks for "il verso 20 e il verso 21" of the chorus to decipher two words; and pp. 279-280 (VMMMMCCXLII, to the
Fratelli di Messina, 1 July 1870): "della cifra fondata sul Coro d'Ermengarda".

The "Dizionario" of the same letter is the number code: bare numbers such as 19., 20., 44. stand for places or people
(11035 says so: "che chiameremo d'ora innanzi 70.").

Lines VII-XV of the chorus (Manzoni's printed text) were added on 25 Dec 2026. Line XV is used twice, in two letters: vince[re] and conv[egno] (warrofua, issue #3935). No group uses lines VII-XIV.

## Transcription doubts

All groups are transcribed from the printed edition (archive.org scrittieditiedin89mazz, page images at 1600 px), printed
type. The doubts are numbers that do not give the word the context requires, numbers that sit next to a group, and the
names. Each misprint is a hole in the count; none was changed to make the word.

- 11035 g01 `IV.14.12.17.6.7.9.II.8.IV.2.` - read: castelai; checked: image, decode, transcription (second reader); page image p. 6 (leaf = page + 13); a name; not identified.
- 11035 g02 `I.13.3.II.3.6., etc.` - read: calf.; checked: image, decode, transcription (second reader); page image p. 6 (leaf = page + 13); a name, abbreviated; not identified.
- 11038 g08 `II.1.2.3.` - read: sul; checked: image, decode, transcription (second reader); page image p. 113-114 (leaf = page + 13); printed '19.II.1.2.3.'; 19 is a code number used alone elsewhere in the letter, not part of the group.
- 11038 g12 `II.14.III.14.15.11.12.I.1.II.1., etc.` - read: promess.; checked: image, decode, transcription (second reader); page image p. 113-114 (leaf = page + 13); printed with spaces: 'II. 14. III. 14.15.11.12.I.1.II.1.'.
- 11041 g03 `2.4.8.11.IV.13., etc.` - read: pre[s]en.; checked: image, decode, transcription (second reader); page image p. 189-190 (leaf = page + 13); line I carried over; key gives preen, the s is not given.
- 11041 g06 `IV.6.5.12.10.4.14.16.1.4., etc.` - read: trabo[c]ca[n]do; checked: image, decode, transcription (second reader); page image p. 189-190 (leaf = page + 13); key gives trabocado; two letters not given.
- 11041 g16 `3.2.1.IV.14.7.13.6.5., etc.` - read: [nel] centr.; checked: image, decode, transcription (second reader); page image p. 189-190 (leaf = page + 13); as printed 3.2.1 goes on with line IV (= mid); III. is missing before it (III.3.2.1 = nel, as in the group after next).
- 11041 g17 `V.3.12.14.5.` - read: [agite]; checked: image, decode, transcription (second reader); page image p. 189-190 (leaf = page + 13); key gives aote; 12 printed where 1.2 is needed (V.3.1.2.14.5 = agite, twice in this letter).
- 11041 g24 `VI.6.7.1.15.4., etc.` - read: [agir.]; checked: image, decode, transcription (second reader); page image p. 189-190 (leaf = page + 13); key gives ocgir; context 'dovrebbero agir[e]'; not read.
- 11041 g26 `6.7.III.5.4.17.` - read: alati; checked: image, decode, transcription (second reader); page image p. 189-190 (leaf = page + 13); line I carried over; the surname Alati (Reggio Calabria).
- 11042 g07 `II.1.V.1.V.2.6.12.` - read: #####; checked: image, decode, transcription (second reader); page image p. 212-213 (leaf = page + 13); key gives sgilo; not read.
- 11042 g08 `IV.1.12.` - read: da; checked: image, decode, transcription (second reader); page image p. 212-213 (leaf = page + 13); printed 'IV.1.12.?' (question mark of the sentence).
- 11042 g12 `I.2.3.4.9., etc.` - read: part.; checked: image, decode, transcription (second reader); page image p. 212-213 (leaf = page + 13); printed '19.I.2.3.4.9.'; 19 is a code number (also '19.7.' earlier in the letter).
- 11050 g01 `III.18.19.8., etc.` - read: dap.; checked: image, decode, transcription; page image p. 326 (leaf = page + 13); as printed. dap[prima], 'first of all' (warrofua, issue #3716): "Quanto a me, dapprima domando un congresso".
- 11050 g04 `I.12.16.III.3.4., etc.` - read: cont.; checked: image, decode, transcription (second reader); page image p. 326-327 (leaf = page + 13); printed '19.I.12.16.III.3.4.'; 19 is a code number.
Two readers: Claude's image transcription and the Gemini agent's (made separately) agree group for group in all five
  letters. No blind sheet: the text is clean print, not handwriting.
- none other: every other group of the first five letters gives, with the key, a word that fits its sentence.

Letters added from issue #3935:

- vmmmmccxl.g01 `IV.10.4., etc.` - read: bo.; checked: image, decode, transcription; a name cut short; probably Bo[zzetti], whom the edition supplies for "B." in the letter of 26 July 1870 (warrofua). Not certain.
- vmmmmccxl.g02 `III.11.2.3., etc.` - read: men.; checked: image, decode, transcription; the same letter has "a Men[otti]" in clear.
- vmmmmccxl.g03 `3.15.14.18.` - read: nord; checked: image, decode, transcription; goes on with line III.
- vmmmmcclx.g01 `XV.3.20.12.16.2., etc.` - read: vince.; checked: image, decode, transcription; line XV of the chorus, "Leva all'Eterno un candido".
- vmmmmcclxxiii.g02 `I.18.16.7.` - read: bol; checked: image, decode, transcription; a place or a person; not settled.
- vmmmmcclxxiii.g03 `IV.3.2.17., etc.` - read: mis.; checked: image, decode, transcription; the edition's note on the page names G. Missori among the signers of the Milan appeal.
- vmmmmcclxxiii.g05 `I.15.18.1.5., etc.` - read: [miss].; checked: image, decode, transcription; p. 339, from the scanned text; key gives mbss; 19 for 18 gives miss[ori]. A hole until the page image is read.
- vmmmmcclxxiii.g06 `I.5.3.4.8.18., etc.` - read: sareb.; checked: image, decode, transcription; p. 340, from the scanned text; not seen on the image.
- vmmmmcclxxiii.g07 `19.15.8.20.IV.2.12.6., etc.` - read: imediat.; checked: image, decode, transcription; p. 340, from the scanned text; goes on with line I; not seen on the image.

## Remaining gaps

- 11041 (five holes), 11042 g07 (sgilo) - blocker: needs-physical-access. Saffi's copies in the Museo del
  Risorgimento, Rome, would show whether the slip is the copyist's or the printer's.
- VMMMMCCLXXIII g05 (key gives mbss, read [miss].) - blocker: workable: read p. 339 of vol. LXXXIX on the page image; the number may be 19, not 18. g06 and g07 (p. 340) should be read there too.
- VMMMMCCXL g01 (bo.) and VMMMMCCLXXIII g02 (bol): names cut short, not settled - blocker: open-codes.
- 11035, two names (castelai, calf.) - blocker: workable. Lead (from the Gemini agent), footnote checked 17 Dec 2026 in the
  edition's text: letter VMMMMCXLI (to Niccolò Le Piane, a Napoli, [Genova] 16 Apr 1870, p. 95) has "Mi duole
  dell'orefice: (1)", and footnote (1) reads "Alessandro Castellani, romano (1824-1883), esule fino dal 1853. Dal 1867
  aveva preso dimora a Napoli, dove fece parte del Comitato per l'Alleanza Repubblicana". The footnote exists as the
  agent said but does not itself call him a jeweller (that is the letter's "orefice"); 11035 speaks of "il
  gioielliere". Filed as decoded, not read until a source ties the name to Giarrizzo.
- The bare code numbers (5., 7., 8., 9., 19., 20., 44., 55., 70., 71., and the letters B., D., Del., T.) - blocker: open-codes. No
  list of Mazzini's numbers for 1870 has been found.
- Not in this target: 11036 (to Aristide Salvatori) - blocker: no-key-material. Lead: the p. 170 letter shows the chorus
  used beyond stanza 1 (verses 20-21); 11036 needs lines of up to 46 letters, so the whole chorus is the next key to test.

## Escalation

Checklist (write-up, 17 Dec 2026):
- [x] siblings: the volume's other cipher letters were swept (mazzini1870 profile step 3); the three other letters that
  name this key (pp. 170, 255, 279-280) were read for it; 11036 (to Salvatori) does not fit it (Remaining gaps).
- [n/a] clear-pages: a printed edition of Saffi's copies; the clear text is the letter itself and the editors give no
  decipherment (PRIOR_ART.md).
- [x] known-keys: the holes decoded with Byron, Foscolo and Berchet (below) and, at the write-up, with the Dante
  Inferno I key of mazzini1859_lugano (mesel, asr, lpcin; 11035 qilanovh, alrr): nothing.
- [x] print: the edition's footnotes, Cyphersolver issues and catalogue, web searches; Sinagra's pamphlet (online PDF)
  seen at the write-up: other Manzoni choruses, not this one (PRIOR_ART.md).
- [ ] key-rebuild: the stanza is fixed by Mazzini's own letter; the chorus past stanza 1 (p. 170) is untested on these
  letters.
- [x] retry: every hole retried with single-number changes and with the other keys (below).

## Open avenues

- 11035, two names (castelai, calf.): find a source tying Alessandro Castellani (footnote to VMMMMCXLI, p. 95, checked
  17 Dec 2026) to Giarrizzo, and look for a Calf[...] in the Messina network in the volume's index.
- VMMMMCCLXXIII g05-g07: compare the scanned text with the page images of vol. LXXXIX pp. 339-340.
- The bare code numbers: a list of Mazzini's 1870 Dizionario numbers, if one survives.

Details:


- Single-number changes: for every hole, each number of the group was replaced in turn by every line and position of the
  key and scored against Italian word lists (wordfreq). 11041 g16 (III. missing) and g17 (12 for 1.2; one change also gives
  arte, note, alte, but "agite" is the word the letter uses twice around it) are the changes stated above. g03 pre[s]en and
  g06 trabo[c]ca[n]do need a letter added, not a number changed (Mazzini's shortened spelling or the copyist's). g24 ocgir
  gives no word with one change. 11042 g07 sgilo gives only stilo, which does not fit. 11050 g01 dap. is now read
  dap[prima], as printed (25 Dec 2026).
- Other keys: the holes were decoded with Byron, Foscolo and Berchet's Clarina as well: nothing.
- Second witness: none; the edition prints Saffi's copies only. Next step: ask the Museo del Risorgimento for scans of
  Saffi's copies of 11041 and 11042.

## Counting

One cipher word = one printed group (80; the figures in this paragraph are for the first five letters, 66). Where a group runs over two words (11041 "[nel] centr.", 11042 "a decisione")
it counts once. 39 of the 66 groups carry ", etc."; 35 of the 60 that match are Mazzini's own abbreviations, counted as read when every number gives the letter
he wrote; treating them as holes would give 25 of 66.

## Checks

- `python3 replay.py --write`; `python3 docs/_replay.py mazzini1870giarrizzo --check`: words 80, exact 73: reproduces (every
  difference marked).
- `python3 control.py`: 73 of 73 checkable words with the real key; 2000 line-wise shuffles give mean 0.07, max 3.
- `docs/_check_profile.py`: valid. `docs/_check_terms.py`: 0. `docs/_check_reading.py`: last line in the PR.

## Who

William L. L. Williams V (williamsv) directed the work. The Gemini agent (Google) found the key named in Mazzini's letters
and made the first transcriptions. Anthropic Claude Opus 5.5 (lead) checked the key letter and every group on the page
images and wrote this folder.

Reading of 11050 g01 (25 December 2026): warrofua, with Claude (issue #3716; CC BY 4.0, statement in issue #3600).

Four letters of 1870 (25 December 2026): warrofua, with Claude (issue #3935; CC BY 4.0). Groups g05-g07 of VMMMMCCLXXIII were found in the review.
