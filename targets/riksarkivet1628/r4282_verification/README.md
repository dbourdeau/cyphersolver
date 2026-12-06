# R4282: an independent decipherment, compared with `targets/decode4282/` (5 Dec 2026)

**R4282 was deciphered by George Lasry on 14 Oct 2026** (`targets/decode4282/`, pull request #33). This folder is not
a second solution. It is a verification: the cipher was broken again from the images alone, by a different
transcription and a different solver, and the result was then compared with his, sign by sign.

How it came about: the "take further" page for `riksarkivet1628` still listed R4282 as "not yet tried", because the
`## Remaining gaps` lines of `../NOTES.md` were not changed when the group was split on 14 Oct. The work below was done
from that list. `targets/decode4282/` was opened only after the reading here was finished and checked against the
images. The comparison and the checks that followed it were therefore not blind, and are marked as such.

Tools: Claude Fable 5.2 in Claude Code (transcription from crops, solver scripts, reading). No person read the Latin
independently.

## Result

- **The key agrees with Lasry's in every letter value** (`comparison.txt`): every sign class here falls on a single
  value of his, and the 28 lines that align sign for sign carry no disagreement in a letter except the one in line 12
  below.
- **The reading agrees with his** except in the two places below, where his transcription differs from the page.
- Two of the things first believed here turned out wrong on the check and are withdrawn (see "Withdrawn").

### Two places where the page gives more than `decode4282` has

| line | here | `decode4282` | on the page |
|---|---|---|---|
| 18, last group | `fu5m` = \_ \_ s e: **se** | not transcribed (31 signs in the line, 35 here) | a separate four-sign group at the right margin, after `F4n` (*pre*); clear on a 3x crop. The sentence is *gens arrogans, superba, omnes pre **se** contemnit* ("despises everyone beside itself"); `decode4282` has *omnes prae contemnit* |
| 12, last group | `KMEkrbu` = a n g l o \_ \_: **Anglo** | second sign classed 26 (a null), giving `A_GLO`, restored as [Anglo] | the second sign is a mu with its descender, the same sign as n everywhere else (55 times); clear on a 4x crop. *Anglo* is written out, not restored |

Proposed for `decode4282`: add the four signs of line 18 and reclass that one sign in line 12. Its count would go from
773/805 to **780/808** non-null signs in the conservative floor (96.02% to 96.53%), and its five restored words to
four. By manuscript groups (150, the all-null group of line 28 left out): the five code groups are holes, so 145 of
150 (96.7%) if the four words with a letter emended inside them count as words, as under the rule of 14 Nov 2026,
and 141 of 150 (94.0%) if they are counted as holes. The sign count above is the one to compare with `decode4282`.

### Other differences, none of which changes the text

- Lines 6 and 11: `decode4282` has one more null in each (class 29, in *mi\_libus* and before *nam*). No sign was
  seen there on 4x crops; over the alpha of *milibus* there is a small mark, not read as a sign here.
- Line 25: `decode4282` counts the blotted sign after *facturi* as a null; here it is noted as blotted.
- Three nulls are classed differently (two `b`, one `u`, against his 29 and 16). All nulls.
- The small round `s` and the theta are one class (27 = O) in `decode4282`; they are two shapes with one value.
- The figure 8: `decode4282` separates 36 (x, inside words) from 38 (code). On the crops they are the same figure; the
  difference is that 38 stands alone between nulls. Observation only.

### Withdrawn after the check

- **The box signs.** All three were first transcribed as one sign. On 4x crops the two on page 1 (lines 1 and 4)
  have the diagonal rising to the right and the one on page 2 (line 30) has it falling. `decode4282` keeps them apart
  as 37 and 39, and that is right. The transcription here was corrected (`Z`, `W`).
- **prorsus, promitat.** The third sign of each was first classed as the small round `s` (= o), which would have made
  both words regular. That class came from the decode, not from the ink. Test: all 54 signs of the classes 5 and
  round `s` were cut out as tiles without context, shuffled and numbered (positions from
  `decode4282/positions/`, fitted to the page images); the three tiles picked out as round before the numbers were
  revealed were *forte*, *bonitate* and *eorum*; the tiles of *prorsus* and *promitat* look like the other figure 5s.
  Both signs are 5. The two words stay restorations, as in `decode4282`. (The reader of the tiles knew the question,
  not which tile was which; no second reader.)

## What is added to `decode4282`

1. **The two corrections above** (*se*, *Anglo*).
2. **A second ciphertext-only recovery with a control.** `decode4282` records that the settings of its solver run are
   not attested. Here: `solver/hom.py` (homophonic annealing on the repository's Latin 5-gram model `la`, with a
   chi-square penalty on the letter frequencies) and `solver/hom2.py` (the same with a null value). Runs and the
   control are in `../WORKLOG.md`. In short: of 10 restarts without nulls one gave Latin (-2.621 per letter against
   -2.64 to -2.70 for the others); from that key, with nulls allowed, 6 of 6 restarts converged on one key (-2.353
   per letter, 286 nulls). Control: a known Latin text of 1,087 letters enciphered with 36 signs and 3% wrong signs
   was recovered by the same script in 2 of 4 restarts (about -2.2 solved, -2.8 failed); without the frequency
   penalty the search collapsed to *iiii…* and failed.
3. **How the key is built** (`key.txt`), which explains the nulls and the two slips:
   - the eleven nulls are the plain Latin letters a b c d e f g h i o u;
   - the five vowels are the remaining Latin letters taken in pairs in order: a = k l, e = m n, i = p q, o = r s,
     u = t x (and theta as a third o);
   - the consonants are Greek letters: b c d f g h = alpha beta gamma Delta epsilon zeta (the first six, in order),
     l m n = kappa lambda mu, p = phi; qu is a long s with a loop; r s t x are the figures 4 5 7 8.
   So the pair for o is `r` and a small `s`, and the two words that fail (*prsrsus*, *prsmitat*) have a figure 5
   where that `s` belongs: the same slip twice, by the writer or a copyist. The other two (*simpir*, *it*) both have
   an i-sign for e.
4. **A date from the contents** (inference; see below). `decode4282` leaves date, sender and recipient open and its
   `print` and `siblings` steps undone.

## What the letter is about, and a date (inference, not established)

The text itself gives: a report from England to a principal addressed in the plural (*ut hoc faciatis nunquam
consulerem*, *in vestro arbitrio*) who is a possible husband for [38]; the Spaniards are about to leave; [37] courts
[38] "for himself or for Ferdinand's son"; the "papist religion is still in force" and its future is in doubt; all
England wants [38] to marry an Englishman; a coronation is coming, and nothing can be proposed openly before it; the
dukes of Alba and of Savoy are said to be coming.

Put together, this is England between the accession of Elizabeth I (17 Nov 1558) and her coronation (15 Jan 1559):
the Spanish household leaving after Mary's death, Philip II's suit for himself and then for a son of the Emperor
Ferdinand, the religious settlement not yet made. On that reading **[38] is the Queen and [37] is Philip of Spain;
[39], the mirror image of [37], is not identified** (Philip again, in a variant form, or another Habsburg party).
These are proposals from the context only. No key gives them, and they are not in the reading.

A letter of that date in a Swedish cipher box would be from the Swedish envoy then in London about Prince Erik's
suit. The envoy usually named for those months is Dionysius Beurreus; that name is from general knowledge and was not
checked against a source here. The sheet may be a later copy: the date is of the text, not of the paper.

Checked: the DECODE record gives 1600-1699 and no correspondents; if the above holds, the catalogue date is a century
out. The pencil note "Legat bland bel. till L. Camerarii bref för 1628" is on the R4284 sheet photographed with page
2, not on this letter. Two web searches (the Latin phrases; Beurreus's letters of 1558-59) found no edition or earlier
decipherment; no library or archive catalogue was searched.

## Files

| file | what |
|---|---|
| `transcription.txt` | the transcription made here, 32 lines, 1,085 signs, with the sign legend |
| `key.txt` | sign, value, shape |
| `decode.py`, `decryption.txt` | the key applied sign by sign, unedited; the script prints the counts |
| `reading.md`, `translation.md` | the Latin as sentences and an English translation, departures marked |
| `compare.py`, `comparison.txt` | sign-by-sign comparison with `decode4282/transcription.txt` |
| `solver/` | `hom.py`, `hom2.py`, `mkcontrol.py`, the control cipher (`ctl1.txt`, `.pt`, `.key`), and the first-pass transcription and key the solver ran on. Needs numpy and the Latin model built once with `python -m lang.lm la` at the repository root. The runs in the log were made before the scripts were moved here; from this folder only a short run was made, to see that they start |

Images: the public PDFs `IMG_R4282_I25746_P.pdf` and `IMG_R4282_I25747_P.pdf` from DECODE's file server (no login);
the embedded page images were cropped and enhanced locally (grey, background flattened, 2x to 4x). No image or crop
is committed. DECODE's terms of use were not checked.

## Doubts left

- line 6, the mark over the alpha of *milibus*: a correction, an inserted sign or a blot; not read. `decode4282` has
  a null in this word that was not found here.
- lines 5, 25, 26, 29: signs struck or blotted by the writer, noted in the transcription, not read.
- the gamma (`Y`, d) and the Latin r (`r`, o) differ only by the descender; every instance was looked at on 2x
  strips, and the classes agree with `decode4282` in all aligned lines (15 and 22 instances).
- line 28, `obgD`: a group of four nulls and nothing else.
