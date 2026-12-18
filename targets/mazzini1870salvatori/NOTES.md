# Catalogue 11037: Giuseppe Mazzini to Aristide Salvatori, 14 March 1870

Status: 16 of 19 cipher words read with nothing supplied (3 holes, all from two misprints); 107 of 112 cipher numbers give
the reading's letter exactly (0.955, docs/_replay.py). One cipher word = one printed group. Read in part by the word count
(3 holes, one over the short-text floor of 2).

Split out of mazzini1870 at the maintainer's request (one folder per key): the nine letters to Sara Nathan use Byron and
stay there; this letter uses Foscolo.

## What it is

Mazzini, writing from Milan in March 1870 to Aristide Salvatori, sizes up the republicans of Florence for the rising he
was preparing: many returned exiles and Roman emigrants, but disorganised and without leaders (Frigesi and Riccit[...] are
dismissed as useless); a core of young men ready to act as soon as a rising starts elsewhere. Salvatori is to contact
Andrea Gianelli at via Porta Rossa 14, first floor, study the ground, and suggest how to disorganise the defence. The
edition prints the letter from a copy held by the R. Commissione (no autograph) and gives no decipherment.

## The system and the key

Mazzini's verse book cipher (as in mazzini1870 and mazzini1859_lugano): Roman numeral = line of a poem, Arabic numbers =
letters of that line, letters only; the line holds until the next Roman numeral. Key: Ugo Foscolo, Dei Sepolcri (1807),
verses 1-7 (KEY_TEXTS.md, key.tsv). Found by the Gemini agent by testing verse Mazzini quotes against the groups; checked
by Claude group by group on the page images with its own copy of the poem.

## Transcription doubts

Printed type (archive.org scrittieditiedin89mazz, pp. 40-42, page images at 1600 px). Each misprint is a hole; none was
changed to make the word.

- 11037 g01 `II.4.14.6.10.3.VLL.10.11.` - read: firen[ze]; checked: page image pp. 40-42 (leaf = page + 13), zoomed; printed VLL. for VII. (a 7-line key has no line VLL).
- 11037 g06 `4.6.12.V.15.2.I.16., etc.` - read: friges.; checked: page image pp. 40-42 (leaf = page + 13), zoomed; line II carried over from the group before.
- 11037 g15 `22.21.23.27.8.` - read: rossa; checked: page image pp. 40-42 (leaf = page + 13), zoomed; line II carried over.
- 11037 g16 `13.1.7.12.5.4.` - read: p[rimo]; checked: page image pp. 40-42 (leaf = page + 13), zoomed; printed digit 1 where the Roman I is needed (13 = p on line II, then I.7.12.5.4 = rimo).
- 11037 g17 `13.12.8.22., etc.` - read: pia[n].; checked: page image pp. 40-42 (leaf = page + 13), zoomed; as printed, line II carries over from the misprinted group before (22 = r); with the Roman I restored, 22 = n.
- Two readers: Claude's image transcription and the Gemini agent's agree group for group. No blind sheet: clean print.
- none other.

## Remaining gaps

- g01, g16, g17 - blocker: needs-physical-access. The edition used a copy held by the R. Commissione; that copy or the
  original would show whether VLL. and the digit 1 are the copyist's or the printer's.

## Escalation

- Single-number changes: each number of the three groups was replaced in turn by every line and position of the key.
  g01: VLL. -> VII. gives firenze (the only change giving a word; a seven-line key has no line VLL). g16: digit 1 -> Roman
  I gives primo, and then g17 carries line I and gives pian[o]. As printed, g17 gives piar; on its own, a one-number
  change gives pian or pier. For g01 and g16 no one-number change (line kept) gives an Italian word.
- Other keys: the 19 groups decoded with Byron (mazzini1870), Manzoni (mazzini1870giarrizzo) and Berchet's Clarina
  (mazzini1869clarina): no Italian.
- Other copies: none found online; the original is not located by the edition.

## Counting

One cipher word = one printed group (19). 7 are Mazzini's own ", etc." abbreviations, counted as read when every number
gives the letter he wrote; treating them as holes would give 9 of 19.

## Checks

- `python3 replay.py --write`; `python3 docs/_replay.py mazzini1870salvatori --check`: words 19, exact 16: reproduces (every
  difference marked).
- `python3 control.py`: 16/16 checkable words; 2000 line-wise shuffles max 1.
- `docs/_check_profile.py`: valid. `docs/_check_terms.py`: 0. `docs/_check_reading.py`: last line in the PR.

## Who

William L. L. Williams V (williamsv) directed the work. The Gemini agent (Google) identified the key text and made the
first transcription. Anthropic Claude Opus 5.5 (lead) transcribed every group from the page images and wrote this folder.
