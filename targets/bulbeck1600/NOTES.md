# bulbeck1600: Alexander Bülbeck's recipes partly in cipher, Kassel (catalogue 11859)

Status: read in part: the eleven running texts are read, the list of single words (31 of 35, 88.6%) is under the bar (24 Dec 2026). 251 cipher words in eleven running texts, 7 holes (0.972). The first eight pages have 194 words and 7 holes (0.964,
measured from the transcription of the scans); the pages added from issue #3527 have 57 words and no hole. 35 single words in other
recipes are counted apart, 4 of them not sure. Every running text is read, ff. 105r, 114r and 117r by the short-text floor (15 words with 1 hole, 10 with 1, 23 with 1). An independent solution: a key
and a partial reading of the same folios were published before (Matthew Kennedy, Zenodo, 26 Nov 2026), not known here and not used
(see "Earlier work").

## Earlier work

Matthew Kennedy, "Paleographic Cryptanalysis, Diplomatic Edition, and Cross-Codex Key Analysis of Early Modern Hessen-Kassel
Alchemical Ciphers (UB Kassel 4° Ms. chem. 60[8,1, 60[8,2, and 4° Ms. chem. 28)", preprint, Zenodo, 26 Nov 2026,
https://doi.org/10.5281/zenodo.24574566 (CC BY 4.0; files kassel_alchemical_ciphers_2026.pdf and buelbeck_8folio_edition.json).
It reads the same eight folios with a key found from the signs. We did not know it when this folder was made: the catalogue
vetting (21 Dec 2026) found no reading, and the maintainers named it in their second review of PR #3317 (23 Dec 2026). It was
not used for the key, the transcription or the reading; the key came from the solver run in solve/ (logs there). The comparison
below was made afterwards, from the edition file of the preprint, on 24 Dec 2026.

- **Key.** The preprint has 17 sign classes, with the values e n s i r a d o u m t h l c g b f. These are all values of key.tsv,
  and wherever both read the same word the two keys give it the same letters; the classes were not matched to our shapes one by
  one. Its classes merge shapes that key.tsv keeps apart: its m class (S09) takes in the p-sign
  ρ as well as ♀ (its paleographic note calls this the ρ-loop collision and reads MELLICAN, LIMUOR, SIMILLO), and its 17 letters
  have no k, p, w or z, which key.tsv has (E k, ρ p, ꝏ w, € z).
- **Reading.** The preprint's decoded runs read much of ff. 114r, 114v, 115r and 115v as words (for f. 115r: "erotos ... mit
  simillo hermetis ... gdiemariren ... das ran uomunreinen ... angder sonnen stehen ein mongd"), and leave ff. 105r, 117r, 118r
  and 191r mostly unread ("eimflufuaadss ahffananf ..." on f. 117r). It counts 169 cipher words (115r 57, 105r 11, 114r 11,
  114v 31, 115v 34, 191r 6, 117r 11, 118r 8); this folder counts 194, with 187 read.
- **Where they meet.** Both read f. 114r's ingredients and vessel (mirre, croci, cinamomi, mellican, arena) and the Paracelsian
  procedures of ff. 114v-115v. The preprint reads mellican on both pages because its m class takes in ρ; on f. 114r the writer did
  write the m-sign (see "The writer's slips"), on f. 115v the p-sign.

## More pages in the same alphabet (issue #3527, 24 Dec 2026)

Tarruck Wheeler, with Claude Opus 5.6, found the alphabet on more pages and read them with the key as it stands, no value changed.
The issue says that the key was found first by Matthew Kennedy and twocool. Text under CC BY 4.0
(https://creativecommons.org/licenses/by/4.0/). The maintainers wrote the signs in the notation of key.tsv and ran the key; they
did not compare them with the scan (the library's site shows a bot check).

- c8f370v: 4° Ms. chem. 8, ff. 370v to 371v (ORKA 1463471191467, images 742 to 744). Secret urine tests for five diseases, "to be hidden
  from all doctors". 27 words, all read. Sudhoff (1899) printed the opening line and noted the cipher, without a reading (as reported). In one line two words
  are written backwards in ordinary letters: gesodene milch.
- c8f360v: the same volume, f. 360v (image 722). An oil against contracture. 12 words, all read.
- v2f129r: 60[8,2, ff. 129r, 129v and 131r (images 257, 258, 261). Four notes on spirits and vitriol. 18 words, all read.
- words: single words in recipes on eleven pages of 4° Ms. chem. 8, ff. 174v to 207r, and one on f. 32v of 60[8,1. 35 words, 4 not sure. They
  are no running text and are left out of the share.

The library gives ff. 174r to 217r of chem. 8 to Bülbeck and names no writer for ff. 360v and 370v to 371v. The other cipher of the
issue, turned capitals on ff. 56r to 58r of chem. 8, is another system and has its own folder, `targets/kassel1606`.

## The source of ff. 114r to 115v: Paracelsus (24 Dec 2026)

Found by Tarruck Wheeler with Claude (comment on pull request #3317, 24 December 2026; text under CC BY 4.0). The maintainers did not
open the printed texts. No count changes: the places below stay holes until the prints are compared with the scan.

- f. 114r: Archidoxa, book 8, the sixth elixir ("Elixir of Propriety"); Bülbeck adds cinnamon. f. 114v: De renovatione et restauratione,
  "Primum ens von Mineralibus" and "Primum ens von Gemmis". f. 115r: the same book, "Primum ens von Herbis". f. 115v: Archidoxa, book 5,
  the arcanum of the first matter and the arcanum of the philosophers' stone.
- Compared by the finder with the German print (Archidoxa, Strasbourg, Theodosius Rihel; Referenzkorpus Frühneuhochdeutsch F084, f. 37r)
  for ff. 114v and 115r, and only with the English translation of 1660 for ff. 114r and 115v. The wording is not the same everywhere
  (sigillo hermetis against luto hermetis), so Bülbeck may have used another edition or a copy.
- f. 115r lines 9-10, [?dem] [?spissuni]: the print has "liquorem spissum", a thick liquid. The signs give l i q u o r d m, s p i s s u n i:
  d for e, and ni for m.
- f. 105r line 1, ρʃ: proposed as the sign for a day and a night, not cipher ("Laß ein [day and night] auf linder werm stehen"). The same pair
  stands in clear text on f. 118v of 60[8,2.
- Less sure: f. 115v line 1 flasco; f. 117r line 4, the sign after leimen as the sign for sulphur.

## What changed after the second review (24 Dec 2026)

The maintainers' second review named the earlier work, three cipher places and clear text on seven pages. Each was checked at the
scans (IIIF crops, 2-7x):

- f. 114r line 5: the first sign of pellican is ♀ with its crossbar, the same sign as in mirre. The transcription now has it as it
  stands; the key gives mellican, a slip of the writer, read [p]ellican (a hole).
- f. 117r, above line 5: the second word has four signs, d e m e (the first copy took the tail of the last e for a fifth sign).
  "ihn deme zunemenden mon" closes a hole.
- f. 117r line 4: the sign after leimen has the open 4-head of l with a second bar below it, the crossbar of the m-sign; its head
  is not the round head of ♀ in leimen just before it. It stays a hole (l or m).
- Clear text, as the reviewer read it: f. 118r, the first note is one sentence, "Der Kranke soll diß ⟦drei tage nach dem vollen mon
  gebrauchen⟧", and the line beside it is main text ("So wol auch der Zorn. Unkeüscheit. Übriges trinkhen. Oder Sauffen"); f. 117r
  "geschöpfet worden, Vndersich, Das ist nicht gegen dem stram"; f. 191r "bis er bedeckt würdt", "Demnach zeuch" and "Durch MB:"
  (probably balneum Mariae); f. 105r "Seitlein" twice, "geüß den allersterkhten" and "Und Laß In der Vesica herüber gehen";
  f. 114r "auß was Kraft nun ein solches Kompt, setzen wir De eorum generatione, Und Signieren hie an Den Process"; f. 114v
  "dasselbig Separir", "Dan nim dz purum", "alle Zeichen gesehen", "in der höhe"; f. 115v "distilir eß per Vass herüber",
  "Demselbigen nach las", "Demnach setz". One place differs from the review: on f. 117r line 4 the scan has "Wasser, unnd" (a u-bow
  over minims and a looped d), not "muß"; kept as unnd.
- The English of ff. 105r, 114r, 114v, 115v, 117r, 118r and 191r was changed to match, and the count, replay, validation and
  profile rerun. The key is unchanged.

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

Validation (docs/_validate.py, model de-1500s, validation.tsv: 1,558 read signs of all pages, written by make_validation.py from
transcription.txt): the key scores -2.445 against random keys -6.955 (sd 0.617, max -5.162, z 7.3) and a key refitted to shuffled
text -4.234 (max -4.175, z 53.5); the annealer started from random keys on the real text reaches the same -2.445. Verdict: pass. Run
by the maintainers on 24 Dec 2026 with the full de-1500s model, after the pages of issue #3527 were added. On the first eight pages
alone twocool had -2.511, with a model from 87 of its 145 texts.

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
| f114r | 10 | 1 | 0.900 (short-text floor) |
| f114v | 29 | 0 | 1.000 |
| f115r | 64 | 3 | 0.953 |
| f115v | 33 | 1 | 0.970 |
| f191r | 8 | 0 | 1.000 |
| f117r | 23 | 1 | 0.957 (short-text floor) |
| f118r | 12 | 0 | 1.000 |
| c8f370v | 27 | 0 | 1.000 |
| c8f360v | 12 | 0 | 1.000 |
| v2f129r | 18 | 0 | 1.000 |
| all running texts | 251 | 7 | 0.972 |
| words (single words, apart) | 35 | 4 | 0.886 |

The holes: f. 105r ρʃ; f. 114r [p]ellican; f. 115r [?dem], [?spissuni], schw[e]ben; f. 115v mona[t]; f. 117r ɋ:. The struck word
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
- ⟜ɔ♀ɔ (f. 117r line 4a) - read: deme; checked: image at 7x, decode (ihn deme zunemenden mon); four signs, as the second review saw; the first copy took the
  tail of the last e for a fifth sign.
- ɋ: (f. 117r line 4) - read: l:, not resolved; checked: image at 6x, decode (l: or m:, no abbreviation found); the open 4-head of l with a second bar below it
  (the crossbar of ♀); l or m.
- ♀ at the head of pellican (f. 114r line 5) - read: m, written for p; checked: image at 4x, decode (mellican, read [p]ellican); the same crossed sign as in mirre.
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

- Ↄ in ⊏⊙Ↄ7 (chem. 8, f. 191r) - read: nothing, [?thon]; checked: image, decode (contributor); neither the tail of e nor the dot of o.
- S at the end of bolus and armenus (chem. 8, f. 191r) - read: nothing, s supplied; checked: image, decode (contributor); like a plain S or the f-sign.
- fourth sign of geples (60[8,1, f. 32v) - read: l, supplied from the sense; checked: image, decode (contributor); small.
- last b-sign of schwebel (chem. 8, f. 370v line 21) - read: b; checked: image, decode (contributor); it could be f, schwefel; the sense is the same.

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
- mellican (f. 114r line 5): the m-sign written for the p-sign; read [p]ellican, a hole. The same word is written with ρ on f. 115v.

## Remaining gaps

- f. 105r line 1 ρʃ - blocker: too-short; two signs after "Laß ein", beside the marginal "putre:" (putrefy); perhaps an
  abbreviation, p... f...; not resolved.
- f. 115r L9 ⟜♀ - blocker: too-short; the key gives dm; read as a guess, [?dem], with the e left out as in schwben.
- f. 115r L9-L10 spissuni - blocker: too-short; the key gives the word whole; it is not a German or Latin word as written.
- f. 117r line 4 ɋ: - blocker: too-short; a one-sign abbreviation after "Der leimen" (l or m), not resolved.
- f. 114r line 5 [p]ellican - blocker: too-short; the writer's m-sign for p; the word is clear from the sense and from f. 115v.
- f. 115v line 11 mona[t] - blocker: illegible; the last sign is in the gutter.
- f. 117r, three stretches cancelled by the writer (blotted, or overwritten with loops) - blocker: illegible; not transcribed and
  not counted. The words written above them replace them and are read.

- chem. 8, f. 191r (thon, bolus, armenus) and 60[8,1, f. 32v (geples) - blocker: illegible; one sign each.
- chem. 8, f. 179r, right edge - blocker: illegible; about five signs, half covered by the next leaf.

## Escalation

- [x] siblings: the catalogue's other Kassel entries (11858, 11860-11864) use other sign sets; f. 212r of the first volume, named in the catalogue note, has two rows of a different alphabet with no letter values (not this cipher, not used).
- [x] clear-pages: the clear German around each cipher word was used to check the reading, and is copied with whole sentences.
- [x] known-keys: the catalogue vetting (21 Dec 2026) found none; a key and partial reading were published before by Matthew Kennedy (Zenodo, 26 Nov 2026), found after this reading and compared under "Earlier work"; not used.
- [x] print: Broszinski 2011 marks the leaves as Geheimschrift with no reading.
- [x] key-rebuild: every sign has a value; the open words are holes in the reading, not in the key.
- [x] retry: the open words were tried against the sentence around them and the parallel recipes of ff. 114v-115v; they stay open.

## Images

The record of 4° Ms. chem. 8 (1463471191467) also has the Public Domain Mark 1.0, as the contributor of issue #3527 reports.

ORKA, the digital collections of the Universitätsbibliothek Kassel (viewer links in profile.json). Both volumes, 60[8,1
(record 1549361605629, "Chemische Rezepte. Alchemische Traktate und Lehrgedichte") and 60[8,2 (record 1548932034848,
"Chemische Kurztraktate und Rezepte. Lehrgedichte"), show the licence of use "Public Domain Mark 1.0" in the viewer (checked
23 Dec 2026). Read from the viewer's IIIF crops; no image is committed.

## Checks

- `python3 targets/bulbeck1600/decode.py` (writes decryption.txt from transcription.txt and key.tsv)
- `python3 docs/_replay.py bulbeck1600 --check` (286 words: 277 exact, 7 marked, 2 unread; every difference marked)
- `python3 targets/bulbeck1600/make_validation.py` then `python3 docs/_validate.py bulbeck1600` (pass)
- `python3 targets/bulbeck1600/make_profile.py` (counts and profile.json; keeps the validation block)
- `solve/`: see solve/README.md for the solve and the shuffle control.

## Who

twocool (GitHub: two-cool) asked for the work and for its publication under that handle. Anthropic Claude Opus 5.5, as an
agent, transcribed the signs from the scans, ran the solve and the control, read the pages and wrote this folder. No second
reader has checked the transcription.
