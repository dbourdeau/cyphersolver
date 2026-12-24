# Paris, BnF Arabe 2698, f. 75v: the message in "the Rayhan script"

Status: decoded, not read (key recovered in part, and only with the help of the treatise's clear pages; every gap is blocked from outside the page). First worked 23 Dec 2026; state changed from "read in part" on 24 Dec 2026 after Brice Dudout's review (PR 3504).

**Model reading. No reader of Arabic has checked it.**

## What it is

- Bibliothèque nationale de France, Arabe 2698, f. 75v (Gallica btv1b11001880k, view 78, right-hand page). Ten lines in invented signs, 247 signs with the three marginal insertions, four-dot dividers between some groups.
- It stands in the second of three works in the volume, ff. 74-78 in Vajda's typed notice: "On composing the names and how to extract them from the science of letters", by Muhammad al-Shabramallisi ("M. b. M." in Vajda, Muhammad b. Ali in an online database). The other two works, also his, are on magic squares.
- Date: the copies are undated. Vajda: contemporary with the author, so first quarter of the 17th century at the latest; an owner's mark is dated 1045 H (1635/6).
- The clear text (views 77-78, `clear_pages.txt`; its last paragraph stands after the message) says why it is in signs. The author gave the names, the helpers and the oath openly in another work, but not their real composition, for fear that the ignorant would gain the knowledge, and wrote the real way of composing them "in the Rayhan script" (*bi-qalam al-rayhan*). He curses whoever works out the script and teaches it to wrongdoers. Just above the signs he writes: "this is the script that holds the method of the natural composition, so conceal it".

## The cipher

- One sign for one letter, written right to left like Arabic. 23 different signs (`key.tsv`). Five of them also serve for a second or third letter (the sign for w also for d and dh; k/l; th/t; h./t; h./j), so the sense has to choose. Five signs occur once and have their letter from the sense only.
- The dividers are not word or sentence breaks: several stand inside a word.
- The page was proof-read. Three circled groups in the right margin, each with the mark for "correct" (*sahh*), have carets at their places in lines 6, 7 and 8: *wa-ma* ("and water"), *y* (of *wa-hiya*, "and they are"), *ma w-* ("water and"). Two more marginal notes repeat a sign in a clearer form, one headed *bayan* ("clarification"), one headed with a single *n*, perhaps for "another copy" (not settled). The treatise ends (view 81) with a note that it was compared with its original.

## How the key was found (23 Dec 2026)

1. A plain solver with the general Arabic model of `lang/` (ar-mamluk) placed the signs above every shuffle but gave no sense. It still does on the corrected transcription: -2.65 per letter against -2.85 for the best of 12 shuffles, 105 of 247 signs given the main letter of `key.tsv` (`solver/general_only.py`, `general_only.log`).
2. The same solver, with the general model mixed half and half with the author's own clear pages (`clear_pages.txt`, read by the model), gave readable text (`solver/domain.py`, `domain.log`). On the corrected transcription: -2.33 against -2.83 for the best of 12 shuffles. Its key gives 221 of 247 signs the main letter of `key.tsv` and 12 more a listed second letter. Four signs were then changed from the sense: A (kh, solver d), F (th/t, solver h.), I and K (once each).
3. Because the clear pages of the same treatise were needed, the method is "key recovered based on adjacent plaintext", not "from the ciphertext alone". No clear copy of the message exists there.
4. The margin was looked at only after the first reading. The first reading had one sign that did not fit in line 7, where the sense wanted *y*: the copy in use had a different sign, misread at the caret, and the margin supplies exactly *y* (the second copy already had it). The *wa-ma* and *ma w-* insertions had been copied into the first transcription, the second at the wrong place; at the caret it fits. Between that draft and the present reading, signs that do not fit fell from 14 to 8 and letters supplied from 22 to 16. Part of this comes from the corrected signs, part from a second look at the wording and one sign (K) newly told apart; the other values of the key are unchanged.

## Tests

- **Blind phrases** (`solver/blind_test.py`, `blind_test.log`): the key fitted on some of the 11 phrases and used unchanged on the others. Score on the unseen phrases, and the best of 12 shuffled texts treated the same way: phrases 1, 3, 5, 7, 9, 11: -2.47 against -3.26; 2, 4, 6, 8, 10: -2.96 against -3.25; 1-6: -3.05 against -3.22; 7-11: -2.42 against -3.39. Unseen signs that get the main letter of `key.tsv`, in the same order: 99 of 113 (88 %), 96 of 134 (72 %), 57 of 102 (56 %), 129 of 145 (89 %) (`outside_text.log`; Brice Dudout counted the same). **Fitted on phrases 1-6, the unseen text is not readable.**
- **Weight of the author's wording:** the same reading at 25, 50 and 75 %; at 10 % a few words spoil, the set phrases hold (blind_test.log).
- **Second copy of the signs (not independent evidence for the words)** (`transcription_second.txt`, made in another session before the key was known; `solver/check_second_copy.py`): with the main letters of `key.tsv` and no repair, 91 of 246 signs fall inside words of a list drawn from the reading and the clear pages; the best of 20,000 shuffled keys covers 24 (`second_copy.log`). An early form of the key, with F as t and K as l, gave 102 against 22. The word list comes from the reading itself and the two copies differ very little, so this shows that the copies agree, not that the words are right.
- **Other texts in place of the clear pages** (24 Dec 2026, asked for by Brice Dudout; `solver/outside_text.py`, `outside_text.log`): the same solver with Ibn Arabi on letters, or random pages of his, instead of this treatise. **The key does not come back and no text appears.** Seven passages of the same length: 19 to 84 of the 247 signs get the main letter of `key.tsv` (221 with the treatise). Forty passages on letters together (193,587 letters): 141. Five short books on letters: 60. The treatise with the main words it shares with the message taken out: 60. In every case the solver finds another key that scores better than `key.tsv` does under that model (-2.58 to -2.68; `key.tsv` -2.88 to -2.98 under the four checked).
- **What that test can show** (`solver/outside_control.py`, `outside_control.log`): on four passages of the clear pages enciphered here, the same outside texts give back 35 to 100 % of the letters when the signs are clean, and 28 to 94 % when they are damaged like the message (11 % wrong signs, 16 letters left out). So a failure on this message does not refute the key, but the key rests on the treatise's own set phrases and has no support independent of them except the marginal *y*.
- A looser solver that lets many signs share a letter reaches a slightly higher score (-2.32) with nonsense. Scores alone do not prove the reading.
- **Limits.** The message repeats set phrases of the clear pages ("fire, air, water and earth"), and the model was given those pages. The shuffles face the same model. There is no frozen held-out test (`tools/holdout`): the whole message had been read before one could be set up, and no unread passage in this script is left.
- `docs/_validate.py` does not apply: more than 10 % of the signs carry a second letter or a correction.

## How much is read

63 words. **28 are sure** (44 %): the main letters of the key give every letter. 12 need only the choice of a sign's second letter; 16 have a letter supplied that the page lacks; 4 have a sign corrected; 2 rest on a sign that occurs once; 1 (*fa-sunhu*, "so guard it") is a guess. Counted by signs: 219 main letter, 20 second letter, 8 corrected; 16 letters supplied (`build.py`).
Every sentence has holes: sure words by sentence, in order, 3 of 15, 8 of 13, 5 of 8, 6 of 9, 6 of 11 and 0 of 7. The last one has none, and its wording follows the clear pages closely. By the rule in README Conventions (holes in most sentences) the text is *decoded, not read*. The only review of the reading is by the model that made it. "The name of the one ..." has no end on the page, and after "four others, fire" the other three elements may have been left out by the copyist.

## Already published?

Searched 23 Dec 2026: no earlier reading and no mention of the secret script found. BnF online notice (de Slane) and Vajda's typed notice (btv1b84701114, view 720) describe the treatise without a word on the signs. Studies that cite the volume (Sesiano on magic squares; a paper in the Bulletin de la Société vaudoise des sciences naturelles, 1994) were seen only as search extracts and cite it for magic squares. Not seen: Brockelmann (GAL II, 2nd ed., 480), the full studies, the Cairo catalogues. An online database lists one manuscript of the treatise; a forum offers a scan of a volume with the same three works, perhaps this one, not opened.

## Transcription doubts

- K (line 2, 5th sign from the divider) - read: k; checked: image, decode, transcription; a triangle with an inner line, first copied as the plain triangle, occurs once
- y in line 7 (margin) - read: y; checked: image, decode, transcription; circled in the margin with "correct", caret at its place; first copied as b
- ma w- in line 8 (margin) - read: m a w; checked: image, decode, transcription; both first copies put it one sign away from the caret
- F at the end of lines 6 and 7 - read: th (thumma, "then"); checked: image, decode, transcription; the ring is cut by the upright, the second copy had the plain ring p
- the two small crosses in line 1 - read: y and z; checked: image, decode, transcription; the same shape twice, so one is a slip or a second letter
- W and V in line 9 - read: q and s.; checked: image, decode, transcription; each a joined group that occurs once, so the letter rests on the sense
- C small and C long (line 10) - read: b; checked: image, decode, transcription; two sizes of one angle, both fit b
- marks cut off at the inner edge beside lines 7-9 - read: not read; checked: image, decode; three signs or strokes in the gutter, not part of the lines

## Remaining gaps

- the 16 letters the page lacks and the 8 signs that do not fit - blocker: no-key-material; the copyist's losses, only another copy of the treatise could restore them; none was seen (an online database lists one manuscript, place not shown)
- the choice between the letters of the five shared signs - blocker: no-key-material; made from the sense, no alphabet of this script was found
- the five signs that occur once (H, I, K, W, V) and the word fa-sunhu - blocker: too-short; one place each
- the row of about 28 other signs after the message (end of line 10 to the start of line 12) - blocker: too-short; other shapes, perhaps an alphabet of a second script, no gloss, not read

## Escalation

- [x] siblings: all 106 views of the volume looked at (views 77-84 closely, the rest as small sheets): no key and no second text in these signs
- [x] clear-pages: views 77-81 read; they explain the method and gave the solver its wording, but hold no clear copy of the message
- [x] known-keys: compared by eye with the alphabets of Arabe 6683 and 6134, and the script books searched by name for a Rayhan alphabet: no match
- [x] print: catalogue notices, Google Books and web searches in English and Arabic: no edition or study of this treatise
- [x] key-rebuild: solver rerun on the corrected transcription, same key
- [x] retry: every doubtful sign looked at again on the full-size image; the marginal insertions found and used

## Files

`transcription.txt` (signs; {} = marginal insertions), `transcription_first.txt` and `transcription_second.txt` (the two earlier copies), `key.tsv`, `alignment.txt` (each sign with its letter), `build.py` (writes `decryption.txt`, `reading.md`, `validation.tsv` and the counts), `translation_en.md`, `replay.py`, `outside_text.log`, `outside_control.log` (24 Dec 2026), `solver/` (`baseline_cribs.py`: a first search for set phrases with the general model, which found none). Images: BnF / Gallica; crops on the site page.
