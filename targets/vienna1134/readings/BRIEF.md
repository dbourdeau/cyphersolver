# Brief for transcription agents: ÖNB Cod. 1134 (target vienna1134)

Folder: C:\Users\dbour\AppData\Local\Temp\claude\s\435121747134\scratchpad\wt\targets\vienna1134\
Images (full IIIF size, 3196 px wide): img\DTL_8053086_NNN.jpg, NNN = canvas number. Fetch more with
`python tools\fetch.py DTL_8053086 img 3196 <canvas numbers>` (run from the target folder; one at a time, polite).

MASTER RESOLUTION: the ÖNB masters are only about 2067-2785 px wide (canvas 179: 2067 x 3645). The 3196-px
files in img\ are upscales. The true masters are in img\max\ (fetch: `python tools\fetch.py DTL_8053086 img\max max <n>`).
Crop from img\max\ and upscale 3-4x yourself.

## What the book is

12th-c. Sunday/feast Gospel lectionary from Villers-la-Ville, written wholly in an invented alphabet: a
letter-for-letter substitution of Latin minuscule, word division kept, abbreviations as in ordinary Latin
script (macrons, -rum, nomina sacra like ihm = Ihesum). i is written as two dots ':'. The Tironian et
appears as a single sign (a 'Z'-like capital, small 'h'/'4'-like).

- Canvas 7 (fol. 1r) begins: rubric "In die sancto pasche secundum Marcum", then "In illo tempore. Maria
  Magdalene et Maria Iacobi et Salome emerunt aromata ut venientes ungerent ihesum. Et valde mane una
  sabbatorum veniunt ad monumentum orto iam sole ..." (Mark 16:1-7, to "sicut dixit vobis"). The second
  lection on the page (green initial, about line 18) is "In illo tempore ..." for the next feast.
- The lectionary ends on fol. 85r (canvas 179) with Luke 10:38-42 (Assumption).
- Then, on canvas 179 lower half (brown ink) and the following pages, ANOTHER HAND, smaller letters, same
  alphabet: superstitious medical notes, partly French, partly Latin. Denis (1795) printed only the gapped
  incipit: "Totes fevres garir — — a premieres de — — — — si croit en ces choses bis ter dites en l am — — —
  et de nostre dame et des sains et de sa — — — ave — — ter — — in nomine patris et f. et s. s." (dashes =
  words Denis did not read). Last leaves: excerpts from an antiphoner, e.g. "Ramus florens et onustus.
  Rubus ardens non combustus Matrem signat Virginem. Que intacta concepisti. Virgo manens peperisti Deum
  atque hominem".

## The key

img\denis_plate_x2.png is Denis's printed key (1795): a cipher sign over each Latin capital and small
letter. Use it as a guide, but the hands vary and some of Denis's small-letter signs may be misassigned.
Hand forms checked so far in the French hand (fol. 85r, first line, "Totes fevres garir. a premieres"):
t = t-like with tall stem and crossbar; o = small 8/ø loop; e = reversed-d / open loop with a tail
(looks like a d or a); s = long-s with a crossbar (looks like f); f = a Y-shaped sign; g = 9-shaped;
a = Z-shaped; r = 4-shaped (ч); i = ':'; p = ?-shaped hook (ʔ). Check every value against cribs and
record the evidence word for it.

## How to look at the page

Brown ink reads best in the BLUE channel with autocontrast. Use
`python tools\blk.py <image> <out.png> <x> <y> <w> <h> [scale]` (crops, blue channel, autocontrast,
upscales; default 2x). Crops about 780 px wide and 210 px high at 2x (one line plus its neighbours) are
the most legible. `python tools\seg2.py <image> x0 x1 y0 y1 mindist` prints ink-row peaks (line centres)
but is approximate: check visually. Put your crops in work\ (git-ignored). Do not view the whole page at
small scale to read: read at 2x crops, a third of a line at a time.

## Output

Write incrementally (append after every few lines, so nothing is lost if you are cut off) to the file
named in your task. One line of output per manuscript line:

    c179 L05 | <transliteration in Latin letters, cipher-faithful> | <normalised reading / translation note>

Transliteration rules: one Latin letter per cipher sign; keep abbreviation marks as ~ (macron) or ' ;
unreadable sign = ?; unreadable stretch = [... n] with n your estimate of the number of words; doubtful
letter in [brackets]. Do NOT invent words to make sense: mark doubt. Then at the end of the file, a
section "## Glyph notes" with any sign whose value you established or corrected, with the word that shows it.

## Verified sign tables (use these, not the plate)

- Hand 1 (lectionary): work\alphabet.md, work\alphabet_sheet.png (checked against the Vulgate on fol. 1r).
- Hand 2 (charms): work\g2_table.md, work\g2_sheet.png, crops in work\g2\ (from secure words on 85r and 88v).
  Key rules: a = Z without bowl (also r rotunda after o); e = ∂ with SHORT stem (x-height); d = ∂ with TALL stem;
  l = tall stem, small hook; t = plain top, bar at x-height; s = tall stem, large curled flag + mid bar; f = Y/F arms;
  n = stem + diagonal, left stem at x-height; u/v = left stem rising above x-height; r = 4 at x-height with descender;
  et = 4/h-like, ascender height, standing alone; g = closed loop over z-foot; o = small loop; i = ':'; "8" alone = de?
- Other readings to compare with (another session, independent, low coverage; pointers only, check every letter):
  C:\Users\dbour\AppData\Local\Temp\claude\s\268678843853\scratchpad\c1134hi\transcription_A.md (85r-86v),
  transcription_B.md (87v-89v), transcription_C.md (Latin 88v-89v: 88v l.9-32 = Adam of St Victor "Salve mater
  salvatoris", AH 54 no. 245), transcription_D.md (French recipes 88r-88v l.8: gout "Contra .. gote. Pren cire",
  betone, "si le boive", "si garra", "pie de caval", "bure de mai", "poevre et lonc poevre ana", "acces", and 88v l.1
  "a tote fievre ... Pater noster iii. Foilles de sauge"). Free-standing "8" may be "de", "4" = et.
- Language: Old French, Picard/Walloon (fem. article "le", "garir", "garra", "Diu"), with Latin prayers. Charms and
  recipes often end with a curly R (Recipe/℞ sign). Typical: "Pren ... si le boif/boive", "si garra", "en vin", "a
  jeun", "Pater noster", "In nomine patris et filii et spiritus sancti", "+" crosses, saints' names.
