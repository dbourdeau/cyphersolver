# Letter signed Camus, Bordeaux, February 1584 (lead 11374): key from the margin

Status: already solved. The text was deciphered in the margin at the time; the key is the contribution.

Contributed by Brice Dudout with Claude Opus 5.6, 22 December 2026. **No person has checked it.** No `reading_review` is recorded.

## Source and correction

BnF, Français 15567, [Gallica btv1b90639282, view 106](https://gallica.bnf.fr/ark:/12148/btv1b90639282/f106.item), a verso facing f. 100. Three lines of drawn signs in a letter otherwise in clear. The signature reads *Camus*. He may be Claude Camus de Pontcarré, who writes in [camus1586](../camus1586/NOTES.md); we have not verified this.

The note in the left margin **is the decipherment**. It matches the cipher lines word for word:

> Mais ie croy que ce ne soit leur intention, ains ay peur qu'elle ne soit pire que ne la pensons.

The margin has "q[ue]lle", not "que ce" (issue #3824; seen on the image in the review of 25 December 2026).

The vetting of 20 December in leads.json calls it "a clear annotation, not a decipherment", while the status line of the same record says it looks like one. The status line is right.

## Key

17 forms, 68 signs ([key.tsv](key.tsv)): 14 letters, one of them (*n*) with two signs, one sign for *ll* and one for *que*. `python3 targets/camus1584/replay.py` decodes the lines. 19 of 20 words agree with the margin (*qu'elle* counted as one). That is agreement of the pair with itself, not a test.

**Another table tried.** Tomokiyo's table for Matignon's Cipher-1 (Cryptiana, henryiii page), applied by shape, scores 0.740 against the margin; the best of 5,000 shuffles scores 0.411. The preset bar was 0.85, so the table is **not validated** here, though some signs do agree. The margin had been read before this test, and the hashes stayed on this machine ([work/PREREG.md](work/PREREG.md), in French). The charts for Aubeterre and for Camus 1586 were compared by eye only.

**It is Matignon's Cipher-1 after all, by issue #3824.** Jacob Houtrouw set the 17 signs beside Matignon's memoir of 10 January 1584 on f. 24 of the same volume (view 29), which has the values written over the signs, and found every value of this letter there; *n* and *p* are drawn a little differently. In the review of 25 December 2026 one word of f. 24, "voleries", was looked at: the crossed p has "ll" over it, as here. The other signs were not looked at. The key is then that of [matignon1584c1](../matignon1584c1/NOTES.md).

## Prior work

- **DECODE**, 22 December 2026: "Francais 15567" and "Camus", no record.
- **Cryptiana**, 22 December 2026: henryiii.htm describes related ciphers and gives no reading of this leaf; GL.htm has no match.
- **HCPortal register**, 22 December 2026: no match for "15567" or "Camus".
- **leads.json**, 22 December 2026: lead 11374, partly read, with the contradiction described above.

## Transcription doubts

- third word (SQ F AT NN OM) - read: *crons*; the margin has *croy*. *Crois* would need the sign for *i* in place of NN; not settled; checked: image, decode

## Remaining gaps

- The third word - blocker: workable.
- Letters that do not occur in 68 signs - blocker: too-short.

## Escalation

- [ ] siblings - other cipher leaves of fr. 15567 have not been tried with this key
- [x] clear-pages - margin note read; the clear body of the letter is not transcribed
- [x] known-keys - Matignon's Cipher-1 tested, not validated; two others by eye only
- [x] print - no edition searched beyond the vetting of 20 December
- [x] key-rebuild - done from the pair
- [x] retry - n/a

## Next

Try key.tsv on other leaves of fr. 15567 in similar signs.

Prepared with Claude agents, for Brice Dudout.
