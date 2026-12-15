# Álvaro Obregón and Joaquín Amaro, the order and reply of 1–2 November 1923

**Read in part.** In SP.K-131, Obregón wants troops concentrated discreetly in Monterrey so they can move if disorder breaks out in Coahuila. Amaro’s no. 2420 acknowledges that number in clear the next day. The reply puts the enciphered word *dos* directly before the clear *regimientos en esta plaza*. This establishes the number of regiments. Neither message reports a departure.

| Catalogue | Table applied | Pairs | Firm cipher words |
|---|---|---:|---:|
| 8436 | OBK- from this order | 127 | 23/23 |
| 8438 | OBK- transferred blind to the reply | 93 | 8/15 |
| 8438 | OBKX fitted using the reply | 93 | 10/15 |

The profile counts the reply once at the fitted reading, giving 33/38 across this key. The three-head stage reads *tengo, para, primer, dos, que, seguridad, objeto, caso*. It leaves six signs uncovered. Fitting X adds *movilización* and the second *para*. Five words still need six substitutions. The clear phrase *Facultarme mas* is awkward. Its precise link with the proposed inspection and departure is uncertain.

[Enrique Arriola’s account](PRIOR_ART.md) appears to describe the order. No first-reading claim is made.

## Sources and texts

The Fideicomiso Archivos Plutarco Elías Calles y Fernando Torreblanca (FAPECFT) holds the originals. The University of New Mexico Libraries (UNM) and partners digitized them. The copies repeat the same typing. The transcription records each numeric body once with the intervening clear text. Dots between pairs are separators.

