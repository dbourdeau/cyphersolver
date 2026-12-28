# Seven lines in altered Greek letters, Munich, Cod.graec. 288, last page

Status: read in part (28 Dec 2026). **A household note in Greek spelled by ear: "Theodore has ... one ... one ... of the hand, the ... which his mother-in-law owes."** 14 of 25 words are sure. The names of the goods are mostly not explained.

Lead 12844 of the sweep `research/sweep_2026-12-27_bodleian_munich_greek`, where the first transcription and the failed searches are recorded.

## The text

Munich, Bayerische Staatsbibliothek, Cod.graec. 288: a paper book of medicine (John the Archiater, *Therapeutica*), 15th century, third quarter, in Pinakes (Diktyon 44735); 14th century in Hardt. The leaves after the text carry later notes. On the last written page ([bsb00049972, image 224](https://www.digitale-sammlungen.de/en/view/bsb00049972?page=224)) seven lines stand between plain cursive notes, in another and clumsier hand. No date. After line 1 a bar and "n . 5 /" follow, in another script.

The page was read from a copy of the scan saved by an earlier session (1703 x 2442 px, a microfilm copy). The library's image server refuses Claude's bot, so nothing more was fetched.

## The reading

Shapes: `transcription.txt`; values: `key.txt`. One sign stands for one letter. Several letters look like other letters: ε like z, ι like T, ν like a square n, ρ like 6, τ like a cross, α like a blob with a wave.

| line | letters | reading |
|---|---|---|
| 1 | οθεοδοροσεχι | ὁ Θεόδορος ἔχι, "Theodore has" |
| 2 | [..]ιουνεχαδετουτ?να dοιπαχNα | ... του, "of his" ... |
| 3 | χουρNdινενα | ... ἕνα, "one ..." |
| 4 | dουπ^? [..]ναρ?ινενα | ..., [ζο]νάριν ἕνα (?), "one belt" |
| 5 | τοιραχατNdατουχερος | ... τοῦ χερός, "of the hand" |
| 6 | τασταχαναοπουχρε | τὰ ... ὅπου χρε- |
| 7 | οστιιπενθερατου | -οστῖ ἡ πενθερά του, "which his mother-in-law owes" |

Spelling by ear: ο for ω (Θεόδωρος, χρεωστεῖ), ι for ει and η (ἔχει, ἡ). The word χρεοστῖ runs over the end of line 6.

Words counted (25, the blot left out): 14 sure (ὁ, Θεόδορος, ἔχι, του, ἕνα, ἕνα, τοῦ, χερός, τὰ, ὅπου, χρεοστῖ, ἡ, πενθερά, του); [ζο]νάριν probable; ten not explained (ιουνεχα, δε, τ.να, dοιπα, χNα, χουρNdιν, dουπ., τοιραχα, τNdα, σταχανα). The second reader called 12 of the 14 sure and the του of line 2 and the τὰ of line 6 probable.

τοῦ χερός: the letters are clear, the grammar is not. "Hand" is feminine, so τῆς χερός would be expected; του might also belong to the word before it, as "his". The sense "of the hand" is therefore only probable.

[ζο]νάριν: only -ναρ.ιν is clear. The ο is under a blot, and the ζ is a tall hook that occurs nowhere else.

## How sure

- **The machine finds it too.** `tests/crib.py` fixes only seven of the eight sign values of line 1 (ο θ ε ρ ς χ ι; not δ) and fills the other signs from lines 2 to 7. It arrives at ...σταχαναοπουχρεοστιιπενθερατου without help. It ran on the older transcription of the sweep, which did not tell the δ of line 1 from the unexplained sign d, so δ was left free. With the seven values dealt at random over the same signs, about one run in a hundred reaches as good a score (19 of 2,218 in three sets; `tests/results.txt`).
- **A second reader** (AI, separate, shown only the photograph and the idea that it might be Greek spelled by ear) found the same line 1, the same end of line 5 and the same text from ὅπου in line 6 to the end, with the same sign values. In line 6 it read σταχαια, not σταχανα. It also saw ἕνα in lines 3 and 4, where the first reading had taken λινενα as one word, "of linen". Its reading is better, because it gives "one" twice in a list.
- **The whole is weaker than its parts.** Line 1 (-2.41 a sign) and lines 6 and 7 (-2.12) score like real Greek (-2.15 to -2.46); the whole does not (-2.55), because of the unexplained words. A free search reaches -2.40 with a text that is not sense.
- No palaeographer has checked it.

## Is it a cipher?

Not certain. Most of the odd shapes could be an unpractised hand, perhaps one used to Latin letters (n for ν, C for σ, a cross for τ). ε and ι are odder. The lines look nothing like the fluent notes around them. The method is the same in either case: the letter values were found from the text alone.

## What was tried on the unexplained words

- N stands in the places of a vowel; η is the likeliest, because ι and υ have signs. d stands in the places of a consonant: λ, κ or a second form of δ. With λ: λοιπά "remaining" (line 2, if so spelled), τήλα (line 5); with κ: κούπα "cup" (line 4). None fits all four places.
- ιουνεχα (line 2) could be γυναίκα, "wife", with an old sound of υ and χ for κ. That needs two steps, so it is not claimed.
- τοιραχα (line 5): ῥοῦχα, "clothes", if the sign after ρ is ο + υ; the strokes are broken there.
- σταχανα (line 6) is clear but for ν. No such word in Kriaras's dictionary of medieval vernacular Greek (searched online for σταχ*, στακ*, κουρι*, κουρη*, χουρ*, τελα*).

## Prior art

Hardt's catalogue and Pinakes do not mention the lines. Two web searches: nothing. DECODE searched for the shelfmark on 27 Dec 2026: no record. **Not opened:** M. Molin Pradel and K. Hajdú, *Katalog der griechischen Handschriften*, vol. 5 (2019), which describes this book and may print its notes; B. Zipser 2009, pp. 18-19; Capone Ciollaro 2006.

## Remaining gaps

- ten words, probably names of goods, lines 2 to 6 - blocker: illegible (blots, one overwritten sign, two signs without a proved value; only a microfilm copy is online)
- the figures after line 1 - blocker: too-short (three or four signs in another script)

## Escalation

- [x] siblings: all pages of the book were looked at in the sweep; no other lines in these letters
- [x] clear-pages: the plain notes above and below are accounts in another hand; no name or word shared so far
- [n/a] known-keys: no key applies; the values come from the text
- [x] print: see Prior art; the 2019 catalogue not opened
- [x] key-rebuild: 14 of 16 signs have a value
- [x] retry: search with the new values, dictionary searches, second reader

Next: a colour photograph of the page, and the entry in the 2019 catalogue.

## Transcription doubts

The image is the microfilm scan; "independent" is the second reader's own transcription.

- S (line 5, sign 5) - read: α; checked: image, decode (α gives no word; ο + υ would give ῥοῦχα), independent transcription (same doubt)
- ? (line 2, sign 14) - read: unread; checked: image (overwritten, accent above), decode (a vowel is expected between τ and ν), independent transcription (same)
- ? (line 4, sign 5) - read: unread; checked: image (d again, or a figure 4), decode (neither gives a word), independent transcription (same doubt)
- ? (line 4, sign 9) - read: unread; checked: image (a hooked stroke between ρ and ι), decode (left out, the end reads -νάριν ἕνα), independent transcription (takes it as part of ι)
- n (line 6, sign 7) - read: ν; checked: image (faint), decode (neither ν nor ι gives a known word), independent transcription (ι)
- S (line 2, last sign) - read: α; checked: image (could be υ), decode (neither gives a word), independent transcription (α, doubtful)
