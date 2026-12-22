# Sigismondo Lodron to Ferrante Gonzaga, December 1549 (Modena, Estense, Autografoteca Campori): key taken from the glosses of the time

**The frozen test of this key failed**: 0.470 against a bar of 0.85 set beforehand (best of 200 permuted keys 0.289). The key published here was completed after that test, with the glosses in view. It is **not validated**.

Status: **already solved at the time**: a reader of 1549 wrote the clear text over the signs. New here: a corrected transcription of the 22 runs and a key that accounts for them. No new reading is claimed; no write-up.

Contributed by Brice Dudout, with Claude agents (claude-opus-5-5 on 5 November 2026, claude-opus-5-6 on 22 and 23 December). No person has checked the signs against the images.

Lead 2158 was found by WAINUT, who had located the pairs and started a key (3 November 2026).

## Documents

Two letters in Italian, clear except for short runs: one dated only December 1549 (cc. 1-3), one of 13 December 1549 (cc. 4-6). The runs are on 1r, 1v, 4r, 4v and 6r: names (*Ferrara, Salviati, Don Diego, Duca Ottavio*) and short phrases on the conclave. The clear text of the letters is not transcribed.

## System

Letters written with Latin-looking signs, several of them joined pairs (`gl` = r, `ap` = l, `mp` = o), two signs for *a*, three word signs, and nulls (`tar.` `del.` `gel.` and dotted letters). `key.tsv` describes each shape.

What the cipher shows beyond the gloss:

- 1v:08a, thought to be without a gloss, is the end of the phrase before it: *Salviati è inclinato a Franza*. The runs thought bare on 1v and 4v are all covered by glosses that run on.
- 1v:08b-09 gives *la tardeza del scriver **de** S. M.ta*, where the gloss has *a* S. M.ta: the slowness of the Emperor's writing, not of writing to him. The same *de* and word sign stand in 1v:06, *il voler de* [the Emperor], where the gloss itself has *dell'Imp.re*. The second reading of 23 December has the same signs in both places. The clear text goes on *fa zelar li animi* (chills men's spirits), which suits the Emperor's delay. That reader had seen the glosses, so a person should still look.

## Test

Key from the runs of the second letter, applied to the first letter in the transcription of 5 November; one measurement; protocol hashed locally first (`verification/frozen/2026-12-22/`, protocol in French; run `measure.py` from there. The first draft of the key and the result note, also in the hash list, are not included: `key.tsv` replaces the draft).

| | |
|---|---|
| letter agreement | **0.470** (bar 0.85): **failed** |
| best of 200 permuted keys | 0.289 (margin 0.181, bar 0.30) |

The transcription of 5 November confused close shapes (barred and plain *a*, `zo`, the barred *s*). The signs were read again on the images after the test, by the agent who had the key and the glosses. So the good fit of `decryption.tsv` is **not evidence** of its own. No second measurement was made.

## Check of the first letter on the page (23 December 2026)

The seven runs of 1r and 1v were read again by sign shape, from screenshots taken by hand by Brice Dudout; that reading was hashed before this folder's signs and key were opened. **80 of 81 signs are the same.** The other one settles the doubt in 1v:03: the blotted barred *a* has a dot under it, so it is a null, and the run gives *ferara*. The reader could see the glosses, which stand over the signs: the check bears on the shapes and is not a test of the key. Details in `captures_check/`.

## Check of the second letter on the page (23 December 2026)

The 15 runs of 4r, 4v and 6r were read again in the same way, by an agent that had not seen this folder's signs or key. **128 of 132 signs are the same.** Two of the other four are plain dots which that reading left out and the screenshots show. One is a barred *h* that has no bar in 4r:13 (kept as `hs`, with a note). One is the word sign of 4v:10, struck through and blotted, now marked doubtful. The check also adds three nulls: `tar.` before 4r:05 and a dot in 4v:11 and 4v:14, so the letter has 135 signs. No letter value and no decrypted word changes. The same limits hold: the glosses were visible, and this is not a test of the key.

## Transcription doubts

- a=. (1v:03, fourth sign) - read: blotted, with a dot under it; checked: screenshot of 23 December; settled as a null
- L (1v:07, eleventh sign) - read: L, where *n* is expected in *inclinato*; checked: image, decode, second reading; kept as seen
- hs (4r:13, first sign) - read: h without its bar; checked: screenshot of 23 December; kept as hs
- fac? (4v:10) - read: *far* or *fac*, blotted under the stroke; checked: screenshot of 23 December; stays doubtful
- t3, p+, Q, tor - each rests on one or two places

## Prior art (22 December 2026)

- Repository: lead 2158; WAINUT's sweep, pull request 242; no target.
- HCPortal AI register (2184 records): no hit for "Lodron"; "Campori" gives 15 records, of which three were opened (other letters).
- Cryptiana: 33 pages of about 320, `italian.htm` and `spanish2.htm` (Ferrante's imperial cipher) among them: no Lodron.
- DECODE: **inconclusive**, not searched live (sign-in); the lead's search of the harvested dump gave nothing.
- Printed: Bonora, *Aspettando l'imperatore* (2014), not opened.

## Remaining gaps

- a reading of the signs by a person, and a new test on another letter in this cipher
- the clear text of the two letters
