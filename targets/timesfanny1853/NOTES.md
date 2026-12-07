# The Times personal column, 1853-56: Willie and Fanny (Clay 1881 Nos. 466, 467, 520, 539, 753)

Status: read in part (`profile.json`; round 20, 7 Dec 2026). Class read in part; no page yet (owed, with a claims review).

Five advertisements in The Times personal column, 9 and 13 July 1853, 20 May 1854, 21-23 September 1854 and 13 September 1856, as
printed in Alice Clay (ed.), *The Agony Column of the "Times" 1800-1870* (London, 1881), Nos. 466, 467, 520, 539 and 753 (Project
Gutenberg ebook 54658); copied to `clay1881_ads.txt`. The editor gives no reading. **Contributed by Anton Zaytsev (GitHub antalez),
issue #1403, 7 Dec 2026**, who worked from the book text only; no image of The Times was used by him or here.

## The key and the reading (his; replayed here)

One reciprocal alphabet in two blocks, `a b c d e f g <-> h i j k l m n` and `o p q r s t <-> u v w x y z`; an apostrophe doubles a
letter (Wil'ie, Fa'ny, ble'sings); cipher c, which the key gives as j, also stands for l (consolation, bless, lesson). He found it
by simulated annealing with English quadgrams over all five advertisements at once (they share the words Mh'gs = Fanny, Khxebgn =
Darling, fhxdy = marks, nuk = God; score -10.45 per quadgram, shuffled controls reported by him, not re-run), then by hand. The
reading is a correspondence between "Willie" (Qbe'bl) and "Fanny" (Mh'gs): 466 Willie, about to sail ("We are off"), thanks Fanny
for her letter and tells her never to doubt his love; 467 Fanny says the letter is "again guessed" and bids him try once more
(the July 1853 advertisements were being read in public); 520 Willie loves her better than ever, thanks her for "Mark's papers";
539 and 753 (headed THIRTEEN and THIRTEENTH, in plain) send good wishes and speak of "no marks" for a long time. English; no
translation needed.

## Checked here (`decode.py`, output `decode.out`)

- Gutenberg ebook 54658 holds the five advertisements at the numbers and dates he gives, with the ciphertext he quotes.
- The stated key applied to the printed text gives 96 cipher words (the plain headings THIRTEEN and THIRTEENTH not counted): **70 are
  his reading word exactly (0.729)**; 24 differ by a one- or two-letter slip that he lists (n for u, a dropped letter, i for e;
  466 thgusand, knoiz, iely; 467 fuxh; 520 sno for suo four times, lely for iely, npk, yqlz and others; 539 yloz, yzbi, zbfi,
  xifefilx; 753 jhguz, clyug, bmijzbug), read from the sense; 2 are doubtful (520 b'mpl, 539 Jeysuo). The key is reproduced
  and the reading is coherent; the share by key output is under the 0.95 bar. By the repository's reading count
  (`research/reading_audit/v10_relabel.py`, every repaired word a hole) the five readings give 0.889, 0.900, 0.538, 0.636 and 0.786
  (pooled 0.625).
- Not checked: the slips against The Times (the 1881 book has misprints; his own example is No. 531, where Babbage's clipping on
  Cryptiana reads czyq/dyziu and the book czyg/dyzin), the annealing run and its controls, his prior-work search.

## Prior art

His check: not in Cyphersolver, not on Cryptiana (babbage2.htm), not in the 1881 editor's notes, no web hits. **Not checked, by him
and here: Jean Palmer (Tony Gaffney), *The Agony Column Codes & Ciphers* (2005)**, which catalogues hundreds of these advertisements
and probably reads many; Klaus Schmeh's blog (research/top50/arts/29.txt, 30.txt) calls it a source of solved and unsolved Times ads.
Whether the reading is first is therefore open; `prior_solution` is "unknown".

## Remaining gaps

- The Times pages (Times Digital Archive, Gale) against the 1881 text: the 24 slips may be misprints of the book - blocker: needs-physical-access
- Prior art in Jean Palmer 2005 - blocker: needs-physical-access (printed book)
- Doubtful or unread words: 520 b'mpl (I love) and zahgel (thanks), 539 Jeysuo (bless you) and xifefilx (remember) - blocker: too-short (one occurrence each)

## Escalation

- [x] siblings: no sibling key in this repository; the same writers appear in the "Kensington" series he mentions (not filed here)
- [x] clear-pages: the headings THIRTEEN and THIRTEENTH are plain
- [x] known-keys: his key applied; no archive key exists
- [ ] print: Palmer 2005 not seen
- [n/a] key-rebuild: the key reads; the holes are slips and one-offs
- [x] retry: replay of the key on the printed text, 7 Dec 2026 (decode.out)

## Credits

Anton Zaytsev (key and reading, issue #1403); Alice Clay (the printed text). Tools as he words them: an AI model for code and the first
reading, Python scripts (quadgram solver with shuffled-ciphertext controls).
