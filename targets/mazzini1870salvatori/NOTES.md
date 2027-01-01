# Catalogue 11037: Giuseppe Mazzini to Aristide Salvatori, 14 March 1870

Status: 16 of 19 cipher words read with nothing supplied (3 holes, all from two misprints); 107 of 112 cipher numbers give
the reading's letter exactly (0.955, docs/_replay.py). One cipher word = one printed group. Read in part by the word count
(3 holes, one over the short-text floor of 2).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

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

- 11037 g01 `II.4.14.6.10.3.VLL.10.11.` - read: firen[ze]; checked: image, decode, transcription (second reader); page image pp. 40-42 (leaf = page + 13), zoomed; printed VLL. for VII. (a 7-line key has no line VLL).
- 11037 g06 `4.6.12.V.15.2.I.16., etc.` - read: friges.; checked: image, decode, transcription (second reader); page image pp. 40-42 (leaf = page + 13), zoomed; line II carried over from the group before.
- 11037 g15 `22.21.23.27.8.` - read: rossa; checked: image, decode, transcription (second reader); page image pp. 40-42 (leaf = page + 13), zoomed; line II carried over.
- 11037 g16 `13.1.7.12.5.4.` - read: p[rimo]; checked: image, decode, transcription (second reader); page image pp. 40-42 (leaf = page + 13), zoomed; printed digit 1 where the Roman I is needed (13 = p on line II, then I.7.12.5.4 = rimo).
- 11037 g17 `13.12.8.22., etc.` - read: pia[n].; checked: image, decode, transcription (second reader); page image pp. 40-42 (leaf = page + 13), zoomed; as printed, line II carries over from the misprinted group before (22 = r); with the Roman I restored, 22 = n.
Two readers: Claude's image transcription and the Gemini agent's agree group for group. No blind sheet: clean print.
- none other: every other group gives, with the key, a word that fits its sentence.

## Second copy (issue #4469, 27 December 2026)

Claude agents for Brice Dudout copied groups 1 to 7 from the image of p. 40 before they opened `key.tsv`. All 41 numbers and the Roman numerals agree, and the key gives the same output. They too read VLL. in g01, so the two numbers after it stay without a value. The letters of `key.tsv`, lines 1 to 7, agree with the verses quoted in it. They had seen a few lines of `profile.json` before. That order is their own statement; the time-stamp is not from outside. One model, one pass. No person looked at the image. Groups 8 to 19, with the holes g16 and g17, were not part of this check.

## Remaining gaps

- g01, g16, g17 - blocker: needs-physical-access. The edition used a copy held by the R. Commissione; that copy or the
  original would show whether VLL. and the digit 1 are the copyist's or the printer's.
- 11036 (VMMMMXCVIII, to Salvatori, [Genova], 25 Feb 1870, pp. 21-22), not in this target. Read in part on 26 Dec 2026 by
  Davide Caniatti (issue #4165) with another key, a page of Macchi's *Almanacco istorico d'Italia* for 1870: see
  `targets/mazzini1870salvatori_feb`.

## Escalation

Checklist (write-up, 17 Dec 2026):
- [x] siblings: 11036, the other letter to Salvatori in the volume, opened at the write-up: another key (Remaining
  gaps); the rest of the volume's cipher letters are in mazzini1870 and mazzini1870giarrizzo.
- [n/a] clear-pages: a printed edition of a copy; the clear text is the letter itself and the editors give no
  decipherment.
- [x] known-keys: the 19 groups decoded with Byron, Manzoni and Berchet (below).
- [x] print: the edition's footnotes, Cyphersolver issues and catalogue, web searches (as in mazzini1870/PRIOR_ART.md);
  Sinagra's pamphlet (online PDF) seen at the write-up: no Foscolo key, no reading of 11036 or 11037.
- [n/a] key-rebuild: the key is a published poem, fixed letter for letter; nothing to extend.
- [x] retry: the three holes retried with single-number changes (below).

Details:


- Single-number changes: each number of the three groups was replaced in turn by every line and position of the key.
  g01: VLL. -> VII. gives firenze (the only change giving a word; a seven-line key has no line VLL). g16: digit 1 -> Roman
  I gives primo, and then g17 carries line I and gives pian[o] (the o is Mazzini's ", etc." abbreviation, not a further gap). As printed, g17 gives piar; on its own, a one-number
  change gives pian or pier. For g01 and g16 no one-number change (line kept) gives an Italian word.
- Other keys: the 19 groups decoded with Byron (mazzini1870), Manzoni (mazzini1870giarrizzo) and Berchet's Clarina
  (mazzini1869clarina): no Italian.
- Other copies: none found online; the original is not located by the edition.

## Counting

One cipher word = one printed group (19). 8 groups carry ", etc."; 7 of the 16 read words are Mazzini's own abbreviations, counted as read when every number
gives the letter he wrote; treating them as holes would give 9 of 19.

## Checks

- `python3 replay.py --write`; `python3 docs/_replay.py mazzini1870salvatori --check`: words 19, exact 16: reproduces (every
  difference marked).
- `python3 control.py`: 16/16 checkable words; 2000 line-wise shuffles max 1.
- PR review of #2626 (maintainers, 17 Dec 2026): all 19 groups decoded with the reviewers' own script and copy of Dei
  Sepolcri vv. 1-7 give exactly decryption.txt, the two misprints included.
- `docs/_check_profile.py`: valid. `docs/_check_terms.py`: 0. `docs/_check_reading.py`: last line in the PR.

## Who

William L. L. Williams V (williamsv) directed the work. The Gemini agent (Google) identified the key text and made the
first transcription. Anthropic Claude Opus 5.5 (lead) transcribed every group from the page images and wrote this folder.
