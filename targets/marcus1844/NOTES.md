# marcus1844: whaling journal of the ship Marcus of Fairhaven, 1844-1846, entries in the keeper's digit code

Status: read. The eight coded passages hold 438 cipher words: 424 are exactly what the key gives and 14 need a marked emendation of one or two letters (`docs/_replay.py`). Two of the 14 are one-digit slips of the pen and count as read, so the measured share is 426 of 438 (97.3%), and every passage is at 95% or more. Read with the keeper's own key, written on the same leaf.
Catalogue: none. Found by the whaling-logbooks sweep (`research/sweep_2026-12-24_whaling_logbooks/`, issue #3727, PR #3732).

## The journal

Providence Public Library, Nicholson Whaling Collection, Wh M322 1844J: *Journal of the Marcus (Ship) out of Fairhaven, MA, mastered by Samuel H. Taber, on a whaling voyage between 1844 and 1846*. Digitised on the Internet Archive as [journalofmarcuss00marc](https://archive.org/details/journalofmarcuss00marc) (220 images). The library's description: "At front: personal notes and 'A Serenade' entered in code." The rest of the volume is the plain-text journal of the voyage, with whale stamps and many pressed flowers.

The code fills two leaves at the front (archive.org leaves 0013 and 0015; leaf 0017 is a second photograph of 0015 with a pasted newspaper cutting turned over). Leaf 0013 opens with the key, then six passages: two log entries, two letters, a note signed *David Russell*, and a song. Leaf 0015 holds two songs; a cutting advertising the Mansion Square Boarding School for Girls in Poughkeepsie is pasted between them.

## What it says, and why it matters

The two log entries are ordinary shipboard days put into code for practice or privacy: fine weather and fine breezes, the crew setting up the rigging and breaking out water; on another day rattling down and tarring the fore-topmast rigging and making spun yarn. The letters are the personal part. To his sister he writes that he is well, that the ship has been out eight weeks "last Saturday" and has "seen nothing" (no whales), and that he would like to hear from her very much. To *Isabel* (once *Issabella*) he writes that he is well and in good health and that it seems a long time since he left home; a short note to Issabella ends "if I could but see you I would give worlds", signed **David Russell**. The songs are the words of three popular songs of the day, copied from memory with the keeper's spellings: "Roll on, silver moon", the serenade "Sleep, gentle lady", and Epes Sargent's "A Life on the Ocean Wave" (1838).

The pages give a young whaleman's own voice two months into a voyage, hidden from his shipmates in a schoolroom code: homesickness, a sweetheart ashore, and the songs he sang. The signature gives a name for the keeper, which the library's record does not have; whether David Russell was the keeper of the whole journal, and his place in the crew, are not established here (crew lists of the Marcus would settle it).

## The code

The keeper wrote his key at the head of leaf 0013:

| a | e | i | o | u | y | t | n | s | r |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 0 |

and below it the capitals A E I O U Y T N S R numbered 1-10. Every other letter is written as itself, and words are spaced as in plain writing. In the first lines of the first log entry (document a) he wrote r as 10, from the capital row (*f4510* four, *h45109* hours, *w217h210* weather, *b1022z29* breezes, *f104m* from); everywhere else r is 0 and 10 is *ar* (*D210* dear, *h210* hear, *6108* yarn). `replay.py` treats 10 as one unit in document a only. The key is a common nineteenth-century schoolroom device: the vowels in order, then frequent consonants.

Slips of the pen, marked in `reading.md`: *ot* for *to* (a), *ther* for *the* and *jeesy* for *jessa* (c), *fuew* and *sasm* (d), *rattlitg* (e), *yhat*, *yhese*, *sasm*, *setce* (f), *werry*, *fe* for *be* (g), *founding* for *bounding*, *throught* for *through* (h).

## How it was read

1. The coded pages were found from the library's description during the whaling-logbooks sweep.
2. Leaves 0013 and 0015 were read from the jp2 masters (2972 x 4972 and 2916 x 5004 px), in bands at full resolution, by Anthropic Claude. One reader, not blind. No check by a person. The review of PR #3734 (an AI agent, 25 Dec 2026) compared leaves 0013, 0015 and 0017 with the transcription and changed six places in c and h.
3. The key on the leaf was applied word by word (`replay.py`); the output is `decryption.txt`. The three songs, whose printed words are known, confirm every value of the key.

## Transcription doubts

- c / 0 (throughout) - read: by context, 0 in *04ll38g* rolling (h) and *450* our (g), c in *9c177202d* scattered (h), *938c2* since (d), *p21c2* peace (g), *48c2* once (h); checked: image, decode; the two shapes are nearly the same in this hand.
- g / 9 (throughout) - read: g in *23gh7* eight (d) and *948g* song (h); checked: image, decode; g has the longer tail.
- l / 1 (throughout) - read: l in *04ll38g* (h), *04ll* (c), *913l* sail (h); checked: image, decode; l is the tall loop.
- 7w2876 (a, word 2) - read: 7, first stroke looped and the 7 rewritten; checked: image, decode; the same word in e has a plain 7.
- 47 (a, line 3) - read: 47 as written, reading *[to]*; checked: image, decode.
- 74 9457h (a, line 3) - read: *to south*, written above the line after *w38d* with a caret; checked: image, decode.
- 3991b2ll1 (b) - read: two 9s, *Issabella*; checked: image, decode; in f the name is *391b2l*, Isabel.
- 3 (d, line 2, after *938c2*) - read: 3, written over a 2; checked: image, decode.
- f52w (d) - read: 5 present, reading *f[e]w*; checked: image, decode.
- 919m (d, f) - read: 919m in both places, reading *sa[me]*; checked: image, decode.
- 927c2 (f, line 5) - read: 9 2 7 c 2, reading *s[in]ce*; checked: image, decode.
- 6h17, 6h292 (f) - read: 6 (y), reading *[t]hat*, *[t]hese*; checked: image, decode.
- 0177l37g (e) - read: 7 before g, reading *rattli[n]g*; checked: image, decode.
- f130 w2ll (h, line 12) - read: f130, *fair well*; checked: image, decode.
- 48 (h, line 10) - read: 8 written over f, *on*; checked: image, decode.
- 1b1f7 (h, line 13) - read: *abaft*, as in the printed song; first transcribed 1f7; checked: image, decode, 25 Dec 2026.
- 7h045ght (h, line 14) - read: one word with a plain t and a small loop at the end, *throught*, reading *throug[h]*; first transcribed 7h04 5gh; checked: image, decode, 25 Dec 2026.
- heading of h - read: *A life on the ocean wave*; a pasted cutting hides its middle on leaf 0015, leaf 0017 shows it whole; checked: image, decode, 25 Dec 2026.
- 29p3d2 (c, line 7) - read: *espide*, where line 4 has 29p32d *espied*; checked: image, decode, 25 Dec 2026.

## Remaining gaps

None in the coded passages. The two other journals with code found by the same sweep (Moctezuma 1844-47, George and Martha / Phoenix 1821-24) are separate leads.

## Statistical validation

`docs/_validate.py` (25 Dec 2026), on `validation.tsv` (1,747 units, the key's own output, corrections not used; written by `mk_validation.py`), model en-modern: **pass**. The key scores -2.112 per letter; 200 random keys of the same kind average -7.764 (z = 9.0); keys fitted to shuffled text reach -4.459 at best (z = 40.2); the annealer from a random start on the real text reaches -2.112, the key's own score. The key was taken from the leaf, so this is a check of the transcription and reading, not a held-out test.
