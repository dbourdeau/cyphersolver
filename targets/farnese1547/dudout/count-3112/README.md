# c. 76r counted again, word by word of the cipher (31 December 2026)

| c. 76r, cipher words | Words of 247 | Share |
|---|---|---|
| Key alone, dots and bars as filed on 9 November | 232 | 93.9 % |
| Key alone, dots and bars as we see them on the image | 239 | 96.8 % |
| Key or clear copy of the time (c. 79r) | 241 | 97.6 % |
| **The same, with the six words that rest on the place of a dot left open** | **235** | **95.1 %** |
| Bar (95 %) | 235 | |

`python3 -I count.py` checks the files against each other and prints this table. The earlier figure, 192 of 243, counts the words of c. 79r with the
frozen `key_76r.tsv`; it stays in `reading_76r.md`. This count uses `key_mdp384_witness.tsv` by tttzqw (with Gemini 4 Carbon), which had not been applied to the whole of c. 76r.

## What changed

- **Key.** The witness key adds the word signs and rare letters that the frozen key lacks.
- **Unit.** The words are those of the cipher. It has words that c. 79r leaves out: *mostrandoli*, *e entrare in qualche impresa*, *dal contestabile*.
- **Dots.** Our copy of 9 November had some dots on the wrong figure. On the image L05 has `2^4 3^8` (*detto Re*), L09 `12 1^3` (*dal con-*), L10 `12 1^0` (*qualche*),
  L11 and L17 `1^2` (*non*). No figure is changed ([transcription_76r_marks.txt](transcription_76r_marks.txt)); `transcription_76r.txt` is left as it was.
- **c. 79r.** Our copy of 9 November (`cleartext_79r.txt`) had wrong words. The leaf has *adesso*, *potervisi*, *mostre da chi per una passione*, *la consigliava et confortava*,
  *qui inditio*, *spronatovi*, *contenerlo*, *in ricordarlo*, *non conosceva*, as the cipher does ([clear_79r_second_copy.txt](clear_79r_second_copy.txt)).
  Several "divergences" listed in `reading_76r.md` were our misreadings.

## Is c. 79r a clear copy of the same message?

We think so. It has the same heading as c. 76r ("Copia d'un Cap.lo d'una l.ra di Roma de x d'Agosto 1547"), is written fair, and has one overwritten word and no other correction, so it is not a draft.
It runs with the cipher from the first word to the last, but leaves out the three passages above and changes small words (*per lui* for *per detto Re*, *queste* for *quelle*).
Only two words are counted from it, *scrisse* (one figure blotted) and *haveva* (`7^9` has no value); without them the count is 239.

## A blind look at the dots (31 December 2026)

A new AI agent that knew neither text nor key copied eight lines from the image, figures and dots: the five lines in question and three control lines. The rule was written and hashed before (kept locally, not published):
at least 9 of the 11 marks of the control lines on the expected figure, or the look settles nothing; a dot seen elsewhere, or with a doubt, puts the word back among the holes.

- **Controls: 6 of 11.** The figures agree. The other dots were placed on the figure after the expected one, mostly to the right of a 1; the writing leans to the right.
- **So the look settles nothing, and the six dot words are open in the count we claim: 235 of 247.** That is exactly the bar, with nothing to spare.
- For the record, on the five lines the reader put the dots of L05 (`2^4`, `3^8`) and of L17 (`1^2`) where we have them, without a doubt; that of L09 on our figure with a doubt; those of L10 and L11 on the next figure with a doubt.

## Still open (6, and the six dot words)

*passati* (the key gives *patsati*); *maggior* (`13`); *guerra* (`28` with a bar has no value); *considerasse* (the key gives *considera e si*);
*contestabile* (a small raised 3 is left over; not in c. 79r); *Francia* in L11 (the sign is that of *Italia* in L13). Where the clear and the key disagree the word stays open.

## Limits

- [RULE.txt](RULE.txt) and its list of 15 holes were written and hashed before the images were opened (SHA-256 `44d19b45d2c141be2ad6bbf819ad9545e181da4eded341a3d57020590ae79901`, kept locally, not published). They were not blind: the notes, both keys and the old copy of c. 79r had been read.
- The seven words gained on the image are *detto, Re, dal, qualche, non, non* (dots) and *la* (L08: the key gives it, and it was held open because of our wrong copy of c. 79r). We knew the expected words when we looked. The blind look above did not settle the six dot words.
- Six words the key gives have values that rest only on c. 79r itself: *Ambasciatore* (three times), *Italia*, *Inghilterra*, *poi(che)*. The table of DECODE R6047 (`c78r_r6047/key.tsv`) supports `3^8` *Re*, `55` with a bar *Francia* and `1^8` *qui*.
- No person has checked this.

## The text (corrected English)

The French ambassador, in a short discourse, wrote some days ago to his King, showing him that the greatest glory he could have at this beginning of his reign was only to look to his own guard,
keep what his father had left him and govern himself well; and that the wish to gain by breaking into [war] and entering some enterprise was not now for the said King, since he saw many great dangers in it;
that he should consider that he was young and had time to go into it with better occasions than those shown to him by people who, out of one passion or another, advised it and encouraged him otherwise.
I hear that word was given here to the said ambassador by the [Constable] that the King's ardour to enter on some enterprise was so great that, spurred to it by some great men of [France], it was not possible to contain him or draw him back from this wish;
that it was for him to do what he judged fitting to the rank he held, and to learn the humours of Italy and to what end those moved who pushed him to it at this time;
and that those over there, for reminding the said King of it and trying to draw him back, were held to be of little spirit.
The said ambassador also persuaded him to make every effort to stay united with England and to win it over wholly, since he knew no easier or more open way to have him troubled in his own house than to be at odds with it.

Images (linked, not copied): Archivio di Stato di Firenze, Mediceo del Principato 384, PAD ids 513462 (c. 76r) and 513468 (c. 79r).
