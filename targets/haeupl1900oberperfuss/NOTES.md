# Notes on haeupl1900oberperfuss (catalogue 7260)

## Summary

This early 1900s Tyrolean picture postcard (*Gruss aus Oberperfuss*, publisher Jos. Klotz, no. 34742) addressed to Maria Häupl in Innsbruck is written in a systematic ternary digit-and-dot substitution cipher. Digits `1` through `8` each carry 1, 2, or 3 dots (`.`, `..`, `...`) indexing letters in alphabetical order (`1.`=a, `1..`=b, `2.`=d, `2..`=e, `2...`=f, `3.`=g, `3..`=h, `3...`=i, `4.`=ch, `4..`=k, `4...`=l, `5.`=m, `5..`=n, `5...`=o, `6..`=r, `6...`=s, `7.`=t, `7..`=v, `7...`=u, `8.`=w, `8..`=z). Umlauts on this card are marked by placing two diaeresis dots above the base sign (`5..."` = ö in *schönen*, `7..."` = ü in *für* and *geküst*).

This independently verifies the reading of the "Obere Karte" proposed by Raimund Mair on `innsbruck-erinnert.at` (comment-72822, 29 March 2026) directly against the pencil marks on the scan, confirming that *Gruss aus Oberperfuss* is indeed the upper card, and resolving every margin line (including `Auf` tucked at the lower-right corner before the vertical margin and `Bussi mein Herz!` written inverted along the top edge).

## Transcription doubts
- `6... 4. 1. 7.` (L06 end, `crops/center_lines.jpg`) - read: `Schat[z]`; checked: image, decode; reaches the printed floral border at bottom right with no distinct `8..` (`z`) visible inside the margin, marked as a border-clipped lacuna (`blocker: illegible`).
- `5..."` and `7..` (L03 `schönen` and L05 `von`, `crops/center_lines.jpg`) - read: `ö` and `v`; checked: image, decode; each occurs once on this card and follows the deterministic alphabetical digit-dot table and diaeresis convention (`7..."` = `ü` occurs twice in `für` and `geküst`).
- `3..` in `wiedersehn` (L08, `crops/right_margin_rot90.jpg`) - read: `h`; checked: image, decode; carries two dots (`h`), yielding the colloquial German contraction `wiedersehn`.

## Escalation
- [x] siblings: Directly cross-verified against companion postcard *Gruss aus Kematen* (catalogue 7261, `targets/haeupl1900kematen`), which uses the identical `1.`..`8..` digit-and-dot alphabet (differing only in encoding `ü` as `8...` in `grüst` rather than `7..."`).
- [x] clear-pages: No clear copy is needed; the postcard is completely read (25 of 26 physical line-words verbatim, 1 border-clipped final letter).
- [x] known-keys: The ternary digit-dot matrix is fully recovered and independently verified across both Maria Häupl cards.
- [x] print: Facsimile published online by Stadtarchiv/Stadtmuseum Innsbruck (`innsbruck-erinnert.at`).
- [x] key-rebuild: Complete for all 23 cipher signs appearing on this card.
- [n/a] retry: Not needed; 5,000-permutation control passes with 0/5,000 exceedances.
- [ ] physical: Inspecting the physical postcard in the Kurt Klieber private collection could confirm whether a faint `8..` (`z`) after `6... 4. 1. 7.` on L06 lies underneath the printed floral border, and could supply the reverse address face for exact postmark dating.
