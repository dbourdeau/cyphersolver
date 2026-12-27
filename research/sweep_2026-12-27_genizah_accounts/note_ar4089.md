# T-S Ar.40.89 (PGP 21053): a page of Coptic numerals, probably bale weights, not a cipher

Looked at 27 Dec 2026 because a viewer flagged a full page of about 16 lines (some 240 signs) with no names or amounts beside them.

- Sheet from a notebook. The other pages are plain Arabic accounts of payments in dinars. The heading over the signs may contain
  *al-quṭn*, "the cotton" (uncertain; the rest is not made out). Read by a model from the photograph; an Arabist should confirm.
- The last line is short on the right, so the signs run left to right, as numerals do.
- First idea: Arabic letters, one sign each. The commonest sign (S-curve, 52 of 240) looked like alif and the tall L (36) like lam, with "S L" the
  commonest pair. The solver (5-letter model from the Princeton transcriptions) gave no words. The idea also fails on "la": L comes before S once, doubtfully.
- Second idea: numbers. Tall L = 10 and N = 50 are followed by units, never by the S-curve; units are. Between two S-curves, 20 of 39 stretches have the
  form "number under 1,000 with its tens and units in order, then one digit". With the other signs shuffled the mean is 12 (p = 0.0008, `scripts/ar4089_number_test.py`).
  The pattern was chosen after looking at the page, so the p-value overstates the case. It suits "5 (hundredweight) 18, 7 (hundredweight) 52 ...", the S-curve being the sign for the hundredweight or for 100.
- Open: the values of the rarer signs, and about half of the stretches, which do not fit the pattern as transcribed.

Transcription (own labels): `scripts/ar4089_transcription.py`. Verdict: probably not a cipher; no row.

## A second sheet of the same kind: T-S Ar.34.220 (PGP 34230)

About 12 lines (over 120 signs) with the same signs, in two columns, among struck-out Arabic entries. The line over the right column seems to begin
*mā wuzina* or *wazn* ("what was weighed") with a name and *awwal Ramaḍān*, "the first of Ramadan" (read by a model, for an Arabist to confirm). The signs
are therefore most likely a list of weights, and that supports the same reading for T-S Ar.40.89. Not a cipher; no row.
