# Catalogue 11039, 11040, 11043-11049, 11062: letters of Giuseppe Mazzini to Sara Nathan, 1870, and to Giuseppe Nathan, with seven more letters not in the catalogue

Status: read in part. 139 of 152 cipher words read with nothing supplied (13 holes); 611 of 637 cipher numbers give the reading's
letter exactly (docs/_replay.py). One cipher word = one printed group, everywhere in this folder. Fourteen letters are read
(ten with no hole, four by the short-text floor); 11039, 11045 and 11048 are read in part. On 25 Dec 2026 the last four groups of 11045 (pp. 174-175),
missed before, and seven uncatalogued letters of the same volume were added (warrofua, issue #3618). 11062, to Sara's son Giuseppe
Nathan, was folded in on 18 Dec 2026 (pull request #2695, Feng-Yi (Hamilton) Wang): 26 of 26 words, 117 of 117 numbers. The holes are misprinted or missing
single numbers, one disagreement between the English text and the editors' Italian translation, and two short
groups in 11039 that are not read.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## What it is

In 1870 Mazzini, hidden in Genoa and Lugano, was preparing a republican rising. The spring attempts (a band in Lombardy,
hoped-for risings in Tuscany, the soldiers' plot in Milan) failed; he then planned to start the rising himself in Sicily,
sailed in August, and was arrested on arrival at Palermo on 14 August and held at Gaeta. His letters of that year to
Sara Levi Nathan (Lugano), his closest confidante and a main funder of the movement, carry the operational words in a
numeral cipher: dates ("half August", "Wednesday morning"), places ("Sicily", "Tuscany", "Lombardy", "Rapallo",
"Frankfurt"). The Edizione Nazionale (vol. LXXXIX, 1940) prints the numbers exactly but gives no decipherment.

| letter | date | cipher words | holes | state |
|---|---|---|---|---|
| 11039 | [Genoa, April ...., 1870] | 25 | 3 | read in part |
| 11040 | [Genoa, April ...., 1870] | 7 | 0 | read |
| 11043 | [Genoa, July ...., 1870] | 8 | 1 | read (floor) |
| 11044 | [Genova, .... aprile 1870] | 6 | 0 | read |
| 11045 | [Genova], 16 maggio [1870] | 23 | 3 | read in part |
| 11046 | [Genova, .... maggio 1870] | 4 | 0 | read |
| 11047 | [Genoa], July 1st, [1870] | 17 | 1 | read (floor) |
| 11048 | [Genova, .... luglio 1870] | 16 | 3 | read in part |
| 11049 | [Genoa], July 21st, [1870] | 1 | 0 | read |
| 11062 | [Genova], 24 maggio [1870] (to Giuseppe Nathan; vol. LXXXVII prints [Londra], 24 maggio [1868]) | 26 | 0 | read |
| VMMMMCLXVIII | [Genova], 1 May [1870] | 6 | 1 | read (floor) |
| VMMMMCCXXVI | [Genoa], 26 June [1870] | 2 | 0 | read |
| VMMMMCCXLV | [Genoa, July], 1870 | 3 | 0 | read |
| VMMMMCCLII | [Genoa, July], 1870 | 4 | 1 | read (floor) |
| VMMMMCCLXV | [Genoa, July], 1870 | 1 | 0 | read |
| VMMMMCCLXXI | [Genoa, July], 1870 | 2 | 0 | read |
| VMMMMCXLV | [Genova, April], 1870 (to Giuseppe Nathan) | 1 | 0 | read |

The seven letters added on 25 Dec 2026 speak of a delay of one week that will "end in smoke" (1 May), a "failure there" that would ruin his plan
(26 June), the "last week this month" (July), a "long promised band" (July), and the meeting place from the 25th on: Albergo Europa, proprietor
Casac[c]ia. warrofua places the hotel in Rapallo, let to Felice Casaccia in 1868 (hotelsrapallo.it, not checked here); that agrees with rapa[llo] in 11048.

Related targets: mazzini1870salvatori (11037, Foscolo key), mazzini1870giarrizzo (11035, 11038, 11041, 11042, 11050,
Manzoni key), mazzini1869clarina (11064, Berchet key).

## The system

Mazzini's verse book cipher (also mazzini1859_lugano): a Roman numeral names a line of a poem both parties know, each
Arabic number names a letter of that line, counted from 1 over letters only (spaces, punctuation and apostrophes
dropped, accents folded). The line holds until the next Roman numeral, so a group that starts with an Arabic number goes
on with the line last named. Words only; Mazzini often enciphered only the first letters of a word and wrote ", etc."
after it (the edition prints this), which the reading gives as the abbreviation he wrote.

Key (KEY_TEXTS.md, key.tsv): Byron, Childe Harold's Pilgrimage III, stanza 1, in Byron's own ten printed lines. Byron
sets "But with a hope.--" and "Awaking with a start," as two lines (Project Gutenberg #5131), so lines V and VI are short.
The groups confirm the ten-line count: 11048 VIII.11.5.20.3 = five (joining the two short lines would give ohhi), and no
group of the first ten letters asks more than 12 letters of line V. The letter of 1 May 1870 asks for V.16 = k twice: there Mazzini counted on into
"Awaking with a start" (KEY_TEXTS.md; warrofua, issue #3618). V.13-V.29 were added to key.tsv for it.

How the key was found: the Gemini agent tested verse Mazzini quotes against the groups; Byron matched 11047. Claude then
transcribed every group from the page images independently and decoded them with its own copy of the stanza.

## Transcription doubts

All groups are transcribed from the printed edition (archive.org scrittieditiedin89mazz, page images at 1600 px).
Printed type, so no handwriting doubts; the doubts are numbers that do not give the word the context requires, and
places where the editors' Italian translation (printed at the foot of the English letters) prints a different number
from the English text. Each is a hole in the count; none was changed to make the word.

- 11039 g04 `17.1.34.II.26.` - read: mi[ddl]; checked: image, decode, transcription (second reader); page image p. 132-133 (leaf = page + 13), zoomed; English text prints II.26.; the Italian translation at the foot prints II.2.6. (= dl).
- 11039 g12 `IV.8.17.2.4.III.9.4., etc.` - read: #######; checked: image, decode, transcription (second reader); page image p. 132-133 (leaf = page + 13), zoomed; key gives wontin; not read (a printing error is likely, not identified).
- 11039 g13 `III.6.3.6.8.` - read: ####; checked: image, decode, transcription (second reader); page image p. 132-133 (leaf = page + 13), zoomed; key gives aeat; not read.
- 11043 g03 `I.6.22.7.II.22.I.6.18.22.` - read: fra[n]for[t]; checked: image, decode, transcription (second reader); page image p. 309-310 (leaf = page + 13), zoomed; key gives fraufor; read Franfort (Frankfurt), n and t not given.
- 11045 g01 `III.21.6.4.38` - read: band; checked: image, decode, transcription (second reader); page image p. 171-172 (leaf = page + 13), zoomed; the Italian translation prints III.21.5.6.38..
- 11045 g05 `1.17.18.22.9.` - read: [more]; checked: image, decode, transcription (second reader); page image p. 171-172 (leaf = page + 13), zoomed; printed digit 1 where the Roman I is needed (as in both copies; I.17.18.22.9 = more).
- 11045 g11 `8.18.7.I.8., etc.` - read: tusc.; checked: image, decode, transcription (second reader); page image p. 171-172 (leaf = page + 13), zoomed; line III carried over; the Italian translation prints I.8.7.1.1.8..
- 11046 g01 `I.22.9.7.10.II.2., etc.` - read: reald.; checked: image, decode, transcription (second reader); page image p. 177-182 (leaf = page + 13), zoomed; key gives reald; read as Mazzini's abbreviation of realised.
- 11046 g04 `III.7.3.8.29.9.34., etc.` - read: settim.; checked: image, decode, transcription (second reader); page image p. 177-182 (leaf = page + 13), zoomed; Italian settim[ana], week.
- 11047 g03 `I.7.8.3.17.I.6.7.1.10.V.2.IV.12., etc.` - read: act [a] failur.; checked: image, decode, transcription (second reader); page image p. 281-283 (leaf = page + 13), zoomed; one run over a line end; 17 (= m) where the sense needs 7 (= a): act a failure.
- 11047 g10 `I.8.18.17.9.` - read: come; checked: image, decode, transcription (second reader); page image p. 281-283 (leaf = page + 13), zoomed; split over pp. 282-283.
- 11047 g13 `V.1.12.` - read: be; checked: image, decode, transcription (second reader); page image p. 281-283 (leaf = page + 13), zoomed; the Italian translation prints IV.1.12..
- 11048 g05 `12.11.10.1.II.10.33.18?` - read: rapa[llo]; checked: image, decode, transcription (second reader); page image p. 299-303 (leaf = page + 13), zoomed; printed II. before 10.33.18; line II has 32 letters; I.10.33.18 = llo (Rapallo).
- 11048 g12 `III.1.2.3.IV.12.3.` - read: wher[e]; checked: image, decode, transcription (second reader); page image p. 299-303 (leaf = page + 13), zoomed; IV.3 = d where the sense needs e.
- 11048 g13 `II.20.21.21.23.24., etc.` - read: ho[u]se; checked: image, decode, transcription (second reader); page image p. 299-303 (leaf = page + 13), zoomed; the Italian translation prints II.20.21.22.23.24. (= house).
- Digit 1 against Roman I (11045 g05) - read: digit 1, as printed; checked: image, decode; in this type the two are distinct (the Roman I has serifs top and bottom and stands taller).
  Zoomed checks: 11045 "1.17.18.22.9." (digit, both copies), "I.2.8.4.9.17." and "I.17.1.10." (Roman).
Two readers: Claude's image transcription and the Gemini agent's (made separately) agree group for group in all nine
  letters. No blind sheet was used: the text is clean print, not handwriting.
- 11062 g06 `II.11.10.I 11.34.7.22.13` - read: guidare; checked: image (Feng-Yi (Hamilton) Wang, #2695), decode, transcription; vol. LXXXVII p. 95 prints a space for the point in `I 11`; vol. LXXXIX prints `I.24.7.22.13` (variants listed below).
- 11045 g21 `I.22.1.2.11.III.20.` - read: risi[n]g; checked: image, decode, transcription; page image p. 174 (leaf n187); key gives risig; the Italian text at the foot has the same numbers but prints `I.22.I.2.`.
- 11045 g22 `XII.12.I.2.3., etc.` - read: #st.; checked: image, decode, transcription; page image p. 175 (leaf n188), both copies; the stanza has no line XII; only st is given.
- VMMMMCLXVIII g03 `I.3.24.V.16.` - read: [week]; checked: image, decode, transcription; page image p. 148; key gives tmk; with the first sign as the number 1 and line III carried on from the group before it gives week.
- VMMMMCCLII g02 `I.3.24.I.12.` - read: [week]; checked: image, decode, transcription; page image p. 306; key gives tmk; the Italian text at the foot prints `1.3.24.I.12.` with an Arabic 1, which with line III carried on gives week. The English text is followed, so it is a hole.
- VMMMMCCXXVI g01 `I.6.7.1.10.II.10.15., etc.` - read: failur.; checked: image, decode, transcription; the Italian text at the foot prints II.10.16.
- VMMMMCCLII g04 `I.17.18.III.4.13.14.` - read: month; checked: image, decode, transcription; the Italian text at the foot prints II.4.13.14.
- none other: every other group gives, with the key, a word that fits its sentence.

## Remaining gaps

- Each hole above - blocker: needs-physical-access. The autographs (Rome, Museo Centrale del Risorgimento, fondo E.
  Nathan) would show whether the error is Mazzini's or the 1940 printer's.
- 11039 groups g12 (key gives wontin) and g13 (aeat) - blocker: needs-physical-access. Context: "the war changes from
  there to the ___ ___ and time".
- 11045 g21 (risig), g22 (XII.12, no such line), VMMMMCLXVIII g03 and VMMMMCCLII g02 (tmk, read [week]) - blocker: needs-physical-access (autographs, Rome).
- A short passage on p. 78 ("the friend is at I.18.19.VII.3.25.26") gives oteon with this key (warrofua, issue #3618) - blocker: too-short; not filed here.

## 11062: the letter to Giuseppe Nathan (folded in 18 Dec 2026)

The Edizione Nazionale prints this letter twice, with no cross-reference and no decipherment:
- vol. LXXXVII (Epistolario LIV), letter VMMMDCCXXXIV, pp. 95-96 (IA scrittieditiedin87mazz, leaves n92-n93), from a
  copy of the R. Commissione addressed "Herr J. Nathan", bracketed [Londra], 24 maggio [1868], a Zurigo. This is the
  primary witness: its 26 groups decode with no change (transcription.txt, L11062).
- vol. LXXXIX (Epistolario LVI), letter VMMMMCXCI, pp. 194-195 (leaves n207-n208), headed "A Giuseppe Nathan, a Lugano.
  [Genova], 24 maggio [1870]", with the note "Inedita. L'autografo si conserva nel Museo del Risorgimento di Roma (fondo
  E. Nathan). Non ha indirizzo."; the volume's index lists it at p. 194 (read on the page image p. 195, leaf n208, in
  the review of 18 Dec 2026). It leaves out the postscript.

Image check (Feng-Yi (Hamilton) Wang, pull request #2695): g01 is printed `V.1.5.II.4.5.11.IV.2.17.` with a Roman II in
both printings, so it gives bisogno with no change; the earlier "bipwipno" came from the djvu text, which reads the II as
11. It is not a misprint. The review of 18 Dec 2026 saw the Roman II on vol. LXXXIX p. 195 as well.

Date: 24 May 1870, Genoa to Lugano, as the autograph-based second printing has it. The key is the one of Mazzini's 1870
letters to Sara Nathan at Lugano, and the letter's subject (Nathan not to lead the band friends are raising, the
crossing to wait for the internal bands) fits the Lugano band of late May 1870. This is the contributor's argument; the
historical events were not checked here.

Variants of vol. LXXXIX against vol. LXXXVII (all eight on the page, checked 18 Dec 2026): g06 `I.24.7.22.13` where
vol. LXXXVII has `I 11.34.7.22.13` (so the second printing both drops the 11 and has 24 for 34); g12 `12.3` for `12.13`;
g13 `I.17.1.15` for `I.17.1.18`; g15 `III.20.18.19.20.VII.13.29.9`; g16 `VIII.13.14...` for `VII.13.14...`; g19 `II.21`
for `II.11`; g22 `V.1.18` for `V.1.8`; g23 `VIII.5.6.1.3.19.6.1.3.19.6` (a doubling); g26 `29.26.8.19` (30 dropped).
g18 `VII.5.13.3.8` is the same in both. Vol. LXXXVII g06 prints `I 11` with a space for the point; read as I.11.

Not adopted from #2695: its KEY_TEXTS letter counts and its account of the ten lines as a split hemistich (this
folder's KEY_TEXTS.md stands). The expansions Cech. = Cecchi and Barb. = Barbieri are the contributor's, not checked.

(The range "11051-11063" in the body of #2606 should have said 11051-11061 and 11063: those letters fit none of the
known keys; 11062 was not part of that sweep.)

## Escalation

Checklist (write-up, 17 Dec 2026):
- [x] siblings: the volume's other cipher letters were swept (profile step 3): 11037 (Foscolo) and 11035, 11038, 11041,
  11042, 11050 (Manzoni) are separate targets, 11036 open; for the English letters the editors' Italian translation
  is a second witness of every group (below). 11062 (to Giuseppe Nathan, vols. LXXXVII and LXXXIX) uses this key and
  is read in full (above).
- [x] siblings, 25 Dec 2026: the first sweep missed the end of 11045 and seven letters of the same volume; warrofua found them (issue #3618).
- [n/a] clear-pages: a printed edition; the clear text is the letter itself and the editors give no decipherment
  (PRIOR_ART.md).
- [x] known-keys: the holes 11039 g12-g13 decoded with Foscolo, Manzoni and Berchet (below) and, at the write-up, with
  the Dante Inferno I key of mazzini1859_lugano (tlhqil, dedr): nothing.
- [x] print: the edition's footnotes, Cyphersolver issues and catalogue, web searches (PRIOR_ART.md). Sinagra's
  pamphlet, seen at the write-up (online PDF), prints on PDF p. 8 an unattributed key sheet that is this Byron stanza in
  a nine-line numbering (V = "But with a hope Awaking with a start"; only lines I-VII are legible, the rest is cut off); the letters need the ten-line numbering. Its
  Petrarch scheme for Nathan and Rosalino Pilo gives nothing on the 11039 holes (PRIOR_ART.md).
- [n/a] key-rebuild: the key is a published stanza, fixed letter for letter; nothing to extend. The single-number
  search below is the substitute.
- [x] retry: every hole retried with single-number changes and with the other keys (below); no group regraded.

Details:


- Second witness: for the English letters the editors print an Italian translation at the foot that repeats the cipher
  numbers. Every group was compared with it; the differences (11039 g04, 11045 g01 and g11, 11047 g13, 11048 g13) are
  listed above. Where the Italian copy gives the expected word (11039 g04 mi-ddl-, 11048 g13 house) the word is still a
  hole, because the reading follows the English text.
- Single-number changes: for every hole, each number of the group was replaced in turn by every other line and position
  of the key, and the results scored against English and Italian word lists (wordfreq). For the holes listed above, the
  change that gives the word is the one stated there (e.g. 11048 g05 II -> I gives Rapallo). 11039 g12 (wontin.) has no
  one-number change that gives a word. 11039 g13 (aeat) gives beat, heat, seat, meat with one change (III.6 -> III.7 gives
  seat). A reading "to the contin[ent], seat and time" would fit the context, but g12 would need its line changed as well
  as a number (line IV has no c), so it is not adopted: both groups stay holes.
- Other keys: groups g12 and g13 of 11039 were decoded with Foscolo, Manzoni and Berchet as well: nothing.
- Other copies: the autographs are in Rome (fondo E. Nathan); no facsimile found online. Next step: ask the Museo for
  scans of 11039 and 11048 (Will has written to Italian archives before).

## Counting

One cipher word = one printed group (152 in all, 26 of them in 11062). Where a group runs over two words (11047 "act a failure", 11048 "and
Janet") it still counts once. A word abbreviated by Mazzini (", etc.") counts as read when every number gives the letter
he wrote; 48 of the 139 words read are such abbreviations (52 of the 152 groups carry ", etc."; 16 of them in 11062). Treating every abbreviation as a hole would give 91 of 152.

## Checks

- `python3 replay.py --write`; `python3 docs/_replay.py mazzini1870 --check`: words 152, exact 139; units 637, exact
  611: reproduces (every difference marked). Before 11062 was added: words 103, exact 94.
- `python3 control.py`: 139/139 checkable words (25 Dec 2026); 2000 line-wise shuffles of the key: mean 0.28, max 8. Held out
  (the letters other than 11047 and 11043, where Byron was first tried, 11062 and the seven letters of issue #3618 included): 116 words, shuffled max 6
  (71 words before 11062 was added, 97 before issue #3618).
- `docs/_check_profile.py`: valid. `docs/_check_terms.py`: 0. `docs/_check_reading.py`: last line in the PR.

## Who

William L. L. Williams V (williamsv) directed the work. The Gemini agent (Google) identified the key text and made the
first transcriptions. Anthropic Claude Opus 5.5 (lead) transcribed every group from the page images, swept the volume,
and wrote this folder. Feng-Yi (Hamilton) Wang (agp1p7, with an AI agent) checked 11062 on the page images of both
printings and argued its 1870 date (pull request #2695, folded in here at his request on 18 Dec 2026).

The end of 11045 and the seven uncatalogued letters (25 December 2026): found, transcribed, decoded and translated by warrofua, with Anthropic Claude
(issue #3618; CC BY 4.0, statement in issue #3600). All 23 groups were compared with the page images in the review: no difference.
