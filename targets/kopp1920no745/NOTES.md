# Berlin to Moscow, SALAMBO radiogram 745, 15 December 1920, in Russian: Nikolaev to Liubovich on radio valves and a Siemens printer

Status: in progress. Key recovered; read in part: 43 of 89 words as received (48.3%), 43 corrected, 3 unread. Submitted in issue #4403 and this pull request; the reviewer's checks and the write-up are still to come.

## The document

Catalogue 11233. Central Military Archive, Warsaw (CAW-WBH), Polish High Command Division II, I.301.8.660, part 6, PDF pp. 55, 56 (upper half); Toruń 5231 / Berlin 210 W129. A Polish intercept on the printed *Radjotelegram* form, received by Grajkowski. Clear heading
"nr 210 berlin w 129 16/12 – tschitscherin moskwa – funkspruch nr 745 vom 15 dezember 1920 salambo vosem schest nue vosem stop"; the cipher closes "oarhv cao 8760 kopp ar". Four groups written twice at a line break on p. 56 are counted once. The figures 8760 in the close are not explained.

598 letters stand on the sheets; the key needs 608: two whole groups of five lost in reception, fitted at stream positions 480 and 550. The lost letters stand as `?`.

Transcription A was made from the full-resolution page images inside the archive's PDF; pass B was made afterwards by a
second reader from the same images, blind to A and to any decryption. They differ at 64 letters. Both are in
`transcription.tsv`; the `used` column is the text the key is applied to.

## Key

`key.json`. Single ragged columnar transposition, width 20, 608 cells; the first (608 mod 20) columns
are one row longer. Columns in sending order, from 1: `9 17 14 6 15 19 5 10 12 2 11 16 18 4 7 8 13 20 1 3`.

New: none of the 72,287 integer lists in the repository's JSON files matches this width-20 order (checked 27 Dec 2026).

## How it was found, and controls

Widths 10-36 annealed (swap, block-move, shift and rotation moves; whole lost groups allowed to float), scored with a
four-gram model of Russian in this transliteration built from `targets/stomoniakov1921/ru_wiki_corpus.txt.gz` and other
1919-21 decryptions (neither of these messages in it). Width 20 stood far above every other width. On the held-out
neighbour kopp1920no764 the same solver recovers the published order in under two seconds.

Controls on the final transcription: score -0.391 a letter; 1,000 random orders best -1.648 (z = 17.7);
1,000 letter-shuffled texts best -1.681. The corrected letters spread evenly over columns and rows. `decode.py`
applies the key and recounts `reading.tsv`.

## Reading

`reading.md` (Russian) and `translation.md` (English). In Russian. Nikolaev to A. M. Liubovich of the Narkompochtel: why was "MHK" not heard at the agreed time; radio equipment in Germany is incredibly dear and needs a 50% advance; Russia must at any cost set up its own production, above all of high-power valves; Siemens has a new high-speed printing apparatus, of which a pair might be ordered; he will bring the drawings and has visited the factories.

Counting rule: a word is received (L, or S for a stop) when every letter is given by pass A or pass B or is settled on
the scan (see below); otherwise corrected (R) or unread (U). The x markers (M) are not counted.

## Transcription doubts

- In this hand a straight descender is **q** and a looped one **g**. Groups both transcriptions read with *g* are *qaqhs*, *qolde*, *qoqsr*, *eqomi* on the scan; this gives *bolqshoi*, *zdesq*, *estq*, *zakazatq*, *pokupatq*.
- *vo chto by to ni stalo* needs two adjacent letters read in reverse order (*nsi* for *nis*).
- *bolqshie nadejdy mestnymi* needs five single-letter changes and fills two lost letters.
- The spelt indicator *vosem schest nue vosem* (8608) ends in 608, the cell count the solve needs. Kopp's no. 577 has a four-figure indicator 8203 with a width-19 order, so the leading 8 is not read as a key number.

## Remaining gaps

- *mhk*: all three letters clear on the sheet; probably a call sign (blocker: workable for a reader of period Russian; no further copy of the message is known)
- 19 letters after *neveroiatno*; the best fit, *dorogi stp pri zakazah* ("dear; stop; for orders"), needs six changes and is not counted (blocker: workable for a reader of period Russian; no further copy of the message is known)
- *zapduiaw* before *zakazatq paru*: eight letters, all clearly written; unresolved (blocker: workable for a reader of period Russian; no further copy of the message is known)
- 43 corrected words: reconstructions that fit the letters and the context; a reader of Russian of the period should check them (workable).

## Escalation

- Siblings: Kopp's other SALAMBO dispatches of December 1920 in the same file were checked for a second copy; none found.
- Known keys: all JSON key files in the repository were compared with the order (72,287 integer lists).
- Print: a web search found no published text. *Dokumenty vneshnei politiki SSSR* III (1959) was not checked page by page, nor B. Nowak's study of Kopp's reports.
- Retry: the unread pieces were tried against the scan and against the Russian model with the order fixed; no reading reached the bar.

## Credit

Mark Vladimir Prizmic, with Claude: transcriptions, column order, reading and translation (issue #4403; paper https://doi.org/10.5281/zenodo.25676498, CC BY 4.0).

Daniel Bourdeau: catalogue 11233.
