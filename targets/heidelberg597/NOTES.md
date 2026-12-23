# Heidelberg, Cod. Pal. germ. 597 — "Alchymey teuczsch" (East Bavaria, 1426)

Status: read. First written up 18 Sept 2026, extended 22 Dec 2026: https://cyphersolver.com/heidelberg597.html

## Outcome
Wilhelm Wattenbach broke the ciphers of this book in 1869 and printed samples. On 22 Dec 2026 the rest was
transcribed sign by sign from the Heidelberg images and read with the same alphabets: all connected passages, and
every enciphered word of the recipe leaves ff. 7r-22r and 46r-61r. **The system is not new and this is not a first
break.** For most of these passages no printed reading was found, but Horchler 2005, pp. 146-150, which discusses
this book, could not be seen, so they are called "apparently unpublished", never "first read".

Result: 1,013 enciphered words counted (`texts/cpg597_decryption.md`, `texts/cpg597_recipe_cipher.md`), 2 of them open.
Eight more have one letter supplied or doubtful, marked [ ] in the text: *nen[n]* (f. 2r), *bed[ü]rf* (f. 5v), *salcst[a]in* (f. 5v),
*[p]is* (f. 7r), *hör[?]st* (ff. 9r and 44v), *se[ch]zehenn* (f. 57v) and *ort[p]ant* (f. 79ar). Counted strictly these are holes
too: 10 holes, 1,003 of 1,013 words sure (99.0%). Struck-out words are not counted.

Two independent readers transcribed the recipe leaves (`recipe_signs.txt`, `recipe_signs_reader2.txt`): 3,525 of 3,573
signs agree, 98.7% (`compare_readers.py`). Limits: both readers are models of the same family; both knew the sign
values, so neither reading is blind; the first reader froze the codes before opening the second reader's file. The
connected passages of ff. 5v-10r, 44v and 79ar were transcribed and read by two other readers on 22 Dec 2026, who
differ in a few words (list under Transcription doubts). No person has checked a passage against the images.
`python docs/_replay.py heidelberg597` applies the key to the connected text of ff. 46v-58r: 753 of 753 signs, 157 of
158 words exact, one emendation marked.

## Who printed what
Seen here:
- **Wattenbach 1869** (*Anzeiger für Kunde der deutschen Vorzeit* NF 16, cols. 264-268): f. 1r; the first nine cover
  names of f. 5v, from aqua fortis to spangrün, then "u. s. w."; f. 6v; the date note of f. 9r; the note of f. 94r; the
  charter. He noted several systems, mixed, "wie alle einfache Chiffren, leicht zu enträthseln".
- **Eis 1957/1982**, pp. 307-315 (pp. 309-312 and 314 as page images, the others in snippets, Google Books id
  6_JS90_nWD0C, 22 Dec 2026): f. 1r (pp. 310-311), Wattenbach's cover names in modern German as far as Kupfergrün
  (p. 311), the invocation and the clear opening of the f. 46v note, up to "das er es al sein tag usw.", stopping where
  the cipher begins (p. 308). The texts he edits (pp. 312-315) are remedies, the day list, the fever charm and the
  "Visio generalis", none marked as deciphered. On the chemical recipes he says their value cannot be judged "weil die
  Texte noch nicht bearbeitet sind" (p. 311; written in 1957). His 1965 *Vor und nach Paracelsus*, pp. 56-57, repeats
  some of Wattenbach's cover names.
- **Heidelberg catalogue 2014** (Kalning, Miller, Zimmermann), pp. 257-259: the struck line of f. 2r, the preface of
  f. 5v, the opening of f. 93r; f. 79ar noted only as a table. It refers to Eis, p. 312, for part of ff. 5v-47r; that page holds the remedies, not cipher.
