# CHECK v1.0b: disagreements with the first agent, own correction, prior-art top-up

Written 11 Dec 2026 14:17 AEST, after CHECK_v1_0.md was stamped (manifest sha256 c3ab88b562573f5831c67c68b410150fe6ebbdcbca18ec779ba8a5d0cced08be, Sectigo RFC 3161 time 11 Dec 2026 04:15:31 GMT; CHECK_v1_0.md sha256 f078ea9d153238201b420ac6f275102330b0ec080fdec3bca34fbc3bc8e85ed2). Only then were verdict/VERDICT.md and verdict/COMPARISON.md opened. AI tools only; no person checked each passage.

## Bottom line

**Agree on the source. Disagree on the strength of the wording.** The first agent found the right book and tract, and its five passages are real. But "the same German text" for pp.20-29 and pp.40-104 is too strong. My independent count supports "same work, different redaction; close to word for word only in pp.69-98 (in part) and pp.99-106". [derived]

## Where we agree

1. The source is Figulus, Thesaurinella Olympica aurea tripartita, Part 3, 1608, archive.org 10220431bsb (same OCR file: sha256 eed5830e...2f62b9 in both runs). [measured]
2. Gerlach (cipher by 1572) is earlier than the print, so the print is not his exemplar. [sourced: Wellcome catalogue, re-read today]
3. The Geber quotation (pp.41-42) stands in a different place from the rest. [measured]
4. Their passage 4 (pp.91-92, "dealbate latonem" and the German gloss): my script aligns the same pages to the same leaf (137), 60 and 29 words in common. [measured]
5. Pp.7-19 do not match (they tested; I did not).

## Disagreements

| # | First agent | This check | Evidence |
|---|---|---|---|
| 1 | Verdict: pp.20-29 and pp.40-104 "are the same German text" | **Too strong.** pp.20-29: 0 aligned passages, 0 of 1,011 words. pp.40-68: 1 passage (a Latin quotation), 22 of 1,664 words. pp.69-98: 24 passages, 584 of 3,276 words, 3 pages near word for word. | CHECK_v1_0.md tables; align4.json |
| 2 | Bar "4 passages match in order" treated as proof of the same text | Four or five shared passages prove a common work. They do not show the wording is the same in between. Two of the five are paraphrases, not matching wording (their 1 and 2). | Page images, leaves 125 and 129 |
| 3 | Passage 1 pairs Gerlach p.20 with the print's gold sentence (leaf 125) | The closer partner is **Gerlach p.48**, which is that sentence reworded clause by clause. Pp.20-29 is a ten-page working recipe that the print does not have; the print says it gives the process only "so weit zugelassen ist dem Menschen zu offenbaren". | Image leaf 125 (printed p.126) |
| 4 | Passage 2 pairs Gerlach pp.26-27 (chamois leather, glass, sigillum) with print leaves 128-130 | Gerlach has this step **twice**: pp.26-27 and pp.68-70. The print's wording ("auff einem warmen Sandt", "Glaßschalen", "damit keine Feuchtigkeit darbey bleibe") is that of **pp.68-69** ("auf einem warmen sande in einer saubern glasschalen domit keine feuchtigkeit darbei bleibe"); pp.26-27 has "warmen aschen" and "ein mal oder uiere". My script aligns p.69 to leaf 128 (score 21) and scores pp.26-27 at 6 and 8 (noise). | align4.json; fig_leaves.json leaf 128 |
| 5 | Passage 5 pairs Gerlach p.104 ("rex triplici diademate") with print leaf 138 | The saying occurs **twice in both texts**. Gerlach p.94 ("nam ibi generatus est rex") goes with leaf 138 (the Tractatus); Gerlach p.104 ("wie den alle philosophi sagen quod hic generatus sit rex") goes with leaf 141 (the Arcanum), which has the same lead-in "wie dann alle Philosophi sagen". The first agent crossed them. Its offset order still holds. | fig_leaves.json leaves 138, 141; reading pp.94, 104 |
| 6 | The Practica is taken to run pp.40-104 as one tract | **Pp.99-106 are a separate item in the print**: "Sequitur Arcanum de multiplicatione philosophica in qualitate" (printed pp.141-143), and Gerlach heads p.99 "multiplicatio philosophica". The Tractatus proper ends on Gerlach p.98 with the print's closing sentence. The match runs to p.106, not p.104. Ferguson lists the Arcanum as its own item too. | Images leaves 140, 141; Ferguson i, Figulus entry |
| 7 | Reprints 1682 and 1770 cited as sources | The 1682 archive.org OCR is unusable (Fraktur read as roman). I did not open the 1770 item. Not a disagreement on substance. | src_figulus1682 |
| 8 | No control reported | Control run here: five other tracts of the same volume and Gerlach's own pp.107-178, all at noise (highest 13 against a threshold of 14; target tract up to 141). | CHECK_v1_0.md |

