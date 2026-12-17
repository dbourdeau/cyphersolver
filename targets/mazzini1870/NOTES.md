# Catalogue 11039, 11040, 11043-11049: nine cipher letters of Giuseppe Mazzini to Sara Nathan, 1870

Status: 94 of 103 cipher words read with nothing supplied (9 holes); 407 of 429 cipher numbers give the reading's
letter exactly (docs/_replay.py). One cipher word = one printed group, everywhere in this folder. Seven letters are read
(four with no hole, three by the short-text floor); 11039 and 11048 are read in part. Every hole is a single number the
printer (or Mazzini) got wrong, or a disagreement between the English text and the editors' Italian translation; two
short groups in 11039 are not read.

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
| 11045 | [Genova], 16 maggio [1870] | 19 | 1 | read (floor) |
| 11046 | [Genova, .... maggio 1870] | 4 | 0 | read |
| 11047 | [Genoa], July 1st, [1870] | 17 | 1 | read (floor) |
| 11048 | [Genova, .... luglio 1870] | 16 | 3 | read in part |
| 11049 | [Genoa], July 21st, [1870] | 1 | 0 | read |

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
group asks more than 12 letters of line V.

How the key was found: the Gemini agent tested verse Mazzini quotes against the groups; Byron matched 11047. Claude then
transcribed every group from the page images independently and decoded them with its own copy of the stanza.

## Transcription doubts

All groups are transcribed from the printed edition (archive.org scrittieditiedin89mazz, page images at 1600 px).
Printed type, so no handwriting doubts; the doubts are numbers that do not give the word the context requires, and
places where the editors' Italian translation (printed at the foot of the English letters) prints a different number
from the English text. Each is a hole in the count; none was changed to make the word.

- 11039 g04 `17.1.34.II.26.` - read: mi[ddl]; checked: page image p. 132-133 (leaf = page + 13), zoomed; English text prints II.26.; the Italian translation at the foot prints II.2.6. (= dl).
- 11039 g12 `IV.8.17.2.4.III.9.4., etc.` - read: #######; checked: page image p. 132-133 (leaf = page + 13), zoomed; key gives wontin; not read (a printing error is likely, not identified).
- 11039 g13 `III.6.3.6.8.` - read: ####; checked: page image p. 132-133 (leaf = page + 13), zoomed; key gives aeat; not read.
- 11043 g03 `I.6.22.7.II.22.I.6.18.22.` - read: fra[n]for[t]; checked: page image p. 309-310 (leaf = page + 13), zoomed; key gives fraufor; read Franfort (Frankfurt), n and t not given.
- 11045 g01 `III.21.6.4.38` - read: band; checked: page image p. 171-172 (leaf = page + 13), zoomed; the Italian translation prints III.21.5.6.38..
- 11045 g05 `1.17.18.22.9.` - read: [more]; checked: page image p. 171-172 (leaf = page + 13), zoomed; printed digit 1 where the Roman I is needed (as in both copies; I.17.18.22.9 = more).
- 11045 g11 `8.18.7.I.8., etc.` - read: tusc.; checked: page image p. 171-172 (leaf = page + 13), zoomed; line III carried over; the Italian translation prints I.8.7.1.1.8..
- 11046 g01 `I.22.9.7.10.II.2., etc.` - read: reald.; checked: page image p. 177-182 (leaf = page + 13), zoomed; key gives reald; read as Mazzini's abbreviation of realised.
- 11046 g04 `III.7.3.8.29.9.34., etc.` - read: settim.; checked: page image p. 177-182 (leaf = page + 13), zoomed; Italian settim[ana], week.
- 11047 g03 `I.7.8.3.17.I.6.7.1.10.V.2.IV.12., etc.` - read: act [a] failur.; checked: page image p. 281-283 (leaf = page + 13), zoomed; one run over a line end; 17 (= m) where the sense needs 7 (= a): act a failure.
- 11047 g10 `I.8.18.17.9.` - read: come; checked: page image p. 281-283 (leaf = page + 13), zoomed; split over pp. 282-283.
- 11047 g13 `V.1.12.` - read: be; checked: page image p. 281-283 (leaf = page + 13), zoomed; the Italian translation prints IV.1.12..
- 11048 g05 `12.11.10.1.II.10.33.18?` - read: rapa[llo]; checked: page image p. 299-303 (leaf = page + 13), zoomed; printed II. before 10.33.18; line II has 32 letters; I.10.33.18 = llo (Rapallo).
- 11048 g12 `III.1.2.3.IV.12.3.` - read: wher[e]; checked: page image p. 299-303 (leaf = page + 13), zoomed; IV.3 = d where the sense needs e.
- 11048 g13 `II.20.21.21.23.24., etc.` - read: ho[u]se; checked: page image p. 299-303 (leaf = page + 13), zoomed; the Italian translation prints II.20.21.22.23.24. (= house).
- Digit 1 against Roman I: in this type the two are distinct (the Roman I has serifs top and bottom and stands taller).
  Zoomed checks: 11045 "1.17.18.22.9." (digit, both copies), "I.2.8.4.9.17." and "I.17.1.10." (Roman).
- Two readers: Claude's image transcription and the Gemini agent's (made separately) agree group for group in all nine
  letters. No blind sheet was used: the text is clean print, not handwriting.
- none other.

## Remaining gaps

- Each hole above - blocker: needs-physical-access. The autographs (Rome, Museo Centrale del Risorgimento, fondo E.
  Nathan) would show whether the error is Mazzini's or the 1940 printer's.
- 11039 groups g12 (key gives wontin) and g13 (aeat) - blocker: needs-physical-access. Context: "the war changes from
  there to the ___ ___ and time".
- 11062 (vol. LXXXVII, 1868, to Giuseppe Nathan), not in this target: the Gemini agent decodes it with this Byron key,
  with one misprinted group (G01 gives bipwipno for bisogno) and one group on line X. We have not checked its page images
  ourselves, so it stays out. (The range "11051-11063" in the body of #2606 should have said 11051-11061 and 11063: those
  letters fit none of the known keys; 11062 was not part of that sweep.)

## Escalation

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

One cipher word = one printed group (103 in all). Where a group runs over two words (11047 "act a failure", 11048 "and
Janet") it still counts once. A word abbreviated by Mazzini (", etc.") counts as read when every number gives the letter
he wrote; 25 of the 103 are such abbreviations. Treating every abbreviation as a hole would give 69 of 103.

## Checks

- `python3 replay.py --write`; `python3 docs/_replay.py mazzini1870 --check`: words 103, exact 94: reproduces (every
  difference marked).
- `python3 control.py`: 94/94 checkable words; 2000 line-wise shuffles of the key: mean 0.30, max 5. Held out
  (the seven letters other than 11047 and 11043, where Byron was first tried): 71 words, shuffled max 4.
- `docs/_check_profile.py`: valid. `docs/_check_terms.py`: 0. `docs/_check_reading.py`: last line in the PR.

## Who

William L. L. Williams V (williamsv) directed the work. The Gemini agent (Google) identified the key text and made the
first transcriptions. Anthropic Claude Opus 5.5 (lead) transcribed every group from the page images, swept the volume,
and wrote this folder.