- **Bülters**, blog, 23 Oct 2016: the preface, the f. 1r note, three cover names.
- **Bischoff 1954**, p. 13, nos. 70-71 (the Handschriftencensus says p. 12): describes the alphabets, no passage.
- Also seen, with no recipe plaintext: Wilken 1817, Bartsch 1887 (start of the entry), Handschriftencensus ("Ausgabe:
  Fehlt"), Rec 2014, Lang 2024, Schmeh's list of encrypted books (no. 44, "broken").

Keys posted online before this project, both partial in what they read:
- **Tony Gaffney**, 16-17 May 2009, comments on Nick Pelling's post (ciphermysteries.com/2009/05/15/cod-pal-germ-597s-cipher):
  letter values for three rows of signs, and the words kupfer, merkuri and silber.
- **"Davidsch"**, June 2018 (voynich.webpoint.nl/?page_id=5458, read in the Internet Archive copy of 29 Dec 2019): a
  hand-drawn table a to z with ch and sch, several signs to a letter, and an attempt at f. 93r. It covers signs of both
  set C and set A/D, and agrees with the tables here on a, b, c, d, e, i, l, m, n, o, among others. No recipe text.
  Neither was known here until 22 Dec 2026, and neither was used. So the full key is not claimed as a first recovery.

**Not seen: Michael Horchler, *Die Alchemie in der deutschen Literatur des Mittelalters* (2005), pp. 146-150**, the
likeliest place for further quotations (no open copy found); the 1957 original of Eis; Eis, DVjs 25 (1951), 415 ff.;
Telle, Rampling, Mentgen 2009. Google Books snippet searches miss text that is on the page, so they prove little.

| Passage | Content | Printed before, in sources seen |
|---|---|---|
| f. 1r | the compiler's alphabet | Wattenbach |
| f. 2r (struck) | first draft of the preface | catalogue 2014 |
| f. 5v preface | cover names given so as not to write in cipher | catalogue 2014; Bülters |
| f. 5v, cover names 1-9 | aqua fortis to spangrün | Wattenbach |
| ff. 5v-6r, the later cover names | tartar to red sulphur | none found |
| f. 6r | words for the operations; *wildhart* | none found |
| f. 6v | invocation | Wattenbach; Eis |
| f. 7r box and heading | thanks for the findings; memorial of Niklas Gankwicz's work | none found |
| f. 9r ll. 6-12, ff. 9v-10r | mercury with alum and vitriol; calx in aqua fortis | none found |
| ff. 7r-22r | enciphered words of the recipes | none found |
| f. 44v | two notes after the stag | none found |
| ff. 46v-47r | the enciphered part of the Niklas note | none found (Eis stops before it) |
| ff. 54r-61r | enciphered words of the recipes; ff. 57r-58r elixir and transmutation | none found |
| f. 79ar | table of the signs with their names | none found (catalogue: a table) |
| f. 93r | tried in the sign of the Virgin | catalogue 2014 |
| f. 93r, end | *gut* zu taidingen ist (good to negotiate) | here, set C key, 23 Dec 2026 |

In the sources seen, about 900 of the 1,013 words have no printed reading.

## What the new passages say
- **ff. 57r-58r**: three receiving flasks for three waters, white, yellow and red-brown, called water, air and fire,
  with the elixir at the bottom as earth, "die ellement all fier"; the elixir is weighed; one part tinges sixteen parts
  of raw quicksilver to silver; the washing water should be only as warm as a healthy body, "das lert der maister gar
  nammlich".
- **ff. 46v-47r**: "der selb Niklas" assured them that he had never before given or taught this to anyone; take good
  *venerem* (copper).
- **f. 79ar** is a table of the signs: each word names the shape drawn below it (arbais, pea, over a ring and a disc;
  zwai over pairs; gabel over a fork). It confirms the sign values from inside the book.
- **f. 6r**: *wildhart* is hard, sublimed mercury: a substance, not a person.
- **f. 20r**: the red wine grows in *Ungern* (Hungary), the only place name in cipher. The only person named in cipher
  is Niklas Gankwicz (ff. 7r, 10v, 11r). The sign left open in September is **w**.

## Corrections made on 22 Dec 2026
- The September notes said that the f. 6r glossary, f. 9r ll. 7-12 and f. 44v had never been read or printed, and gave
  Wattenbach only ff. 1r, 5v, 6v in general terms. The table above replaces that.
- F. 44v is in the stroke-and-figure alphabet (set D), not in set C.
- The m-ch part of the September table for f. 1r was read from shapes under the strike. The values now come from
  running text (`texts/key.md`); r, s, t, u, w, sch and ch had been given wrong or doubtful shapes.
- Gold is "die **gelb** erd", as Wattenbach printed.
- "ff. 70-71" in the candidate list are Bischoff's item numbers, not folios (September).
- DECODE R2876, "Non-decrypted", is out of date.

The outcome is given per sign alphabet in `outcome.parts` (one-key review, 14 Oct 2026). Not a candidate for the
oldest-unread-solve record (`research/oldest/CANDIDATES.md` A4).

## The book
Free images: https://digi.ub.uni-heidelberg.de/diglit/cpg597 (Public Domain Mark). Only the 85
written leaves are imaged. The IIIF manifest `/diglit/iiif/cpg597/manifest.json` fetches with a
browser User-Agent; `/diglit/cpg597/...` pages are behind the Anubis bot wall. Local copies
(git-ignored): `img/`, catalogue pp. 256–261 `cat_*.jpg`, Bischoff 1954 `bischoff1954.pdf`,
Wattenbach's pages `watt_015*.jpg`, OCR `wattenbach_ocr.txt`.

Contents (catalogue): cisioianus 2r–v; alchemical and medical recipes 5v–47r, 54r–58v, most headed
Niklas Jankowitz; unlucky days (Michael von Pirpach) 47v–48r; charms (Michel Wulfing) 48r–49v;
astrological text 83r–84v (struck); calendar 86r–v; address to Bishop Leonhard of Passau 91r;
notes 93r–94v, among them the gold-multiplication weighing of Easter week [14]23. Wrapper: an
unexecuted 1413 Leuchtenberg charter for the Jew Salman Teublin. Dated 1426 on f. 9r:
*Das puch ist angehaben ym [tauro] xiiii und xxvj*.

## Where the cipher is (survey of all 85 leaves, three agents, 18 Sept 2026)
- f. 1r: four struck lines, the first sign alphabet (key A).
- ff. 5v–6r: preface and glossary of cover-names, in a third set (set C) mixed with key A.
- f. 6v: three lines, the invocation, in key B.
- f. 7r: ruled box of four sign lines (key B); ff. 7r–22r, 46r–v, 54r–61r: substance names and quantities
  inline in the German recipes (key A with admixtures). Densest on 20v–22r and 57r–58r.
- f. 9r: after the invocation in clear, lines 7–12 largely in cipher (*Nu nym des …*).
- f. 44v: two notes almost wholly in cipher (set D). f. 93r: two lines, set C.
- f. 79ar: ruled table, not struck; sign names over the signs. f. 91v: struck line, key B in abc order.
Per-line boxes and glyph counts are in the session log; enlarged strips in `crops/` (git-ignored).

No cipher on ff. 8r, 8v, 14r, 19v, 22v, 44r, 45r, 45v, 58v, 60r (checked by both readers, 22 Dec 2026).

## The alphabets
Full tables: `texts/key.md`.
- **Set A/D**: the "new abc" of f. 1r and its use in the text (ff. 7r-22r, 44v, 46r-61r, 79ar). One sign for a letter, a
  sign each for ch and sch, two for s (inside, end). In the text e is a filled head on a stem; f. 1r has the dotted box.
  The d is three dots or a tailed 3; f. 60v uses a second p, a box on a stem.
- **Set C**: ff. 1r ll. 1-2, 5v-6r, 93r. F. 2r mixes A and C.
- **Key B**: ff. 6v, 91v and the box on f. 7r.

## Key B — f. 6v and f. 91v (stroke and figure signs)
Aligned glyph by glyph (`seg.py`, `crops/6v_*`) against Wattenbach's plaintext of f. 6v:
*In dem namen des faters vnd des suns vnd des heiligen geistes so fach ich schuldiger man dises buch an.*

| sign | letter | sign | letter |
|---|---|---|---|
| : | i | ⊙ ring with dot | h |
| Y hooked top | n | T | l |
| 3 | d | ꝑ-like with dot | g |
| trefoil on stem | e | two loops on stem | t |
| Ω with inner triangle | m | ring with 3-tail | sch |
| ● blob, no stem | s (final) | 8 with inner loop | b |
| tall stroke | s (medial) | c with 2 | ch |
| short stroke | a | 9 | o |
| ring with tail | f | T with wavy top | r |
| cup + 3 | u (in *vnd*) | | |

f. 91v is the same set written in abc order and struck; its first signs agree with a, d, e, g, h, i, l.

The box on f. 7r adds k and confirms g, ch, b, o, u in this set (second reader's file, lines 7r.1-7r.4).

## Remaining gaps
- struck-out words (ff. 1r l. 2, 5v, 9r, 12v, 13v, 20v, 21v, 22r, 60v) - blocker: illegible; cancelled by the scribe under heavy ink
- f. 60v l. 4 *akwa*, third sign - blocker: too-short; a sign met nowhere else, w from the sense only
- f. 14v l. 6 *nohen* - blocker: too-short; letters retouched, "tut als nohen" gives doubtful sense
- f. 79ar *elchs*, *narb*, *ortpant*: letters read, meaning open - blocker: too-short; single words without context

## Escalation
- [x] siblings: no other manuscript with these alphabets found; all 85 leaves surveyed
- [x] clear-pages: the clear German of the recipes used as context for every word
- [x] known-keys: f. 1r, f. 6v and f. 91v alphabets of the book itself, Wattenbach's plaintexts
- [x] print: Wattenbach, Bischoff, catalogue 2014, Eis 1982, Bülters, two online keys; Horchler 2005 pp. 146-150 not reachable
- [x] key-rebuild: all letters of set D and set C met in running text except q and k in single words
- [x] retry: second reader, then targeted zooms on every difference

## Transcription doubts
Image size is about 583 x 845 pixels a page; every sign below was looked at again at 3 to 9 times enlargement.
"transcription" = the other reader's independent sign list.
- f. 46v, l. 2 of the cipher: the second e is inserted above with a caret; read: *fenerem*; checked: image, decode, transcription
- f. 46v, same line: the sch sign is smudged; the same sign is clear in geschiden, wusch, schreiben; read: *menschen*; checked: image, decode, transcription
- f. 5v l. 4, oil of sal ar...: as Wattenbach printed; read: *salar haisse*; checked: image, decode, transcription
- f. 5v ll. 6-7, common salt: clear *aller* is inserted above, Wattenbach "sal aller"; the struck word before it is unread; read: *sal*; checked: image, decode, transcription
- f. 2r l. 1: the last sign is filled in by the strike; from the sense; read: *nen[n]*; checked: image, decode, transcription
- f. 79ar cell 7: the third sign is the ch of *morch* beside it; meaning open; read: *elchs*; checked: image, decode, transcription
- f. 79ar cell 10: the fourth sign has loops above and below, p or w; read: *ort[p]ant*; checked: image, decode, transcription
- f. 79ar cell 12: one reader had h for the last sign; read: *ein, and a q beside it*; checked: image, decode, transcription
- f. 7r box: first sign unclear; from the sense; read: *[p]is*; checked: image, decode, transcription
- ff. 9r, 44v: 44v has one r-like sign too many; read: *hör[?]st*; checked: image, decode, transcription
- f. 5v, preface: signs crowded; read: *bed[ü]rf*; checked: image, decode, transcription
- f. 21v l. 3: clear *vol-* before it: vollkommene Dauung (complete digestion), a proposal for the sense; read: *kumner deung*; checked: image, decode, transcription
- f. 21r l. 13: still-head; first reader s, second h; h fits the shape and the sense; read: *hut*; checked: image, decode, transcription
- f. 54r l. b12: of vinegar; first reader l, second s; s on the zoom; read: *sauer*; checked: image, decode, transcription
- f. 57v l. b6: one sign short, written in full three lines below; read: *se[ch]zehenn*; checked: image, decode, transcription
- f. 60v l. b4: one r too many, l inserted above; read: *salrarmoniak*; checked: image, decode, transcription
- f. 20v l. 17: second sign blotted; read: *ersten*; checked: image, decode, transcription
- f. 12v l. 13: a blot-like filled head and a disc at the start of the line; the first reader had taken them as clear, the second as cipher; cipher on the zoom; read: *es*; checked: image, decode, transcription
- f. 21r l. b9: an r stands above the line; missed by the first reader, seen by the second; read: *distoliern*; checked: image, decode, transcription
- f. 61r ll. 2, b5: the last sign is i or an abbreviation hook; read: *tartari*; checked: image, decode, transcription

## Tools
`mk_texts.py`: writes `texts/cpg597_recipe_cipher.md` and `texts/cpg597_transcription.md` from the sign files.
`compare_readers.py`: agreement of the two readers. `replay.py`: adapter for `docs/_replay.py`.
`halves.py`, `zoom.py`: enlarged crops. `lines.py`, `seg.py`, `seg2.py`: line detection and glyph boxes (September).
`passage_signs.txt`: codes of the connected passages, by a sibling session of 22 Dec 2026.
