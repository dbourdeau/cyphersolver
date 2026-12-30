# Irish Script on Screen sweep, second pass (30 Dec 2026)

Lane: cipher notes in medieval and early modern Irish manuscripts. `research/sweep_2026-12-27_north_east_codices` searched the catalogue of Irish Script on Screen (ISOS) but opened no page and read only the first 90
of its 185 hits. This pass read all 185 and opened the pages worth seeing. Asked for by Daniel Bourdeau; done with Claude. **One cipher found and handed to a target, two leads looked into (one held back, one probably not a cipher), one short note read.**

## Finds

1. **Book of Fermoy (RIA 23 E 29), p. 55 col. 2**, four lines after a colophon of 1457: now `targets/bookoffermoy1457` (separate pull request), read in part. The page is 55; the earlier sweep's "p. 53 or near it" was wrong.
2. **Trinity College Dublin MS 1435 (E.3.30), p. 273 foot**: one line of about 70 letters that does not read as words. Held back after vetting (30 Dec 2026): dense abbreviation is at least as likely as cipher; needs a reader of early modern Irish hands.
3. **RIA D i 3, f. [1]v**: note with letter groups the cataloguer could not decipher. Closed as probably not a cipher (30 Dec 2026): the main text on the same page also writes words as single letters between points.
4. **UCD Franciscan MS A 15, p. 374 (old 274)**, read here: *Is é manm bhntdlng Mc [..]dlndlch*. With the printed consonant ogham table (bh = a, dl = o, ng = i; Vallancey 1782) = *Is é m'anm Antoi Mc [..]onoch*, "my name is
   Antoi(n) Mac [..]onoch". An owner's or scribe's name in a book of 1638-1746. The start of the surname is struck out. A key in print, so not a lead.

## Opened and left out

| Page | What it is |
|---|---|
| King's Inns MS 12, f. 20r | catalogue "Cipher": only faint marginal marks seen, nothing to transcribe |
| RIA 24 P 33, p. 31 | "some cryptic writing": written over other writing, illegible |
| RIA 23 D 4, p. 67 | three lines with words cut to their initials |
| RIA C iv 3, f. 203r | an upside-down row of numbers |
| RIA C iv 2, f. 20r | "cryptic numbers" over two Latin verses, *Augurio decies audito ...*: the mnemonic for the unlucky "Egyptian days", twelve words for the months with the days written above (verse in Thorndike, "Unde versus", Traditio) |
| UCD A 40, p. 94 | "Cipher": a drawn grid of triangles with single letters, dated 1815; a scribe's ornament or puzzle, not solved |
| RIA C ii 3, f. 13r | last word of a later note in blue ink, smeared; one word |

## Not located or not opened

- **TCD MS 1319, "p. 482 bis"**: "a cryptic note, partly legible" after a poem for Manus O'Donnell (Abbott and Gwynn, supplement). The parts of MS 1319 on ISOS do not carry that page number.
- TCD 1362 p. 38 (lines in briathar-ogam), TCD 1337 pp. 197-202 (a tract in consonant ogham, transcribed by O'Curry), late cryptograms in TCD 1415 p. 138, 1416 p. 23, 1423 p. 219.
- RIA 23 E 29, p. 10 (a line of ogham, "largely illegible owing to staining").
- Egerton MS 88 and RIA 23 Q 6 have more cipher passages than catalogue entries 3760 and 3761 name; not compared.

All other hits were plain ogham, ogham alphabets and treatises, notes already read by the cataloguers (King's Inns 15, NLI G 3, G 453, G 455, NLS Adv. 72.1.2 and 72.1.5), or pages called indecipherable because they are worn.

## Route

`www.isos.dias.ie` (catalogue pages, manifests) and `iiif.isos.dias.ie` (images), one request every 3 s; no robots.txt (404), no 403 or 429, a few dropped connections. 523 pages fetched, 465 with a description. Scripts:
`isossearch.py` and `isoslist.py` of the earlier sweep; `pg.py` here fetches one page image. No image is kept in the repository: the ISOS terms do not allow it.
Also searched: Abbott and Gwynn's Trinity College catalogue (1921), Abbott's of 1900, the British Museum's Irish catalogue, Todd on the Book of Fermoy (archive.org). Not reachable from here: mural.maynoothuniversity.ie, leigheas.maynoothuniversity.ie, ogham.glasgow.ac.uk.

## What is left

The items above; Irish manuscripts not on ISOS; and the inside pages of those on it, since only what a cataloguer noticed can be found this way.
