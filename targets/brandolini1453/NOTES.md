# Tiberto Brandolini to Francesco Sforza, ten cipher letters from Fossa, January-February 1453 (ASMi cart. 1597 no. 122, cart. 1598 nos. 28-32, 40, 41, 43, 44)

Status: read in part, open avenues. Eight of the ten letters are read; R5504 (92.8%) and R5502 (94.7%) are read in part. Page: `docs/brandolini1453.html`.
Key state: recovered from ciphertext-only (nine letters, 8 Dec 2026), then confirmed by the key sheet of the time (31 Dec 2026). R5422 was read with that sheet.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Catalogue 2630 (family C of 1311). R5422 was in catalogue 2405 until 31 Dec 2026: same key, so it belongs here.
The texts of record are the transcriptions, readings and translations of Mikael Hammarlind (issues #5622-#5668, 31 Dec 2026, CC BY 4.0).

## The letters

Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, seen through DECODE (login needed; status N/A, no metadata). The day is read in the
cipher; no year is written. Words are cipher words; a corrected, supplied, doubtful or left-out word is a hole (`count_words.py`, `counts.json`).

| DECODE | cart., no. | pages | date | signs | exact words | share | state | issue |
|---|---|---|---|---|---|---|---|---|
| R5505 | 1598, 31 | 2 | 3 January | 3,459 | 783 of 810 | 96.7% | read | #5668 |
| R5503 | 1598, 29 | 1 | 5 January | 1,607 | 337 of 343 | 98.3% | read | #5633 |
| R5506 | 1598, 32 | 2 | 7 January | 1,958 | 413 of 433 | 95.4% | read | #5648 |
| R5504 | 1598, 30 | 2 | 18 January | 4,682 | 930 of 1,002 | 92.8% | read in part | #5664 |
| R5502 | 1598, 28 | 1 | 22 January | 2,234 | 430 of 454 | 94.7% | read in part | #5652 |
| R5514 | 1598, 40 | 1 | 30 January | 1,852 | 392 of 402 | 97.5% | read | #5641 |
| R5517 | 1598, 43 | 1 | 5 February | 1,661 | 320 of 328 | 97.6% | read | #5625 |
| R5422 | 1597, 122 | 1 | 6 February | 924 | 174 of 180 | 96.7% | read | #5622 |
| R5515 | 1598, 41 | 1 | 13 February | 1,742 | 343 of 356 | 96.3% | read | #5636 |
| R5518 | 1598, 44 | 1 | 27 February | 568 | 100 of 103 | 97.1% | read | #5631 |
| all | | 13 | | 20,687 | 4,222 of 4,411 | 95.7% | | |

The contributor's own figures differ by a few words, because word signs, joined words and left-out signs are divided in another way: R5505 789 of 816,
R5503 347 of 353, R5506 415 of 433, R5504 934 of 997, R5502 438 of 456, R5514 393 of 403 (97.5%, his correction of an earlier 98.5%), R5517 328 of 335,
R5422 175 of 181, R5515 343 of 356, R5518 100 of 103.

Three dates of our December reading were wrong or open: R5504 is of the 18th (not the 10th; the blind copy agrees), R5503 of the 5th and R5502 of the 22nd.

## Sources of the files

- R5422, R5503, R5504, R5514, R5515, R5517: the newest Zenodo version of each package on 31 Dec 2026 (25830282, 25831166, 25835953, 25837952 = version 3,
  25837947 = version 2, 25830723). The checksums in the packages hold. Transcription and key are the same as in the issues, except R5514.
- R5514: in version 1 (still printed in issue #5641) the word sign in L03 was the Signoria of Florence. Version 2 has the king of Aragon. The sign of
  Florence does not occur in R5514 (his correction in #5648).
- R5502, R5505, R5506, R5518: no Zenodo record found; from the issues. In R5502 the two signs that he corrected after Dudout's check are put in (L34 *subito*,
  L41 *ianuarii*); he has not posted the corrected file.
- Changes made here, each noted in the reading: signs that a reading left out without a mark are marked `<·: ...>` and are holes; R5502 L28 has the spelling of the
  key, *executione*; R5506 *ianuari*; R5505 M11-M12 `<non: nnon>` takes both *nn* and *on*.

## Writer, recipient, date

Tiberto Brandolini signs in cipher, with his name or with his sign, a looped M. He was a condottiere, captain of Venice until 4 Nov 1452, and went over to
Francesco Sforza in mid-December 1452, taking refuge at the Mirandola; arrested 21-22 April 1462, died September 1462 (DBI 14, 1972, P. Partner).
R5505 opens "on New Year's day I reached the territory of la Mirandola". With the date of the key, 21 December 1452, this gives 1453. Sforza is not named
in the text of the letters; by Dudout's copy (`dudout/r5505-p2-3112/README.md`) the outer side of R5505 has an address in clear, "[Fr]ancisco Sfortie vicecomiti [...] ac Cremone domino". "Fossa" may be the village near the Mirandola: not checked. The names below are not checked in outside sources either: conte Iacomo (probably Jacopo
Piccinino), Sigismondo Pandolfo (Malatesta), messer Santi (probably Sante Bentivoglio), Malvecci (the Malvezzi), messer Manfredo da Corezo (Correggio), Andrea
Gualengo, Iacomo Antonio Marcello, Ghirardo Dandolo, Iacomo Loredan, Galaotto da Canedolo, Francesco Zorzo, Guido Benzone.

## The key

`key_sheet.tsv`, 84 rows: the key rows of the ten issues in one table. No row contradicts another. The sheet is in Cremona, Biblioteca Statale, ms. Albertoni 97, a
register of keys of the Milan chancery (DECODE R2853, image P58, right page): "Cum d. T. ex Cremona xxi decembr. 1452". We did not see it; it needs a DECODE login.
- Letters: one to three signs each in these ten letters. Signs for double letters (ss, nn, tt, cc, rr, ff, pp, uu, mm).
- Word signs: *che, con, et, non, perche, como, quanto, tanto, qui, quando, pratica, denari, cavalli, fanti*.
- Names: Venice, the Signoria of Venice, the Signoria of Florence, the king of Aragon, the duke of Modena, the marquis of Mantua, Bologna, the Pope, Sigismondo
  Pandolfo, Tiberto Brandolini himself.
- Nulls: about a dozen signs, and the clear words *quando* and *benche*.
- What stands between a six-armed star and a T-shape with three rings means nothing. 1,126 of the 20,687 signs are cancelled in this way.
- `p` without a bar is not on the sheet. The contributor takes it as *l* (two words in R5517; in R5422 the word stays a hole).

**The sheet and the letters belong together.** R5503: "El segno sotto scritto et seperato importa lo nome mio: fatilo notare su la cifra" (the sign below, standing
apart, means my name: have it noted on the cipher). Below the date stands the looped M. On the sheet the same sign is the last entry, after the closing rule, by the
contributor's report. He infers that it was added on this request; ink and hand were not examined.

**Lone stars and rings.** In R5502, R5504, R5505 and R5506 he takes some stars and rings as single nulls (`*0`, `A0`), against the rule of the sheet, because the rule would cancel good text.
`python replay.py --rule` applies the rule without exception: R5504 loses about 240 letters (L11-L16), R5506 two passages (*chi* in L21, *me pare possere credere habia animo
farme ancora pezo. Un|de* in P01-P02); in R5502 and R5505 no word of the reading is lost. In R5518 the last star has no ring and is taken to cancel to the end.
He has announced decryptions with the rule alone; they are not posted yet.

## How the key was recovered (November-December 2026)

The full log is in `superseded_2026-12-08/NOTES_2026-12-18.md` and, for the first days, in `../sforza1598/NOTES.md` (family C).
1. 14 Nov: CTTS (George Lasry's homophonic solver, run headless) recovered the letter key from the ciphertext of R5518 alone (ratio 1.55 against shuffled).
2. 14-15 Nov: the key, fitted on R5518 and R5514 and corrected by hand, decrypted the other letters out of sample: 40-47% of their letters in dictionary words, 10-23% for shuffled signs.
3. 7-8 Dec: three reading passes against the images; word signs *che, con, como* and nulls found; 64.7% of the letters read. The sheets of cart. 1597 and 1598 did not match; Albertoni 97 was not among those compared.
4. prabal-rje recovered a key independently (pull request 825, 19 Nov 2026), and a partial key and reading of R5422 (issue #2103, 12 Dec 2026).
5. 18 Dec: Jakub Frąckiewicz corrected a sign in R5505 (p. 2, l. 1; issue #2687): "da mi Iacomo da Cesena". The new transcription has it too.
6. 31 Dec: Brice Dudout noticed that R5422 agrees with the key of this folder (issue #5599, below his own threshold). Mikael Hammarlind found the sheet and read the ten letters with it.

## Checks

- **Replay.** `python docs/_replay.py brandolini1453`: every difference between key and readings is marked.
- **The December reading.** It was made from another transcription and without the sheet. Of the letters it counted as read, these shares stand in the new key output in the same order:
  R5505 97.0%, R5503 98.2%, R5506 97.2%, R5504 95.7%, R5502 95.9%, R5514 97.7%, R5517 96.2%, R5515 96.4%, R5518 95.0%. For keys with shuffled values the review found at most 27%.
- **Blind copies** (`dudout/`, pull requests 5659, 5662, 5669, 5670): R5504 and R5505, two copyists and an arbiter for each page. They are checks, not a second text of record, and their counts do
  not enter the state. Decoded with one key they agree with Hammarlind's signs in 93.8% and 96.3% of the letters (R5504 p. 1 and p. 2) and 96.2% and 96.0% (R5505; page 1 after a relabelling of *m* made
  after the measure). Dudout reports a blind check of R5502 too (0.910 on held-out lines); its files are not in the repository.
- **Statistics.** `python docs/_validate.py brandolini1453`: -2.063 a letter, best random key -3.504, best key fitted to shuffled signs -3.029: pass.
- **Not checked:** no image of a letter or of the sheet was opened for this round. The new transcriptions are not blind. No person is known to have checked the text. Printed editions were not searched for R5422.

## Transcription doubts

- `Q3 t s` (R5505 M11-M12) - read: *non* (Hammarlind) or *Si*, *et* (Dudout, blind); checked: image (by both contributors, not here), decode, transcription; unresolved, and it turns the answer from no to yes. The words that follow seem to fit *si*
- `(+)` ring with a cross (R5505 M11) - read: hole; checked: image (by both contributors, not here), decode, transcription; perhaps the sheet's *Federicus de Urbino*; unresolved
- R5504 L26 - read: *oglia* (Hammarlind), *taglia* (Dudout, blind); checked: image (by both contributors, not here), decode, transcription; "li metteno taglia" gives the better sense; unresolved
- R5504 P11 - read: *conrizano* / *drizano*; checked: image (by both contributors, not here), decode, transcription; unresolved, *drizano* gives the better sense
- R5504 P16-P17 - read: *in che anci* / *inanci*; checked: image (by both contributors, not here), decode, transcription; unresolved
- R5504 P18-P19 - read: *do?io* and *auittare* / *dotio* and *auisare*; checked: image (by both contributors, not here), decode, transcription; unresolved
- R5506 L10 *gmarche se* - read: *Marche se(?)*; checked: image (by the contributor, not here), decode; the review suggests *marchese de Cotrona* from the sense only; unresolved
- `h` / `t`, `+`, `4` (all letters) - read: i / o, a, i; checked: image (by the contributor, not here), decode, transcription (R5504, R5505); the shapes are close on the scans, and some were settled by the sense (his notes)
- R5502 L25 `2 6 O b s 2 4 s` - read: *eoftnein*; checked: image (by the contributor, not here), decode; not explained

## Remaining gaps

- R5504: 72 holes in torn and folded places and in passages that do not hold (L34, M24-M29), and the five places where the blind copy differs - blocker: workable; both contributors have to compare the image there; what is torn is lost
- R5502: signs the reading leaves out (*ee* L09, one sign L17, *u?* L35), the margin words *del voglia*, the run *eoftnein* - blocker: workable; asked of the contributor (issue #5652); the torn foot is lost
- R5505 M11-M12, yes or no, and the ring with a cross - blocker: workable; the image and the sheet decide
- scattered holes of the other seven letters - blocker: illegible; blots, paper loss and look-alike signs, marked in each reading

## Escalation

- [x] siblings: R5422 found and added (31 Dec 2026). No other letter in this key among the 110 letters of cart. 1598 (`../sforza1598/split1311.py`)
- [x] clear-pages: the clear leaves of cart. 1598 checked in November; none is a decipherment of these letters
- [x] known-keys: matched on 31 Dec 2026: Albertoni 97, "Cum d. T. ex Cremona xxi decembr. 1452" (DECODE R2853 P58). The sheets of cart. 1597 and 1598 had given nothing
- [x] print: DBI entry read; no edition or calendar of the nine letters found. For R5422 one web search only
- [x] key-rebuild: the key of the sheet, one table for ten letters
- [ ] retry: the places under "Transcription doubts" on the image; decryptions with the rule of the sheet alone (announced by the contributor)

## Files

`key_sheet.tsv`; `transcription_`, `decryption_`, `reading_`, `translation_` for each record; `replay.py`, `count_words.py`, `counts.json`, `validation.tsv`; `dudout/` (blind copies);
`superseded_2026-12-08/` (key, transcriptions and readings before the sheet was known); `passes/` and `work/` (reading passes and scripts of December).

## Credit

Mikael Hammarlind, with Claude (key sheet matched, transcriptions, readings, translations); Brice Dudout, with Claude agents (blind copies, the hint on R5422, two corrections in R5502); prabal-rje (independent
key, first work on R5422); Jakub Frąckiewicz (correction in R5505); this project (first key from the ciphertext, first reading of nine letters, writer and dates).
