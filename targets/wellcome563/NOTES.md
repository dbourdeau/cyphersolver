# Wellcome MS.563 (Giuseppe de Mogliettis), last leaf: a book list with its vowels in cipher

Status: read in part (9 of 14 cipher words read with no letter supplied, 64%; four of the nine, Macrobius, de, occulta and
Philosophia, rest on stroke counts marked "?" and chosen by the sense, see Transcription doubts; the first sign of Picatrice is marked "?" too, so only four, Arnaldo, Villa, noua and Il, read from
clear counts alone). The key is complete (five vowel signs; u = five strokes rests on one "?" sign, occulta, and on the order a e i o u);
the five holes are words whose clear consonants or crowded strokes cannot be made out on the online image at full
size (5649 x 7149 px), so every gap is blocked as illegible.

## What it is

Wellcome Collection MS.563 (b19495523) is an alchemical volume, "Altissimus liber et profundus ubi continentur multa segreta [sic] chimica, alchimica et de
Lapide Philosophico" (catalogue title), written mainly
about 1550 by an unnamed compiler, with receipts and notes added by Giuseppe de Mogliettis; the catalogue dates the
volume c. 1550-1659 (Mogliettis's holograph sections carry 1658 and 1659). On the last leaf (stamped 330; IIIF image
b19495523_0480, PDF page 481) a hand wrote a short list headed in clear "D. Anselmo Bel(t)rammi Roma", with a rule
under the heading: six entries of book titles and authors, with rules under lines 1, 4 and 5 (none between lines 2, 3 and 4), with every vowel replaced by a sign. The list is not dated, and
whose hand it is (Mogliettis's or another) was not checked.

Found by the hunt of 24 Dec 2026, lane `wellcome` (held.json, research/hunt_2026-12-24/wellcome/ in the hunt
checkout), which gave the system and the first reading: "Arnaldo Villa noua", "Macrobius de occulta Philosophia",
"... Picatrice", with three entries doubtful. This folder re-transcribes the leaf from the image and measures the
reading.

## The system

Consonants are written in clear. Each vowel is a q-like sign written in the line, whose descender is crossed by one to
five strokes: one = a, two = e, three = i, four = o, five = u (key.tsv). The u of "noua" (a consonant v) and the -us of
"Macrobius" are clear; the only u written as a sign is in "occulta". The heading and "in 4°" are wholly clear.

How the key was found: line 1 has six signs, with 1, 4, 3, 1, 4, 1 strokes, under the clear consonants A-rn-ld V-ll
n-u; a = 1, o = 4, i = 3 give "Arnaldo Villa noua" (Arnaldus de Villanova). The order a e i o u then puts e at 2 and u
at 5, and "de" (2) and "Picatrice" (3, 1, 3, 2) confirm e. Every count that can be seen agrees with this order; no sign
reads against it.

## Reading

See reading.md, translation.md and decryption.txt (replay.py output).

1. Arnaldo Villa noua - Arnaldus de Villanova.
2. Il Cau#a#no in 4° - "Il" reads; the second word has two clear letters not read (between the first a and the second
   a, and before the n); the hunt's "Cauagno" and a "Cardano" both need letters the image does not show clearly.
   Not identified.
3-4. Macrobius de occulta / Philosophia - the two lines are not ruled apart (nor are lines 2 and 3). Whether this is one title or two (Macrobius,
   then Agrippa's De occulta philosophia) is not settled here (that identification is not from the sources and was
   not checked).
5. Cons##se d#r##ena - two words; several clear letters are overwritten or blotted and three signs cannot be counted.
   The hunt's "Consulto d'(?)ragona" is not confirmed: the sign before the n of word 2 looks like two strokes (e),
   not four (o), though that count is itself doubtful. Not read.
6. #a T##lla Picatrice - "Picatrice" (the Picatrix) reads, its last three signs clearly counted and the first (three strokes) less clearly; the two words before it are blotted
   (the first letter of word 1, and two signs of word 2 too dense to count). Not read.

Count (cipher words only, README Conventions 16 Nov 2026): 14 words carry at least one vowel sign; 9 read with nothing
supplied (Arnaldo, Villa, noua, Il, Macrobius, de, occulta, Philosophia, Picatrice); 5 holes. 9/14 = 0.643. The text
is under 40 cipher words, so the short-text floor (at most 2 holes) applies and is not met: read in part.

## Prior art

- Wellcome catalogue (api.wellcomecollection.org works a2h9eat9, description and notes, checked 24 Dec 2026): the
  description is the printed catalogue entry (Moorat 1962 wording, not seen in print); it mentions the title page,
  the Arbor alchemica, the ownership note of Canon Francesco Piervesani, and the dates 1658-1659, but no cipher, no
  book list and no Beltrammi. The catalogue API search for "Mogliettis" returns this one work.
