# BnF Greek manuscripts, end leaves, oldest first (27 Dec 2026)

Claude session, model claude-opus-5-6. Aim: unread ciphertext on the first and last leaves of the BnF Greek books (Grec, Supplément grec, Coislin). The earlier sweep `sweep_2026-12-25_bnf_greek` (258 volumes) covers other books.

**Result: 69 volumes seen, 914 images (the wrong images linked to Grec 430 are counted in the 914). No certain cipher. One doubtful item is in `candidates.json` (Coislin 105 f. 1v).**

## What was viewed and how

- Queue: 3,336 digitised volumes, sorted by the first century number in the BnF notice (`scripts/list.py`). 4th to 9th c.: 56 entries, all done. 10th c.: 14 of 141 done. 11th c.: 0 of 410.
- For each volume: the boards or cards, the first two or three leaves, the last three or more leaves (`scripts/get.py`, later `scripts/get2.py`, which reads the folio labels). Usually 11 to 15 images at 900 px wide, from the IIIF server openapi.bnf.fr, one download lane.
- The images were put on contact sheets (`scripts/sheet.py`, `sheet2.py`) and every sheet was looked at. Odd places were fetched larger (1,500 px wide or a cut-out of the full scan) and turned where needed.
- Many volumes are black and white films of double pages without folio labels. For these the folio numbers here come from the page or from counting, and are less sure.
- `books_seen.tsv`: every volume with ark, date, views seen and a remark. "(queue)" after a date means the first century number in the notice, not checked. Six volumes sorted as early are of the 16th c., and Coislin 60 is of 1345 with older guards.
- Grec 430: the linked images show another item (a card index of Italian manuscripts). The roll was not seen.

Only end leaves were seen. Nothing here says anything about the inside of the books.

## Candidate, doubtful

**Coislin 105 f. 1v, foot of the page** (image 4, left page; later note in a book the queue gives as 10th c.). Two rows of single spaced letters. My reading from a cut-out of the full scan:

    row 1   α ε μ τ λ χ and a damaged sign (ρ or β ?)
    row 2   αλλη.. λλη.. /  α χ ε μ ν α α(ω?) τ(π?) α(ω?) λ α υ χ  and a short word above the end
    below   λην πρεξ.. (?), a few joined letters

- The letters make no words. α, ε, μ, τ, λ, χ come back in both rows.
- Tried without result: Byzantine numeral cipher, reversed alphabet, all shifts of the 24-letter alphabet, reading backwards. The number sums (1076; 4207 or 2030) were not matched to a name.
- About 20 letters with several doubtful: too short to solve alone. It can as well be a row of initials, marks or a pen trial. It is not shown to be a cipher.
- Prior art: nothing in our catalogue or leads for a Coislin 105 note. One web search found no reading. R. Devreesse, *Le fonds Coislin* (1945), and Omont's notice were not checked for this note.

## Doubtful places not read, probably not cipher

| Volume | Place | What it is |
|---|---|---|
| Grec 856 | p. 751 | "+ιγο + αβξη..ις", about 7 signs beside plain verses, perhaps a name |
| Grec 923 | f. 394v | loose note of 4 or 5 signs |
| Grec 1476 | f. 102v, foot | about 8 signs, probably a count of leaves |
| Coislin 202 | f. 14v | two signs after a worn plain line |
| Grec 63 | f. 267v | two rows of looped strokes, by their form signatures drawn in one line; names not read |
| Coislin 246 | views 278, 279 | more than ten signatures of the same kind and a row of joined, crossed letters like a monogram; names not read |
| Coislin 347 | last leaf, foot | one line of abbreviated Greek, ordinary letters |
| Grec 279, 705, 1470, 216; Coislin 241 | see `books_seen.tsv` | worn or very abbreviated ordinary Greek, not read in full |
| Coislin 2, 187 | view 3 foot; f. 192v margin | worn pen trials |

## Looked odd, identified

- Coislin 249 f. 168v: the 24 letters in three rows of eight, each marked ͵ατλγ (1333). Read as a number puzzle: the letters add up to 3999, and each row to 1333 (rows α β γ ζ κ χ φ σ; δ ω λ ν ξ π τ θ; ε η ι μ ο ρ υ ψ; checked by adding; σ, ω, θ and ψ are unclear on the film and taken from the sum). The printed notice in the volume names it: "Computum xxiv. alphabeti litterarum (168)".
- Coislin 224, last leaf verso: "α να νε α να ε ε ε" with neumes above, a singing formula. F. 375v: table of the Hebrew alphabet, named in the notice.
- Grec 1470 f. 1r: a row of single letters is the alphabet written upside down.
- Coislin 60 f. 348: a line that looks like cipher is Slavonic (reading tentative).
- Coislin 242, last leaves: explanation of the critical signs used in the margins, in clear Greek.
- Coislin 236, first leaf: maxims in alphabetical order.
- Coislin 20, end: a pasted account of sums. Grec 2934: counts of leaves, quires and speeches.
- Coislin 120 f. 1v: large shelf note "βιβλίον τῆς τρί(της) θέσεως" with pen trials.
- Grec 48 f. 257v: note in Arabic script, ordinary hand, not read.

## Hosts

- gallica.bnf.fr was not used (bot check). openapi.bnf.fr worked, with some 502 and 504 answers that passed on retry.
- Most larger images come at 1,500 px even when 2,000 is asked. A region of the full scan (`/x,y,w,h/1500,/`) gives more detail.

## Left to do

- 127 volumes of the 10th c. (next in the queue: Coislin 25) and all 410 of the 11th c.; then the later centuries.
- Grec 430 (right images to be found). Grec 797: the first old leaf was not seen, only the guards.
- Coislin 105: check Devreesse 1945.
