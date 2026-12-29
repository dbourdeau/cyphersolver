# weiden1918: postcard to Betty Kögner, Weiden to Mitterteich, 20 May 1918

Status: read. 11 of 12 words in cipher (one sign at the edge of the envelope is open; the floor for short texts is used).
Method: key recovered from ciphertext-only, with the clear words around the groups as a guide.
Catalogue: 5474.

[HCPortal record 1064](https://crypto.hcportal.eu/dashboard/cryptograms/1064), postcard collection of Tobias Schrödel. The scans are linked, not copied.

[Transcription](transcription.txt) · [key](key.tsv) · [key output](decryption.txt) · [German](reading.md) · [English](translation.md) · [check](verify.py)

## What it says
The card is in plain German ("Liebe Babet") except nine groups. The groups hide little: "mit ihrer besseren Hälfte", "Grüße an sie", the name Anton, and "Mitterteig und Weiden hogleben", a cheer for the two towns of the postmark and the address.

## The cipher
One sign for each letter: figures, + for i, - for n, and a few drawn signs. The root sign v stands for t (6 times), h (3 times) and l (once). On the scan these are drawn a little differently, so the writer may have used three signs; ten examples are too few to say. ä and ü are the signs for a and u with two strokes above.

## Test
`python verify.py`: 63 signs, every letter of the reading is a value of the key. There are few signs for the number of values: six signs of the key occur once, and v stands for l once. What supports it is the clear text. The groups fit after *Viele*, after *Von* and before *habe ich auch eine Karte bekomen*, and *und* joins the two towns that stand on the postmark and in the address. No name or word was put in from outside. No statistical test was made: the text is too short.

## Transcription doubts
- C3, last sign - read: 2; checked: image, decode (it would be e, and no word follows from it); on the clover leaf at the edge of the envelope, not clear
- C3, fifth sign - read: 5; checked: image, decode; clear, gives the s in *Hälfste*
- mark before C8 - read: no sign of its own, only the dot that ends *Weiden*; checked: image, decode; the contributor reads `!` there

## Limits
- All readers are AI models. No person has compared the signs with the scan.

## Remaining gaps
- last sign of C3 - blocker: illegible; at the edge of the glued envelope

## Escalation
- [x] siblings - no other card to Betty Kögner known
- [x] clear-pages - both sides read
- [x] known-keys - not needed
- [x] print - see Prior work
- [x] key-rebuild - every sign has a value
- [x] retry - every group looked at again on the scan

## Prior work
hcsolve (JOPPA5) has a [partial attempt](https://github.com/JOPPA5/hcsolve/blob/main/ciphers/hcp-1064/SOLUTION.md) of 3 November 2026: seven groups, e for 2, no reading. No solution was found on HCPortal or in its AI register (24 December 2026).

## Credit

Vincent Johansson (OrjanLax345), issue #3463, 23 December 2026: transcription, key and reading, made with Google Gemini, MIT licence. Lead: catalogue 5474.

## Independent verification (29 December 2026)

Independent inspection (blind for C1-C7; C8 and C9 corrected after comparison) by `kubafracek` (with Google Gemini in Antigravity) from the unresized HCPortal master JPEGs (3469 × 2298 RGB, media 3252 and 3253), using rotated crops and green-channel separation over the clover wreath, before reading any repository files in `targets/weiden1918/`.

- **Blind pass coverage:** captured `C1`–`C8` on the picture side (`C9` on the address side was missed on the first pass because the initial crop was rotated upside down, and verified directly after rotating the panel upright).
- **Group-by-group comparison with `transcription.txt`:**
  - `C1`: blind `3 + √ . + √ 4 2 4` vs `3 + v . + v 4 2 4` (9/9 exact; `mit ihrer`).
  - `C2`: blind `⊢ 2 5 5 2 4 2 -` vs `B 2 5 5 2 4 2 -` (8/8 exact; `besseren`).
  - `C3`: blind `√ 6″ √ ·) 5 √ 2 , 2` vs `v 6" v F 5 v 2 . 2` (9/9 exact; comma-like thick dot before the trailing `2`).
  - `C4`: blind `[6/8/0̶] 4 ẍ 5 2` vs `8 4 x" 5 2` (4/5 exact; first glyph confirmed as narrow `8` against `C6`/`C8`).
  - `C5`: blind `6 - 5 + 2 ,` vs `6 - 5 + 2 .` (6/6 exact; `an sie`).
  - `C6`: blind `3 + √ √ 2 4 √ 2 + 8 :` vs `3 + v v 2 4 v 2 + 8 .` (10/11 exact; after `8` there is a thick dot plus a small curved stroke/wave above-right, separate from the `ŭ` arc over `und`, not a cipher letter).
  - `C7`: blind `[e/l/s?] 2 + ⊙ 2 - .` vs `W 2 + D 2 - .` (7/7 structural match; `W` is a looped cursive glyph, `D` is a circle with a thick central dot).
  - `C8`: blind `√ 0 8 √ 6 √ 6 -` vs `v 0 8 U 2 B 2 -` (4/8 before orientation fix; the initial crop was read upside down, turning `2`s into `6`-like loops and tilting `U`/`B`; re-inspection upright confirms all 8 signs, with `B` showing the stem-and-arm shape tilted slightly along the margin curve).
  - `C9`: verified directly on the rotated address-side crop as `6 - v 0 -` between clear `Von` and `habe ich auch eine Karte bekomen` (`Anton`, 5/5).
- **Additional palaeographic notes:**
  - **Last sign of `C3`:** green-channel separation over the clover leaf shows the trailing `2` (`e`) is physically legible on the leaf edge, with only printed floral ink (no further concealed cipher sign) to its right. It remains semantically unexplained as a second `e` after *Hälfste*.
  - **Mark before `C8`:** immediately after the period ending `C7` (*Weiden*), the right-margin strip contains a distinct vertical stroke and dot (`!`) aligned with `C8`, corroborating the contributor's `!` reading rather than only a trailing period.
  - **Date:** handwritten date on the address side clearly reads `20/5 18`, matching the Weiden `(Opf.) 2` postmark (`20 ... 18`).
- **Script re-run:** `python -B targets/weiden1918/verify.py` reproduces (`63 signs, 17 different; all letters of the reading are values of the key; 7 sign-letter pairs occur once`). All existing transcription, key and reading files are left untouched.
