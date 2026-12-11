# Vetting, dbourdeau (2026-11-30)

Run in Claude Code (Claude Sonnet 5.5) for dbourdeau, following `research/VET.md`. One lead. Nothing here is committed, and
`research/leads.json` was not edited (the project applies the file after review, `vet.py --apply`).

| Lead | Verdict | Why |
|---|---|---|
| 3857 | `open` | Gotha A 1299 (+ BnF Arabe 2764): sign lines inside Arabic prose seen at full size; no reading on the leaf, in print or on DECODE; seven searches. |

`python research/vet.py --check research/vetting_2026-11-30_dbourdeau/vetting.json` prints `result: pass`.

## What I looked at myself

- Gotha fol. 106v (image 218, 1837 x 2581) in 700-px crops at full size: four underlined sign lines (digit-shaped glyphs, tally
  strokes, a few plain Arabic letters), the red heading "kitaba thalitha", pictographic rows, and an Arabic sentence ending
  "its writing is thus" before more sign lines. The other pages (34v, 36r-36v, 102r, 106r, 111v, 117r-117v) are the sweep's
  readings in `research/sweep_2026-11-30_gotha_arabic/`; I did not re-open them.
- Paris Arabe 2764 views 69 and 70 (1800 px): view 70, right page, top, is a red-headed table "qalam al-Qibt 'ala abjad" with
  signs and small letters above some of them. Recorded as `key_in_volume`, not tested.
- De Sacy 1810 (archive.org text) and El Daly's UCL thesis (text extracted and searched): both read in the source, not at second hand.

## A judgment to check before promotion

`open` assumes the sign lines encode language. For: the scribe calls them writing (kitaba) and numbers them (first, second,
third); Pertsch says the text is often written in secret alphabets; de Sacy says one alphabet is used instead of the Arabic one
and its values can be found by comparing places; plain Arabic words stand inside some lines (sweep reading of 36v and 102r).
Against: El Daly calls the scripts in these manuals pseudo-ancient Egyptian and Coptic inserts meant to impress, and says the
decipherments the author claims on Paris fols. 66a-b and 70b are wrong (he does not discuss the sign lines themselves); the
sweep's counts (index of coincidence 0.156, a digit-shape 37 percent of tokens) do not look like one sign per letter. If a
reviewer reads this as a pseudo-script, the lead should be `unvetted` or `not_cipher`; an Arabic reader on the sentence that
introduces the signs (Gotha 36r, 106r) and on the Paris view-70 table would settle it.

## Routes

- Gotha viewer (`dhb.thulb.uni-jena.de`): a proof-of-work check that solves itself and then needs a click on "Continue" in Chrome;
  curl gets the check page. After that the IIIF image URLs open in Chrome. Images were viewed, not saved.
- BnF: plain curl through `openapi.bnf.fr` IIIF works; views were saved to the scratchpad, outside the repository.
- archive.org text files and the UCL thesis PDF work with curl.
- qalamos.net: unreachable from curl and Chrome on 30 Nov (connection error, not a bot check).
- GitHub issue and pull request search (`gh api`): no open issue or pull request names 3857 or the manuscript.

## Left

- An Arabic reader for the prose around the signs and the grey labels (Gotha 36r, 106r; Paris views 69-70).
- Pair the Paris view-70 table with the Gotha sign lines (the one key in the volume).
- Qalamos record and the Gotha catalogue notes for A 1299; Tomokiyo's site was not crawled (frameset).
- Arabe 2765 and 2767 (El Daly: related manuals with the same text) and Gotha A 2095, A 2507 are unopened.
- Credit: Gotha and BnF images are not for the site as they stand.