- Moorat, Catalogue of Western Manuscripts on Medicine and Science in the Wellcome Historical Medical Library, vol. 1
  (1962): not seen; the online description above follows its entry.
- DECODE: no Wellcome Collection record in the local list dump (research/catalogue_harvest/decode/list.json and the
  views files); no Mogliettis, Beltrammi or Picatrix record.
- Repository: `known.py` on MS.563, Mogliettis, Beltrammi, b19495523 and Picatrice: no hits (catalogue, leads,
  targets, queue, DECODE views). Wellcome entries already in the catalogue (1252, 3900, 3902, 8595-8601) are other
  manuscripts.
- Tomokiyo (cryptiana.web.fc2.com, domain-limited search): nothing on a Wellcome vowel cipher.
- Web search ("Mogliettis" Wellcome MS 563 cipher / Beltrammi): only the catalogue record; no reading found.
  Lasry's papers and HistoCrypt/Cryptologia were not searched beyond this.
- Wellcome works pages (wellcomecollection.org) were not fetched: its robots.txt closes the site to Claude bots.

## Transcription doubts

- L1 sign 5 (noua, the o) - read: S4; checked: image (four long strokes, the top one close to the clear o of the line), decode (noua; five strokes would give nuua).
- L2 word 2, clear letters 3 and 5 - read: not read (u, then a letter like r crossed by a grey stroke; before n, a letter like g); checked: image at full size, decode (Cau#a#no matches no title known here); left as holes.
- L3 signs 2-5 (Macrobius o, i; de e; occulta o, u) - read: S4, S3, S2, S4, S5 as the sense needs; checked: image (strokes crowded into short descenders, counts not certain), decode (Macrobius de occulta); kept with "?" in the transcription; the words count as read because the clear consonants fix them and no other vowel gives a word.
- L4 all five signs (Philosophia) - read: S3 S4 S4 S3 S1; checked: image (signs overlap the rule and the line below), decode; marked "?" as above.
- L5 both words - read: C o n s # # s e | d # r # # e n a; checked: image at full size (the C and a letter of word 2 are overwritten by a blot, three signs too dense to count), decode; holes.
- L6 word 1 letter 1 - read: not read (a long stroke, long s or L); checked: image, decode (#a: neither "sa" nor "la" fits a known title with the next word); hole.
- L6 word 2 signs 1-2 - read: not counted (dense, blotted); checked: image, decode (T##lla: no title found that the clear T, ll and a fix); hole.
- L6 Picatrice sign 1 - read: S3; checked: image (two clear strokes and a long third), decode (Picatrice).
- Heading "Bel(t)rammi" - read: the t is a short stroke after l; checked: image, decode (Beltrammi; the other letters of the heading are clear); clear text, not counted.

## Remaining gaps

- L2 word 2 "Cau#a#no" - blocker: illegible; two clear letters cannot be made out at the image's full size (5649 px), and the strokes of an overlying grey flourish cross them.
- L5 word 1 "Cons##se" - blocker: illegible; one clear letter and one sign hidden by overwriting.
- L5 word 2 "d#r##ena" - blocker: illegible; a blot covers the first letters, two signs too dense to count.
- L6 word 1 "#a" - blocker: illegible; the first letter is a single long stroke, not readable as a letter with confidence.
- L6 word 2 "T##lla" - blocker: illegible; two signs too dense and blotted to count.

## Escalation

- [x] siblings: the leaves before it (IIIF images 0477-0479) have clear Italian receipts and a struck-out page, no cipher; the hunt viewed PDF pages 1-88, 309-352 and 397-484 of 488 and saw no other cipher in the volume.
- [n/a] clear-pages: the list has no clear copy in the volume; the heading and "in 4°" are clear and were used.
- [n/a] known-keys: the key is complete (all five vowels attested); the gaps are of legibility, not of the key.
- [x] print: Wellcome catalogue (Moorat's entry, online) and a web search: no mention of the list; Picatrix and Arnaldus checked only as titles.
- [n/a] key-rebuild: nothing to rebuild; the five values cover every sign.
- [x] retry: every hole retried at full size with contrast stretched (crops x2-x6, v5a-v5c in the scratch work) and against the titles the consonants allow (Cardano, Cauagno, Consulto d'Aragona, Conciliator, d'Abano); none fits every countable sign and letter, so none is counted. A sharper photograph of the leaf could settle them.

## Checks

- `python replay.py --write`: 14 cipher words, 5 with a hole, 9 read with nothing supplied; decryption.txt written.
- `python docs/_replay.py wellcome563`: reproduces (every difference marked); words exact 9 of 14.
- No statistical test: 37 vowel signs over five values is too short for one; the reading rests on the clear consonants.

## Who

Found and first read by the hunt of 24 Dec 2026 (lane `wellcome`, run by the maintainers with Claude). Re-transcribed
from the image, measured and written up by Claude Opus 5.5 on 24 Dec 2026. Images: Wellcome Collection, Public Domain
Mark.
