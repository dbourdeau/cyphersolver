# Antonie Dederová to Anton Dedera, 1914–1918 (catalogue 7128)

## What it is
A registered postcard from Počátky (south Bohemia) to Res. Vormeister Anton Dedera, Ersatzkader of Gebirgsartillerie Nr. 8, Brixen (Tyrol), and a continuation sheet in the same hand, signed Antonie. Austro-Hungarian military censorship held both as suspicious because of the digits and strokes mixed into the words. The images are the two appendices of a University of South Bohemia thesis (PDF p. 105).

## The system
Most letters are written in clear. Ten letters are, often but not always, written as other signs (key.tsv): 2 a, 3 e, 4 r, 5 s, 6 d or b, 8 k, h or g, an upright or slanted stroke for l, two minims for n, three minims for m. One sign covers d and b, and one covers k, h and g; the reading gives the letter the word needs (declared as POLYPHONY in replay.py). The language is spoken Bohemian Czech with the writer's own spelling (votebe, vobzela, snat, uš, patnác, sladkej), kept as written.

## Date
The letter gives no date, and none could be read on the postmark of the 5 heller card. The catalogue has "1914–1918, exact date unread", and this folder follows it. 1916 in the folder name and in the profile's year field is only the catalogue's placeholder year, not a finding.

## Reading
reading.md: 227 words, 221 read, 6 holes (97.4%): three words not transcribed and three with a letter supplied in brackets. The texts are in profile.json outcome.texts.

## Second comparison with the images, 21 Dec 2026
After the review of PR #2574 both parts were compared again, letter by letter, on enlargements of the two images in the thesis PDF (1299 x 719 and 693 x 1208 px). Letters that stand in ordinary writing are now transcribed as letters: among others "do5talasem" (sheet line 15), "dost2/2 5eM" (13), "t28" (12), "ce82M" and "poslas" (10). In "do5talasem" the first s has the angular form of the 5 sign and is kept as the sign; the other letters are clear. The comparison also changed the reading:
- postcard line 8, "paN3N82 M24ij2": Panenka Marija, the Virgin Mary (was "pamtuj na me i ja", remember me).
- postcard line 4, "z28t3 4i ti M2 5totisi / č842t": za které ti (na) sto tisíckrát (was a hole).
- sheet line 2, "83428": kerak, dialect for how (was a hole).
- sheet line 4, "voI2I2j 53": volalaj se, called on (was a hole).
- sheet line 14, "a N26o Ne": anebo ne, or not (was a hole).
- sheet lines 16–17, "zbo / heM": sbohem (was a hole).
- sheet lines 19–20, "8342 N2 t363 vzpoMiN2 v3 d N3 vNoci": která na tebe vzpomíná ve dne v noci, who thinks of you by day and by night (was "nezapmene", does not forget).
- postcard line 3, the word after hlavičku, and sheet line 2, the first word, are now holes.

## Transcription doubts
- [#] (postcard line 3, word 3, "up4i..." and minims) - read: hole; checked: image, decode; earlier "uprimne"; the strokes after the i do not settle a word.
- [#] (sheet line 2, word 1, "vo", d and four or five signs) - read: hole; checked: image, decode; the sense wants vobdržela (received), the signs do not show it.
- [#] (sheet line 20, the scribbled words under the last line) - read: hole; checked: image, decode; W. Williams (blind sheet DD1): crossed out or smudged.
- NNo8o (sheet line 18, word 3) - read: [m]noho; checked: image, decode; W. Williams (blind sheet DD3): 4 strokes, where m + n takes 5.
- do8o (sheet line 12, word 8) - read: d[l]o[u]ho; checked: image, decode; the d and l may be one stroke.
- zI2t38 (sheet line 15, word 5) - read: zlate[ch]; checked: image, decode; one sign stands for ch.
- /i58i, /i5ki (sheet line 1, postcard line 3) - read: liski; checked: image, decode; taken as lístky, cards; the first minim could belong to an n.
- N3p4ot3 (sheet line 6) - read: neprote; checked: image, decode; clear signs, sense not sure.
- M2 before 5totisi (postcard line 4) - read: ma; checked: image, decode; three strokes, the sense wants na.
- pozdavuju (postcard line 2) - read: as written; checked: image, decode; W. Williams (blind sheet DD2): no sign between d and a.
- s and 5 - read: as each looks; checked: image, decode; some are between the two forms, and the reading is the same either way.
- {10}, {30} (sheet lines 8 and 15) - read: 10 and 30; checked: image, decode; clear digits, not cipher.

No independent transcription exists; the thesis gives the images only.

## Checks
- replay.py and docs/_replay.py --check: reproduces, every difference marked; 221 of 227 words read (227 counted, 6 holes).
- control.py: 181 of 181 words that contain a cipher sign match the reading under key.tsv; 2000 random keys give mean 6.5, max 60 (z 20.9).
- docs/_check_reading.py: 0.074, low only because lang/lexicons has no Czech word list (same as ticha1903 and langer1914).
- Blind sheet DD (williams_blindcheck_20261216/): four places, check item right.

## Who
William L. L. Williams V, with Google Gemini (key and first transcription) and Anthropic Claude (line-by-line check against the images, holes, blind sheet, this folder).
