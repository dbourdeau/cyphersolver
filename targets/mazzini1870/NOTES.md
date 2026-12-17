# Catalogue 11037, 11039, 11040, 11043-11049: ten cipher letters of Giuseppe Mazzini, 1870

Status: 113 of 125 cipher words read with nothing supplied (12 holes); 514 of 541 cipher numbers give the reading's
letter exactly (docs/_replay.py). Seven letters are read (four with no hole, three by the short-text floor of two holes);
three (11039, 11037 at 3 holes, 11048) are read in part. Every hole is a single number the printer (or Mazzini) got wrong,
or an English/Italian disagreement between the two printed copies of the same number; two short groups in 11039 are
not read.

## What it is

In 1870 Mazzini, hidden in Genoa and Lugano, was preparing a republican rising. The spring attempts (a band in
Lombardy, hoped-for risings in Tuscany, the soldiers' plot in Milan) failed; he then planned to start the rising himself
in Sicily, sailed in August, and was arrested on arrival at Palermo on 14 August and held at Gaeta. His letters of that year to Sara Levi Nathan (Lugano), his closest confidante and a main funder of
the movement, and to Aristide Salvatori, carry the operational words in a numeral cipher: dates ("half August", "Wednesday
morning"), places ("Sicily", "Tuscany", "Lombardy", "Rapallo", "Frankfurt"), and the people to contact ("Andrea Gianelli,
via Porta Rossa 14, first floor"). The Edizione Nazionale (vol. LXXXIX, 1940) prints the numbers exactly but gives no
decipherment.

| letter | to | date | key | cipher words | holes | state |
|---|---|---|---|---|---|---|
| 11037 | Aristide Salvatori | [Milano], 14 March 1870 | F | 19 | 3 | read in part |
| 11039 | Sara Nathan | [Genoa, April ...., 1870] | B | 25 | 3 | read in part |
| 11040 | Sara Nathan | [Genoa, April ...., 1870] | B | 7 | 0 | read |
| 11043 | Sara Nathan | [Genoa, July ...., 1870] | B | 8 | 1 | read (floor) |
| 11044 | Sara Nathan | [Genova, .... aprile 1870] | B | 6 | 0 | read |
| 11045 | Sara Nathan | [Genova], 16 maggio [1870] | B | 19 | 1 | read (floor) |
| 11046 | Sara Nathan | [Genova, .... maggio 1870] | B | 4 | 0 | read |
| 11047 | Sara Nathan | [Genoa], July 1st, [1870] | B | 19 | 1 | read (floor) |
| 11048 | Sara Nathan | [Genova, .... luglio 1870] | B | 17 | 3 | read in part |
| 11049 | Sara Nathan | [Genoa], July 21st, [1870] | B | 1 | 0 | read |

## The system

Mazzini's verse book cipher (also mazzini1859_lugano): a Roman numeral names a line of a poem both parties know, each
Arabic number names a letter of that line, counted from 1 over letters only (spaces, punctuation and apostrophes
dropped, accents folded). The line holds until the next Roman numeral, so a group that starts with an Arabic number
goes on with the line last named. Words only, never whole sentences; Mazzini often enciphered only the first letters of
a word and wrote ", etc." after it (the edition prints this), which the reading gives as the abbreviation he wrote.

Two keys (KEY_TEXTS.md, key.tsv):

- B, Byron, Childe Harold's Pilgrimage III, stanza 1, for the nine letters to Sara Nathan. Mazzini numbers the stanza
  as ten lines: the fifth verse ("But with a hope.—Awaking with a start,") is two lines, V and VI. The split is forced by
  11048 VIII.11.5.20.3 = five (nine-line numbering gives ohhi) and no group contradicts it (V is 12 letters; no group asks
  more of it).
- F, Foscolo, Dei Sepolcri 1-7, for the letter to Salvatori (11037).

How the keys were found: the Gemini agent tested Italian and English verse that Mazzini quotes or that appears in
reports of his ciphers against the groups; Foscolo matched 11037 (Firenze, Andrea Gianelli, via Porta Rossa) and Byron
matched 11047. Claude then transcribed every group of the volume from the page images independently, decoded them with
its own copy of the two texts, and swept all sixteen cipher letters of vol. LXXXIX.

## Transcription doubts

All groups are transcribed from the printed edition (archive.org scrittieditiedin89mazz, page images at 1600 px).
Printed type, so no handwriting doubts; the doubts are numbers that do not give the word the context requires, and
places where the editors' Italian translation (printed at the foot of the English letters) prints a different number
from the English text. Each is a hole in the count; none was changed to make the word.

- 11037 g01 `II.4.14.6.10.3.VLL.10.11.` - read: firen[ze]; checked: page image p. 40-42 (leaf = page + 13), zoomed; printed VLL. for VII. (a 7-line key has no line VLL).
- 11037 g16 `13.1.7.12.5.4.` - read: p[rimo]; checked: page image p. 40-42 (leaf = page + 13), zoomed; printed digit 1 where the Roman I is needed (13 = p on line II, then I.7.12.5.4 = rimo).
- 11037 g17 `13.12.8.22., etc.` - read: pia[n].; checked: page image p. 40-42 (leaf = page + 13), zoomed; as printed, line II carries over from the misprinted group before (22 = r); with the Roman I restored, 22 = n.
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
  Zoomed checks: 11045 "1.17.18.22.9." (digit, both copies), "I.2.8.4.9.17." and "I.17.1.10." (Roman); 11037 "13.1.7.12.5.4."
  (digit 1).
- Two readers: Claude's image transcription and the Gemini agent's (made separately) agree group for group in all ten
  letters. No blind sheet was used: the text is clean print, not handwriting.
- none other.

## Remaining gaps

- Each hole above - blocker: needs-physical-access. The autographs (Rome, Museo Centrale del Risorgimento, fondo E.
  Nathan; for 11037 the edition used a copy) would show whether the error is Mazzini's or the 1940 printer's.
- 11039 groups g12 (wontin) and g13 (aeat) - blocker: needs-physical-access. Context: "the war changes from there to the
  ___ ___ and time"; no single-number change gives a clear word.
- Not in this target: 11035, 11036, 11038, 11041 (and, unchecked, 11042, 11050) use a third key (lines to IX, letters to
  46) - blocker: no-key-material. 11062 (vol. LXXXVII, 1868, to Giuseppe Nathan) seems to use the Byron key but has not
  been checked on the page images by us; left for a separate PR.

## Counting

Cipher words = the cipher groups as Mazzini divided them, split where one run of numbers covers two words (11047 "act a
failure", 11048 "and Janet"): 122. A word abbreviated by Mazzini (", etc.") is counted as read when every number gives
the letter he wrote; 36 of the 122 are such abbreviations. A stricter count that treats every abbreviation as a hole
would give 78 of 122 read (0.639); we report it here so the reviewer can choose: the edition's ", etc." shows the short form is the
writer's own, so the letters are not supplied by us.

## Checks

- `python3 replay.py --write`; `python3 docs/_replay.py mazzini1870 --check`: words 122, exact 110, marked 10, unmarked 0,
  unread 2: reproduces.
- `python3 control.py`: real keys read 110/110 checkable words; 2000 line-wise shuffles of the same keys (seed 1870): mean
  0.32, max 6. Held out (the eight letters other than 11047 and 11043, where Byron was first tried): 71 words, shuffled
  max 5.
- `docs/_check_profile.py`: valid. `docs/_check_terms.py`: 0. `docs/_check_reading.py`: last line in the PR.

## Who

William L. L. Williams V (williamsv) directed the work. The Gemini agent (Google) identified both key texts and made the
first transcriptions. Anthropic Claude Opus 5.5 (lead) transcribed every group from the page images, found the ten-line
numbering, swept the volume, and wrote this folder.
