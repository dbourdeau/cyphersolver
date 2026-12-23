# BnF Arabe 2357, ff. 1v and 12r-58v: incense lists in a sign alphabet inside an Arabic treasure-hunting tract

Status: in progress (key recovered, 363 of 489 cipher words, 74.2%; Arabe 2765, which writes the same kind of lists in clear, is still to be compared)

- Paris, Bibliotheque nationale de France, Arabe 2357 (Ancien fonds arabe 929; Regius 1002), 225 ff., paper, "various hands of the 16th and
  17th centuries". Colour scan Gallica btv1b52506742m, one page per view: view = 2 x folio + 7 (recto), + 8 (verso); checked on the pencil
  numbers of ff. 12, 32, 45, 46. A second scan is btv1b11002192k.
- Date (added 23 Dec 2026): 17th century for ff. 1v and 12-58 (Vajda's typed notice, Gallica btv1b8452212z view 521); views 519-520 describe the volume
  as a made-up collection of 16th- and 17th-century pieces. Title on f. 1v: "k. al-Ma'arib fi jami` al-khabaya wa-l-mana'ih wa-l-matalib".
- **F. 1v (view 10) is the first leaf of the tract**, bound out of place. Copied 23 Dec 2026 from both scans: a preface ("from the time of Hermes the wise
  philosopher, copied from his book that was in the treasury of Pharaoh in Egypt") and three passages, faded and stained. (1) y 1000-1065, "so burn this
  incense": after a stained spot where no sign can be made out, "[ka]mmun aswad wa-kundur wa-sandarus wa-kalkh" (black cumin, kundur, sandarac, giant fennel): five words, "cumin"
  corrected (the signs give `mmun), four read. (2) y 1230, after "go down on your right": k-a-l-kh, not understood (one letter off "kalkh", but no incense is named there). (3) y 1520: signs mixed
  with joined ordinary letters, as on view 39; not this alphabet. (1) and (2) are in the count since 23 Dec 2026, (3) is not.
- Arabe 2764, a treasure book with its own two alphabets, has a very similar title ("Ghayat al-ma'arib fi 'l-mana'ih wa-'l-khabaya wa-'l-matalib"). All its openings
  (views 3-104) were compared on 23 Dec 2026: see "Comparison with Arabe 2764".
- The tract is the piece the catalogue calls "Sur l'art de decouvrir les tresors caches". Its catalogue notice for the volume mentions
  "passages en chiffres et en caracteres de convention" (de Slane, quoted in `research/sweep_2026-11-15_arabic/part_C.md`).
- Two kinds of sign writing stand in the tract: (1) strings to be copied on potsherds, introduced as writing to be copied: charms, not taken
  as text and not transcribed; (2) the ingredients of the incense, written in signs inside the running sentence after "wa-l-bakhur" ("and
  the incense is ..."), after which the clear text goes on ("they are pounded fine and kneaded with old wine"). These are the cipher.
- `part_C.md` (Nov 2026) had gone through views 14-62 as small sheets and enlarged two views; it noted "a few incense quantities ... in signs too"
  but put the signs down as charms. Wrong for kind 2; corrected there.

## Files
- `runs.tsv`: 172 runs on 63 views, copied sign by sign by shape by an agent that was not given the readings (it did see the
  letters written over some of the signs, and records them); `signs.tsv` describes the shapes.
  The four runs of f. 1v were copied later by another agent, which knew the key; the shapes were set down before decoding.
- `parallels.tsv`: the 14 restored words that another copy or clear text bears out, each with what settles it.
- `decode.py`, `key.tsv`: the key. `decrypt.txt`: the key's output, unedited. `words.txt`: that output cut into words with every correction
  marked, and the English; `words.py` refuses a word list that differs from the key's output, counts, and writes `reading.md`, `translation.md`,
  `validation.tsv`. `control.py`, `score.py`, `control.txt`: chance test.

## How the key was found (23 Dec 2026)
1. Clear text beside the signs. View 40 has the usual list in clear, "wa-kundur wa-sandarus"; view 45 has "the incense is kundur" in clear
   and then signs. Taking those signs as "wa-sandarus" gave w, s(ad), n, d, r, s; with these, "kundur" and "muql azraq" (blue bdellium) came out
   elsewhere: twelve values (C SAD HA K AD SH, H, MLY O ALY LAM TWO).
2. View 71 (f. 32r): over the two lines of signs a small hand wrote one Arabic letter over each sign, from the fifth sign on: "qadima
   wa-shadanaq wa-turmus barri wa-kundur wa- / [s]andarus wa-muql azraq wa-nawa tamr 'atiq" ([wheat,] old, hempseed, wild lupin, kundur, sandarac,
   blue bdellium, old date stones). Ten of the twelve signs stand in these lines and all ten agree (SAD and ALY do
   not occur there); in all the two lines value 19 signs. Views 96, 99, 107, 119 and 123 have letters or words over or near the signs.
3. The other values come from words that repeat (church incense, storax, labakh, black cumin).
4. Check on the images (same day): signs that carry a second letter. SAD = s(ad), also d(ad) in "egg" and t(ah) in "cat", "wheat", "melon",
   "vine wood", "mastic"; HAT = h, also f in "saffron", "lamb", "half", "Mary's hand"; VX = sh, also gh in "gazelle" (twice) and "crow".
   LPM = f ("hedgehog", "dig", "foot", "mouth"), TRI = f ("lamb"); EE and BW = j ("hempseed", "hen", "benzoin", "skin", "side").

5. View 96 (found in the claims review): at the head of the page stand the separate letters a f th q, b t(ah) n h for the eight signs below. They give
   "iftaq batnahu", "slit open his belly" (of a statue), and show SAD = t(ah) and Q1 = f there. The next signs, after "you will find", are "fiha", its
   first sign half lost in the gutter.

## Result
489 cipher words in 116 passages. 363 are the key's output as it stands (74.2%). 98 are corrected (a sign left out, doubled or exchanged by
the copyist: sandarus alone needs a correction in 17 of its 55 places), 18 need the second value of a sign, 10 are not understood. Counting the
second values as read the share is 77.9%. 2,157 of the 2,171 signs in these passages have a value. The sentences around the signs are in clear.
The content: fumigations for opening hidden treasures. Kundur (frankincense) and sandarac open most lists; then blue bdellium, the two
storaxes, labakh kernels, nigella, "church incense", hair, feathers and blood of animals, the hair of a fair-haired man, the blood of a
black slave. A few runs are not incense: "turn the ring five turns to the right" (view 53), "ten feet to the north" (56), "to its qibla side
seven cubits" (94), "dig ... half a man's height" (99), "dig beneath the horse's mouth" (114).

Before f. 1v was added: 483 words, 114 passages, 359 read (74.3%), 97 corrected, 18 second value, 9 not understood.

**Restored words borne out by another copy or by clear text: 14 of the 98** (`parallels.tsv`). They stay holes in the strict count, since the signs themselves are wrong there.
- By 2357 itself, 9: five on view 85, where the same recipe stands in clear lower on the page; "kundur" written over the signs on view 99; "and bdellium" (w m q l) over the signs on
  view 71; "hair" on view 97 and "kite's" on view 98, where the passage stands twice and the other copy has the word right in signs.
- By Arabe 2764, 4: "hen" (view 70), "and amber" (98), "and asafoetida" (108), "and sandarac" (113).
- By Arabe 2765, 1: "blue" (view 61), from a trial of three openings.
Two of the 14 (views 71 and 99) have the plain letters directly over the signs; if the README rule "or the plain text beside it does" is applied to them the count is 365 of 489 (74.6%). The
glosses on views 107 and 119 repeat the slips of the signs, so they settle nothing.

## Comparison with Arabe 2764 (23 Dec 2026)
Gallica btv1b110024829, views 3-104, all paged at reading size, the matching places enlarged. It is another compilation that shares many sections with ours (same places, same
charms, often the same sentences), not a copy: the order differs, and the incense is mostly shortened to cover words or written in its own two alphabets (the key to those is PR #2081,
by minimumnz). Where both books give a list, its cover words can be tied to ours: *kas* (k + s) = kundur, sandarus; *akhin* = the same two; *ukhtayn* = the two storaxes; *munfarid* = blue bdellium.
R/L = right/left page.
| 2764 | 2357 view | what it gives |
|---|---|---|
| 24L, clear | 98 (y 772-858) | the aloes-woods list: settles "and amber" |
| 92L, clear | 113 (y 1385) | al-Kum al-abyad: settles "and sandarac" |
| 95R, clear | 70 (y 965) | Hulwan: settles "hen" |
| 54L-55R, signs | 108 (y 1345-1380) | Damanhur al-Wahsh: settles "and asafoetida"; has "Mary's tree" where we restore "Mary's hand" |
| 88R, partly signs | 86 (y 600-655) | Maydum: agrees with words already read (kundur, sandarac, sulphur, asafoetida) |
| 75L-76L | 105 (y 1120-1185) | "kas, the two sisters, mahaleb shell, labakh stones": fits, but by cover word only |
| 81L | 86 (y 1268-1325) | "storax, kas, munfarid": fits, but by cover word only |
| 22L | 61 (y 450-512) | al-Muharraqa: "kas and munfarid": fits, but by cover word only |
Other shared sections (2764 views 12, 21, 25, 28, 34, 36, 57, 60, 74-75, 79, 93, 94, 102) have no list, or a different one. None of the ten words not understood has a parallel there.

## Arabe 2765: a lead, not worked (23 Dec 2026)
Gallica btv1b11002293d, about 156 views. Only views 8, 14, 15 and 16 were looked at. It is a treasure book of the same kind and **writes its incense in clear**: "kundur and sandarac and blue bdellium
and labakh stones", "church incense", "male frankincense and Mary's tree". One section of ours stands on these few pages: al-Muharraqa with the small mounds and the
white stones (its view 16 = our view 61), which settles "blue" there. A full comparison is the next step.
Gotha Ms. orient. A 1299, a copy of 2764's text (`research/sweep_2026-11-30_gotha_arabic/`), was not compared.

## Outside support
Ahmed Bey Kamal, *Livre des perles enfouies* (Cairo 1907), a treasure tract printed in clear with a French translation, has the same
kind of lists: "l'encens des eglises, du bdellium, de la sandaraque" (sec. 55), kondor, sandarac, bdellium, hair of a black man and dry storax
(before sec. 72), feathers of a kite with sandarac (sec. 72 ff.), ostrich egg shell, pig's bristles, labakh seeds, nigella. No passage was found
to be word for word the same; the search was on the OCR of the French text only.

## Chance test (`control.txt`)
Only the 19 glossed values, scored on all other views, repeated lists once: 1,037 letters lie in common words against a mean of 855 for shuffled keys,
and 19 of 2,000 shuffles do as well; the trigram score is reached by 386 of 2,000. Weak by itself: drug names are rare in the word list.
The key rests on the gloss, not on this test.

The repository's general test (`docs/_validate.py`, letter model of Mamluk-period prose) gives **underdetermined**: the reading scores -3.555 a
letter, above the mean of 200 random keys (-4.479) but below keys fitted to shuffled text (-2.856). It neither confirms nor refutes. The model knows prose, and
the text is lists of drug names, with kundur and sandarus together in 47 of the 116 passages.

## Prior art (23 Dec 2026)
- DECODE: none of the 10,106 records lists the shelfmark (record list by API). Repository, catalogue, leads, pull requests: only part_C.md.
- Web: nothing on these signs. C. Bonmariage and S. Moureau, *Le Cercle des lettres de l'alphabet* (Brill 2017), edit another text of the volume.
- Vajda's typed notices for Arabe 2357 (views 519-521) read on the images: no key, no reading, no mention of the signs.
- Not seen: C. Braun's thesis on Arabic treasure manuals (Warburg Institute, 2017). So: no published reading
  found, not "first".
- No person who reads Arabic has checked the readings.

## Transcription doubts
- SAD against LPM (views 71 line 2, 86) - read: s(ad), although the shape is LPM; checked: image, decode; the word is sandarus, glossed on view 71
- AY (view 71) - read: d in shadanaq; checked: image, decode; the gloss over it is a small d or r, elsewhere AY is w: marked as a correction
- MLY against LPM (view 117) - read: s(ad) in sandarus; checked: image, decode; loop head seen, word marked as a correction
- AY before "ambergris" (view 98) - read: w; checked: image, decode; a small smudged sign, may be a word divider; marked as a correction
- qana in "`ud qana" (view 54) - read: galbanum; checked: image, decode; may also be "cane"
- <?> (view 93) - read: nothing; checked: image, decode; an ink smear over the middle of "black cumin"
- E3 (view 94, three times) - read: no value given; checked: image, decode; a thick 3-like hook, looks like a careless C or K
- FT, FT2, SY, SE, VL, INV, KT, SW, TT, CR (once each) - read: no value given; checked: image, decode; words that contain them are holes
- f. 1v (view 10), last sign of y 1000 - read: k; checked: image, decode; faint, in the gutter. The three `?` of y 1520 are outside the count
- `?` marks in runs.tsv (39) - read: as copied; checked: image, decode; most of the doubtful lines were looked at again on enlarged strips

## Remaining gaps
- 98 words with a sign missing, doubled or exchanged - blocker: workable; 14 borne out by another copy or clear text (`parallels.tsv`), 84 rest on sense; Arabe 2764 is used up, Arabe 2765 has lists in clear and is not yet compared
- 18 words that need the second value of SAD, HAT or VX - blocker: workable; only the sense decides so far; no parallel in Arabe 2764, Arabe 2765 not yet compared
- 10 words not understood (views 10, 31, 42, 53, 88, 90, 99, 107) - blocker: workable; no parallel in Arabe 2764, Arabe 2765 not yet compared
- shapes seen once (FT, FT2, SY, SE, VL, INV, KT, SW, TT, CR) and E3 (three times, view 94) - blocker: too-short; one place each
- views 64 (y 895), 106 (y 1590), 109 (y 830), 39 (y 865): runs in other sign sets, 6 to 21 signs - blocker: too-short; not this alphabet, not counted
- f. 1v (view 10): the stained spot before the first signs - blocker: illegible; no sign made out on either scan
- f. 1v (view 10, y 1520): signs mixed with ordinary letters - blocker: too-short; not this alphabet, not counted
- view 57 (y 430): ordinary letters written apart - blocker: too-short; not this alphabet, not counted

## Escalation
- [x] siblings: whole tract, views 28-128, opened; Arabe 1224 (own write-up, split off) has a different alphabet
- [x] siblings: f. 1v (view 10) copied from both scans and decoded, 23 Dec: six words, four read, one corrected, one not understood
- [x] siblings: Arabe 2764 compared, all openings, 23 Dec: shares many sections, bears out four restored words, explains none of the unread ones
- [ ] siblings: Arabe 2765 (btv1b11002293d), lists in clear: views 8, 14-16 only; one word borne out; compare the rest. Then Gotha A 1299
- [x] clear-pages: the clear lists of views 34, 40, 73, 77, 114 name the same drugs; used for step 1
- [x] known-keys: the gloss of view 71 applied throughout; other glosses on views 96, 99, 107, 119, 123
- [x] print: Kamal 1907 searched for parallels; Bonmariage and Moureau is another text; Vajda read, nothing on the signs; Braun not seen
- [x] key-rebuild: 23 Dec, second values and j, f added from the images
- [x] retry: every run decoded again with the extended key and cut into words
