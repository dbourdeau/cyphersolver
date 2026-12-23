# Coenraad van Heemskerck to Griffier Fagel, Adrianople, 16 February 1694

Ciphered end of a letter of the Dutch ambassador, copied in the States General's register of secret letters: Nationaal Archief, NL-HaNA 1.01.02 inv. 11692, scan 0290. The cipher is on the left page; the decipherment of the time is on the right page, headed "Ontcyffering vanden brieff vande Heer Ambr. Heemskerck".

**Already solved at the time; no first reading is claimed.** This folder adds the key, taken from the two pages, and the transcription.

**Printed editions.** Heemskerck is a known diplomat, so we looked for the letter in print. Van der Heim, *Het archief van den raadpensionaris Heinsius*, two volumes on archive.org, machine text: no "Kisler Aga" and no Adrianople letter of 1694. Full-text searches on archive.org (Heemskerck, Paget, Adrianople, Kislar/Kisler Aga) showed nothing relevant in the results we looked at. Not opened: Heeringa, *Bronnen tot de geschiedenis van den Levantschen handel* II, and the *Europische Mercurius* of 1694.

## System

- Letters: 24-letter alphabet (a b c d e f g h i k l m n o p q r s t u w x y z), numbers 26 to 97. Each letter has three numbers, 24 apart.
- A single letter followed by a point shifts the alphabet and holds until the next one. After indicator L, 26 is the letter that follows L (after *t*, 26 is *u*), and the count runs on from there.
- Numbers from 101 up are whole words, some of them with their article: 1563 *den primo visier*.
- Commas mostly part the words; "/" is a stroke of the clerk.

## Test

The rule was found by hand on lines 1 to 4 (*serrail*, *Kisler Aga*, *amoveren*), then hashed locally with the criteria, before the rest was decoded. There is no public registration. On the remaining 120 letters, compared with the decipherment of the time:

| key | share of letters that agree |
|---|---|
| true key | 0.933 |
| best of 200 shuffled alphabets | 0.425 |
| mean of the 200 | 0.223 |

The criteria were 0.85 and 0.30 above the best control. The indicators *f, b, g, d, m* first occur in the tested part.

## Count

- 25 words in letters. 23 come out complete with the key alone. *ragende* lacks its first letter (*vragende*; it follows a passage the clerk struck out), and *hoofde* stands for *hoofden*.
- 53 code numbers, 46 different. Their values come only from their place in the decipherment. Four occur more than once and fit each time: 208 *het* (5), 227 *is*, 229 *met*, 1563 *den primo visier* (2 each). The other 42 occur once; 566, after *hoofde*, is not identified.
- So the key alone gives 23 of 78 words. The full text is the decipherment of the time.

## Transcription

Two Claude agents copied both pages; the second worked blind. All 204 groups agree (197 in the text and 7 struck out). See `verification/README.md` for the few differences. No person has checked them.

## Prior art, 23 December 2026

- This repository, its pull requests and issues: nothing on this letter. `heemskerck` appears for letters of 1675 (#3308) and 1676 (#3293).
- Same family of cipher (24 letters, three numbers each, an indicator): `wijngaerden1673` (#3307), with three consecutive numbers per letter and a numeric indicator, and the Rumpf letters described by Gustav Fagerlind in issue #3244, with three runs of 24.
- `research/sweep_2026-11-11_dutch_oai/na_hits.jsonl`: no line for 1.01.02 inv. 11692. Line 4106 is NL-HaNA 1.02.01 inv. 112, "Sleutel van een cijfercode", in Heemskerck's own archive. It is not digitised. It may be this key; we have not verified it.
- DECODE, public search for "Heemskerck" and "Adrianople": no records. Cryptiana (GL.htm, unsolved.htm, crypto.htm): nothing. HCPortal was not checked.

## Open

- Other letters of Heemskerck in the same cipher. Reduced images of scans 0270 to 0299 of inv. 11692 show no other cipher of his. The registers of 1692 and 1693 were not searched for them.
- The same register (scans 0278 and 0279) has two letters of Châteauneuf of June 1693 with a few cipher groups, cut short with "&c." by the copyist. They were not worked on here.

Photographs: Nationaal Archief. No image is copied here.
