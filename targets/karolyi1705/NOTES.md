# Sándor Károlyi to his wife Krisztina Barkóczy, 7 March 1705 (MNL OL P 396, series 1, no. 699)

Status: read (2 Jan 2027). 26 of 26 cipher words (100%), strict count; all 144 signs have a value. Key state: complete; it is drawn in the letter itself.

Catalogue 1902. Contributed by Gábor Gyurák, https://doi.org/10.5281/zenodo.25902346 (CC BY 4.0), [issue #6206](https://github.com/dbourdeau/cyphersolver/issues/6206).

## The letter

One letter in Hungarian, in clear with passages in numbers, in the Károlyi family archive of the National Archives of Hungary (MNL OL, P 396, series 1, no. 699). Two images on eleveltar.hu:

- `HU_MNL_OL_W_287_P_396_1_00699_1` (2375FB6C-000A-4C4E-A34F-C442E96D56DA)
- `HU_MNL_OL_W_287_P_396_1_00699_2` (F7A19406-5E62-48EC-8D45-9E470E5F913A)

The site answers only connections from Hungary. Andrew Aymeloglu found the images and described them in November 2026 ([issue #1100](https://github.com/dbourdeau/cyphersolver/issues/1100)). We opened no image for this folder, and none may be shown without the archive's permission.

**Date.** Gábor Gyurák reads "7 Marty 1705" on the letter and "7 Mart 1705" on the back. The note of issue #1100 had "7 Maij". The archive's record has March, and so does its reference to the edition of 1994. We take 7 March.

**Content.** Heister has gone towards Trencsén. There is no enemy yet on Károlyi's side, and the country people do not want to take up arms. He has heard that the King had the Palatine's son Mihály killed. He adds in clear that perhaps it is not so. It was a false rumour: the contributor notes that Mihály Esterházy lived until 1721.

## The key

Numbers 1 to 24, one for each letter: 12-24 = a-n, 1-11 = o-z. i and j are one letter, u and v are two, there is no w. So it is one fixed shift of an alphabet of 24 letters. ö stands in clear inside two cipher words. 3 (q) and 9 (x) do not occur.

The contributor found the key at the foot of the second image: a row of the numbers 1 to 24, and under each a piece of a 3 x 3 grid with no dot, one dot or two dots (the pigpen pattern). In the usual order of the grid, a-i without a dot, k-s with one and t-z with two, this gives the table. No value was fitted to the text. We did not see the drawing, and the contributor does not say in whose hand it is.

`key.tsv` is the table, `transcription.txt` the signs word by word, `decryption.txt` the output of the key, `reading.txt` and `translation.txt` the text and the English.

## Other ciphers in the same archive

- **No. 379** was linked in catalogue 1902 as the key of this letter. It is not a key. It is a short message in another cipher ([issue #6207](https://github.com/dbourdeau/cyphersolver/issues/6207)).
- Nos. 378, 379 and 9250 (Gábor Gyurák, issue #6207) each have a key of their own, so each has a folder: [bercsenyi1704](../bercsenyi1704/NOTES.md), [karolyislip1704](../karolyislip1704/NOTES.md), [bercsenyi1710](../bercsenyi1710/NOTES.md). They stand on the same page, karolyi1705.html.
- [bercsenyi1711](../bercsenyi1711/NOTES.md) is another system.

- **Worth trying:** catalogue 10712, Károlyi to his wife, 13 April 1706 (P 398 no. 35409), has one unread line in drawn signs. The dotted grid at the foot of this letter pairs such signs with the same alphabet. We have no copy of that line, so nothing was tested.

## Earlier work

The contributor found no earlier reading, and does not claim to be the first. By the archive's record, the edition of 1994 (*Károlyi Sándor levelei feleségéhez (1704-1724)*, ed. Ágnes Kovács, Debrecen, vol. I, p. 49, no. 39) leaves out the parts in cipher as not deciphered. Neither the contributor nor we have seen that volume, or Zoltán Révay's books of 1974 and 1978.

## Transcription doubts

- "1957.20.5.6.16.4, 64.16.24.14.5.16.24" in the note of issue #1100 - read: 19.12.20.5.6.16.4 and 6.4.16.24.14.5.16.24 (*haister*, *trencsen*); checked: decode, and the contributor's reading of the image; the two copies differ only in the first numbers of each word.

The contributor marked no sign as doubtful; we asked if any was. We did not compare the transcription with the images.

One passage in clear, between *fogni* and *az palatinus*, is left out in the contributor's text. It is not cipher and is not counted. We asked for it.

## Verification

- A short script of our own from the contributor's table: 144 signs (142 numbers and two ö), 26 words, each as the contributor gives it. Their `verify.py` was read, not run.
- `python docs/_replay.py karolyi1705 --check` reproduces.
- The cipher words join the clear words on both sides in whole sentences.
- No person who knows the Hungarian of the time has checked the reading, as far as we know.

## Remaining gaps

None in the cipher. The clear passage that is left out has been asked for.

## Escalation

- [x] known-keys: the key stands in the letter and gives all 144 signs
- [n/a] siblings: nos. 378, 379 and 9250 have other keys (issue #6207)
- [n/a] clear-pages: no clear copy is needed
- [n/a] print: the edition of 1994 leaves the cipher out, by the archive's record; not seen
- [n/a] key-rebuild: the key is complete
- [n/a] retry: no open sign
