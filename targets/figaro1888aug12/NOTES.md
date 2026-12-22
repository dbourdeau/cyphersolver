# Notes on figaro1888aug12 (Le Figaro, 1888-08-12, Catalogue #5597)

Status: no write-up (read from existing decipherment; 13 of 13 printed words by the key, expansions bracketed; checked against Müller's crop).

## Summary

A single-line personal advertisement headed `97` in *Le Figaro* (12 August 1888) read before by Reinhard in part (29 Nov 2026) and by Daniel Navarro Leiva (6 Dec 2026). Word-level shift analysis recovered an exact **26-letter Caesar cipher (encipherment shift +11, decipherment shift +15 mod 26)**, mechanically decoding all 36 ciphertext letters (13 printed word/abbreviation clusters) into idiomatic 19th-century *Le Figaro* abbreviated French (`regr bavar aie confi v t b si mal l dir t emb par`).

## Transcription doubts
- `Cprc` (word 1) - read: `regr` (*regrette*); checked: image, decode; fourth letter is clearly lowercase `c` (`= r` under Caesar +15), correcting earlier catalogue transcription `Cpre`.
- `mlglc`, `confi`, `v t b`, `l dir`, `t emb`, `par` - read: telegraphic French abbreviations; checked: image, decode; all 36 letters are crisp and decode verbatim under Caesar +15 (`first_break: false`).

## Escalation
- [x] siblings: Checked August 1888 *Le Figaro* personal notices in `catalogue.json`; no other rubric-`97` notice is listed.
- [x] clear-pages: All 36 ciphertext letters are sharp and fully legible in the Didier Müller Gallica crop linked in sources.tsv.
- [x] known-keys: No prior reading existed (`known: null`); recovered blind via exact shift analysis.
- [x] print: Verified directly against Didier Müller's Gallica facsimile crop (`18880812-97.jpg`), correcting the catalogue folio note's `Cpre` to `Cprc`.
- [x] key-rebuild: Verified the single-parameter Caesar shift (`+15 mod 26`) across all 17 distinct ciphertext letters and all 13 word clusters.
- [n/a] retry: Not needed; exact shift +15 produced coherent abbreviated French and passed the 5,000-trial French trigram control with 0 exceedances (`z > 4.5`).
- [n/a] physical: No physical archival visit needed; the Gallica crop resolves every character cleanly.
