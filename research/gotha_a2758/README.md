# Gotha, Ms. orient. A 2758, f. 120v: tree-script page

Status: filed 30 Nov 2026 as a **key-material / comparandum note, not an open lead**: the leaf carries its own plaintext
(see "Filing"). Not in `research/leads.json` or `catalogue.json`; not a target; no page.
Reviewed against the LJS 51 f. 63v tree system (`targets/ljs51corpus/keys_eye/63v.trees.json`).

Relation to `../sweep_2026-11-30_gotha_arabic/README.md` (another session, same day): that sweep saw this leaf at 32% zoom,
counted "18 signs" and left it out of the leads as "a bare tree-alphabet sample, no running text". Close-ups give 16 trees
(5, 3, 3, 5) that decode to a 16-letter text repeated in the Arabic line below, so it is a short enciphered text with its
plaintext, not an alphabet table. That README is not edited here (uncommitted work of the other session); its two
statements about f. 120v should be corrected there.

## The item

- Forschungsbibliothek Gotha (Universität Erfurt), Ms. orient. A 2758, an anonymous collection of tales (*Hikayat*), 120 leaves,
  15.5 x 11 cm, 13 lines. Old shelfmarks arab. 251, Stz. Hal. 498 (Seetzen). Digitised by Gotha, CC BY-SA 4.0.
- Images: ThULB viewer `https://dhb.thulb.uni-jena.de/rsc/viewer/ufb_derivate_00006831/Ms-orient-A-02758_001.tif`;
  manifest `.../api/iiif/presentation/v2/ufb_derivate_00006831/manifest`; f. 120v is canvas 244, image
  `.../api/iiif/image/v2/ufb_derivate_00006831%2FMs-orient-A-02758_244.tif/full/full/0/default.jpg` (1410 x 1960).
  curl gets the repudiator check page; Chrome passes it (the check solves itself), so the page was read in Chrome.
  Nothing was downloaded to the repo.
- Pertsch, *Die arabischen Handschriften ... Gotha* Bd. 5 (1892), pp. 464-466: "120 Blaetter ... deren erste und letzten mit
  der uebrigen Handschrift nicht zusammenhaengen ... Auf der letzten Seite ein Stueck Baumalphabet (vgl. Nr. 1373, sowie den
  Jahresbericht der DMG fuer 1879, S. 164 Nr. 227)". No date, scribe or author given for the leaf.

## The page (f. 120v)

16 trees in four rows (5, 3, 3, 5), three lines of Arabic above (not read: partly legible naskh, one line ends
"... ʿinda l-thalitha ...", not transcribed) and two lines below. Counted at close range from IIIF crops, right to left,
row by row, with the f. 63v rule (right-hand strokes = abjad word 1-8, left-hand strokes = place in the word 1-4):

| row | trees, right to left (R = right strokes, L = left strokes) | letters |
|---|---|---|
| 1 | R1L1, R4L2, R5L1, R1L1, R4L3 | ا ل س ا م |
| 2 | R5L2, R4L2, R1L1 | ع ل ا |
| 3 | R1L1, R4L3, R3L3 | ا م ي |
| 4 | R5L4, R1L1, R4L2, R3L1, R1L1 | ص ا ل ح ا |

Decoded: ا ل س ا م ع ل ا ا م ي ص ا ل ح ا (16 letters). Bottom line 1, a run of 16 separate letters, reads the same
sequence (read in Chrome crops; the two letters at the join of the two crops, ع ل ا ا, are the least sure).
So the page is a short ciphertext in tree script with its plaintext under it. Word division and sense are not settled
("al-sam ... salih-an": the lam of al-salam looks to be missing; not resolved). Bottom line 2 and the three top lines are unread.

## What it is, and is not

