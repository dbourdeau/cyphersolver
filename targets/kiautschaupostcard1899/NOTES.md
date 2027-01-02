# "Gruss aus Kiautschau": cipher postcard to Georg Wojnović in Indija, 21 January 1899 (catalogue 11656)

Status: read in part

Milan teases his friend Djoko in rhyme: moonlight leaves him cold, but picture postcards give him endless joy, so here is another. The [German reading](reading.txt) gives 24 of the 33 cipher words (72.7%) straight from the key, and 25 of 33 (75.8%) with *stud*, where shape and sentence together settle three faint signs. Since those three signs alone carry it over the 75% bar, the card stays "read in part". Most of the other eight make sense as well, but each needs a letter that the card does not give. See the [literal decryption](decryption.txt), the [translation](translation.md), the [names of the signs](signs.md) and [prior work](PRIOR_ART.md).

> Lieber Djoko!
> Für Mondschein schwärmst Du nicht, ach nein,
> doch Karten, lieber Djoko, im Mon[d]enschein,
> die ma[c]hen unendliche Freude Dir,
> drum se[n]d ich Di[r] [h]eut eine solche [...] [...]ier.
> Dein Milan, [stud]. [med].

## The card

A comic card of the new German colony. The message is in pencil or pale ink on the picture side, nine lines at the right of the picture and one along the bottom edge. The address is in clear: Georg Wojnović junior, a grammar-school pupil, Indija, Syrmia, Slavonia.

The catalogue dates the card about 1901 from a 2-heller stamp. The stamp is 2 kreuzer, and the Vienna postmark reads 21.1.9., with the last figure worn (it looks like a 9). Germany leased Kiautschou in March 1898, so the year is 1899.

An earlier description supposed that the lines start at the left edge and run under the printed picture, so that about half the text is lost. The reading runs on from the end of each line to the start of the next (*sch-wärmst*, *ma-[c]hen*), so nothing is missing there.

The scan is on HCPortal. Its [terms](https://hcportal.eu/terms.html) allow academic, non-commercial use and forbid copies on other servers; the record itself names no licence. The scan is therefore not included here.

## How it was read

1. One simple alphabet of 20 signs, with the words divided.
2. The first search used a provisional copy taken in the wrong direction and failed in four languages. The last line stops short with a full stop and a dash, which gave the true direction. German then stood far ahead of Croatian, Serbian and Hungarian.
3. The key was written down and hashed before any outside source on the cipher was opened ([work/freeze.md](work/freeze.md)). The address had been seen, including the name Georg.
4. `derive_key.py` repeats the search on the final copy with the repository's German model and without the word division. It gives 16 of its 18 values. F and K come out wrong; f and k come from *für, Freude, Karten, Djoko*. The two signs with dots are outside that search.

## The key is on the card

Up the left margin stands a faint row of signs. Turned a quarter to the left it runs: a, b, c, d, e, f, an angle pointing left, h, i, k, l, m, n, o, two signs like triangles on stems, r. That is the alphabet in order, and it puts all 14 of our values that occur in this stretch in their places. The angle would be g and the triangles p and q; none of the three is in the message. After r the row goes under the printed boat.

The row was recognised as an alphabet only after the key was frozen. It had been on screen once before the freeze, turned the other way, and was not understood. The signs for h, k and l are weak there. The blind copyist listed the same order, marks those three as weak, and remarked that the order of our list of sign names may have helped there ([work/margin.tsv](work/margin.tsv)).

## Checks

- **Two copies.** The second copyist had the images and the names of the signs, not the values. On 162 places the copies agree in 151. Every difference is in [work/readers.tsv](work/readers.tsv).
- **Image alone.** 22 of 33 words (66.7%): *Freude* and *Milan* each have a sign that the second copyist read differently, while allowing ours.
- **The word *stud*.** A reader who saw only shuffled tiles of single signs, with control signs among them and no reading, named these four s, t, u, d, each "probable". The second copyist had read the third as e. We count *stud* only in the second figure, 25 of 33.
- **Shuffled text.** The same search on 20 shuffled texts reaches at most -3.465 per letter group, against -2.347 on the card. `docs/_validate.py`: pass.
- **From outside the cipher.** *Djoko* is a short form of Đorđe, the Serbian George, and the address has Georg.
- Independent AI check; no person has compared the readings with the scans.

## Words not counted

| Word | What the card has |
|---|---|
| Mon[d]enschein | all signs clear; the writer left out the d |
| ma[c]hen | only a small curl where the c should be, at the edge of the print |
| se[n]d | the bar sign has more than two strokes, so the key gives m |
| Di[r] (second) | the last sign has the shape of a t |
| [h]eut | a smear before e |
| [...] | last word of line 8, three weak signs; the middle one may be i |
| [...]ier | line 9 begins at the edge of the print. *hier* would fit and rhymes with *Dir* |
| [stud]. | faint; settled by shape and sentence (see Checks), counted only in the second figure |
| [med]. | the faintest part of the card. The blind copyist read m, e, d, all but e weak |

## Transcription doubts

The review of 2 January 2027 did not open the image; the checks named here are the contributor's.


- ? (line 6, ma-?hen) - read: [c]; checked: image, decode, transcription; only a small curl, both copies have no sign there that can be named
- D (line 6, fifth sign of Freude) - read: d; checked: image, decode, transcription; the second copy has a weak I and allows D
- M3 (line 7, semd) - read: m, for n in the sentence; checked: image, decode, transcription; the bar has more than two strokes in both copies
- T (line 7, second Dit) - read: t, for r in the sentence; checked: image, decode, transcription; the sign has the shape of a t
- ? (line 8, before eut) - read: [h]; checked: image, decode, transcription; a dark smear; the first copy thought of an H
- ? I ? (line 8, last word) - read: open; checked: image, decode, transcription; the second copy has L1 I N2, all weak
- A1 (bottom line, fourth sign of Milan) - read: a; checked: image, decode, transcription; the second copy has a weak I and allows A1
- S T ? ? (bottom line, third word) - read: [stud]; checked: image, decode, transcription; a third reader of single signs named s, t, u, d, each "probable"
- ? E ? (bottom line, fourth word) - read: [med]; checked: image, decode, transcription; the second copy has M3 E D, all but E weak

## Remaining gaps

- The words above - blocker: needs-physical-access. Only the watermarked scan of 1785 by 1175 pixels is public. The card itself, or a larger scan without the watermark, would settle the faint signs. It would not change the three slips (*Monenschein, semd, Dit*) if they are the writer's own.
- The signs for s to z in the margin - blocker: needs-physical-access. The same scan might show them above the printed boat. They would test s, t, u and w, and may name the unknown first sign of the last word of line 8.

## Escalation

- [x] siblings - The portal descriptions we hold (163 records) and its AI register name no other card to Wojnović. The other cards of the collection were not compared sign by sign.
- [x] clear-pages - The address side is in clear and has no message.
- [x] known-keys - The key is the row in the margin, as far as it can be seen.
- [x] print - No printed or posted reading found (PRIOR_ART.md).
- [x] key-rebuild - f, k and the two dotted signs were set from words after the search; the row in the margin confirms 14 values.
- [x] retry - The faint signs were looked at again by a second and a third AI reader (see Transcription doubts); nine words stay open.
