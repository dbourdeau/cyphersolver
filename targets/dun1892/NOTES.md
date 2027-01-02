# Edwin Dun, Tokyo, to Augustine Heard, Seoul: telegrams of 1 April and 11 May 1892 in the State Department cipher of 1876

Status: read (2 Jan 2027). 7 of 8 code words (87.5%) in two telegrams: 4 of 5 on 1 April, 3 of 3 on 11 May. Key: the State Department code book of 1876 (the Red Cipher).

Contributed by Mikael Hammarlind, with AI-assisted research: [issue #6094](https://github.com/dbourdeau/cyphersolver/issues/6094) (11 May) and [#6156](https://github.com/dbourdeau/cyphersolver/issues/6156) ([DOI 10.5281/zenodo.25900726](https://zenodo.org/records/25900726)) (1 April; with Muse (Meta AI); CC BY 4.0).

## The texts

**1 April 1892**: form no. 65/1, item [245](https://jeonbo.omeka.net/items/show/245), to Heard. "The negotiations are progressing satisfactorily. A report is expected in three weeks." Grade of the review: A.

**11 May 1892**: form no. 186/9 in NARA RG 84 (Legation in Korea), telegram archive item [250](https://jeonbo.omeka.net/items/show/250). The stamp has May 11, 92; the archive's English description gives June (contributor). The scan is linked, not copied. Grade of the review: A (an AI agent, not a person).

## The key

John H. Haswell, *Cipher of the Department of State*, 1876 ([NARA T1171](https://catalog.archives.gov/id/417267710), roll 1): Mandrake 37768 My letter of (image 0374), Races 46759 Relates to (0465), Fructures 30082 Fisheries (0297). For 1 April: Needer 40654 (0404), Portrays 44879 Progressing (0446), Rewardless 48632 (0484), Rebaters 47152 (0469), Fizzle 28962 (0286).

`roosevelt1903` and `kobe1918` use the same book and are other correspondences. There the numbers are sent, here the code words.

## Transcription doubts

- 1 April, *sortrays* - read: as on the form, for Portrays (44879, Progressing); checked: image, decode, code book; corrected from the book alone, so it is a hole. The contributor left it open.
- None in the other code words; checked: image, decode.

## Verification

- Opened at the review (2 Jan 2027): items 245 and 250, the three pages of the code book for 11 May and page 0446 (Portrays). All agree. The other four values of 1 April rest on the contributor's crops.
- `python decode.py --check`: 7 of 8. `docs/_replay.py dun1892 --check` reproduces.
- Not checked: the letter of 2 April 1892; earlier readings outside this repository.

## Remaining gaps

- sortrays (1 April) - blocker: no-key-material; the book gives the sense, but no clear copy of this telegram is known here

## Escalation

- [x] siblings: `roosevelt1903` and `kobe1918` have the same key.
- [n/a] clear-pages: none on the archive page.
- [x] known-keys: the code book is held here (key k-redcipher1876).
- [n/a] print: no print of the telegram was looked for.
- [n/a] key-rebuild: the book is complete.
- [x] retry: sortrays was tried against the book.
