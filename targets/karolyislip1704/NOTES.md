# A slip in cipher in Bercsényi's letter to Károlyi, July 1704 (MNL OL P 396, series 1, no. 379)

Status: read (2 Jan 2027). 14 of 18 words (77.8%), strict count; all 78 signs have a value. Two of the four open words have a probable sense. Key recovered from the ciphertext alone. Key state: recovered, but the order of five extra signs is not certain.

Contributed by Gábor Gyurák, https://doi.org/10.5281/zenodo.25902346 (CC BY 4.0), [issue #6207](https://github.com/dbourdeau/cyphersolver/issues/6207). Page: [karolyi1705](https://cyphersolver.com/karolyi1705.html), with the other texts of the same archive.

## The text

National Archives of Hungary, MNL OL, P 396 (Károlyi family), series 1, no. 379: a small slip of three lines, enclosed in no. 378 (Bercsényi to Károlyi, 14 July 1704). The writer is not known. The image is on eleveltar.hu (`HU_MNL_OL_W_287_P_396_1_00379_1`), which answers only connections from Hungary. We did not see it. It may not be shown without the archive's permission.

**It is a message, not a key.** The archive's catalogue calls it a cipher key of 4 July 1704, and our own lists copied that.

> Ő kigyelme [o] {ideig ő} adja ki a parolát addig, míg oda megyek Forgácsnak; ne kérje tőlem vaktában.

> His lordship [o] {himself, for the time being,} should give out the password until I go there to Forgách; let him not ask it of me blindly.

Forgách is Simon Forgách, another general of Rákóczi.

## The key

A shift of 5 on a ring of 29 signs: the 24 letters, then ï ë ö ü ß. All 78 signs decode by this one rule. **The order of the five extra signs is not certain**: other orders give nearly the same text.

## Count

The cipher has no word division. In the contributor's second division the text has 18 words. Open, and counted as holes:

- *kïgem*: a short or faulty form of *kigyelme* (his lordship);
- *o*: one letter, no sense found;
- *idoïgh*: probably *időig*, today *ideig* (for a time);
- *eo*: probably an old spelling of *ő* (he).

14 of 18 words. With the two probable words it would be 16 of 18. The first version of the issue divided the start as *oido ïgh eo*; the count is the same, and the signs are the same.

## Earlier work

Kálmán Thaly printed the text without a solution (*Rákóczi Tár* II, Pest 1868, p. 87). Benedek Láng's repertory (2015) is cited by the contributor, who says that it marks no. 379 as undeciphered. The contributor found no earlier solution and does not claim to be the first. Not seen by the contributor or by us: Zoltán Révay's books of 1974 and 1978. We did not see Thaly's print either.

## Transcription doubts

- `u` (the 26th sign, *parolat*) - read: p; checked: image (by the contributor), decode; n and u look alike, and Thaly prints n.
- `x` (*forgacsnak*) - read: r; checked: image (by the contributor), decode; blotted.

In this hand c and e, n and u, and r, t and v look alike. The contributor settled several of them with the shift already known; the first raw copy gave 5 as the best shift too.

We did not compare the transcription with the image.

## Verification

- `python docs/_replay.py karolyislip1704 --check` reproduces.
- `docs/_validate.py` (our test): too short to judge.
- The contributor's `verify.py` was read, not run. Its score tests (no shift of 1,000 shuffled texts scored as well) are the contributor's, not checked.
- No person who knows the Hungarian of the time has checked the reading, as far as we know.

## Remaining gaps

- *kïgem*, *o*, *idoïgh*, *eo* (signs 2-15) - blocker: too-short; they decode, but the sense is not certain. A reader of the Hungarian of the time may settle them.
- the order of ï ë ö ü ß in the key - blocker: too-short; the slip has too few of them.

## Escalation

- [x] siblings: nos. 378, 699 and 9250 have keys of their own
- [n/a] clear-pages: no clear copy is known
- [x] known-keys: the shifts of 13 and 14 of no. 378 use another alphabet
- [x] print: Thaly 1868 prints the slip unsolved (by the contributor)
- [x] key-rebuild: one rule gives all 78 signs
- [x] retry: the contributor divided the start again after the review
