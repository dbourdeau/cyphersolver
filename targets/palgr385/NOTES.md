# palgr385: the dyad and the triad, a reader's note in invented signs (Pal. gr. 385, f. 114v)

Status: finished (key recovered from the signs alone; one word open; write-up `docs/palgr385.html`)

Vatican Library, Pal. gr. 385 ([f. 114v, image 236](https://digi.vatlib.it/view/MSS_Pal.gr.385/0236)). In the lower margin of a leaf of Aristotle's *Categories* (14th-century paper), in the chapter on relatives, stand a line and, at its right end, two single words one above the
other, in invented signs with ordinary accents. The note itself is not dated.

Stevenson (Codices manuscripti Palatini graeci, 1885): "nonnulla leguntur ταχυγραφικῶς scripta, quorum sensus nos fugit" (some things written in shorthand, whose sense escapes us). It is not shorthand: each sign is a letter.

Found on 26 Dec 2026 in the sweep `research/sweep_2026-12-26_vatican_early/`.

## Result

45 signs of 19 kinds, 42 with a value, some endings cut short by a mark above:

> [.]η[.]ί[.]αμεν τὴν δυάδα, ἵνα εὕρωμεν τὴν τριάδα.  πλήρωμα  ἐντελέχια

"We [..] the dyad, so that we may find the triad." Then "fullness" and "entelechy" (written for ἐντελέχεια). Entelechy is Aristotle's word for a thing's completed state. 8 of 9 words are read.

The first word is probably a verb in -αμεν, "we ...ed". It has two signs that stand nowhere else, and one of them stands twice (third and fifth). No letter is supplied: -ίσαμεν would need σ for the fifth sign, and then the third, which looks the same, would be σ too. Both candidates below take the two for different letters.

- **ψηφίσαμεν**, "we reckoned (counted with pebbles)", is the only stem that fits, spelled correctly, with no letter that already has another sign, among the 113,510 Greek word forms searched (`first_word.py`; it matches stems ?η?ισ- with the usual endings).
  It needs the third and fifth signs, which look alike, to be two signs, φ and σ.
- **μερίσαμεν**, "we divided", would suit the sense as well. The first sign could be a large μ and the third the sign for ρ, but then the word is misspelled with η for ε. Here too the third and fifth signs differ (ρ and σ).

Both lack the augment ἐ- of the past tense. If the third and fifth signs are both ρ, as the second transcriber thought likely, the ending -ίσαμεν falls. The word is left open.

## How it was read

- The accents and the comma are ordinary, so words could be marked off. The repeated group of a 7 with a small arch and a grave accent is τὴν. The word between, d υ α d α, is δυάδα; the same signs then give τριάδα, ἵνα and εὕρωμεν.
- The two single words use the same values and gave π, λ and χ. They were not needed for the sentence, but each brings a new sign, so they are not an independent test.
- Letter-model test: see `profile.json`, `outcome.validation`.

**Second transcription**: a separate AI agent of the same model family got only the images and sorted the signs by shape. It agrees on the division into signs and on the repeats that carry the reading, with these differences: it is not sure that
the η of πλήρωμα lacks the left leg (60% for the μ sign), it takes the second sign of ἐντελέχια as ω rather than ν (55 to 45), χ as ε and ρ joined (60%), and the open sign 3 as probably the ρ sign (75%).

**Check from outside** (issue #4490, 27 December 2026): Nithin Nagarajan, with Claude, had the 45 signs copied and the key sought again by an AI agent that saw only the image. It found the same division into signs and the same places for the accents, 41 of the 45 signs, and the words τὴν, δυάδα, ἵνα and τριάδα before it opened this folder. It started from δυάδα, as we did, so it is not a second route to the key. Where it differed (ω, μ) it gave way on a second look. It advised against supplying a σ in the first word, because `cipher.txt` has the same sign in the third and fifth places; the reading was changed on 28 December 2026. It also looked for a form with the same letter in both places among 13,570 word forms of the New Testament and found none.

## Earlier work

Stevenson 1885 could not read it. DECODE keyword search, `known.py` and web searches of 26 Dec 2026, one of them for the sentence: nothing. The nearest thing found is Gregory of Nazianzus, Oration 29.2, where the monad moves to the dyad and stops at the triad;
the wording is not his. The commentaries on the *Categories* were not searched.

## Remaining gaps

- first word (three signs of 45) - blocker: too-short; two signs that stand nowhere else in the note, and no other text in these signs is known.

## Transcription doubts

- first sign - read: open; checked: image, decode, transcription; no verb was settled with μ or any other value; like the μ sign but larger, its left end curled in; the second transcriber was undecided between a sign of its own and a large μ, and so was Nithin Nagarajan's (issue #4490).
- third and fifth signs - read: open; checked: image, decode, transcription; larger and rounder than the ρ sign; the second transcriber took them as alike and probably ρ.
- second sign of ἐντελέχια - read: ν; checked: image, decode, transcription; a filled blot with a point at the top.
- C3 (ἐντελέχια) - read: χ, from this one place only; checked: image, decode, transcription; perhaps two signs joined; ε + ρ would give no word. In the check of issue #4490 the second part looked more like the μ sign than like a 9.
- first sign of πλήρωμα - read: π; checked: image, decode, transcription; two level strokes; the second transcriber thought it might be a reference mark; λήρωμα is no word.

## Escalation

- [x] siblings: ff. 106v, 113v, 114r, 115r, 120v and 121r seen; no more cipher.
- [x] clear-pages: no key and no clear copy on these leaves.
- [x] known-keys: not the usual numeral cipher; not the keys of BnF Coislin 126, Supplément grec 223 or Vat. gr. 308.
- [x] print: see Earlier work.
- [x] key-rebuild: 17 of 19 signs have a value.
- [x] retry: first word tried against 113,510 word forms (`first_word.py`).
