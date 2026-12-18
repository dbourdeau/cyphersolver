# Henrietta Maria at Saint-Germain, 22 January 1648

[Catalogue 8703](https://cyphersolver.com/solve/8703.html) · **Ciphertext-only break, partial**.
The main text is intelligible. The encrypted address still does not prove who received it.
The attribution to the marquess of Argyll comes from the collection.

## What the Queen asks for

Henrietta Maria has heard that the Scottish Committee of Estates approved declarations
made in London. She hopes this first step will bring much greater advantages to the King.
She tells her correspondent she knows how much he can contribute, asks him to use his
influence and promises to show her gratitude as fully as her means allow.
The preceding letter in the volume, Charles I to Argyll on 23 December 1647, asks for
support for his agreement with the Scottish commissioners. It is context, not a parallel text.

## Reading

Word divisions, accents and punctuation are editorial. Angle brackets preserve every
unresolved group. A question mark in brackets flags a doubtful word or repair.
The apparent extra letter before *la vérité* remains visible. The line-by-line
[mechanical result](reading.txt) takes precedence over this spaced version.

> Pour <303> <13> <502>
>
> <402> Mon cousin <330> ayant apris que le committé des estas en [?] Escosse
> ont aprouvé les déclarations des <51> à Londres, il me semble que je dois
> espérer [?] de ce commencement des advantages bien plus considérables pour
> les affaires du Roy mon seigneur. Ce que vous y pouvés contribuer m'estant
> si bien connu, j'y manquerois fort si je ne vous en [?] demandois par [?]
> vos offices et [o ?] la vérité des reconnoissances que j'en <302> auray
> si je [?] ne vous asseurois pas qu'elles [?] seront à <304> l'estendue des
> moyens que j'auray [?] de vous les [?] faire paroistre. Ce sont les subiects de
> cellecy, à quoy je n'ay rien à adiouster, que de vous prier de m'en croire,
> et que je suis véritablement, mon cousin,
>
> De St Germain ce 22 de Jan. 1648. Vre affectionnée cousine et amie,
> Henriette Marie R.

The clause beginning *et* admits an ellipsis of *j'y manquerois*. She would
fail in her duty to the King if she did not ask for help, and in her gratitude
if she did not assure him of it. The isolated o is unexplained.

## Evidence and recovery

* [Maitland Club, Letters to the Argyll Family (1840), no. 34, pp. 41–42](https://deriv.nls.uk/dcn23/8027/80270671.23.pdf#page=81),
  PDF leaves 81–82. I read the printed facsimile, including the separately typeset
  address. No interlinear reading is visible. The flanking letters are different.
  [HMC VI, Appendix, Argyll 25](https://archive.org/details/reportofroyalcom06grea/page/612/mode/1up)
  repeats the address and quotes the subscription. Its O resembles the looped P
  here. Neither the searches by date and collection nor the local Cryptiana and
  DECODE project notes yielded a previous reading. No exhaustive priority claim.
* The household comparisons [R924](../sp106r924/NOTES.md) and
  [R929](../sp106r929/NOTES.md) use English word codes. The more productive
  analogy was the [Brienne office material](../bordeaux/NOTES.md), with runs
  of syllables and separate signs for letters. No key values were imported.
* The two occurrences of 5^ q w after *si je ne* and before the end of
  *faire paroistre* suggested VO U S. The address then suggested PO U R.
  The independent spelling 109 41' P just before *les affaires* gives POUR
  again. The same 109 q followed by 3^ w gives POUVES, and 119 q 3^ gives
  ROUVE in APROUVE. The salutation MO N CO U SI N fixes three more rows.
* The vowels run A E I O U in rows of five. Observed cells fit BA at 56,
  CA at 61, DA at 66, FA at 71, LA at 91, MA at 96, NA at 101, PA at 106,
  RA at 116, SA at 121 and TA at 126. These are row origins inferred from
  the used cells. Unused slots are not recovered key entries. The marked V
  series continues at 2^ VA, 3^ VE, 5^ VO. In particular 94 LO makes
  A LO N D RE S and 96 MA gives DE MA N DO I S. The run CE CO M ME N CE
  ME N T and later RE CO N NO I S SA N CE S check the same values in context.
* [Transcription](transcription.txt) uses printed page and physical line.
  Brackets enclose visible French, with underscores for spaces. P is the
  looped phi-like sign, w the omega-like one. A straight descender q and a
  looped g are distinguished. A prime, double quote or caret records an
  overhead stroke, two strokes or a roof-like mark. Their shapes vary.
  Question marks flag uncertain readings. Colons are separators.
  The signature is expanded in conventional spelling.

## Checks

Run `python targets/hm1648/decode.py` to regenerate the alignment from
[key.txt](key.txt). Of **223 cipher tokens** (71 types, address included,
clear words excluded), **206 are read** (92.4%), nine tentative and eight
open. Including every tentative token would give 215/223 (96.4%).
The stricter count falls short of the project's 95% threshold.

Run `python targets/hm1648/check.py` with the shared fr-grand-siecle model.
Given the smaller signs, the best of seven offsets on a separate 223-token
synthetic French message is the planted 56. The same test on the cipher
alone, omitting clear words and holes, prefers 56 (mean log score -2.119,
runner-up -3.134). None of 2,000 shuffles of the observed syllable values
reaches that score (best -2.658). This checks the grid conditional on the
other readings. It cannot validate individual names, prove priority or
reconstruct the whole key blindly.

## Remaining gaps

* 303, 13, 502 occur only in the address. A title and name would suit the
  position, but no assignment is unique. The larger numbers 402, 330, 302,
  304 sit at natural breaks or interrupt words and may be padding. They
  cannot safely be discarded. The number 51 between DES and A LONDRES
  could denote commissioners but has no second occurrence to check it.

## Transcription doubts

* Line 2 gives ESTAS, retained as written. The following g is less distinct
  than in BU E R on line 9. On line 5 the second 107 looks like a repeat.
  The grid gives ESPEPER. Substituting 117, independently RE on lines 4
  and 12, gives ESPERER. Line 10 ends in a cramped h with a trailing stroke.
* Line 11 plain 47 as R gives PAR. The last sign looks like a = O but does
  not scan. Line 13 plain 9 as E would give SI IE NE, distinct from marked
  9' B. Line 14 needs EL before LE S. On line 15 the second y-like sign
  looks like q in the enlargement. Line 16 needs LES, possibly written LEZ.
  A sharper original and another letter in the same key could settle these.

* I compared enlarged, unobstructed page images with the decode. There is no
  independent body transcription known to me. HMC independently records the
  address. The reading of 51 as figures is clear, its meaning is open.
  The plain 47 in PAR and single-mark 47 in LES have only one example each.

## Tools and files

OpenAI Codex transcribed and analysed the facsimile using PyMuPDF, Python,
NumPy, Numba and the shared French models. The early annealing experiments
were exploratory. The final key was reconstructed by hand from repeated
spellings and the ordered grid. See [French](french.txt), [English](english.txt)
and [work log](WORKLOG.md). No archive images are included.

The repository validator also passed on the 206 secure tokens alone.
Run `python docs/_validate.py hm1648` after decode.py writes validation.tsv.
The automated reading check rates the French marginal (7/15 clean segments).
The line alignment contains cipher figures and is separate from the French prose.
