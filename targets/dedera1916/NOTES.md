# Antonie Dederová to Anton Dedera, 1916 (catalogue 7128)

## What it is
A registered postcard from Počátky (south Bohemia) to Res. Vormeister Anton Dedera, Ersatzkader of Gebirgsartillerie Nr. 8, Brixen (Tyrol), and a continuation sheet in the same hand, signed Antonie. Austro-Hungarian military censorship held both as suspicious because of the digits and strokes mixed into the words. The images are the two appendices of a University of South Bohemia thesis (PDF p. 105).

## The system
Most letters are written in clear. Ten letters are, often but not always, written as other signs (key.tsv): 2 a, 3 e, 4 r, 5 s, 6 d or b, 8 k, h or g, an upright or slanted stroke for l, two minims for n, three minims for m. One sign covers d and b, and one covers k, h and g; the reading gives the letter the word needs (declared as POLYPHONY in replay.py). The language is spoken Bohemian Czech with the writer's own spelling (vod, vobdržela, snat, uš, patnác, sladkej), kept as written.

## Reading
reading.md: 230 words, 221 read, 9 holes (96.1%). The texts are in profile.json outcome.texts.

## Transcription doubts
- postcard line 4, word 5 (ritiM, between zakte and stotisi): read: hole. checked: enlarged image; the page seems to show viti followed by minims; no sure reading.
- sheet line 1, word 6 (N38i, "nechce"/"nechci"?): hole; the letters after n are unclear.
- sheet line 2, word 5 (428, where the sense needs jak): hole; the transcribed signs give rak.
- sheet line 4, word 1 (voI2I2j, where the sense needs volej or modlej): hole.
- sheet line 6, word 9 (N3p4ot3, where the sense needs neboť): hole; the signs give neprote.
- sheet line 14, word 10 (6ou3, where the sense needs bude): hole; the signs give boue.
- sheet line 16, word 7 (N2 before bo-hem, where the sense needs s): hole.
- sheet line 18, word 3 (minims + o8o, "mnoho"): hole; blind sheet DD3: 4 minim strokes, not the 5 that m + n would take.
- sheet line 20, scratched word: hole; blind sheet DD1: crossed out or smudged.
- postcard line 2, pozdavuju: stands as written; blind sheet DD2: no sign between d and a.
- three letters added in brackets where one sign stands for ch: za[ch]ranil (twice), zlate[ch].
- numbers 10 and 30 are written in clear digits ({10}, {30} in transcription.txt) and are not cipher.
- independent transcription: none exists; the thesis gives the images only.

## Checks
- replay.py and docs/_replay.py --check: reproduces, every difference marked; 221 of 230 words read.
- control.py: 174 of 174 words that contain a cipher sign match the reading under key.tsv; 2000 random keys give mean 5.7, max 59 (z 20.9).
- docs/_check_reading.py: 0.074, low only because lang/lexicons has no Czech word list (same as ticha1903 and langer1914).
- Blind sheet DD (williams_blindcheck_20261216/): four places, check item right.

## Who
William L. L. Williams V, with Google Gemini (key and first transcription) and Anthropic Claude (line-by-line check against the images, holes, blind sheet, this folder).
