# Edwin Dun, Tokyo, to Augustine Heard, Seoul: telegram of 11 May 1892 in the State Department cipher of 1876

Status: read (2 Jan 2027). 3 of 3 code words (100%), among six clear words. Key: the State Department code book of 1876 (the Red Cipher).

Contributed by Mikael Hammarlind, with AI-assisted research: [issue #6094](https://github.com/dbourdeau/cyphersolver/issues/6094).

## The text

Form no. 186/9 in NARA RG 84 (Legation in Korea), telegram archive item [250](https://jeonbo.omeka.net/items/show/250). The stamp has May 11, 92; the archive's English description gives June (contributor). The scan is linked, not copied. Grade of the review: A (an AI agent, not a person).

## The key

John H. Haswell, *Cipher of the Department of State*, 1876 ([NARA T1171](https://catalog.archives.gov/id/417267710), roll 1): Mandrake 37768 My letter of (image 0374), Races 46759 Relates to (0465), Fructures 30082 Fisheries (0297).

`roosevelt1903` and `kobe1918` use the same book and are other correspondences. There the numbers are sent, here the code words.

## Transcription doubts

- None in the code words; checked: image, decode.

## Verification

- Opened at the review (2 Jan 2027): item 250 and the three pages of the code book. All agree.
- `python decode.py --check`: 3 of 3. `docs/_replay.py dun1892 --check` reproduces.
- Not checked: the letter of 2 April 1892; earlier readings outside this repository.

## Remaining gaps

- none: all three code words have a value

## Escalation

- [x] siblings: `roosevelt1903` and `kobe1918` have the same key.
- [n/a] clear-pages: none on the archive page.
- [x] known-keys: the code book is held here (key k-redcipher1876).
- [n/a] print: no print of the telegram was looked for.
- [n/a] key-rebuild: the book is complete.
- [n/a] retry: nothing is open.
