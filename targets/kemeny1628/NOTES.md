# Kemény collection cipher letters, DECODE R4933-R4935 (Kemény_XIX_1628)

Status: attempted, open (relabelled 7 Dec 2026 from "in progress": not being worked)

Split on 14 Oct 2026 from `targets/transylvania1645/` under the one-key rule (George Lasry, 14 Oct 2026). That target
grouped ten DECODE records by their number range (R4933-R4942) across two collections and three decades. These three
are the Kemény_XIX_1628 records, a different collection, writer and decade from the Keresdi Bethlen letters of
1645-48 (`targets/transylvania1645/`, a different cipher as far as is known, with its own entry) and from R4941
(`targets/r4941/`). No key is claimed for them, shared with each other or with the Bethlen family.

## Records

| Record | DECODE name | DECODE year | Images | Symbol sets (DECODE) | State |
|---|---|---|---|---|---|
| R4933 | Kemény_XIX_1628_1 | 1658 (name says 1628) | 2 | alphabet, numerical | letter of Kemény János, 11 June 1658, addressed to Kemény Simon; Hungarian clear text with enciphered words in Latin letters; not transcribed |
| R4934 | Kemény_XIX_1628_2 | 1628 | 2 | graphic signs, alphabet, numerical | a sign cipher (loops, dotted strokes, barred digits) with a letter-by-letter decipherment written above it in brown ink; dated "12 9bris" with a year not made out (looks like 1617); not transcribed |
| R4935 | Kemény_XIX_1628_3 | 1628 | 4 | alphabet | a Hungarian letter that reads as clear text at the inspection's resolution; pencil note "(Kemény László, XVIII. sz.!)"; no cipher span identified; not transcribed |

Romanian National Archives, Cluj. Access mode on DECODE: authentication required. The images (downloaded 23 Sept 2026,
hashes and URLs in `targets/transylvania1645/image-manifest.json`) are git-ignored and live in the main checkout under
`C:\Users\dbour\cypher\transylvania1645\` (`IMG_R4933_*`, `IMG_R4934_*`, `IMG_R4935_*`). Metadata: `R4933-metadata.txt`,
`R4934-metadata.txt`, `R4935-metadata.txt`.

## Inspection of the images, 7 Dec 2026

All eight images were looked at whole and in enlarged crops (write-up session, 7 Dec 2026). Nothing was transcribed
and no attack was run. What the leaves show:

- **"1628" is the archive number, not a year.** R4933's address leaf carries the pencilled number "XIX / 1628 a)",
  R4934 "K 1628 f." and R4935 "K 1628 w.": items a, f and w of Kemény XIX/1628. DECODE's year 1628 for R4934 and
  R4935 comes from that number, not from the letters.
- **R4933** is signed "Kemény János" and dated "11 Junii 1658" (p. 2, right-hand page, last lines); a later blue
  pencil note at the head reads "11. VI. 1658". The address on the outer leaf reads "Kemény Simonnak adassék" (to be
  given to Simon Kemény). Hungarian clear text, opening "Salutem promissa", with runs of Latin lowercase letters that
  do not form Hungarian words (e.g. `ghhgg`, `xyrmx`, `adtrxm`, `sgyzgyxgys`); a few marks like a star or asterisk
  stand in the text. No decipherment on the leaves.
- **R4934** is a different system from R4933: rows of signs built from `o`, `rr`, `c`, dotted and barred strokes and
  small digits with bars, with a few lines of clear Hungarian at the head of each page (not read), and an interlinear decipherment in brown ink (date of the hand not established), one letter above each sign, over almost every line of
  p. 2 and the cipher block of p. 1. A date line on p. 1 reads "... 12 9bris" with a year that looks like 1617 (not
  certain); a second date "13 octobr" stands inside the text of p. 2.
- **R4935** (four pages: a letter of two leaves, with the address on p. 4 and a red seal) reads as Hungarian clear
  text throughout at this resolution; no span of cipher was found. A pencil note at the head of p. 1 reads
  "(Kemény László, XVIII. sz.!)", an archivist's attribution to the eighteenth century (reading of the note not
  certain).
- **A printed sibling of R4933.** Wikimedia Commons holds a scan, made from Révay Zoltán, *II. Rákóczi Ferenc és
  korának rejtjelezése* (1974), p. 59, of a partially enciphered letter of Kemény János to György II Rákóczi, dated
  7 February 1658 (caption: written from Tatar captivity): Hungarian clear text with enciphered words in the same
  look as R4933 (`ghhgg` occurs in both). Whether Révay prints its decipherment or key was not checked.

So the three records are three different documents and at least two different systems (R4933 letter strings,
R4934 signs); R4935 may not be a cipher at all. They share only an archive number.

## Remaining gaps
- R4933 - blocker: not-attempted; images good enough, no transcription made; the Révay 1974 sibling is the first route
- R4934 - blocker: not-attempted; the interlinear decipherment on the leaves has not been transcribed
- R4935 - blocker: not-attempted; no cipher span found on inspection, to be confirmed by reading the letter

## Escalation
- [ ] siblings: Commons/Révay 1974 letter of 7 Feb 1658 found, not yet compared sign by sign
- [x] clear-pages: R4934's interlinear decipherment is on the leaf; R4933 and R4935 have none
- [ ] known-keys: Bethlen family key (targets/transylvania1645) not tried on R4933
- [ ] print: Révay 1974 not opened
- [n/a] key-rebuild: nothing transcribed yet
- [n/a] retry: nothing transcribed yet

## Next work

1. Inspect every image; transcribe the cipher spans of each record separately.
2. Decide per record whether the three share a system; test the Bethlen family mapping only as one hypothesis among
   others, and only after a transcription exists.
3. R4933's date is resolved (11 June 1658; 1628 is the archive number). Identify R4934's writer and year from the clear text.
4. Record every step in `profile.json` (`python docs/_check_profile.py kemeny1628`).

Written up 7 Dec 2026 as attempted, open (`docs/kemeny1628.html`): inspected, not transcribed.
