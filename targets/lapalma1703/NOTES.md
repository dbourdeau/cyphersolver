# Willem de la Palma, Elmina, to the Chamber of Amsterdam of the West India Company: three letters in cipher, January to April 1703

Nationaal Archief (The Hague), NL-HaNA 1.05.01.02 (Second West India Company), inv. 484: letters of 16 January (scans 226-227), 8 March (228-229) and 23 April 1703 (230-231). Willem de la Palma was director-general on the Gold Coast.

**Already read at the time; no first reading is claimed.** Every line of cipher has its decipherment written under it, in a hand of the time. The letters of 16 January and 23 April also exist in clear, in the copies of the Chamber of Zeeland (inv. 1284, scans 5 and 6-7). This folder adds the key, which we did not find anywhere, and the transcription. The letter of 10 October 1703 (scan 232) is wholly in clear.

## System

Simple substitution, letter by letter, into letters and figures of an ordinary hand, so that a line looks like writing. Words are divided. Numbers stand in clear. No code words were seen.

- Two signs each for *e* (q, v), *a* (%, u) and *n* (x, long s); two for *i/j/y* (w, b), where w is mostly *i* and *j*, and b mostly *y* and *i*.
- One sign, g, for *u*, *v* and *q*.
- Some signs are swapped letters: p = g and 8 = p; k = s, s = d and d = h; e = t, t = o, o = m; l = r and 6 = l.
- *x* is a short stroke with one dot (i), seen three times: *expeditie*, and *protexie* twice.

`key.tsv` has each value with its counts.

## Tests: two passes, both below the criterion

Key taken by a script from letter 1 alone, frozen, then run once on letter 3 and compared with the Zeeland copy, which is separate from the interlinear text. Criteria fixed before each pass: 0.85, and 0.30 above the best of 2,000 keys with shuffled values.

| | images | letter 3 | best control | result |
|---|---|---|---|---|
| first pass | 1,100 pixels a double page | **0.808** | 0.344 | **not passed** |
| second pass | 5,000 pixels a double page | **0.847** (0.8466) | 0.332 | **not passed** |

Both passes meet the margin over the controls and miss 0.85. The second pass is not a fresh test: letter 3 had been used once, and the main agent knew the key and the text. Its copyists were new and had seen neither. Its protocol was hashed before the new copies were made (locally; nothing was registered outside the machine).

Reported without a criterion, second pass: the first blind copy alone 0.839, the second alone 0.859; key of letter 1 on letter 2 against its interlinear text 0.893 (best of 200 controls 0.316; first pass 0.740).

Where the points go in the second pass, seen after the fact:

- The third copyist wrote gv5 for gvs in the short title. The frozen script takes the title out only when it is spelt gvs, so it stayed in. Taking it out would give 0.864. This is not a test result.
- Many lines of scan 230 lose their last letters or words in the worn edge, and the Zeeland copy spells and words some passages differently (*verwagte* for *verwachten*, *zon* for *son*).

## Check of the key

- **c = w.** The first pass gave c = *t* by its frozen rule and we corrected it by hand. In the second pass the same rule gives *w* without help: 33 of 37 signs in letter 1, 81 of 89 in the three letters.
- The other values of the first table are all confirmed by the new copies.
- **i = x** is new. In the second pass the frozen rule gave it *s*, from four signs of which three are not this sign (a double k written close, twice, and a capital). It rests on three words.
- b and 6 are the weak pair: b stands for *y* or *i* in 101 of 130, and nearly all the rest are 6 (*l*) copied as b.
- In line A4.01 the cipher has c where z is expected, in *Abraham* and *November*. We take it for a slip of the cipher clerk.
- The decipherment sometimes departs from the cipher: line C2.19 has *hebben* where the clerk wrote *hadden*.

## Copies

