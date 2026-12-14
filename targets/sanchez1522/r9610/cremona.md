# Who left Cremona in May 1522?

The Venetian captain in Sánchez's 14 May letter was probably **Piero
Longena**. The given name comes from the cipher. The surname is a
historical identification and remains open in the [trial](R9607_cremona.txt).

## Reported speech, R9607 f. 65v.3–7

My translation of the proposed passage follows. Brackets mark conjectures
or gaps. The speakers are answering a question about Venetian involvement.

> They told me that in Cremona there was only one captain of theirs
> with [fifty men] at arms, called Piero de […], whom they had ordered
> [to leave] … and that no other troops of theirs remained. [They said]
> that [provisions] from their territories had not been [taken] to
> Cremona …

The [earlier translation](../dudout/R9607_en.md) takes the second
*que* with the preceding negative, yielding an exception to the claim
that no other troops remained. I take it to introduce another answer
to *dixeron me*. The second clause then has its own subject matter.
The number agreement in *vituallas … no se havia levado* is difficult.
The new punctuation and supply term are tentative.

## The Venetian reports

* [Sanuto XXXIII, cols. 235–236](https://upload.wikimedia.org/wikipedia/commons/1/13/I_diarii_di_Marino_Sanuto_%28IA_idiariidimarinos33sanu%29.pdf#page=130).
  Read the two columns separately. The left records the arrival at
  **Crema** on 8 May of reinforcements including Piero da Longena
  with approximately fifty. The right reports news dated 10 May.
  Piero di Longena and his company had been made to leave **Cremona**.
  He reported that Cremona had provisions. That does not tell us
  where they came from or who ordered his departure.
* [Col. 269](https://upload.wikimedia.org/wikipedia/commons/1/13/I_diarii_di_Marino_Sanuto_%28IA_idiariidimarinos33sanu%29.pdf#page=147).
  A later notice from Crema of Piero di Longena's death explicitly
  describes him as commanding fifty men at arms. Compare the
  [list at col. 395](https://upload.wikimedia.org/wikipedia/commons/1/13/I_diarii_di_Marino_Sanuto_%28IA_idiariidimarinos33sanu%29.pdf#page=210),
  which uses the unit *lanze*.
* [Col. 186](https://upload.wikimedia.org/wikipedia/commons/1/13/I_diarii_di_Marino_Sanuto_%28IA_idiariidimarinos33sanu%29.pdf#page=105)
  already reports him leaving Cremona in April. A departure alone
  cannot identify a particular occasion. These reports appear in
  the same diary and their information may overlap.

## Testing the transcription

Positions count from one after the [line label](../dudout/R9607_signs.txt).
I tested all overlapping windows of the requested length wholly within
one line of each of the five primary transcriptions from May through
November used by the earlier trials. Each label must occur in the
respective lot's letter table. No word boundaries, nulls or code groups
are supplied. Count one mismatch per letter outside the declared
alternatives, treating u and v alike. The words were selected after
reading the passage, so the counts describe recurrence only.

* **65v.3, groups 18–21.** Q # rug pag gives *s o la mente*.
  The misplaced break had concealed *solamente* before *un capitan*.
* **65v.4, groups 25–29.** Of 2,231 five-letter windows only
  `tt ai 3 g #` permits *Piero*. Pedro fails at ai. The earlier
  *pidro* chose d where 3 also permits e.
* **65v.4, groups 4–12.** Of 405 nine-letter windows none gives
  *cinquenta* exactly. Three miss only the fourth letter, g for q.
  The other two are the [June galley count](../dudout/R9610_reading.md)
  at 133v.20 and the [November ducat figure](../dudout/R9647_reading.txt)
  at 257v.30. Dudout already proposed fifty at both. June's second
  pass has a different middle sequence. Group 13, req, could be
  re (*hombre*) plus q as s. This is a new division of a singleton.
* **65v.5, groups 2–10.** Reading q as l and oo as g, both confusions
  discussed in Dudout's June notes, permits *longuien* before a final
  g. Even the fitted spelling *longuiena* requires a third change at
  this g. There is no direct recovery of *Longena*. At groups 18–22
  *salir* requires g as l. The same change gives *levado* from
  `g 3 m Z vuc` on line 7.

## Limits of dug

The [earlier verb comparison](endings.md) suggests *proveer* at 65v.19.
The same passage has *de dug al campo*, 65v.25 has *lo de las dug*,
and 66r.21 has *el dar dug y todo lo que …*. These and 65v.6 permit
a plural supply term. I use *vituallas* as a conjectural expansion
near the vi vocabulary. The cipher does not establish the spelling.
At 65v.1 the preceding line is damaged in the reading. At 66r.22
a possible additional s follows dug. Both stay open, as does March
27r.28 after the unresolved verb.

Run `python -B r9610/cremona.py` from targets/sanchez1522. The script
lists the counts and all dug contexts and checks the complete 146-line
May trial against the saved text. Braces mark probable readings and
daggers flag additional assumptions. The trial builds on endings.py.
It leaves the original edition, key and scores unchanged. Full images
were unavailable for a new check of the handwriting.