- The same system as LJS 51 f. 63v and Ibn al-Durayhim's *Miftah al-kunuz* (Mrayati 1987, vol. 1, p. 335): right word, left place,
  alif = Y fork. All 16 trees decode, and R5 occurs (Dorn's value rule below has no R5).
- Not Dorn's system: Dorn, Bull. de l'Acad. St-Petersbourg XIV (1869-70), cols. 144-146 (BHL item 27843, OCR read, page image not seen),
  describes tree signs for the abjad VALUE (right strokes 1-4 = units/tens/hundreds/thousand, left strokes = digit).
- Pertsch no. 1373 (Gotha arab. 810, vol. Bd. 3 p. 34): four imaginary alphabets, two of them Baumalphabete of Plato and Dioscorides,
  said to differ from Hammer's pp. 38, 46. So tree alphabets vary; only some use the Miftah rule.
- Burton, *Ogham-Runes and El-Mushajjar* (Trans. RSL XII, read 22 Jan 1879) gives six forms, no branch rule for the Arabic signs;
  cites Munch's left-class / right-rune rule for Maes Howe runes. Hammer 1806 p. 38 (Shawq al-mustaham): tree alphabet, no rule stated.
- Not found: Pertsch's "Bull. hist. phil. X, 77", ZKDM I, 335 note (Paris MSS).

## Open

- Read bottom line 2 and the three top lines; they may say what the leaf is.
- Date and hand of the leaf (Pertsch: it does not belong to the book).
- Check the 63v table against this page by an independent second counter before any page or claim.
- Check Dorn's cols. 144-146 against the BHL page image, and the Petersburg Turkish manuscript.
- Prior art not yet searched for this lead: DECODE, Tomokiyo, Lasry, qalamos record (qalamos.net was unreachable on 30 Nov).

## Prior-art searches (30 Nov 2026)

- **Duplicates:** `known.py` on "A 2758", "Baumalphabet", "mushajjar", "tree alphabet", "Seetzen": no catalogue entry and no lead
  for A 2758 or any tree-script page. Hits are this folder, `research/sweep_2026-11-30_gotha_arabic` (the same leaf, see above),
  LJS 51 (`targets/ljs51corpus`, `research/ljs51_pass`: f. 63v, 79 trees, one red plaintext letter per tree, margin couplet) and
  lead 3857 (Gotha A 1299, a different manuscript).
- **DECODE:** `sweep_2026-11-11_german/decode_search.py` on "Gotha", "Seetzen", "mushajjar", "Arabic": 0 records; "tree": 5 rows
  shown, all BL Add MS 20361 (1717-18, French, Decrypted), unrelated. Keyword search only, so weak evidence.
- **Tomokiyo:** web searches for the tree script / mushajjar / Gotha found no Cryptiana page; the site's front page is a frameset
  and was not crawled. Not a proof of absence.
- **Lasry:** `cryptiana.web.fc2.com/code/GL.htm` (his key list, 184 kB, Shift_JIS): no hit for tree, mushajjar, Gotha, Arabic,
  Ibn, Dioscorides. No Lasry paper found on tree scripts.
- **Edition/literature:** Pertsch Bd. 5 pp. 464-466 (Baumalphabet noted, nothing read from it); Pertsch no. 1373 (Bd. 3 p. 34);
  Dorn 1869-70; Burton 1879; Hammer 1806; Mrayati et al. 1987 (the *Miftah* rule). Nothing prints a reading of this leaf.
  Not searched: Gotha's own qalamos record (unreachable), the Gotha Seetzen catalogue literature, El Daly, Negri 2025.
- **Web:** three searches (shelfmark with tree alphabet; mushajjar with Ibn al-Durayhim and decipherment; Tomokiyo/Lasry with
  Gotha) returned nothing on A 2758.

## Filing

- **Not an open lead.** `archive_sweep_2026-10/BRIEF.md` leaves out bare alphabets and items that carry their own decipherment;
  here the plaintext is written on the leaf. It would fail the `open` verdict and cannot enter the catalogue.
- **What it is for the project:** (1) a second manuscript on the *Miftah* tree rule (right = word, left = place) after LJS 51
  f. 63v, with a plaintext of 16 letters (the first such sample I know outside LJS 51); (2) evidence that the f. 63v counts and
  the red-letter plaintext follow a rule used elsewhere (an independent check of the decode); (3) key material for any other
  tree-script text.
- **Where it should be cited:** the LJS 51 page and `targets/ljs51corpus/prior_art_2.md` (comparandum), and the Gotha sweep
  README (correction). Neither file was edited: both are modified by other sessions in this checkout.
- **Not done:** `python research/_index.py` (the index is already out of date by about 100 folders; this folder needs an
  OVERRIDE or a rule there), the profile (not a target), a `decode_updates/queue.json` entry (A 2758 is not on DECODE).

## The three lines above the trees (30 Nov 2026, one reader, tentative)

Read from four IIIF crops of f. 120v (x 130-1340, y 60-360 of the 1410 x 1960 image, each shown at about 2x). Naskh in a
ragged hand with heavy ink, bleed-through and a damp stain at the right end of lines 1-2. Right to left, `?` = doubtful:

1. `... رقنا بخششوني الكبرى وصلت وتبت عن الفم(؟)` : the opening word at the right edge is a heavy smear (perhaps بسم); `بخششوني`
   (or `بخشنوني`) is not a word I can place; `الكبرى` and `وصلت وتبت` are fairly clear; the last word reads `الفم` or `الفض`.
2. `اعد الهذو با نميت ...  قالوا تعالى ال(ع)دي حتى ا(ن)كيلك(؟)` : only the first word (`اعد`) and `حتى` are secure; the middle is a run of
   words I cannot separate, with a possible `قالوا تعالى`.
3. a short line below lines 1-2, set left of centre: `عند الثالثة سفره` ("at the third ... a table / journey"?): `عند` and
   `الثالثة` are fairly clear, the last word could be `سفره` or `سفرة`.

What can be said: this is ordinary Arabic prose or verse in a different hand and ink from the trees, not tree script and not the
same text as the 16 letters (no word of the trees' ا ل س ا م ع ل ا ا م ي ص ا ل ح ا recurs). No sign of a title, date, colophon,
owner's name or an explanation of the trees; nothing here tells what the leaf is for. It may be a pen trial, a quotation or a
reader's note. The words `وصلت وتبت` (a tale formula, "I arrived and repented"?) fit the tales in the volume, which suggests
the lines belong to the tales' text rather than the alphabet. **Needs an Arabic reader**; do not quote this transcription.
Bottom line 2 is still unread.