## Correction to my own CHECK_v1_0.md (found while comparing)

In "Order" I listed p.94 ("triplici diademate") as out of order, mapped to leaf 141. Wrong: its true partner is leaf 138, in order (see row 5). The OCR of leaf 138 dropped "Rex Triplici", so the script took the second occurrence. The only real out-of-order passages are the Geber quotation (p.42) and the Turba saying on p.79. CHECK_v1_0.md is left as stamped; this file corrects it.

## Prior-art top-up

Searched today (web search and direct reading of sources):

| Source | Result | Tag |
|---|---|---|
| Wellcome catalogue, MS.309 (wellcomecollection.org/works/qb3carav) | Names no source text or author other than Gerlach; no Lull, no Figulus; no bibliography | [sourced] |
| alchemywebsite.com list of Wellcome MSS (mss716) | MS.309 entry names no source | [sourced] |
| Ferguson, Bibliotheca Chemica (1906), i, Figulus entry; ii, Lullius cross-references (full text searched locally: prior/ferguson1_djvu.txt, ferguson2_djvu.txt) | Lists "Raymundus Lullius: Tractatus de praeparatione Lapidis Philosophici, p.146" and "Arcanum de Multiplicatione Philosophica in qualitate, p.193" in the 1682 edition, and under Lullius only "See FIGULUS". No manuscript, no Gerlach, no comment on the tract's origin | [sourced] |
| Glasgow, Strathclyde, Andersonian MS. Young 7 (alchemywebsite mss1549) | A late 18th-century copy of the same tract "copied from Benedictus Figulus' Thesaurinella Olympica, Frankfurt 1682". A later copy from the print, not a link to Gerlach. New to the file | [sourced] |
| Web searches: MS.309 or Gerlach with Lull/Figulus; the tract title; Figulus with Pereira/Telle/Ferguson; Llull DB | No scholar found linking MS.309 or Gerlach to this tract | [measured: 6 searches, none positive] |
| Pereira, The Alchemical Corpus Attributed to Raymond Lull (1989) | **Not checked**: no searchable full text reached. The Pereira paper fetched (prior/Pereira.pdf, "Per una historia de l'alquimia a la Catalunya medieval") has no hit for Figulus, Thesaurinella or Wellcome | [measured for the paper; catalogue unverified] |
| Telle (on Figulus; Corpus Paracelsisticum), Kahn (Alchimie et paracelsisme) | **Not checked**: not open online | [unverified] |

Verdict on prior art: **no published link found; not excluded.** The three works not checked are the ones most likely to hold one.

### Phrases for Malcolm's prior-art sheet (Google Books / HathiTrust; I cannot search these)

1. "Tractatus de praeparatione lapidis philosophici" Lullius Figulus
2. "de benedicti lapidis philosophici praeparatione"
3. "Arcanum de multiplicatione philosophica in qualitate"
4. "Lux in tenebris lucens Raymundi Lullii"
5. "Thesaurinella" Pereira "Alchemical Corpus"  (look in her list of spurious and vernacular items, and the index under Figulus)
6. Telle "Benedictus Figulus" "Thesaurinella" Lullius   (Telle, "Benedictus Figulus. Zu Leben und Werk eines deutschen Paracelsisten", Medizinhistorisches Journal 22, 1987; and Corpus Paracelsisticum) [unverified citation: check the reference]
7. Kahn "Figulus" "Thesaurinella" Lulle
8. "Gerlach" OR "Girlach" "Occulta scripta chymica"
9. "Practica de lapide benedicto philosophorum"
10. "durch die Quartier oder" "zum allerhöchsten gereiniget"
11. "durch ein semisch Leder"
12. "Proceß der rothen und weissen Medicin" "so allein im Gold gelegen"
13. "Mercurius Solis" "Sigillo Hermetis" "3. Theil deß Glases leer"

Also worth a look: the Figulus translation of Ventura, "Rosarii novi Olympici et benedicti pars altera ... de lapide benedicto philosophorum" (Basel 1608, Wellcome works/jepvtt43). The title phrase is close to Gerlach's "Practica de lapide benedicto philosophorum". Not compared. [unverified lead]

## Suggested wording for any filing

"Gerlach's Practica (pp.40-98) and multiplicatio (pp.99-106) are an earlier German redaction of the pseudo-Lullian Tractatus de benedicti lapidis philosophici praeparatione and the Arcanum de multiplicatione philosophica printed by Figulus in 1608. The second half runs close to the print, with pages word for word; the first half and the gold process of pp.20-29 are the same matter in different words. Counted against a poor OCR; no person has checked."
