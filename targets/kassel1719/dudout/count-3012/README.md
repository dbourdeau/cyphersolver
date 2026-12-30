# Count with the clear copies of 1719, 30 December 2026

A word that stands in a clear copy of the same message counts as read (Daniel Bourdeau, issue #4889, 29 December 2026). Clear copies of all five letters lie in the same volume. Viktor Kvant found them, compared them with the decode and put every word that the number key does not give in brackets. The transcription, the keys, the readings, the comparison and the discovery of the printed book are Viktor Kvant's work. We only sorted the 95 bracketed words, from the files of this folder. We opened no image.

| Letter | Cipher words | Number key alone | Key or clear copy | Of these, with the copy quoted line by line |
|---|---|---|---|---|
| L42 | 43 | 42 (97.7 %) | 42 (97.7 %) | 42 |
| L41 | 212 | 196 (92.5 %) | 200 (94.3 %) | 200 (94.3 %) |
| L43 | 47 | 32 (68.1 %) | 42 (89.4 %) | 32 (68.1 %) |
| L44 | 146 | 102 (69.9 %) | 102 (69.9 %) | 102 (69.9 %) |
| **L46** | **204** | **185 (90.7 %)** | **200 (98.0 %)** | **195 (95.6 %)** |
| German letters | 609 | 515 (84.6 %) | 544 (89.3 %) | 529 (86.9 %) |
| All five | 652 | 557 (85.4 %) | 586 (89.9 %) | 571 (87.6 %) |

`python count.py` prints the table. [decisions.tsv](decisions.tsv) has one row for each bracketed word: decision, grade, where the copy is cited, reason.

**Rule.** [RULE.txt](RULE.txt), written before the word-by-word decision; SHA-256 `754152687bf8222a087452f7157dced24b3656819a37ef9ccc3f7eb7c02a921b`. The files of the folder had been read before, so the count is not blind. A word counts only if a file here says that this word stands in the copy.

- **Grade A, 14 words.** `book_cipher_references.tsv` or `book_cipher_L50_transcription.txt` gives the words of the copy with the image and the line or mark.
- **Grade B, 15 words.** `NOTES.md` (Transcription doubts) names the word as settled by the copy, with the range of images, but does not quote the line. So the words around it in the copy cannot be checked from the files. The weakest are *appuy* and *affection* in L43.
- **Open, 66 words.** Nothing here says that they stand in the copy. Most are clerk's slips and stained places.

**L46** passes 95 percent, also with grade A alone. Open: *propositiones, Mylord, durch, geneigt*.

**L41** stays under the bar of 202 words.

- *Landgrafen Hochfürstliche* (places 81 and 82) stays open. The copy has "des Landgraffen Hfl. Dhl."; the book references give *(Pfaltz-)Graff, Wilhelms, Fürst-liche, Durchlaucht*. With these two words the count would be 202, just on the bar.
- *Kaysers Mayestät* (173 and 174) stays open. The copy has "Ihro Majestät dem Kayser", other wording and order. The printed book gives both words; if words read with the book count too, L41 has 202 of 212.
- The copy of L41 also leaves out the adjective before *Flotte*. Whether it is a copy of the same message in the sense of #4889 is for the maintainers. If it is not, L41 stays at 196.

**Six cipher words missing from the reading of L41.** `book_cipher_references.tsv` has three references with no word in `reading_june1719_de.md`: L41.01 *zu Hessen-Cassel* (after *des Herren Landgrafen*), L41.04 *Wilhelms*, and L41.10 *Cron Schweden* (after *zu können der*). The copy has the first and the third. With them L41 has 218 cipher words: 196 by the number key (89.9 %), 205 by key or copy (94.0 %), 208 with the book as well (95.4 %). We did not change the reading.

**L44** gains nothing. The folder says that its copies were compared, but quotes no word of them.

**Control.** Twenty words read by the key were drawn at random (seed in RULE.txt; `count.py` prints them). Only two stand in a passage of the copy that the folder or #3139 quotes: *point* and *eu* in L42. Both agree. For the other 18 the copy is not transcribed here, so there is no real control.

**What would settle the rest.** A transcription of the clear copies, volume A0073642: images 00137 and 00138 (L46), 00146 and 00147 (L41), 00110 to 00112 and 00125 (L43), 00111, 00113, 00114, 00124 and 00125 (L44).

No person has checked this.
