# Marquês de Sande's papers, ANTT Luís de Miranda Pereira liv. 1: cipher B, letters from Rome, 1664

Status: in progress (1 Jan 2027). Letter table known from glosses of the time. In the 16 runs transcribed here 21 of 25 words are read, but
most of the cipher is not transcribed, so the letters as a whole are not read. Next step: transcribe the other runs of m0059-m0062.

Catalogue 390. Cipher A of the same volume has another key and is `targets/sande1660/`. The two were one folder until 1 Jan 2027; they
are apart now because a folder holds one key. WAINUT (https://github.com/WAINUTAI) found both ciphers in October 2026 (PR #124). Andrew Beling with AI agents
transcribed the glossed runs and made the table in November 2026 (PR #447).

## The document

- ANTT, Luís de Miranda Pereira, liv. 1 (PT/TT/LMP/0001), DigitArq
  [7d037cd7783448dfb5fa761cf9301aa5](https://digitarq.arquivos.pt/documentDetails/7d037cd7783448dfb5fa761cf9301aa5), scans m0059-m0063.
  Portuguese in clear with cipher runs inside it. m0063 ends "Roma em 21 de Janeiro de 1664".
- The survey of October 2026 named more scans as possible cipher B: m0055-56, m0065, m0069-75, m0098, m0113, m0116-117, m0170. We have looked at m0055-56 and
  m0065 since and saw no cipher runs of this kind there. The others are not looked at again. m0069-75 are letters from The Hague,
  not Rome.
- A reader of the period wrote the plain words over or beside most runs on m0063 and some on m0062. So part of this cipher was read in its own time.

## The cipher

One number for one letter, several numbers for most letters; doubled letters written once; groups of 9xx at the ends of runs stand for no letter.
`key.txt` is the table; `table.py` builds it from the glosses and tests it (`table.txt`): 26 groups for 18 letters, no conflict; 48 of the 53 groups of six
glossed runs on m0062, read after the table was made, are in it and all 48 agree. 60 = t comes from the m0062 glosses; the unglossed run R1 then reads "ministros".

## The count

`python3 count.py` (writes `words.tsv`): 133 letter groups, 25 words, **21 read (84%)**; 19 without the two words that hold a blotted sign. Most of these words were already
written out by the period reader, and the table was made from them, so this is no measure of a new reading.
It covers only the 16 runs in this folder. A provisional look at m0059-m0061 finds over 400 more letter groups there, so these runs are at most about a quarter of cipher B.
`fraction_read` 0.19 in profile.json is an estimate for the whole from these two figures.

Independent AI check of the runs: none yet; one AI reader. No person has compared the readings with the scans.

## The earlier notes (October and November 2026, moved from `targets/sande1660/NOTES.md`)

- Numerical: two-digit multiples of 5 (10, 25, 30 … 95), small numbers (12, 13, 14, 18, 24, 37), three-digit groups
  (120, 200, 204, 325, 330, 400, 405, 570) and 9xx groups (900-912) closing each cipher passage (end marks or nulls).
- Glosses of the time on m0063 over some groups, for example "do Cardeal" over 70.14.40.12.95, "da Casa" over
  70.14.10.12.10.204.907, "ninguem" by 45.30.45.18.25.80.45.13.912, "nosso" over 405.
- The groups do not line up one-to-one with letters (nine groups for "ninguem"), so the system is probably syllabic or
  homophonic with nulls. Not attacked. This part was not re-checked by the second reader.
- 12 Nov 2026 (Andrew Beling with AI agents): the groups line up one to one with letters ("ninguem" is spelled "ninguens"): a
  homophonic letter substitution with 9xx end marks. Table from the m0063 glosses in `table.txt`.

## Transcription doubts

- 204* (m0063 R3, "cardeal") - read: a; checked: image, decode; under a blot, settled by the gloss "do Cardeal"
- 14 (m0062 H4, "protector") - read: o; checked: image, decode; under a blot, settled by the gloss "protector"
- 28 (m0063 R8, "hum") - read: u; checked: image, decode; could be 25, which is also u
- 33* (m0062 H2, "penetrar") - read: not read; checked: image, decode; 33, 330 or 33.4; the gloss wants e
- 3* (m0062 H6, "mercancia") - read: not read; checked: image, decode; cut at the edge; the gloss wants i, which 30 would give

## Remaining gaps

- The other runs of m0059-m0062 - blocker: workable. To be transcribed twice and read with the table.
- Numbers without a value (65, 200 and others on the untranscribed pages) and the drawn signs for persons - blocker: open-codes.
- Writer and addressee - blocker: workable. The close of m0060 and the letters around it have not been worked through here.
- m0098, m0113, m0116-117 and m0170, named as possible cipher B - blocker: workable. To be looked at again.

## Files

- `m0063_runs.txt`, `m0062_runs.txt`: the runs and their glosses. `key.txt`: the table. `table.py`, `table.txt`: how it was made and tested.
- `count.py`, `words.tsv`: the word count.
