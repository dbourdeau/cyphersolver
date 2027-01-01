# estremoz1918: urgent code telegram from Estremoz to the commander of Cavalry 1 at Elvas, about October 1918

Status: read in part (25 of 29 cipher words, 86.2%). One group has no page, and three words need a change of the sender's text.
Read by Lance Skarada (issue #4627, 28 December 2026), CC BY 4.0, with a printed code book and a page rule from another telegram. Catalogue 6185.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

[Transcription](transcription.txt) · [key](key.tsv) · [output of the key](decryption.txt) · [Portuguese](reading.md) · [English](translation.md) · [words](words.tsv) · [script](decode.py)

## The telegram

Museu da Presidência da República, Lisbon, papers of Sidónio Pais, PT/MPR/ASP/CX028/0032 ([record 132464](https://www.arquivo.museu.presidencia.pt/details?id=132464)): one page, a copy on paper of the Presidency, without a date or a sender's name. 34 code groups stand among clear words.

The sender at Estremoz asks the commander of Cavalry 1 at Elvas to come with some forces for an attack on Évora, wants an answer with a name, and says that nothing has happened if the commander does not want to.

By the finder, this fits the revolt of October 1918 against Sidónio Pais at Évora, where the commander of Cavalry 5 was killed on 15 October. The review did not check this history. The date is an inference.

## The key

The book is the *Diccionario Cryptographico especialmente coordenado para a correspondencia official* (Lisbon, 1890), [on Google Books](https://books.google.com/books?id=zNuWr_gIfCoC). It was known from [evora1913](../evora1913/NOTES.md) and other targets. The page rule is new here.

For a group d1 d2 d3 d4 d5 the line is d1 d5 and the page label is d2 d3 d4:

| pages | label |
|---|---|
| 1-50 | 2 x page + 99 |
| 51-100 | 3 x page + 55 |
| 101-150 | 2 x page + 163 |
| 151-200 | 3 x page + 19 |
| 201-214, and places on 217-238 (counted as 215-236) | 2 x page + 227 |

Example: 56717 has label 671 and line 57: count 222, page 224, *Evora*.

The finder took the rule from an army telegram of 2 June 1926 in the same museum (PT/MPR/AOC/CX030/040, record 101541), where the words are written over 21 groups. There the figures of a group stand in another order. That the record is glossed was noted in `research/hunt_2026-12-22/mpr/README.md`.

## Test

- `python decode.py --check`: the rule gives the stated page and line for 33 of 34 groups. Only 236 of the 1,000 possible labels are used, so wrong groups would mostly fall outside.
- The entries of 12 of the 33 places are also in the key tables of other targets here that use this book, made by other people. All 12 agree (for example 159.51 *Particular*, 47.76 *Cinco*, 224.57 *Evora*). This confirms the entries, not the page rule.
- The rule was made on another telegram. That it gives sense here is the main test.
- The scans of the telegram, of record 101541 and the pages of the book were not opened in the review. No person has checked the copy or the reading.

## Doubts in the reading

- **83730** gives *fol*, a syllable. *Foi* stands two lines above it in the book, by the finder. "Foi morto" fits.
- **43346** gives *espera*, and the clear word after it is *mas*. The finder reads *esperamos*.
- **24331** gives *lido*. The finder proposes 24334 *ligado* or 24231 *junto*.
- **81641** has no page. 81671 would give *ca*, and so *Tarouca*. Only five groups that differ from 81641 in one figure have a page in the book, and *ca* is the only syllable among them that fits.
- **"às dez três"**: ten and three, or thirteen. The finder thinks of 13 hours, or of 10 hours and Cavalry 3, which was at Estremoz. The review asked about *de* for *dez* ("ligadas às de três", joined to those of [Cavalry] Three). By the finder the book has *de* on page 66, lines 62 and 63, which gives 62532 or 62533. Four of the five figures differ from 32866, so a slip in a figure is ruled out. The group stands for *dez*. Whether 13 hours or 10 hours and Cavalry 3 is meant is not proved.
- **"nome Tarouca ou Teixeira"**: Brice Dudout suggests a reply code, one name for yes and the other for no. Not proved.

## Transcription doubts

- 83730, 24331, 81641 and the clear word *mas* after 43346 - read: as copied; checked: image (looked at again by the finder on 29 December 2026, every figure is clear), decode (*fol*, *lido*, no page, and *espera* before *mas*). The slips are on the page, not in our copy.

## Prior work

No reading found in the museum's file or by our catalogue check of 8 December 2026. The finder's search of the literature was broken off for one source (Zenodo).

## Remaining gaps

- *[foi]*, *espera[mos]*, *[ligadas?]*, *Tarou[ca]* - blocker: no-key-material; slips in the only copy known

## Escalation

- [x] siblings: the 33 other items of the box were looked at by the finder; no clear text of this one
- [x] clear-pages: none
- [x] known-keys: the book is the printed one of 1890
- [x] print: no reading found
- [x] key-rebuild: the page rule covers the whole book
- [x] retry: one-figure changes were tried by the finder for the groups that do not fit; the finder also looked at these groups on the scan again (29 December 2026)
