# The Buda letters to Maffeo da Treviglio, catalogue 1897

The alphabet Harrison Bornstein reconstructed for Maffeo’s letter to Tamás Bakócz of 30 November 1490 also reads passages in two letters addressed to Maffeo. On the recto of the letter dated Buda, 18 October 1492, eleven signs give *mesere Mafeo*. In the other letter the same alphabet gives *Reuerendo domino* at the start of the address. All three letters in the entry carry earlier interlinear readings. The 1492 contribution is a comparison between an independently reconstructed alphabet and the originals. The annotator and date of the interlinear handwriting remain unknown. [Bornstein’s 1490 solution](https://cyphersolver.com/buda1490.html) · [Catalogue 1897](https://cyphersolver.com/solve/1897.html)

## Manuscripts and readings

The originals are in the Archivio di Stato di Milano, Sforzesco, Ungheria e Oriente, cart. 645. For no. 22 (DF 295774) and no. 23 (DF 295775), the glossed addresses are on Vestigia image 4. For no. 24 (DF 295776), the salutation is on image 1 and the address on image 2. Vestigia dates no. 24 to 18 October 1492. A later copyist attributed it to Paolo Lanterio by the handwriting and copied the text written in the clear, marking the cipher omissions with dots. Nos. 22 and 23 are undated. [No. 22](https://www.vestigia.hu/documents/2807) · [No. 23](https://www.vestigia.hu/documents/2808) · [No. 24](https://www.vestigia.hu/documents/2809) · [Later extract of no. 24](https://www.vestigia.hu/documents/852)

| Passage | Reading from the 1490 key |
|---|---|
| No. 24, opening of the recto | MESERE MAFEO |
| No. 24, first address line | REUER?NDO DOMINO. The faint gloss supplies E at position 6. |
| No. 24, beginning of address line 2 | MAFEO |
| No. 24, remainder of address line 2 and beginning of line 3 | TRIUILLIEN, if the z and following crossed b are separate signs |
| No. 23, first address line after its extra leading sign | REUERENDO |
| No. 23, first six signs of address line 2 | DOMINO |
| No. 23, address line 3 through the beginning of line 4 | TRIUILLIENSI, with the same qualification about LL |

The 1490 labels are human transcriptions made with the glossed 1492 material in view. The script prints them and applies the published key unchanged. Some glyphs have several values. The table uses the first listed value in each case. For the surname on no. 23, the joined circles could be **ooA** or **ooB**, and **qA** near the end resembles **gB**. The visible z preceding a crossed b in both manuscripts may be a separate sign. The 1490 key gives L to each. No. 24 uses alternative homophones for I and U in the same part of the surname. Dóra Labancz prints the spelling *Triviliensi* on a 1491 address to the same recipient. This supports the identity while leaving the spelling on the cipher letters open. [1490 sign inventory](../../targets/buda1490/transcription/signs.md) · [Published alphabet](../../targets/buda1490/key.json) · [Labancz’s edition, June 1491, pp. 87–89](https://btk.ppke.hu/storage/tinymce/uploads/old/uploads/articles/1636637/file/Dora_Labancz_tesi_finale_per%20P%C3%A1zm%C3%A1ny.pdf#page=89)

The September 1492 letter offers a separate check. In Lanterio’s cipher of 14 September, plain 8, triangle, w and y give *dare* against the contemporary clear copy. The final three shapes also close *obligare* between two stretches of ordinary writing. On the October address the triangle and w give M and E. An independent reader transcribed 87 signs in two unglossed portions of the October recto before consulting the Bakócz key. Its published values yielded no continuous intelligible clause in either passage. The running diplomatic text remains open. [September cipher](https://www.vestigia.hu/documents/2239) · [Contemporary clear copy](https://www.vestigia.hu/documents/2240) · [October original](https://www.vestigia.hu/documents/2809)

## Reproduce the comparison

From the root of the cyphersolver checkout, run `python3 research/buda1492_lanterio/replay.py`. It reads the repository’s 1490 alphabet, prints the options for each glyph and checks all seven passages above. An unidentified sign is recorded as a question mark. The original sheet R5407 remains a possible identification for this alphabet. [Archival key record](https://de-crypt.org/decrypt-web/RecordsView/5407)

## Proposed catalogue wording for entry 1897

### `vetting.seen.cipher`

The three letters have similar hands and repertoires of signs. Their full alphabets have yet to be compared. They use runs of digits (3 4 5 8 9 0), Latin letters (y w g p q n m z) and a few signs (a crossed circle, #, a triple stroke, Greek-like ε), written continuously without word breaks and alternating with clear Italian (DF 295774 opens 'Nuperrime qua son stati rotti quelli bohemi del serenissimo quondam re Matthia'; DF 295776 has 'Vegno a Milano cum mancho de ducati sei' in clear). Faint interlinear handwriting gives part of the plaintext on the ciphered addresses of all three originals (Vestigia 2807 and 2808, image 4 of each; 2809, image 2). On the October address the first 15 signs align with “Reverendo domino”. The same 3-shaped sign is n at positions 7 and 14; the same hook-shaped sign is o at positions 11 and 15. Eight values from that address reproduce r-e-?-e-r-e-n-d-o in order on the separately glossed address of no. 23 (Vestigia 2808, image 4), allowing for the additional sign before the first letter. The opening cipher line of the October recto has a faint gloss; the independently reconstructed 1490 key reads mesere Mafeo in that position. The annotator and date of these readings are unidentified.

### `vetting.key_held`

DB’s reconstructed alphabet for the 30 November 1490 letter from Maffeo to Tamás Bakócz (targets/buda1490/key.json, obtained from that dispatch and its own Milan clear minute) also reads signs on nos. 23 and 24. On no. 24 recto, D w qA o a w x L j w N gives mesere Mafeo, corroborating the faint gloss; on the verso D L j o U gives Mafeo. On no. 23 verso, a o M w Y o 3 5 gA gives reuerendo and 5 N D 4 P U gives domino. The third cipher row and the first sign of row 4 support the Latin surname Triviliensi (Q Y 4 ooA 2 z hA 4 w 3 qA m). Counting z and the following crossed b separately gives two l letters. The joined circles (ooA) and final q-family sign are less clear. No. 24 has a parallel run using alternative homophones for i and u. The identity of the reconstructed alphabet with archival key sheet R5407 remains unverified. The September 1492 original (Vestigia 2239, R1155) and contemporary decipherment (2240) give dare for plain 8, triangle, w, y, with the same three final signs closing obligare. Its triangle and w values differ from October. Vestigia 852, the later October extract, omits the cipher. Most running ciphertext remains open.

