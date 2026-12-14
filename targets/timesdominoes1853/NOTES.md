# The Times personal column, 23 December 1853: DOMINOES (Clay 1881 No. 493)

Status: read in part (`profile.json`; round 20, 7 Dec 2026). No page yet (owed, with a claims review).

*The Times*, personal column, Friday 23 December 1853, headed DOMINOES, as printed in Alice Clay (ed.), *The Agony Column of the
"Times" 1800-1870* (London, 1881), No. 493 (Project Gutenberg ebook 54658); copied to `clay1881_ad.txt`; no reading is given there.
**Contributed by Anton Zaytsev (GitHub antalez), issue #1405, 7 Dec 2026**; from the book text only, no image of The Times.

## The key and the reading (his; replayed here)

A designed substitution of 12 letters and the 10 digits: plain a b c d e f g h i l take z y x j h g f d c b (the consonants b c d f g h
j x y z in reverse order), plain m n o p r s t u w y take the digits 0-9 in order; k stays; cipher l also stands for n (promenades, going; the issue text as filed said cipher b, but the replay and the printed words need l: b is plain l in talks and would; corrected here, not yet confirmed with him). He found it by an
injective annealing solver on the 22 symbols with English quadgrams (16 restarts, -9.58 per quadgram against -13.16 for the shuffled
ciphertext; a homophonic run failed), and saw the regular structure afterwards. Reading: "I am glad to learn that your sister
promenades with you. It shows your authority. Would that I had as much! Willy dines with me on Friday. He talks of going abroad."
A private note between relatives or friends; no sender or recipient named.

## Checked here (`decode.py`, output `decode.out`)

- The stated key applied to the 31 cipher words: **23 are his reading exactly (0.742)**; 5 carry a one-character slip (czo for the
  digit 0 written as o, y27 for you, jc7h5 for dines, 8cbd for with, 3420hlzh5 without the d); 3 are doubtful ('bhz4 bhz6', read
  learn that, and '17', read on). The key table is regular as he says (the consonants reversed, the digits in order); it is read
  out of the replay, not shown independently. By the repository's count (v10, repaired words as holes) 0.727 (33 words counted, 9 holes, 24 read): read in part.
- Not checked: the slips against The Times, the solver run and its controls, whether the writer meant the digit-and-letter mix as a
  game ("dominoes").

## Prior art

His check: not in Cyphersolver, not on Cryptiana, not in the McGill library posts on Times ciphers, no web hits. **Not checked:
Jean Palmer 2005** (*The Agony Column Codes & Ciphers*). `prior_solution` is "unknown".

## Remaining gaps

- The Times page against the 1881 text (the five slips may be misprints) - blocker: needs-physical-access
- 'bhz4 bhz6' (learn that) and '17' (on) - blocker: too-short (one occurrence each)
- Prior art in Palmer 2005 - blocker: needs-physical-access (printed book)

## Escalation

- [x] siblings: none in this repository (the Fanny and Willie series is `timesfanny1853`, a different key)
- [n/a] clear-pages: the advertisement has a plain heading DOMINOES only, no clear page or postscript
- [x] known-keys: his key applied
- [x] print: Cryptiana and the McGill library posts on Times ciphers searched by the contributor, nothing; Palmer 2005 is a printed book not seen by anyone here (kept as a gap)
- [n/a] key-rebuild: the key reads
- [x] retry: replay of the key, 7 Dec 2026

## Transcription doubts

The printed text is Clay 1881 (Gutenberg), not The Times; there is no image to enlarge, so each doubt is checked against the decoded text only.

- 'czo' (word 1) - read: I am (as one word 'iam' in the key output); checked: image (none exists here: the text is Clay 1881 as on Gutenberg, no image of The Times was seen), decode (key gives 'iam'); the digit 0 was probably printed as the letter o, not checked against The Times
- 'y27' - read: you; checked: image (none), decode (key gives 'bou'); one character
- 'jc7h5' - read: dines; checked: image (none), decode (key gives 'diues'); one character
- '8cbd' - read: with; checked: image (none), decode (key gives 'wilh'); one character
- '3420hlzh5' - read: promenades; checked: image (none), decode (key gives 'promenaes', one letter short)
- 'bhz4 bhz6' - read: learn that; checked: image (none), decode (key gives 'lear leat'); doubtful, kept as [?]
- '17' - read: on; checked: image (none), decode (key gives 'nu'); doubtful, one occurrence

## Credits

Anton Zaytsev (key and reading, issue #1405); Alice Clay (the printed text). Tools as he words them: an AI model and Python.
