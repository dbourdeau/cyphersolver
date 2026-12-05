Status: in progress (alphabet recovered from the headwords; leaf 4 read in part, leaves 5–6 transcribed sign by sign, leaves 7–36 not read; stopped 5 Dec 2026 at the user's request, no outside blocker for leaves 11–36)

# NLI Ms. Heb. 8° 2550=28: a Hebrew–English Bible lexicon in a private alphabet (Ribeauvillé, 19th century)

National Library of Israel, Jerusalem, Ms. Heb. 8° 2550=28 (system number 002580535). Catalogued as "כתב סתרים למלים
עבריות" ("secret writing for Hebrew words"), 19th century, Ribeauvillé (Rappoltsweiler, Alsace); author Yosef ben
Yehuda Lehmann; 37 leaves, 41 images. Found on 4 Dec 2026 as the top hit of the term כתב סתרים in a search of the
NLI Ktiv catalogue. That search was run in the session that produced this folder and is not yet in `research/`; the
manuscript is not in `research/leads.json` or `catalogue.json`.

## What it is

- **Leaves 4–37** are an alphabetical lexicon of biblical Hebrew with **English** glosses in the wording of the King
  James Bible. The glosses are written left to right in a private alphabet of simple strokes, one sign per English
  letter, with a few joined forms (`key.md`). A large square letter with a small second letter opens each section
  (א with ב for words in אב-); a column in the right margin gives the remaining letters of each headword, one per
  ruled line; the gloss stands on the same line; dots separate senses.
- **Leaf 37** is an addenda page with a few extra headwords under each letter, several of them rare (גבעל, זלזל, חרול,
  הבהב, יאת, כתת, גלם, אלמגים).
- **Leaves 1–3** are not enciphered. They are the list of headwords in compressed form (`index_leaves1-3.md`).

So the catalogue's "secret writing" is a private alphabet for English, used to gloss a Hebrew word list. Nothing in
the volume is a message. Who used English in Ribeauvillé, and why the glosses were hidden, is not known from the
manuscript pages seen.

## Prior work (contamination question)

- The NLI record cites one publication, the library's 1960 acquisitions list (p. 25, no. 129). It was not opened.
- `python research/archive_sweep_2026-10/known.py "Heb. 8° 2550" "Lehmann" "Ribeauvill"` (4 Dec 2026): no hit for the
  manuscript in the catalogue, the leads or the targets (the Lehmann hits are Heidelberg charters).
- `unsolved.htm` (the snapshot of Tomokiyo's list) has no Lehmann or Ribeauvillé entry.
- DECODE (`research/sweep_2026-11-11_german/decode_search.py`, 5 Dec 2026): "Ribeauvill", "Rappoltsweiler", "Hebrew
  English": 0 records; "Lehmann": 5 records, all postcards of a Fritz Lehmann in Silesia, unrelated. The keyword search
  is shallow, so this is weak evidence.
- **Not searched:** Cryptiana beyond the `unsolved.htm` snapshot, Lasry's papers, HistoCrypt, and the literature on
  Alsatian Jewish manuscripts. No reading of the script is known to us; that is a statement about what was searched, not a
  claim that none exists.

## Access

- NLI IIIF, no login: `https://iiif.nli.org.il/IIIFv21/<FL>/pct:x,y,w,h/800,/0/default.jpg`. The `pct` values must be
  integers (decimals return HTTP 500). The native width of an opening is 6464 px.
- Page ids: FL79716122 (page 1), FL79716123 (pages 2–3), FL79716124 (page 4), FL79716125 (leaf 4, where the lexicon
  starts), FL79716126–FL79716130 (leaves 5–9), FL79716160 (leaf 36), FL79716161 (leaf 37).
- All reading was done from crops shown in a browser. No image was downloaded and none is in this folder.
- The NLI search page shows a Cloudflare Turnstile check on some networks and rate-limits bursts with HTTP 429. The
  IIIF image server did neither.

## Method

1. The glossary was first taken for a shorthand, then for German or French in a secret alphabet. Both were wrong.
2. Leaf 37 gives rare headwords whose King James rendering is nearly unique: חרול "nettle", זלזל "sprig", יאת "to
   appertain", אלמגים "almug tree", הבהב "offering". Writing those English words under the signs gave consistent
   values, and the same values then read the first entries of leaf 4: אב "father", אבד "perished. destroyed", אבה
   "willing. desired", אבן "stone".
3. The remaining letters came from further entries of leaf 4 (bulrush, bason, tabernacle, bottle, firebrand, because
   for b; mourned, man for m; verily for v and y).
4. The index on leaves 1–3 was understood only after that: the letters after ב and ג in its first paragraph are the
   letters of the margin column of leaf 4, in the same order.

The key therefore comes from plaintext that stands beside the cipher in the same volume: the Hebrew headwords.

## Steps

1. 4 Dec 2026. NLI record read; page ids taken from the viewer's thumbnail list; pages 1–5, the leaf-14 opening and
   the last two openings viewed. Structure described: 22 square-letter paragraphs on leaves 1–3, a glossary in a
   looped cursive on leaves 4–37.
2. 4 Dec 2026. Leaves 1–3 transcribed in part (7 lines, 212 letters; then 22 lines, 670 symbols; then lines 1–10 of
   leaf 1, 313 letters). The transcriptions read ד as ר and ם as ס in many places.
3. 4 Dec 2026. Tests on the square-letter text, all failed or at control level: every affine shift with and without
   Atbash; Atbash, Albam, Atbah; Ayak Bakar; a progressive shift reset per word, line or paragraph; one-to-one
   substitution into Hebrew, German and French, forwards and reversed, by simulated annealing on four-letter
   statistics, each against a shuffled-ciphertext control. Index of coincidence 0.057, flat for periods 1–8.
   Conclusion at the time: a code or nomenclator. That conclusion was wrong (step 9).
4. 4 Dec 2026. Leaf 37 taken as a crib list: the cursive entry beside each square headword does not match it in
   length, so the cursive is not the headword letter for letter. Read as a shorthand; wrong (step 7).
5. 4 Dec 2026. Leaf 37 cursive transcribed into stroke codes (noisy: similar strokes merged). Annealing on it against
   German, French and Hebrew: nothing.
6. 4 Dec 2026. Proper-name cribs (Chemosh, Damascus, Belial beside כמש, דמשק, בליעל): no consistent values.
7. 4 Dec 2026. **The gloss language is English.** The rare headwords of leaf 37 with their King James words gave a
   consistent alphabet (Method, 2).
8. 4 Dec 2026. Leaf 4 read with it; headword order אב, אֵב, אביב, אבד, אבה … shows an ordinary alphabetical lexicon.
   An English four-letter model was built from the Sefaria English Bible text and the annealer was checked on
   synthetic English (recovered in full). An English one-to-one test on the old leaf 1 transcription stayed near
   control (−13.7 against −14.4 shuffled, English −9.7), as it must for a list.
9. 4 Dec 2026. **Leaves 1–3 are the index**, not a cipher (`index_leaves1-3.md`).
10. 4 Dec 2026. Final pass over the left page of leaf 4 at 12% × 8% crops: `reading_leaf4.md`, 35 lines. b confirmed
    in six words. a and i still not separated.

## The printed model: Samuel Pike, *A Compendious Hebrew Lexicon*

Found on 5 Dec 2026 by searching the Internet Archive for Hebrew–English lexicons of 1750–1860 and grepping their OCR
for the leaf 4 glosses (`fatted`, `storehouses`, `potter`, `stools`, `long winged`, `edge of a sword`).

- Samuel Pike, *A Compendious Hebrew Lexicon, Adapted to the English Language* (preface dated 1766; the copy used is
  the Cambridge, Mass., 1811 printing, archive.org `acompendiousheb00pikegoog`). It is arranged by root, and its alef
  section runs in the same order as leaf 4 with the same senses: father; green ears of corn; to desire, consent,
  willing; to perish, destroy; the point or terror of a sword; melons; mount up; to mourn, mourning, but, yet, verily;
  a stone, a stool (Exod 1:16, Jer 18:3); fatted, stalled, a stall, a storehouse (Jer 50:26); to wrestle, dust; strong,
  a wing; a nut; a drop; a lake, a caldron, a rush; a cup, bason; the wing or band of an army; to gather; a letter; a
  piece of coin (1 Sam 2:36); a charger or bason (Ezra 1:9); a firebrand; concerning; ruddy, red, man; a base or
  socket, a lord; magnificent; a dram; ah, alas; to love; a tent, to pitch a tent, aloes; or; to desire, long, lust;
  wo, alas.
- The glosses on leaf 4 are shorter than Pike's and often use the King James word instead (Pike "a piece of coin",
  leaf 4 "piece of silver"; Pike "a rush or reed", leaf 4 "bulrush"). So Pike is the model or a close relative of the
  model, not a text copied word for word. Whether a later abridgement of Pike exists that matches word for word was not
  searched.
- Also checked and not the model: Frey, *Hebrew and English Dictionary* (1839; lists every inflected form, not roots),
  Parkhurst (1813; long discursive entries), Gibbs's Gesenius (1827). Their OCR has the same KJV words in other orders.
- Use: Pike gives the expected entry and senses for every line of the lexicon, which turns the reading of leaves 5–36
  into checking signs against a known text. Readings supported only by Pike and not by the signs are marked as such.

## Result

- `key.md`: 22 letters with values (18 sure or probable from several words; k and y from one word each; a and i share
  a sign in the crops used), 4 joined forms, 4 letters not seen (j, q, x, z).
- `reading_leaf4.md`: the left page of leaf 4, 35 lines. Counted from the file: 62 words read, 13 doubtful (`[?word]`),
  35 unread, of 110. That is 56% read, or 68% with the doubtful words. The unread count includes two estimates
  (lines 24 and 34).
- `reading_leaf37.md`: 9 entries of about 30 confirmed. Not a reading of the page.
- `index_leaves1-3.md`: the system of the index, with the first groups of paragraphs א and ב expanded.

No sign-by-sign transcription exists: the pages were read from the screen, word by word. A decoder cannot be run on
this folder, and the readings are a model's readings from images, not the output of a key.

## Transcription doubts

- a / i (every occurrence) - read: by the word; checked: image; both are a short dash at 9% × 3% crops, no difference
  in length or height found.
- u / v / w (every occurrence) - read: by the word; checked: image; reversed-c forms of three sizes, sizes overlap.
- s / t (every occurrence) - read: by the word; checked: image; short strokes that differ in slant only.
- k (leaf 4 line 18) - read: "lake"; checked: image; one word, value not confirmed elsewhere.
- y (leaf 4 line 10) - read: "verily"; checked: image; one word; "yea", "earnestly" on the same page are doubtful.
- line 6 of leaf 4 - read: "the edg of a sword"; checked: image; the King James Bible has "the point of the sword"
  (Ezek 21:15), so "edg" may be a misreading.
- line 7 of leaf 4 - read: "[?portion]"; checked: image; no headword in אב- is known to us with that sense.
- line 22 of leaf 4 - read: "bason"; checked: image; the King James Bible has "chargers" for אגרטל (Ezra 1:9).

## Remaining gaps

- leaves 5–6 (FL79716126, FL79716127) - blocker: open-codes; transcribed sign by sign in `tr/` (137 rows: 23 sure, 75 likely, 39 doubtful), not yet decoded into a continuous reading or counted in words
- leaves 7–10 (FL79716128–131) - blocker: illegible; two first-pass transcriptions came back with every row doubtful (taped patch, show-through of the next leaf, fast cursive); a redo was stopped, a second attempt needs a better image or a closer look by hand
- leaves 11–36 (FL79716132–161) - blocker: not-attempted; crops partly downloaded, no transcription
- leaf 4, left page, 35 unread and 13 doubtful words of 110 - blocker: open-codes; signs are clear, the a/i, u/v/w and s/t groups leave several words open
- leaf 37, about 21 of 30 entries - blocker: open-codes; looked at, not read
- index, paragraphs ג to ת and the closing "תח" - blocker: not-attempted
- letters j, q, x, z - blocker: open-codes; not met in the words read

## Escalation

- [n/a] siblings: one volume, no sibling records known; the NLI record names no companion manuscript
- [n/a] clear-pages: the Hebrew headwords are the clear text and were used; no page of English in ordinary script was seen on the pages opened
- [n/a] known-keys: a private alphabet, no key of the same hand known
- [x] print: Pike's Compendious Hebrew Lexicon (1766; 1811 printing) found as the model, same roots in the same order with close senses (see above); the 1960 acquisitions list (p. 25, no. 129) still not opened
- [~] key-rebuild: sign-level transcription of leaf 4 and leaves 5–6 done 5 Dec (`tr/`, 172 rows); a/i still one dash only, u/v/w and s/t told apart by size and by sense, not settled; new values in `tr/` footers (Q6 = the, Q7 = an/n, Q10 = th, Q16 = w, Q15 = q) not yet merged into key.md
- [ ] retry: merge the `tr/` values into key.md, decode and measure leaves 5–6, re-read leaf 37, then leaves 7–36

## What would finish it

1. A sign-level transcription of one page (leaf 4, left) from the full-size image, so that the alphabet can be tested
   by a decoder and the a/i and u/v/w questions settled by measurement.
2. The source lexicon. A Hebrew–English Bible lexicon of the early 19th century with glosses "perished. destroyed",
   "willing. desired", "long winged. wing", "fatted. stall. storehouses" in this order would give every line.
3. Then leaves 5–36, about 70 pages at 35 lines.

## Sign-level transcription (5 Dec 2026)

Three openings were transcribed sign by sign, one row per ruled line (`tr/FL79716125.tsv` leaf 4, `FL79716126.tsv` leaf 5, `FL79716127.tsv` leaf 6; the right page of leaf 4 is blank). Columns: page, line, headword, signs, decode, Pike, confidence, note; the footers list new signs and evidence on a/i, u/v/w and s/t. Openings FL79716128–131 were tried with parallel agents and came back as skeletons with every row doubtful (taped patch, show-through, cursive); those files are not kept. The work stopped there at the user's request; leaves 7–36 are open.
