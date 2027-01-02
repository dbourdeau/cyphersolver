# Harry F. Meserve, Unsan, to the American Legation in Seoul: three telegrams of September and October 1900 in the mining code of Moreing and Neal

Status: read (2 Jan 2027). 64 of 67 code words (95.5%) in 3 telegrams. Key: a printed code book (1891) and four names written into its blank table. The telegram of 2 October was already deciphered in 1900.

Contributed by Mikael Hammarlind: issues [#6089](https://github.com/dbourdeau/cyphersolver/issues/6089) and [#6090](https://github.com/dbourdeau/cyphersolver/issues/6090) (AI-assisted research with Smilla (OpenAI)) and [#6134](https://github.com/dbourdeau/cyphersolver/issues/6134) (with Muse (Meta AI); Zenodo, [DOI 10.5281/zenodo.25897343](https://zenodo.org/records/25897343), CC BY 4.0).

## The texts

Forms of the Imperial Korean Telegraphs in NARA RG 84 (Foreign Service Posts, Korea), shown in the open-port telegram archive at jeonbo.omeka.net. The address is "Mining Seoul", the American Legation. Harry Fessenden Meserve (1867-1941) was general manager of the Oriental Consolidated Mining Company (contributor). The scans are linked, not copied.

| Telegram | Item | Code words | Read | Holes | State | Method | Grade |
|---|---|---|---|---|---|---|---|
| 20 September 1900, no. 91 | [387](https://jeonbo.omeka.net/items/show/387) | 8 | 8 | 0 | read | matched with a printed code book | A |
| 1 October 1900, no. 7 | [35](https://jeonbo.omeka.net/items/show/35) | 24 | 22 | 2 | read | matched with a printed code book | A |
| 2 October 1900, no. 11 | [36](https://jeonbo.omeka.net/items/show/36) | 35 | 34 | 1 | read | read from existing decipherment | A |

The grade is that of the review (an AI agent, not a person). A cipher word here is one code word; the clear words are not counted (8, 14 and 29 with the signature).

- **20 September.** The form is marked "Repetition". A note of the time at the foot says that a further repetition was asked for, "probably senders writing indistinct". The hour looks like p.m. at the review; the archive and the issue have a.m. (3:11).
- **2 October.** The body has 63 words, 35 of them in code. Item 36 has two images: the form, and a typed sheet headed "Translation." with the whole message in clear (`contemporary_1900-10-02.txt`). The issue and the Zenodo record say that there is one image and that *yeast* has no known value; both are wrong.

## The key

C. Algernon Moreing and Thomas Neal, *The New General and Mining Telegraph Code*, London 1891 ([Internet Archive](https://archive.org/details/newgeneralmining00morerich)). `key.tsv` has the words used here. Four words stand in the blank part of the book's MESSAGE table (p. 668) and had private values:

- *yapocks* = H. F. Meserve, *yawning* = Yen Ben Governor, *yeanling* = Wunson magistrate: from the telegram of 26 September 1900 (item [18](https://jeonbo.omeka.net/items/show/18)), which has a typed clear copy (`contemporary_1900-09-26.txt`). That telegram is evidence for the key and is not counted as a reading.
- *yeast* = Hunt: from the typed sheet of 2 October.

## The count

Strict: a word corrected from the code book alone is a hole.

- *sealegh* (Sealegs, was) and *rancidety* (Rancidity, has taken): two holes on 1 October.
- *innpeepers* is not in the book. It is probably the clear word "innkeepers", with p for k: "confiscating the innkeepers' dwelling-house". The typist of 1900 wrote "confiscation in dwelling houses". One hole.
- *amblen* (Ambler, all), *disentails* (Disentail, facilities) and *hipjaint* (Hipjoint, bring the matter forward) are also misspelled, but the typed sheet confirms them. They count as read.

## Transcription doubts

- 2 October, *refreshful* - read: refreshful; checked: image, decode; the contributor has refreshfully. The book has Refreshful.
- 2 October, *innpeepers* - read: as on the form, underlined there (contributor); checked: image, decode, typed sheet; hole.

The hour of the telegram of 20 September is clear text, not cipher. On the image it looks like 3:11 p.m.; the archive has a.m. This is not settled.

## Verification

- Images opened at the review (2 Jan 2027): items 387, 35, 18 and 36, both images each for 18 and 36; the transcriptions agree with the forms.
- Code book: all eight words of 20 September agree (Treefern on page image n653, seven in the scanned text). For 1 October, 13 of 17 printed values were checked directly (three on page images, ten in the scanned text); *highway* and *fancyfair* are confirmed by item 18; Remnants and Rancidity are in the scanned text, but their values are split off. For 2 October, 30 of the 31 different printed words were found in the scanned text (not Ridinghood), 22 with the value beside them; every value agrees with the typed sheet.
- `python decode.py --check`: 64 of 67, no unmarked difference. `docs/_replay.py meserve1900 --check` reproduces.
- Not checked: the page images of the book for 2 October and for Remnants and Rancidity; the edition of 1888, which the contributor compared; earlier readings outside this repository and the archive's own pages.

## Remaining gaps

- sealegh and rancidety (1 October) - blocker: no-key-material; the book gives the sense, but no clear copy of this telegram is known here
- innpeepers (2 October) - blocker: no-key-material; not a word of the book, and the typed sheet of 1900 words the place differently

## Escalation

- [x] siblings: item 18 gave three names. Items 37 (7 October 1900) and 53 (30 January 1901) also have a second image with a translation; they are a source for more private words.
- [x] clear-pages: the typed sheets of items 18 and 36 were used.
- [x] known-keys: the code book was found in print.
- [x] print: the code book is the printed source; no print of the telegrams was looked for.
- [n/a] key-rebuild: the book is complete.
- [x] retry: the three open words were tried against the book and the typed sheet.
