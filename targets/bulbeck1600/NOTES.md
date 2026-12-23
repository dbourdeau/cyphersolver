# bulbeck1600: Alexander Bülbeck's recipes partly in cipher, Kassel (catalogue 11859)

Status: read in part, open avenues. 193 cipher words on eight pages, 9 holes (0.953 read, measured); f. 115r on its own is read in part (65 words, 5 holes).

## What it is

Two volumes of medical and alchemical recipes compiled by Alexander Bülbeck, Kassel, Universitätsbibliothek,
4° Ms. chem. 60[8,1 and 60[8,2 (Broszinski, Manuscripta chemica in quarto, 2011, via the Handschriftenportal). The
volumes run from 1552 to about 1620. In some recipes the writer put the ingredients, the operations and the timing in a
private sign alphabet and left the rest of the sentence in clear German. The catalogue entry lists ff. 105r, 114r-115v
and 191r of the first volume and ff. 117r-118r of the second; all eight pages are read here:

- f. 105r (ORKA 1549361605629, image 209): Aqua cinamomi and Oleum croci; spirit of wine, putrefying in horse dung, the still-head.
- f. 114r (image 227): a balsam "that lets nothing rot, living or dead": myrrh, saffron, hepatic aloe, cinnamon bark, a pelican, sand.
- f. 114v (image 228): Primum ens of minerals (gold or antimony with circulated salt, i.e. sublimated sal ammoniac, digested in
  horse dung, coagulated into a stone, dissolved in rectified wine and on marble) and of gems (emerald calcined in dissolved salt).
- f. 115r (image 229): Primum ens from herbs (celandine or melissa): crushed, sealed with Hermes' seal, digested in horse dung
  a month, the pure separated, set in the sun a month with dissolved salt, until a liquor lies at the bottom and the salt floats.
  Almost the whole procedure is in cipher.
- f. 115v (image 230): on the arcanum of the first matter and of the philosophers' stone (purum ab impuro, reverberated to
  whiteness, sublimed with sal ammoniac, coagulated and resolved, digested in a pelican into a body "that never burns").
- f. 191r (image 381): oil of vitriol: vitriol under burnt wine (brandy), set in the sun.
- f. 117r (ORKA 1548932034848, image 233): water for a remedy: loam water drawn before sunrise, "not against the stream but away
  from it", gathered in the waxing moon; with the writer's own corrections written in cipher above the lines.
- f. 118r (image 235): two marginal notes: use it three days after the full moon; three days before the new moon.

These are Paracelsian preparations of the late sixteenth century (the primum ens of melissa, the arcana of the first matter and of
the stone), written in the German recipe language of the time with Latin terms (fimus equinus, sal solutum, usque in albedinem).
What the writer hid is what a reader would need to repeat the work: the materials, the vessel, the timing and the lunar rules.

## The system and the key

A simple substitution, one sign per letter (key.tsv). The signs are planet signs (♀ m, ♁ g, ⊙ h), digits (4 l, 7 n, 8 s,
9 r) and invented or reversed letters (ɔ e, ƨ i, ϶ o, ⊏ t, θ u/v, € z, ħ a, † b, ɛ c, ⟜ d, ʃ f, E k, ρ p, ∂ q). w is
written as two u-circles on one bar (ꝏ); once, on f. 191r, n with a stroke above stands for nn. No y, x or j occurs. Word division is
kept; the writer separates words with , and . or a space, and sometimes runs two words together.

Several shapes are close and were the main source of error: the l-sign is a 9 or 4 with a crossing stroke (ɋ), the plain 9
is r; n is a 7 that can look like a 4; a has three forms (ħ, a looped h without bar, and ɥ); h has three (⊙, Θ with a short
bar inside, a filled blot); i is often flattened into a 2; the d-sign ⟜ and the u-sign θ differ only in where the bar is; in zuvorn (f. 117r) u and v stand side by side as two separate θ, while w is one bar through two circles.
transcription.txt gives every sign in the key's normalised shape.

## How the key was found

From the ciphertext alone. The f. 115r signs were transcribed first with provisional codes (solve/ct_115r_firstpass.txt) and
given to a simulated-annealing solver scored by a 5-gram letter model of German print 1520-1660 (542 DTA texts; solve/). With
the cipher signs and word gaps only, three seeds of 24 restarts each return the same best key (score -928.8), which already
reads "zerstos zu einem mus ... rosmist zu dieseriren ... das rein uom unreinen ... an uer sonnen steuen ein monat so finstu
am toden ein nisueor ... das sartz daraue ... das seleidt uon einander". Given the clear words of the page as well, it returns
the same key. Five of its values were wrong (♁ s, ɛ e, ⊙ r, Θ l, † t) and three codes of the first pass merged two signs; these
were corrected at the scan from words the key nearly gave (versigillire, sigillo hermetis, scheidt, boden, schweben). The
corrected key was then applied unchanged to the other seven pages, including the second volume, which the solve never saw.

Control (solve/control_shuffle.py): the same solver on 20 shuffles of the f. 115r signs with the word lengths kept scores
-1216 to -1341 (median -1300) and produces nothing German.

Validation (docs/_validate.py, model de-1500s, validation.tsv: 998 read signs of all eight pages): the key scores -2.515 against random keys -7.348 (sd 0.632, max -5.321, z 7.7) and a key refitted to shuffled text -4.486 (max -4.398, z 33.9); the annealer started from random keys on the real text reaches the same key (-2.515). Verdict: pass. The de-1500s corpus could not be fetched from deutschestextarchiv.de in the sandbox, so the model was built from 87 of its 145 DTA texts taken from the DTA CSV mirror in github.com/alexanderboxer/voynich-attack; a run with the full corpus may give slightly different scores.

## Reading conventions

In reading_<page>.md the words written in cipher are in ⟦ ⟧ in the line blocks (bold in the paragraph); the rest is clear text as
written, copied as far as it was read (… marks clear text not copied). [..] is an unread word, [?x] a guess, a letter in [ ] is
supplied. Spelling is the writer's; the cipher does not tell u from v or i from j; the ö of geschöpfet is supplied for the
o-sign. ☉ is the planet sign, written in the line beside the cipher words.

## Count

Counted over the words written in cipher (README Conventions, 16 Nov 2026); clear words are neither read nor unread. A hole is
an unread word, a guessed word or a word with a supplied letter (build_texts.py counts them from pages.py).

| page | cipher words | holes | read |
|---|---|---|---|
| f105r | 13 | 1 | 0.923 |
| f114r | 10 | 0 | 1.000 |
| f114v | 29 | 0 | 1.000 |
| f115r | 65 | 5 | 0.923 |
| f115v | 33 | 1 | 0.970 |
| f191r | 8 | 0 | 1.000 |
| f117r | 23 | 2 | 0.913 |
| f118r | 12 | 0 | 1.000 |
| all | 193 | 9 | 0.953 |

Ff. 105r, 115v and 117r are under 40 words and within the short-text floor (at most 2 holes). F. 115r is read in part on its own.

## Transcription doubts

- ɋ vs 9 (l vs r), all pages - read: by the crossing stroke; checked: image, decode; the first pass merged them on f. 115r (versigillire, sigillo, glas, sale, solluto, las), the decode shows which.
- 4-shapes (l, n or a), f. 115r - read: by the word; checked: image, decode; ħ99ɔ4♁ (L5) keeps a bare 4 because the word is not read.
- θ vs ⟜ (u vs d), f. 115r L8 "der" and L10 "schwben" - read: ⟜ɔ9, ꝏ; checked: image (enlarged), decode.
- Θ (bar inside) as h, ff. 115r, 117r - read: h; checked: image, decode (stehen, scheidt, schwben).
- ƨ written as 2, ff. 117r, 118r, 191r - read: i; checked: image, decode (leimen, wein, die, drei).
- ƨ (f. 117r line 1, sign 3 of ɋɔƨ♀ɔ7) - read: i, leimen; checked: image, decode; the same word in line 4 has the same sign, and leimen wasser fits the recipe (loam water).
- ƨ⊙7 (f. 117r line 4a) - read: ihn (= in, a common spelling of the time); checked: image, decode; it stands above the struck words before zunemenden mon; the following ⟜ɔ♀ɔ7 is not read.
- ″ (f. 118r lines 1 and 6, over ħ in tage and θ in neuen) - read: diacritics, not signs; checked: image, decode; without them the words read tage and neuen.
- ink blot (f. 115v line 7, between ƨ♀ and ρθ9϶) - read: impuro, no sign under the blot; checked: image, decode; purum ab impuro needs no further letter.
- clear en after ⟜ƨ♁ɔ9ƨ9 (f. 115v line 1) - read: digerir + en in clear script; checked: image, decode.
- ♀ (f. 115v line 4, last sign of ɔƨ7ɔ♀) - read: m, einem; checked: image enlarged, decode; first read as ♁, which gave no word.
- ρʃ (f. 105r line 1, after nim) - read: not read (key: pf); checked: image, decode; it may be a clear abbreviation; counted as a hole.

## The writer's slips

- schwben (f. 115r L10): e left out; the reading supplies it (schw[e]ben, a hole).
- schdben (f. 114v line 13): struck by the writer and followed by schweben; kept as written.
- stram (f. 117r line 3): the writer's spelling of Strom; not changed.
- diegeriren, diegerirt (ff. 114v, 115r, 115v): the writer's spelling of digerieren, in clear as well as in cipher.
- gebrandten and gebranden (f. 191r): both spellings, two lines apart.
- reverberire (f. 115v line 7): written so at the line end.

## Remaining gaps

- f. 115r L5 ħ99ɔ4♁ - blocker: workable; the key gives arre?g; no word of the period fits after "darnach mer".
- f. 115r L9-L10 ⟜♀ 8ρƨ8 8θɥƨ - blocker: workable; the key gives "dm spis suai" (what the liquor is like); dm may be dem with the e left out, as in schwben.
- f. 117r line 4 ɋ: and line 4a ⟜ɔ♀ɔ7 - blocker: workable; an abbreviation after "Der leimen" and the end of the writer's correction.
- f. 105r line 1 ρʃ - blocker: workable; cipher "pf" or a clear abbreviation.
- f. 115v line 11 mona[t] - blocker: illegible; the last sign is in the gutter.
- f. 117r, three stretches struck out by the writer (blotted, or overwritten with loops) - blocker: illegible; not counted. The words written above them replace them and are read.

## Open avenues

- The four open words of f. 115r (L5 ħ99ɔ4♁; L9-L10 ⟜♀ 8ρƨ8 8θɥƨ) against printed German versions of the Paracelsian primum ens
  melissae of the 1570s-1590s, which may give the wording of the step after the first month and the description of the liquor.
- The abbreviation ɋ: after "Der leimen" and the end of the correction above line 5 on f. 117r, against the other water recipes of the
  second volume.
- A second reader for the transcription of f. 115r, the longest passage.

## Escalation

- [x] siblings: the catalogue's other Kassel entries (11858, 11860-11864) use other sign sets; f. 212r of the first volume, named in the catalogue note, has two rows of a different alphabet with no letter values (not this cipher, not used).
- [x] clear-pages: the clear German around each cipher word was used to check the reading.
- [x] known-keys: none published for this manuscript (catalogue vetting, 21 Dec 2026).
- [x] print: Broszinski 2011 marks the leaves as Geheimschrift with no reading.
- [x] key-rebuild: every sign has a value; the open words are holes in the reading, not in the key.
- [ ] retry: the four open words on ff. 115r, 117r and 105r could be tried against Paracelsian recipe texts.

## Images

ORKA, the digital collections of the Universitätsbibliothek Kassel (viewer links in profile.json). Read from the viewer's IIIF
crops at full resolution; no image is committed. The reuse terms ORKA shows for these images were not checked.

## Checks

- `python3 targets/bulbeck1600/build_texts.py` (rewrites transcription.txt and decryption.txt from pages.py and key.tsv, and prints the count)
- `python3 docs/_replay.py bulbeck1600 --check`
- `python3 docs/_validate.py bulbeck1600` (validation.tsv is written by make_validation.py)
- `solve/`: see solve/README.md for the solve and the shuffle control.
- `python3 docs/_check_reading.py bulbeck1600` scores the readings 'marginal' (0.44-0.62 clean sentences): its German word list does not know the recipe Latin (fimo equino, aloepatico, in sale soluto) or the writer's spellings (diegeriren, solluto), and the clear text that was not copied is marked …; the holes in the cipher words are the nine counted above.

## Who

twocool (GitHub: two-cool) asked for the work and for its publication under that handle. Anthropic Claude Opus 5.5, as an
agent, transcribed the signs from the scans, ran the solve and the control, read the pages and wrote this folder. No second
reader has checked the transcription.
