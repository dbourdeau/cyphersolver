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
- The stated key applied to the printed text gives 96 cipher words (the plain headings THIRTEEN and THIRTEENTH not counted): **71 are
  his reading word exactly (0.740)**; 23 differ by a one- or two-letter slip that he lists (n for u, a dropped letter, i for e;
  466 thgusand, knoiz, iely; 467 fuxh; 520 sno for suo four times (words 4, 10, 16 and 21: the key gives 'ygu' each time), lely for iely, npk, yqlz and others; 539 yloz, yzbi, zbfi,
  xifefilx; 753 jhguz, clyug, bmijzbug), read from the sense; 2 are doubtful (520 b'mpl, 539 Jeysuo). The key is reproduced
  and the reading is coherent; the share by key output is under the 0.95 bar. By the repository's reading count
  (`research/reading_audit/v10_relabel.py`, every repaired word a hole) the five readings give 0.889, 0.900, 0.538, 0.636 and 0.786
  (pooled 0.625).
- Labels corrected after the claims review (7 Dec 2026): the fourth 'sno' of No. 520 (word 21) had been labelled E but outputs 'ygu', a slip like the
  other three; 'ahpl' (key gives 'have') and 'mux' (key gives 'for'; the reading joins it to the next word as 'forgotten', a word-division
  matter) equal the reading and are now E. Net 71 exact, 23 slips, 2 doubtful (0.740); the earlier 70/24 was a mislabelling.
- Strict count: the script doubles only the letter before an apostrophe, and the E label tolerates three rules the script does not apply.
  (a) Two words come out one doubled letter short (elzlx = 'leter', No. 466; qbes = 'wily', No. 753; no apostrophe printed). (b) Five are exact only if
  the apostrophe may double the letter after it (the either-side rule): faany twice (Nos. 466, 467), bleesings, leeter (No. 467), gueesed.
  (c) Two are exact only with cipher c = l: consojation (466) and bjess (753). Without all three, 62 of 96 (0.646); without (a) alone, 69 (0.719).
  The profile and results give 71 of 96 as the key-output figure.
- Not checked: the slips against The Times (the 1881 book has misprints; his own example is No. 531, where Babbage's clipping on
  Cryptiana reads czyq/dyziu and the book czyg/dyzin), the annealing run and its controls, his prior-work search.

## Prior art

His check: not in Cyphersolver, not on Cryptiana (babbage2.htm), not in the 1881 editor's notes, no web hits. **Not checked, by him
and here: Jean Palmer (Tony Gaffney), *The Agony Column Codes & Ciphers* (2005)**, which catalogues hundreds of these advertisements
and probably reads many; Klaus Schmeh's blog (research/top50/arts/29.txt, 30.txt) calls it a source of solved and unsolved Times ads.
Whether the reading is first is therefore open; `prior_solution` is "unknown".

## Remaining gaps

- The Times pages (Times Digital Archive, Gale) against the 1881 text: the 23 slips may be misprints of the book - blocker: needs-physical-access
- Prior art in Jean Palmer 2005 - blocker: needs-physical-access (printed book)
- Doubtful or unread words: 520 b'mpl (I love) and zahgel (thanks), 539 Jeysuo (bless you) and xifefilx (remember) - blocker: too-short (one occurrence each)

## Escalation

- [x] siblings: no sibling key in this repository; the same writers appear in the "Kensington" series he mentions (not filed here)
- [x] clear-pages: the headings THIRTEEN and THIRTEENTH are plain
- [x] known-keys: his key applied; no archive key exists
- [x] print: Cryptiana (Babbage page) and the 1881 editor's notes searched by the contributor, nothing; Palmer 2005 is a printed book not seen by anyone here (kept as a gap)
- [n/a] key-rebuild: the key reads; the holes are slips and one-offs
- [x] retry: replay of the key on the printed text, 7 Dec 2026 (decode.out)

## Transcription doubts

The printed text is Clay 1881 (Gutenberg), not The Times; there is no image to enlarge, so every doubt below is checked against the decoded text only, and the book itself may be misprinted.

- 'zanoyhgk' (No. 466, word 1) - read: thousand; checked: image (none exists here: the text is Clay 1881 as on Gutenberg, no image of The Times was seen), decode (key gives 'thgusand'); a slip of one letter (cipher n, which decodes to g, where u is needed), read from the sense
- 'knoiz' (No. 466) - read: doubt; checked: image (none), decode (key gives 'dgubt'; cipher n where u is needed)
- 'b\'mpl' (No. 520) - read: I love; checked: image (none), decode (key gives 'iifve'); doubtful, one occurrence, kept as [?]
- 'sno' for 'suo' (No. 520, four times) - read: you; checked: image (none), decode (key gives 'ygu'); the same slip each time, so more likely the printer's than the writer's, not checked against The Times
- 'zahgel', 'lely', 'npk', 'yqlz' (No. 520) - read: thanks, bless, God, sweet; checked: image (none), decode (slips of one or two letters); 'ahpl' (key gives 'have') and 'mux' (key gives 'for', which the reading joins to the next word as 'forgotten') are not slips of the key output, the latter a word-division matter; readings from the sense
- 'yloz', 'zusus', 'yzbi', 'zbfi', 'xifefilx', 'flyuf', 'lzbfly' (No. 539) - read: sent, to you, still, time, remember, sometimes; checked: image (none), decode (slips of one or two letters)
- 'Jeysuo' (No. 539) - read: bless you; checked: image (none), decode (key gives 'clsyou'); doubtful, one occurrence
- 'jhguz', 'clyug', 'bmijzbug' (No. 753) - read: cannot, lessen, affection; checked: image (none), decode (slips of one or two letters)
- 'fuxh' (No. 467) - read: more; checked: image (none), decode (key gives 'mora')

## Credits

Anton Zaytsev (key and reading, issue #1403); Alice Clay (the printed text). Tools as he words them: an AI model for code and the first
reading, Python scripts (quadgram solver with shuffled-ciphertext controls).
