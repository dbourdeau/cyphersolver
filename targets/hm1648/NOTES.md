# Henrietta Maria at Saint-Germain, 22 January 1648

[Catalogue 8703](https://cyphersolver.com/solve/8703.html) · **Ciphertext-only break, partial**.

Status: read in part (208 of 223 cipher tokens, 93.3%)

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
> espérer de ce commencement des advantages bien plus considérables pour
> les affaires du Roy mon seigneur. Ce que vous y pouvés contribuer m'estant
> si bien connu, j'y manquerois fort si je ne vous en [?] demandois par [?]
> vos offices et [o ?] la vérité des reconnoissances que j'en <302> auray
> si je [?] ne vous asseurois pas qu'elles [?] seront à <304> l'estendue des
> moyens que j'auray de vous les [?] faire paroistre. Ce sont les subiects de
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
  Satoshi Tomokiyo had drawn attention to the HMC entry as a possibly undeciphered letter on
  [17 March 2026](https://cryptiana.blogspot.com/2026/03/an-undeciphered-letter-from-henrietta.html),
  with no reading; the post had no comments when checked on 23 December 2026.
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
clear words excluded), **208 are read** (93.3%), seven tentative and eight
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

- The address groups 303, 13 and 502 - blocker: no-key-material; each occurs only once, in the address. A title and name would suit the position, but no assignment is unique.
- The groups 402, 330, 302, 304 and 51 - blocker: no-key-material; each occurs once. The four larger numbers sit at natural breaks or interrupt words and may be padding. 51 stands between *des* and *à Londres* and could denote commissioners.
- Seven tentative readings (Transcription doubts) - blocker: too-short; each sign or value has a single example in this letter. A second letter in the same key could settle them.

## Escalation

- [x] siblings: the letters next to no. 34 in the Maitland volume were compared and give no parallel text. No other letter in the key is known here.
- [x] clear-pages: page 42 is the clear ending of the same letter. No decipherment is printed with it.
- [x] known-keys: the household word lists R924 and R929 and the Brienne syllabary were compared; no values fit.
- [x] print: the Maitland Club volume (1840), HMC VI and Cryptiana give the address or a notice only, no reading.
- [x] key-rebuild: the syllable grid was rebuilt from repeated spellings and its offset tested (Checks).
- [x] retry: every doubtful sign was compared again with the facsimile in the review of 23 December 2026, which settled 117 on line 5 and q on line 15.

## Transcription doubts

- `g` (line 2, before h) - read: e, giving *en*; checked: image, decode; less distinct than the g of BU E R on line 9. ESTAS before it is retained as written.
- `10` (line 2, first instance) - read: 10' = e, giving *des*; checked: image, decode; the facsimile shows no stroke over this one, and the transcription supplies it.
- `h` (line 10, last sign) - read: n, giving *en*; checked: image, decode; a cramped h with a trailing stroke.
- `47` (line 11) - read: r, giving *par*; checked: image, decode; the only plain 47.
- `a` (line 11, last sign) - read: o; checked: image, decode; clear as a sign but does not scan in the sentence.
- `9` (line 13) - read: e, giving *si je ne*; checked: image, decode; the only plain 9, distinct from marked 9' = b.
- `26"` (line 14) - read: el, giving *qu'elles*; checked: image, decode; the only example. An earlier version read it 20".
- `47'` (line 16) - read: s, giving *les*, possibly written *lez*; checked: image, decode; the only 47 with a single stroke.

There is no independent transcription of the body known to me. HMC independently records the
address. The reading of 51 as figures is clear, its meaning is open.

## Tools and files

OpenAI Codex transcribed and analysed the facsimile using PyMuPDF, Python,
NumPy, Numba and the shared French models. The early annealing experiments
were exploratory. The final key was reconstructed by hand from repeated
spellings and the ordered grid. See [French](french.txt), [English](english.txt)
and [work log](WORKLOG.md). No archive images are included.

The repository validator also passed on the 208 secure tokens alone.
Run `python docs/_validate.py hm1648` after decode.py writes validation.tsv.
The automated reading check rates the French marginal (7/15 clean segments).
The line alignment contains cipher figures and is separate from the French prose.