- All copies were made by Claude Opus agents. No person has checked them.
- Second pass: two agents copied the cipher from strips of the full-size scans with the interlinear text cut off or painted out, and a sheet of single signs from letter 1 labelled by shape. They agree on 94.9% of signs (68% in the first pass); 6/b makes most of the difference. A third agent settled the differences from the same strips. None had the key, the clear text or the first copies. Scraps of ordinary writing remained at the edges of some strips; the copyists report that they left them out.
- The main agent cut the strips and made the sheet, and knew the key.
- `transcription.txt` is not the copy that was tested. It is the third copy with changes made after the test, with the clear text known: 27 signs taken from one of the two other blind copies where the clear text supports it (13 in letter 1, 8 in letter 2, 6 in letter 3), 6 more places set from the image, the short title spelt one way (all in `verification/passe2/corrections.tsv`), and five numbers in clear put in brackets. `decryption.txt` is the output of `key.tsv` on this corrected transcription, not on the blind copy; the score 0.847 belongs to the copy before the changes (`verification/passe2/lecteurs/y3`).
- Interlinear text of letters 1 and 2: two copies in the first pass (49 words of about 835 differed, most of them left open by one agent), then read again by the main agent on the full-size scans.
- The Zeeland copy was transcribed by one agent and compared with the image by the main agent, at 1,100 pixels; it was not redone.
- The opening formulas, the closings of letters 2 and 3 and the marginal summaries were not copied from the cipher.

The files as they were frozen are in `verification/` (protocols in French): the first pass in `travail/` and `lecteurs/`, the second in `passe2/`.

## A paragraph of 31 August 1704 (added 26 December 2026)

**Already read at the time.** De la Palma's letter of the last day of August 1704 to the Presiding Chamber of Amsterdam (inv. 484, scans 258-266) has one paragraph in this cipher, on scan 260 left. The words stand under it in a hand of the time. The same paragraph is in clear in the sister letter of the same date (inv. 917, scan 226 left), where the clerk noted in the margin: "Dese periode is in d'origineele missive in caracters gest[elt]". Neither page is cited elsewhere in this repository.

The key of this folder reads it without any change: **57 of 58 cipher words** (268 signs). In the last one, *en*, the clerk wrote the sign for *t* instead of a sign for *e*. This confirms the key sixteen months after the three letters; it is not a new solution.

The clear copy is worded a little differently: *possideren* for *possideerde*, *werden* for *waren*, and at the end *geinvadeert* (invaded) for *geenporteert* (carried off).

The paragraph says that the coast was held with 105 men in eleven forts, without provisions or ammunition, "with not so much as a flag halyard in the store". The words around it, in clear, do not say why this one paragraph was put in cipher.

The files are in `addition_2026-12-26/`; `decrypt.py` there gives the output of the key and the count. Two AI agents copied the signs, the second without the key or the first copy, and they agree on all 268. No person has checked them.

## Transcription doubts

- 6 or b, 5 or s (throughout) - read: as in transcription.txt, `?` where a copyist marked it; checked: image, decode; not settled sign by sign.
- Letter 1, line A1.04 - read: Peck; checked: image, decode; the cipher has 8q35 (*peck*), the clerk's word looks like *Peek*.
- Letter 1, line A1.15 - read: Klyne Amasone; checked: image, decode; name of an interloper, not identified.
- Letter 2, line C1.18 - read: [?oliphants]; checked: image; both cipher and clerk have only a barred O before *tanden*.
- Letter 2, line C2.09 - read: [?on]; checked: image, decode; the cipher has *on ontfangen*, perhaps a repeated syllable.
- Letter 2, line C3.07 - read: Weeteringe; checked: image, decode; the cipher spells it out, the clerk's word looks like *Wetsringe*.
- Letter 2, lines C3.14-C3.15 - read: [?segen] en gelukken [... 2]; checked: image; words added in the margin run into the edge.
- 31 August 1704, line D1.06, *god* - read: s (d); checked: image, decode; the last sign is written over another.
- 31 August 1704, line D1.07 - read: tn; checked: image, decode; the first sign is a clear e, which stands for *t*; *en* needs q or v: a slip of the cipher clerk.

## Prior art, 25 December 2026

- This repository at 42676d5c4db, its issues and pull requests: nothing for Elmina, Palma (only the Portuguese expedition of 1916-17), WIC, 1.05.01.02 or Guinea 1703.
- DECODE, public search of the records on 25 December 2026: nothing for Elmina, Palma, Guinea or Gold Coast that concerns these letters. This is metadata only.
- Web searches: nothing on a cipher of Elmina.
- **Not consulted:** Albert van Dantzig, *The Dutch and the Guinea Coast 1674-1742* and his other source editions, which use De la Palma's letters of these years and may print or translate these; Cryptiana.

## Remaining gaps

- A letter of director-general Adriaan Schoonheit of 21 February 1710, "mostly in Caracters", could not be read by the Company (resolutions, inv. 55, scans 124-128). Neither the original nor its duplicate has been located. If it uses this alphabet, this key should read it. We have not seen it. An earlier version of this file also named a letter of 21 February 1705: that was a misreading of the same date.

Photographs: Nationaal Archief. No image is copied here.
