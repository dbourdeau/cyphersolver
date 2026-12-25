# caracena1664: Philip IV to the marqués de Caracena on the Diet of Regensburg, Madrid, 17 January 1664 (AHNOB FRIAS,C.81,D.23-49; lead 3989): key rebuilt from the decipherments of the time

Status: no write-up. Solved at the time. Both cipher letters have the decipherment of the time in the same item (81/35 and 81/37). The text is the clerk's. New here: the key, which was not published, rebuilt from 81/34 and 81/35. A held-out test on the short letter 81/36 **failed**: 0.624 of the letters, against a bar of 0.85. The best of 200 shuffled keys scored 0.256. The key is proposed, not validated.

Contributed by Brice Dudout (L'Europe chiffrée), 22 Dec 2026, with Claude agents. Lead 3989 was filed by us as a pointer on 4 Dec 2026 (#1251). Images: PARES 3965987, Ministerio de Cultura, Archivo Histórico de la Nobleza, FRIAS,C.81,D.23-49. None is included.

## Documents

| Piece (pencil number) | PARES image | Content | Role |
|---|---|---|---|
| 81/34 | 23-24 | Philip IV to Caracena, Madrid 17 Jan 1664, countersigned Blasco de Loyola. Three lines in clear, then 43 lines of cipher (about 960 signs) | learning |
| 81/35 | 26-27 | decipherment of the time: the contingent of the Burgundian Circle | learning |
| 81/36 | 28 | Philip IV to Caracena, same date. "Os ordeno" in clear, then 6 lines of cipher (about 120 signs) | held-out test |
| 81/37 | 30 | decipherment of the time: Stockmans to stay at the Diet after Lisola's arrival | held-out test |

## The cipher

It is a Spanish royal cipher of the 1660s. Numbers stand for letters or syllables (12 n, 93 s, 16 and 92 r, 43 lo, 60 ra, 71 te). Underlined capitals stand for syllables of one consonant and a vowel (L_ co, Y_ ci, M_ cu, E_ bu, P_ di, V_ fi, O_ de). Two-letter groups stand for other syllables (le en, fe es, ce el, lo on, fi is). The sign § is *que*. Longer lower-case groups and three-digit numbers are words: pof *provincias*, der *diligencias*, suf *seguridad*, 155 *razon*, 164 *tratado*. The large sign 2+ opens each cipher passage and has no value. Struck signs are left out.

The first break came by hand. *circulo Burgondico* occurs three times in the clear, and the cipher has a matching run each time: `Y_ 92|16 M_ 43 E_ 92|16 29 12 P_ L_` = ci-r-cu-lo bu-r-go-n-di-co. *finanças* (`V_ 50 12 107 93`) and *de pagar* (`O_ 55 25 92`) then fixed the start. `verification/seed.tsv` lists those 34 values and 26 more from a second round. The rest came from an iterated alignment (`verification/em.py`): a value enters the key when a sign has at least two cases and at least 60% of them give it. Single cases read off the alignment are marked as such in `key.tsv`.

## Test

`verification/PROTOCOL-fr.md` (in French) was written and hashed before any alignment (SHA-256 3201afb7...). At that time the cipher 81/36 had been seen and its clear 81/37 had not. The key was frozen first, then 81/36 was decoded. Only then was the clear 81/37 opened and transcribed (`verification/FREEZE1.sha256`).

| | Agreement with 81/37 (letters) |
|---|---|
| key.tsv, frozen | **0.624** (bar 0.85: fail) |
| 200 shuffled keys | best 0.256, mean 0.185 |

The key is right where it has values. The margin over the shuffled keys is 0.37, and the decode reads *... mandeis ... que no se retire ... parte de la [Dieta] de Ratis[bo]na ... el baron de [Li]sola ... le prebendreis que continu[e] en ... su ... como lo mues[t]ra dessear el ar[co]bispo de [Sa]lsbur[g] ... ser su presencia*. The test fails because the short letter uses about 20 signs that do not occur in 81/34: 459, 79, 52, 30, 35, 97, 108, 83, 159, 158, 198, dar, oy, bef, if, r+, a+ and the capital D_. Their values would be words such as *consejero Stockmans*, *dieta imperial*, *aunque haya llegado*, *todo el tiempo* and *necesario*. None was added after the test.

Departures from the protocol: the hashes stayed on this machine; the author had looked at 81/34, 81/35 and the cipher 81/36 before writing the protocol.

## Transcription

Two Claude Opus agents transcribed the three cipher pages without seeing the clear pages (`verification/readerA.txt`, `readerB.txt`). Reader B is the base. The two readings agree on 936 of about 960 signs of 81/34. No person has checked the signs.

## The decipherment of the time is not word for word

On page 1, line 15, the cipher reads mechanically *el repartimiento i la coleccion de la contribucion en el circulo Burgondico*. The clerk wrote *la misma forma en el circulo Burgondico*. That stretch of the alignment is therefore loose, and values taken from it were not used unless other cases confirmed them.

## Prior work

Searched on 22 Dec 2026:
- This repository: targets, `catalogue.json` and `research/leads.json` (lead 3989 is our pointer; catalogue 732 is the 1660 letters, D.105-137), and open and closed PRs and issues for Caracena, FRIAS C.81 and 3965987. The only hits were #179 (brackxm, the 1660 letters with their decipherments) and #1251 (our pointers).
- Cryptiana, `spanish4.htm`: Caracena appears only as an entry (318) in the nomenclator of another cipher, Cp.64, for Don Fernando de Faro (1656-59).
- Not searched: DECODE and printed editions.

## Remaining gaps

- About 20 signs of 81/36 have no value. Blocker: workable, from other letters to Caracena of 1662-64 in this cipher.
- The key is not validated: the held-out test failed. Blocker: workable, with a longer held-out letter.
- No person has checked the signs. Blocker: not attempted.

## Escalation

- [x] clear-pages: 81/35 and 81/37 transcribed
- [ ] siblings: the 1660 letters (D.105-137) look like another cipher (syllable letters such as *ne ha bo*); not compared
- [ ] known-keys: no published key of this cipher found
- [ ] print: not searched

## Files

`verification/` holds the two blind transcriptions, the hand seeds, the alignment and measuring scripts, and the frozen key (a copy of `key.tsv`). Run `python verification/measure.py` to repeat the test. `common.py` had its path made relative after the freeze, and trailing spaces were removed from `common.py`, `measure.py` and `seed.tsv`. Their hashes therefore differ from `FREEZE1.sha256`; the result is the same.

## A second test, also failed

A second, independent attempt by another AI agent also failed its registered test: 0.654 on page 2 of 81/34 (control 0.292; bar 0.85), and 0.610 on 81/36, reported only (control 0.258). Its protocol let image 26 show the clear text of the first three and a half lines of that page; with that limit corrected after the fact and the key unchanged it gives 0.762, still under the bar. That attempt and its key are not in this folder.
