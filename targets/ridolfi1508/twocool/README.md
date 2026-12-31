# ridolfi1508, cc. 3r-4r: transcription, decryption and reading of the whole letter (twocool, 22 December 2026)

Catalogue 11291. Giovanni Ridolfi, Florentine orator in France, to Piero Soderini, gonfaloniere; Blois, 20 January 1508, with a copy of his
letter of 17 January. Florence, BNCF, Ginori Conti 29.111, cc. 3r-4r. Contributed by **twocool**. The work was done by an AI agent (Claude
Opus 5.6, Anthropic; a first partial pass on 21 December also used Claude Opus 5.5). **No person has compared it with the manuscript.**

Status by our count: **all 49 cipher lines read; 743 words in cipher, 10 of them holes (98.7 %).** The reviewers decide the class.

## What it rests on
- Key: `../h3/key/KEY_UNIFIED.tsv` (Brice Dudout, PR #3031), used unchanged. KubaFracek's #2986 and #2990 used the
  same sheets first. `KEY_3r-4r.tsv` repeats it and adds, below a marked line, values that stand on the VI/82 sheets but were left out of it.
- Images: BNCF Teca idr=BNCF0003826832 to 0003826834 (public, about 830 px wide), 4x crops of quarter lines. Key sheets VI/82 cc. 2r, 3r, 3v:
  idr=BNCF0003858592, 0003858594, 0003858595. No image is included.
- Method: known key applied, then iteration (CONTRIBUTING.md): where the decode lost its sense the sign was enlarged again. **Not blind.**
- We have not seen Mikael Hammarlind's re-transcription reported in #2922 (sha256 baf74986...). It is a good independent check of this one.

## Files
`transcription_3r-4r.txt` (signs) -> `decode.py` + `KEY_3r-4r.tsv` -> `decryption_3r-4r.txt` (unedited) -> `reading_it.md`, `translation_en.md`.
`control/`: two checks and their results.

Run from this folder (Python 3, standard library only):

```
python3 decode.py KEY_3r-4r.tsv transcription_3r-4r.txt            # = decryption_3r-4r.txt
python3 control/control.py KEY_3r-4r.tsv transcription_3r-4r.txt ../../../lang/lexicons/it.json.gz      # = control/RESULT_control.txt
python3 control/agreement.py transcription_3r-4r.txt ../transcription/C_3r_l1-9.txt ../transcription/C_3r_l10-4r_fable.txt   # = control/RESULT_agreement.txt
```

All three were rerun on 23 December 2026 against this repository and give the files as committed.

## Lines covered and how they are counted
- **Lines:** all 49 cipher lines of the letter. c. 3r: 22 lines (3rL01-3rL22). c. 3v: 8 lines of the letter (3vL01-3vL08) and the 5 cipher
  lines of the "Copia" of 17 January at the foot of the page (3vC01-3vC05). c. 4r: 14 lines (4rL01-4rL14). The clear text is not counted.
- **Signs: 1,859**, one for each label in `transcription_3r-4r.txt`, that is each sign as the key sheet lists it: 1,824 letter and syllable
  signs, 18 nulls, 8 name numbers (`N31` etc.: the two digits of a name code count as one sign), 7 plain numerals (`#19`, `#300` etc., one
  each, however many digits) and 2 struck signs. By page: 3r 869, 3v 462 (letter and Copia), 4r 528. A sign with a mark that the key sheet
  treats as part of it (a bar, a raised circle or stroke) is one sign, not two. `control/control.py` reports 1,850: it leaves out the 2
  struck signs and the 7 plain numerals.
- **Words: 743** in cipher by our count, 10 of them holes: `[92]` twice, `[2]`, `[38 = Pisa]{ni}`, `[?quelli]`, `fa{cc}i`, `a{cc}onciare`,
  `app{a}rissi`, `{I}` and `al{l'}`.

## Licence
Transcription, decryption, reading, translation and notes: CC BY 4.0. Code (`decode.py`, `control/*.py`): MIT. Credit: twocool
(GitHub: two-cool). Both as in the repository's README.

## What the letter says
Ridolfi tells the gonfaloniere in private cipher what he has kept vague in his letters to the Ten: who his informants are, and whom he has paid.
- The Pisan envoy ("il Pisano") asked the Legate (86, Georges d'Amboise) to work on the King (32) to take Pisa. The Legate refused. The informant was the
  **lord of Carpi** (Alberto Pio), who asked not to be named.
- Ridolfi put **300 gold écus au soleil** into the hand of "the friend". The wording (3rL10-13: "Rubertet ... lui ... col quale ... li detti") makes
  that **Florimond Robertet**, the King's secretary; this rests on the syntax (the 17 January copy says only "l'amico") and on the sister letter of 25 November 1507 (see Checks). The money came on
  letters of the Lyon banker Tommaso Guadagni, paid out by a merchant of Blois.
- The Pisans suffer from not being able to sow. A papal trial record is circulating. One contact, "Baiona", professes devotion to the Soderini, but
  "what moves him is the hope of profit". The généraux of finance, among them Briçonnet, have not yet given an answer on an amount.

Context, from the literature, not from the letter:
- Alberto Pio, lord of Carpi, was a diplomat at the French court, first for the Gonzaga, later in Louis XII's pay (en.wikipedia.org/wiki/Alberto_III_Pio).
- Tommaso Guadagni (Thomas Gadagne) was a Florentine banker at Lyon, consul of the Florentines there in 1505 (National Gallery of Art, medal caption).
- At the end of 1508 Florence shipped Michelangelo's bronze David to Robertet
  (Mitteilungen des Kunsthistorischen Institutes in Florenz, journals.ub.uni-heidelberg.de/index.php/mkhi/article/view/100826).

## Checks
- `control/control.py`: log-probability per letter under an Italian word model. Key: -1.705; best of 200 permuted keys: -2.672 (mean -3.564).
  Letters inside dictionary words of five letters or more: 0.638 against a best control of 0.506. **Post hoc, not a held-out test:** the
  transcription was settled with the decode in view. It shows that the text belongs to this key, not that every sign is right.
- `control/agreement.py`: agreement with the project's two earlier passes, made without ours (3r l. 1-9; 3r l. 10 to 4r): **0.89 of 1,808 signs**, after
  matching their merged labels to ours automatically. Those passes did not see ours, but we had read theirs, so the two are not fully independent.
- Sister letter, c. 1r (25 November 1507, read by its own contemporary decipherment, and not used to build this reading): its opening says
  in clear that an order was given "a Thomaso Guadagni circha la paga" (about the payment), and the cipher word Rubertet (`pp B 8 te n`,
  glossed) stands in the same passage. The January letter, read here, has the 300 écus arriving on Guadagni's letters and going to Robertet.

## Findings on the signs
- `y` with a bar under it = ma, without the bar = b (3vL03 "publicato", 3vC03 "Bles", 4rL04 "Brixonetto"). KEY_UNIFIED treats the two as one shape.
- Nulls stand mostly where the sense breaks, like a full stop (d with crossed ascender, 2 with circle, beta).
- Numbers for names: 31, 32, 38, 43, 86 as on VI/82 c. 3r. **92 is not on that sheet** (3rL20, 3vL01).
- "y with circle" = come (KEY_UNIFIED, from the 1507 glosses) holds at every place it occurs here (3rL01, L03, L10, L11, L16).

## Transcription doubts
- 38 (3rL21) - read: Pisa; checked: image, decode; after "alli" the sense is Pisani, which is 42 on the sheet; counted as a hole
- 92 (3rL20, 3vL01) - read: [92]; checked: image, key sheet; no such number on VI/82 c. 3r; unresolved
- 2 (4rL08) - read: [2]; checked: image; "circa e' [2]"; either the plain number ("the two") or the entry "Roano 2" of VI/82 c. 3r; unresolved
- blotted sign after "quel" (3vL01) - read: li; checked: image, decode; [?quelli]
- triangle (3rL16, twice) - read: cc; checked: image, decode; same shape as d; VI/82 gives cc as its second value ("facci", "acconciare"); counted as holes
- "a pp ri ss i" (3rL15) - read: app{a}rissi; checked: image; no sign for the second a; counted as a hole
- 14 (4rL11, L12) - read: 14; checked: image, decode; the 4 has the form of the sign for q
- n-like sign with looped tail (3rL07, L15) - read: null; checked: image, decode, key sheet; shape not matched on the sheet
- first sign of 3rL01 - read: null (beta); checked: image, key sheet; B (be) would also fit the shape, not the sense
- overwritten signs (4rL07 "intorno") - read: to r; checked: image, decode
- last d of 3vL06 - read: i, surplus; checked: image; not explained
- struck signs [x] (3vC03, 4rL05) - not read; the sense runs on without them
- date in clear, foot of c. 3v - read: [?xxx]; checked: image

## Remaining gaps
- [92] and [2]: another letter in this cipher that glosses them, or the orator's own copy of the key - blocker: no key known
- "Baiona" is read from the key as spelled; the person is not identified - blocker: workable
- A comparison with the manuscript, or a better image, by a person - blocker: needs the archive
