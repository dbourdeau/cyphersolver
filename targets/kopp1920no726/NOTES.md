# Berlin to Moscow, SALAMBO radiogram 726, 13 December 1920, in Russian: Cherniak on the worker Gross and the visitor "Kom"

Status: in progress. Key recovered; read in part: 61 of 96 words as received (63.5%), 32 corrected, 3 unread. Submitted in issue #4403 and this pull request; the reviewer's checks and the write-up are still to come.

## The document

Catalogue 6724. Central Military Archive, Warsaw (CAW-WBH), Polish High Command Division II, I.301.8.660, part 6, PDF pp. 41 (lower half), 42, 43; Toruń 5762 / Berlin 183. A Polish intercept on the printed *Radjotelegram* form, received by Grajkowski. Clear heading
"nr 183 berlin w 134 – tschitscherin moskau – funkspruch nr 726 vom 13 dezember 1920 salambo deviat nue piat vosem tri stop"; the cipher closes "oio ---- kopp ar". Two groups the operator wrote twice ("ixsla exlli", "otatj mssno") are counted once.

578 letters stand on the sheets; the key needs 583: one whole group of five lost in reception, fitted at stream position 25 (after the third group of the first full line). The lost letters stand as `?`.

Transcription A was made from the full-resolution page images inside the archive's PDF; pass B was made afterwards by a
second reader from the same images, blind to A and to any decryption. They differ at 99 letters. Both are in
`transcription.tsv`; the `used` column is the text the key is applied to.

## Key

`key.json`. Single ragged columnar transposition, width 23, 583 cells; the first (583 mod 23) columns
are one row longer. Columns in sending order, from 1: `4 1 7 19 2 8 11 18 12 5 14 17 13 20 22 15 23 3 6 9 10 16 21`.

Identical in all 23 positions to the key-90 order of Kopp's no. 673 (`targets/kopp1920/frozen/key.json`, catalogue 6645, indicator 90749), recovered by Craig Vander Galien. The order here was found from the ciphertext alone before that file was noticed; the key is his.

## How it was found, and controls

Widths 10-36 annealed (swap, block-move, shift and rotation moves; whole lost groups allowed to float), scored with a
four-gram model of Russian in this transliteration built from `targets/stomoniakov1921/ru_wiki_corpus.txt.gz` and other
1919-21 decryptions (neither of these messages in it). Width 23 stood far above every other width. On the held-out
neighbour kopp1920no764 the same solver recovers the published order in under two seconds.

Controls on the final transcription: score -0.470 a letter; 1,000 random orders best -1.650 (z = 17.4);
1,000 letter-shuffled texts best -1.670. The corrected letters spread evenly over columns and rows. `decode.py`
applies the key and recounts `reading.tsv`.

## Reading

`reading.md` (Russian) and `translation.md` (English). In Russian. Cherniak to the Revvoensovet: the worker Gross, who holds a Revvoensovet mandate and means to go to Poland, wants 30,000 German marks; Vanini, lately from Moscow, does not consider him fully trustworthy; Moscow is asked to make enquiries and answer through the Narkomindel. A second paragraph reports a visitor with a valid password, also called "Kom", whom Moscow never announced.

Counting rule: a word is received (L, or S for a stop) when every letter is given by pass A or pass B or is settled on
the scan (see below); otherwise corrected (R) or unread (U). The x markers (M) are not counted.

## Transcription doubts

- *naladil aparat i hotel* rests on grammar and context; the letter model does not prefer it. Probable, not certain.
- p. 41: the six-stroke group read "aesaiv" by pass A and "alsair" by pass B is **psaiv** on the scan; it gives five words their letters (*prosim*, *rasporiajeniw*, *tysiach*, *telegrafiruite*, *li vozmojnym*).
- Eight letters are counted as received because the sheet supports them: five unlooped *c* that the transcriptions read as *e*, one undotted minim read as *c*, and two where the operator's repeat of the group shows the letter (*ixsld*, *msnno*).
- 23 corrected letters are written plainly as transcribed (every *t* for *p*, every letter that should be *h*, most *v*/*o*): enciphering or transmission errors, kept as corrections.
- *Narkominodel* for Narkomindel: the i for e is plain on the sheet.

## Remaining gaps

- the letter lost in reception before *revvoensovet* (with the four others of that group) (blocker: never received; no other copy of the message is known)
- the addressee *skipeku*, seven letters, probably a name in the dative (blocker: workable for a reader of period Russian; no further copy of the message is known)
- the visitor's name *bre[b/h]ep* (perhaps Brener) (blocker: workable for a reader of period Russian; no further copy of the message is known)
- 32 corrected words: reconstructions that fit the letters and the context; a reader of Russian of the period should check them (workable).

## Escalation

- Siblings: Kopp's other SALAMBO dispatches of December 1920 in the same file were checked for a second copy; none found.
- Known keys: all JSON key files in the repository were compared with the order (72,287 integer lists).
- Print: a web search found no published text. *Dokumenty vneshnei politiki SSSR* III (1959) was not checked page by page, nor B. Nowak's study of Kopp's reports.
- Retry: the unread pieces were tried against the scan and against the Russian model with the order fixed; no reading reached the bar.

## Credit

Mark Vladimir Prizmic, with Claude: transcriptions, column order, reading and translation (issue #4403; paper https://doi.org/10.5281/zenodo.25676498, CC BY 4.0).
Key 90 (the column order): Craig Vander Galien, from no. 673 (`targets/kopp1920`).
Daniel Bourdeau: catalogue 6724.