- [8436](https://econtent.unm.edu/digital/api/collection/fapecft/id/6695/download#page=44) · FAPECFT, Archivo Fernando Torreblanca, Fondo Álvaro Obregón, inventory 786 (1), fols. 38–40, UNM 6695, PDF pp. 44–46, SP.K-131. [Spanish](8436/reading.md) · [English](8436/translation.md) · [Word ledger](8436/words.tsv)

  PDF SHA-256 `87cd8e998e3c30795a946eb00b890e27c1c3a45d83745ed7a3898f751b1cecb2`

- [8438](https://econtent.unm.edu/digital/api/collection/fapecft/id/6696/download#page=4) · FAPECFT, Archivo Fernando Torreblanca, Fondo Álvaro Obregón, inventory 786 (2), fols. 53–55, UNM 6696, PDF pp. 4–6, No. 2420. [Spanish](8438/reading.md) · [English](8438/translation.md) · [Word ledger](8438/words.tsv) · [Strict text](8438/strict.txt)

  PDF SHA-256 `befdd3fad9066d284a9f25b9db3bbc9e0eec3dc5f35fb893575b35f8456123cd`

In each catalogue directory, `transcription.txt` gives the figures and `decryption.tsv` aligns the unedited key output to each numeric line. The Spanish text marks the cipher spans with ⟦ ⟧. Only whole cipher words supplied by the figures count. In the ledger `[x>y]` replaces x by y, `[>i]` supplies a letter and braces flag a doubtful reading. Each affected word counts as one hole. For texts with holes, `strict.txt` replaces each uncertain cipher word by `[…]`.

## Key recovered from ciphertext-only

The [table](key.tsv) uses four forward A–Z alphabets beginning at 01, 27, 53 and 79. Count 00 after 99. At each pair take its zero-based offset in its row and advance that many letters from the row head, wrapping after Z. The label OBKX lists the heads, with a dash for an unobserved row. It is a description of the shifts. No historical keyword is inferred.

At 01, 27 and 53 the order gives O, B and K. For example, `16 57 61` gives *dos* in the reply. Each of the two searches over 17,576 settings, first on 8436 alone and then on 8438 masking row four, selects OBK- uniquely. A separate 456,976-setting fit on the reply selects OBKX. In its last row `00` gives *s*.

“Blind” refers only to applying the three locally fixed heads before fitting the fourth. The numeric reply was already transcribed and had been scored under earlier tables. The local record puts the OBK- calculation before the documented application. There was no public freeze. An earlier unsaved trial cannot be ruled out.

Gemini searched the row shifts with Spanish letter scores trained on Mariano José de Larra. The internal check used a separate implementation and Cyphersolver’s `es-modern` model. [fit.py](fit.py) reproduces the latter search with NumPy. It uses four consecutive letters at a time, restarting at clear spans and masked signs. It reads only the numeric rows. Spanish word breaks, clear text and printed parallels play no part in scoring.

## Transcription doubts

- 39 24 (8436, p. 44, sixth numeric line) - read: 39 24, checked: image, decode, transcription. A missing separator does not change the two digits per sign. The other impressions and second transcription agree.
- 60662 (8438, run 1, pairs 21–22) - read: 60 62, checked: image, decode, transcription. Page 4 gives two pairs. Pages 5–6 show an extra 6 and a stray e after the clear *regimientos*. The last pair 62 still reads *t*, leaving *tviso*.
- 95, 00, 90 and 82 (8438, row four) - read: as typed, checked: image, decode, transcription. The two 00s give *s*, the two 82s *a*, and 90 gives *i*. The 95 gives *n* in *lisnos*. The repeated impressions leave the conflict intact.
- 47 and 23 (8438, run 4), 47 and 49 (run 5) - read: as typed, checked: image, decode, transcription. These give *v*, *k*, *v*, *x*. Repairs are conjectures, including both changes in *revistarlos*.

## Remaining gaps

The run and pair indices below are one-based. A slip with no parallel requires another office copy or an original draft. The repeated impressions cannot establish the intended correction or where an error arose.

- 8438 run 1, pairs 6–11, lisnos → lis[n>t]os - blocker: needs-physical-access. No independent copy settles this repair.
- 8438 run 1, pairs 22–26, tviso → [t>a]viso - blocker: needs-physical-access. No independent copy settles this repair.
- 8438 run 4, pairs 1–11, revisvarkos → revis[v>t]ar[k>l]os - blocker: needs-physical-access. No independent copy settles this repair.
- 8438 run 5, pairs 1–9, exactivud → exacti[v>t]ud - blocker: needs-physical-access. No independent copy settles this repair.
- 8438 run 5, pairs 14–19, sxlida → s[x>a]lida - blocker: needs-physical-access. No independent copy settles this repair.

## Escalation

- [x] siblings — The order and reply identify one another by number and date. The other 1 November order, SP.K-124, uses a different third row and initial heads.
- [x] clear-pages — Screened UNM 6695–6697. Pani and Torreblanca messages have glosses or clear copies in adjoining files. None supplies this text.
- [x] known-keys — Checked earlier Mexican tables and the limits of UNM 7272 p. 3 and Clave Enrique. The Serrano wire [5510](../obregon1923/NOTES.md) uses alphabetic substitution.
- [x] print — Arriola summarizes a matching Amaro order. Neither a draft of 2420 nor a clear parallel for the repairs surfaced. The Amaro office files have not been physically examined. See [the search record](PRIOR_ART.md).
- [x] key-rebuild — Three heads first, then all four on the reply.
- [x] retry — Rechecked the images and replayed every group against the table. The five repairs remain uncertain.

## Reproduction

Run from the repository root with Python 3.10 or later. The model loader can fetch the registered corpus on first use. Validation uses every pair in order, including those in damaged words, with the literal value before editorial changes.

```sh
python targets/amaro1923/fit.py
python targets/amaro1923/replay.py
python docs/_replay.py amaro1923 --check
python docs/_validate.py amaro1923
```

## Credit and AI disclosure

Daniel Bourdeau with Codex identified the sources in [#2206](https://github.com/dbourdeau/cyphersolver/pull/2206). Prabal Gupta and impossiblebearclaw established earlier examples of this family in Mexican telegrams. Craig Vander Galien directed the work and reviewed the reading. Google Gemini transcribed the images and recovered the key. OpenAI Codex reviewed the figures, key and reading internally and prepared the edition and translation. The model review is internal. The maintainer assigns the reading grade.
