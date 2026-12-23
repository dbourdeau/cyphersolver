# bulbeck1600: Alexander Bülbeck's recipes partly in cipher, Kassel (catalogue 11859)

Status: read. 194 cipher words on eight pages, 7 holes (0.964 read, measured from the transcription of the scans); every page is
read, ff. 105r and 117r by the short-text floor (15 words with 1 hole, 23 words with 2).

## What changed after the review of 23 Dec 2026

The first version of this folder (PR #3317) had a transcription.txt that build_texts.py generated from the reading, so it could
not check the reading. That file is withdrawn. transcription.txt is now written by hand from the scans, sign by sign, page by
page (23 Dec 2026), with every doubtful sign described in a note under its line; decryption.txt is the key applied to it
(decode.py), and the replay, the validation and the count are rerun from it. pages.py, build_texts.py and write_readings.py
are removed; the line readings (lines_<page>.md) and the reading and translation pages are written by hand.

What the scans changed:

- Cipher words read again (14): f. 115r L4 per (was mer), L5 arrena (was unread: the n is the open 4 and the last sign the
  turned-h a-sign, not ♁), L9 findstu (a small ⟜ written above the line; was finstu), L9-L10 spis= suni, one word run on over
  the line end with the writer's double stroke (was spis + suai); f. 115v line 5 andern (was anderen), line 9 resolviert and
  line 10 resolviers (a hooked e after the i in both; were resolvirt, resolvirs), line 12 coagulirs (no e; was coaguliers);
  f. 114v line 7 coagulirs (was coaguliers); f. 117r lines 2 and 6 aufgangh, the ⊙ inside the word (was aufgang ☉), line 5a
  eher (was oder); f. 105r line 6 k: (the k-sign, not ⊏; was t:); f. 114v line 19 the struck word is schben, six signs (was
  schdben).
- Two words taken for clear text are cipher: f. 105r line 3 "auf ein" (ħθʃ ɔƨ7).
- f. 118r: the b of gebrauchen is a b-shaped sign, not the cross †; it is a row of its own in key.tsv. The words that run over
  a row end (ta-ge, gebra-uchen, neü-en) are transcribed where they stand and joined by replay.py.
- f. 115v line 6: the m of purum stands at the gutter; only the left arm of its crossbar and the stem show (read ♀). Line 11:
  the t of monat is in the binding (mona[t], a hole, as before).
- Clear text copied with whole sentences: f. 117r "Wie auch das angeregte Wasser" (was "Aber auch das angemachte"); f. 118r
  "Der(?) Kr. soll diß" and "Die Purgierung soll geschehen"; f. 114v "geriben" (was greiben), "berüren" (was brennen),
  "dz blos Δ" and "Die materia" (was thue); f. 115v "durch den salmiac" (was "dann salmiac"); f. 105r "Laß ein ρʃ auf linder
  werm stehen" (was "nim").
- Kept as before: key.tsv (no value changed; the variant shapes Θ, ● for h and b for b are now rows of their own, the bare-4 row
  is gone), the solve and its control (solve/, with the first-pass transcription of f. 115r that the solver used), and the
  translations where the cipher words did not change.

## What it is

Two volumes of medical and alchemical recipes compiled by Alexander Bülbeck, Kassel, Universitätsbibliothek,
4° Ms. chem. 60[8,1 and 60[8,2 (Broszinski, Manuscripta chemica in quarto, 2011, via the Handschriftenportal). The
volumes run from 1552 to about 1620. In some recipes the writer put the ingredients, the operations and the timing in a
private sign alphabet and left the rest of the sentence in clear German. The catalogue entry lists ff. 105r, 114r-115v
and 191r of the first volume and ff. 117r-118r of the second; all eight pages are read here:

- f. 105r (ORKA 1549361605629, image 209): Aqua cinamomi and Oleum croci; spirit of wine, putrefying a month in horse dung, the
  still-head, s. v. poured into the k. (probably the Kolben).
- f. 114r (image 227): a balsam "that lets nothing rot, living or dead": myrrh, saffron, hepatic aloe, cinnamon bark, a pelican, sand.
- f. 114v (image 228): Primum ens of minerals (gold or antimony with circulated salt, i.e. sublimated sal ammoniac, digested in
  horse dung, coagulated into a stone, dissolved in rectified wine and on marble) and of gems (emerald calcined in dissolved salt,
  sealed, set in the bare fire to float and not touch the bottom).
- f. 115r (image 229): Primum ens from herbs (celandine or melissa): crushed, sealed with Hermes' seal, digested in horse dung
  a month, then through sand (per arrena) another month, the pure separated, set in the sun a month with dissolved salt, until a
  liquor lies at the bottom and the salt floats. Almost the whole procedure is in cipher.
- f. 115v (image 230): on the arcanum of the first matter and of the philosophers' stone (purum ab impuro, reverberated to
  whiteness, sublimed through sal ammoniac, coagulated and resolved, digested in a pelican into a body "that never burns").
- f. 191r (image 381): oil of vitriol: vitriol under burnt wine (brandy), set in the sun.
- f. 117r (ORKA 1548932034848, image 233): water for a remedy: loam water drawn before sunrise, "not against the stream but away
  from it", gathered in the waxing moon three days before it is full; with the writer's own corrections written in cipher above
  the lines.
- f. 118r (image 235): two marginal notes: use it three days after the full moon; purge three days before the new moon.

These are Paracelsian preparations of the late sixteenth century (the primum ens of melissa, the arcana of the first matter and of
the stone), written in the German recipe language of the time with Latin terms (fimus equinus, sal solutum, usque in albedinem).
What the writer hid is what a reader would need to repeat the work: the materials, the vessel, the timing and the lunar rules.

## The system and the key

A simple substitution, one sign per letter (key.tsv). The signs are planet signs (♀ m, ♁ g, ⊙ h), digits (4-shapes l, 7 n,
8 s, 9 r) and invented or reversed letters (ɔ e, ƨ i, ϶ o, ⊏ t, θ u/v, € z, ħ a, † b, ɛ c, ⟜ d, ʃ f, E k, ρ p, ∂ q). w is
written as two u-circles on one bar (ꝏ); once, on f. 191r, n with a stroke above stands for nn. No y, x or j occurs. Word
division is kept; the writer separates words with , and . or a space, and sometimes runs two words together.

Several shapes are close and were the main source of error: the l-sign is a 9 or 4 with a crossing stroke (ɋ), the plain 9 is
r; n is a 7 or an open-topped 4 with a crossbar; a has three forms (ħ, a looped h whose bar is faint, and ɥ); h has three (⊙, Θ
with a short bar inside, a filled blot ●); i is often flattened into a 2; the d-sign ⟜ has its bar on the right of the circle
only, the u-sign θ has it through the circle and out on both sides; the t-sign ⊏ has a bar at the top and at the foot, the
k-sign E a middle bar and a foot and no top bar; e is often hooked (ɤ). In zuvorn (f. 117r) u and v stand side by side as two
separate θ, while w is one bar through two circles. Variant shapes that recur or are distinct (Θ, ●, ɥ, b) are rows of their
own in key.tsv, with the value of the sign they vary; transcription.txt writes them as they stand.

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

Validation (docs/_validate.py, model de-1500s, validation.tsv: 1011 read signs of all eight pages, written by
make_validation.py from transcription.txt): the key scores -2.516 against random keys -7.295 (sd 0.710, max -5.344, z 6.7)
and a key refitted to shuffled text -4.229 (max -4.182, z 46.3); the annealer started from random keys on the real text
reaches -2.500. Verdict: pass. The de-1500s corpus could not be fetched from deutschestextarchiv.de in the sandbox, so the
model was built from 87 of its 145 DTA texts taken from the DTA CSV mirror in github.com/alexanderboxer/voynich-attack; a
run with the full corpus may give slightly different scores.

## Reading conventions

In reading_<page>.md and lines_<page>.md the words written in cipher are in ⟦ ⟧; the rest is clear text as written, copied as
far as the sentence around the cipher words goes (… marks clear text not copied, (?) a clear word not sure). [..] is an
unread word, [?x] a guess (also where the key gives the word whole but it is not understood: [?spissuni]), a letter in [ ] is
supplied. Spelling is the writer's; the cipher does not tell u from v or i from j; the ö of geschöpfet and höhe and the ü of
neüen are the two dots the writer put over the sign. A word that runs on into the next line is read whole on the line where
it begins.

## Count

Counted over the words written in cipher (README Conventions, 16 Nov 2026); clear words are neither read nor unread. A hole is
an unread word, a guessed word or a word with a supplied letter. replay.counts() pairs each word of transcription.txt with the
word in the same place of lines_<page>.md and counts the holes; make_profile.py writes the figures into profile.json.

| page | cipher words | holes | read |
|---|---|---|---|
| f105r | 15 | 1 | 0.933 (short-text floor) |
| f114r | 10 | 0 | 1.000 |
| f114v | 29 | 0 | 1.000 |
| f115r | 64 | 3 | 0.953 |
| f115v | 33 | 1 | 0.970 |
| f191r | 8 | 0 | 1.000 |
| f117r | 23 | 2 | 0.913 (short-text floor) |
| f118r | 12 | 0 | 1.000 |
| all | 194 | 7 | 0.964 |

The holes: f. 105r ρʃ; f. 115r [?dem], [?spissuni], schw[e]ben; f. 115v mona[t]; f. 117r ɋ: and ⟜ɔ♀ɔ7. The struck word
schben (f. 114v) is counted, read as written.

## Transcription doubts

- ρθ9θ♀ (f. 115v line 6, last sign) - read: ♀, purum; checked: image at 7.3x, decode (purum ab impuro); only the crossbar's left arm and the stem show at
  the gutter, the circle is in the binding.
- the t of monat (f. 115v line 11) - read: not transcribed; checked: image at 6.25x, decode (mona, read mona[t]); a faint upright at the edge of the gutter.
- ink blot (f. 115v line 7, between ƨ♀ and ρθ9϶) - read: a cancelled sign, not transcribed; checked: image at 5x, decode (impuro); purum ab
  impuro needs no further letter.
- E: (f. 105r line 6) - read: k:; checked: image at 5.7x, decode (s: v: in dem k:, Kolben); middle bar and foot, no top bar (⊏ has both bars, as in spiritu two
  lines above).
- the u of auf (f. 117r line 2) - read: θ; checked: image at 8.4x, decode (auf); a heavy circle whose bar shows only as stubs.
- ⊙ after aufgang (f. 117r lines 2 and 6) - read: h, inside the word (aufgangh); checked: image, decode (aufgangh twice, the same on both lines); it follows the g at the
  normal spacing. It is also the shape of the sun sign ☉; the maintainers' review reads it as the h-sign.
- ⟜ɔ♀ɔ7 (f. 117r line 4a) - read: not read; checked: image at 4.6x, decode (demen or demet, no word); the last sign touches the stem of the sign above it, 7 or ⊏.
- ɋ: (f. 117r line 4) - read: l:, not resolved; checked: image at 2.6x, decode (l:, no abbreviation found).
- ⟜ written small above the line (f. 115r L9, findstu) - read: d, inserted by the writer; checked: image, decode (findstu).
- ⟜♀ (f. 115r L9) - read: d m, not understood ([?dem]); checked: image at 3.75x, decode (dm); the second sign has a clear crossbar.
- ρ (f. 115r L4, per) - read: p; checked: image, decode (per arrena); plain stem, no crossbar (the earlier copy had ♀, mer).
- ɥ (f. 115r L5, last sign of arrena) - read: a; checked: image, decode (arrena); the turned-h a-sign, not ♁.
- b (f. 118r, gebrauchen) - read: b; checked: image at 5.7x, decode (gebrauchen); a Latin-b shape where the cross † stands elsewhere.
- hooked e (f. 115v lines 9 and 10, resolviert, resolviers) - read: e; checked: image at 4.4x, decode (resolviert, resolviers); the same shape as the second sign
  of each word.
- θ in corpus (f. 115v line 12) - read: u; checked: image at 5.8x, decode (corpus; ⟜ would give corpds); the bar runs through the circle and out on both sides.
- ɋ vs 9 (l vs r), all pages - read: by the crossing stroke; checked: image, decode.
- ƨ written as 2, ff. 117r, 118r, 191r - read: i; checked: image, decode (leimen, wein, die, drei).
- two dots (f. 114v hohe, f. 117r geschöpfet, f. 118r tage and neüen) - read: diacritics, not signs; checked: image, decode (hohe, geschopfet, tage, neuen without them).

## The writer's slips

- schwben (f. 115r L10): e left out; the reading supplies it (schw[e]ben, a hole).
- schben (f. 114v line 19): struck through by the writer and followed by schweben; read as written.
- spissuni (f. 115r L9-L10): the key gives it whole; perhaps spissum (thick) with ni for m; marked [?spissuni], a hole.
- arrena (f. 115r L5): the writer's spelling of arena (sand), as in "per arena".
- aufgangh (f. 117r, twice): the writer's spelling of aufgang.
- stram (f. 117r line 3): the writer's spelling of Strom; not changed.
- diegeriren, diegerirt (ff. 114v, 115r, 115v): the writer's spelling of digerieren, in clear as well as in cipher.
- coagulirs and coagulir, resolviert and resolviers (f. 115v): both spellings stand, a few lines apart.
- gebrandten and gebranden (f. 191r): both spellings, two lines apart.
- reverberire (f. 115v line 7): written so at the line end.

## Remaining gaps

- f. 105r line 1 ρʃ - blocker: too-short; two signs after "Laß ein", beside the marginal "putre:" (putrefy); perhaps an
  abbreviation, p... f...; not resolved.
- f. 115r L9 ⟜♀ - blocker: too-short; the key gives dm; read as a guess, [?dem], with the e left out as in schwben.
- f. 115r L9-L10 spissuni - blocker: too-short; the key gives the word whole; it is not a German or Latin word as written.
- f. 117r line 4 ɋ: and line 4a ⟜ɔ♀ɔ7 - blocker: too-short; a one-sign abbreviation after "Der leimen", and the end of the
  writer's correction above line 5 (key: demen or demet).
- f. 115v line 11 mona[t] - blocker: illegible; the last sign is in the gutter.
- f. 117r, three stretches cancelled by the writer (blotted, or overwritten with loops) - blocker: illegible; not transcribed and
  not counted. The words written above them replace them and are read.

## Escalation

- [x] siblings: the catalogue's other Kassel entries (11858, 11860-11864) use other sign sets; f. 212r of the first volume, named in the catalogue note, has two rows of a different alphabet with no letter values (not this cipher, not used).
- [x] clear-pages: the clear German around each cipher word was used to check the reading, and is copied with whole sentences.
- [x] known-keys: none published for this manuscript (catalogue vetting, 21 Dec 2026).
- [x] print: Broszinski 2011 marks the leaves as Geheimschrift with no reading.
- [x] key-rebuild: every sign has a value; the open words are holes in the reading, not in the key.
- [x] retry: the open words were tried against the sentence around them and the parallel recipes of ff. 114v-115v; they stay open.

## Images

ORKA, the digital collections of the Universitätsbibliothek Kassel (viewer links in profile.json). Both volumes, 60[8,1
(record 1549361605629, "Chemische Rezepte. Alchemische Traktate und Lehrgedichte") and 60[8,2 (record 1548932034848,
"Chemische Kurztraktate und Rezepte. Lehrgedichte"), show the licence of use "Public Domain Mark 1.0" in the viewer (checked
23 Dec 2026). Read from the viewer's IIIF crops; no image is committed.

## Checks

- `python3 targets/bulbeck1600/decode.py` (writes decryption.txt from transcription.txt and key.tsv)
- `python3 docs/_replay.py bulbeck1600 --check` (194 words: 188 exact, 3 marked, 3 unread; every difference marked)
- `python3 targets/bulbeck1600/make_validation.py` then `python3 docs/_validate.py bulbeck1600` (pass)
- `python3 targets/bulbeck1600/make_profile.py` (counts and profile.json; keeps the validation block)
- `solve/`: see solve/README.md for the solve and the shuffle control.

## Who

twocool (GitHub: two-cool) asked for the work and for its publication under that handle. Anthropic Claude Opus 5.5, as an
agent, transcribed the signs from the scans, ran the solve and the control, read the pages and wrote this folder. No second
reader has checked the transcription.
