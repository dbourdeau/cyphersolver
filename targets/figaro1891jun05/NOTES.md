# Le Figaro, 243S notice of 1891-06-05 (Cat. 6097)

Status: no write-up (read from existing decipherment; Daniel Navarro Leiva's reading of 13 Dec 2026 is the earlier one; read in part, 15 of 19 cipher words exact in replay, 78.95%)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Summary

Cat. 6097 (`18910605-243S.jpg`, SHA-256 `542c71493a1bf46768f8f1d978104b7c6c9c02a22798ad78171c3bf9dc4b52dd`, BnF Gallica `ark:/12148/cb34355551z/date18910605`) is a Le Figaro personal advertisement headed `243S`. [Daniel Navarro Leiva](https://github.com/Dani-Navarr0/Ciphers/blob/a887a4b5f29cdc2423fd65a88972323e50c4b7df/Solved/Le%20Figaro/1876-1900%20simple%20keys/Vendredi%205.6.1891%20-%2018910605-243S.md) published the same table and nearly the same reading on 13 Dec 2026; the contributor's solution of 25 Dec 2026, from the ciphertext alone, is a second one (the earlier reading was not known to the contributor). The cipher is a structured partial substitution mixing late-alphabet vowel letters (`a->w, e->x, i->0/o, o->y/i, u->z`), phonetic consonant pairs on digits `1–9` (`s/z->1/2, m/n->3/4, v/f->5/6, c/q->7/8, l->9`), and unchanged consonants (`b, g, p, r, t`), interspersed with 9 clear French telegraphic abbreviations (`tjrs, espr, btot, ltr, ecrz, nt, vdrs, sovrs, vs`).

> **{243S} [triste] [voyage] {tjrs} peur oubli {espr} {btot} {ltr} brûle [impatience] {ecrz} on veut éviter {nt} [rencontre] ici {vdrs} tant couvrir baisers fous partout quels {sovrs} pensez {vs} souvent.**

## Transcription doubts

- `o` vs `0` (`tro1t`, `o3pw7x`, `7yz5ror` vs `yzb90`, `x50txr`, `070`, `bw01xr1`) - read: both `0` and `o` decode to `i` (handwriting/compositor alternation between zero and lowercase `o` inside cipher words); checked: image, decode, transcription.
- `i` vs `y` (`5iywgx`, `rx47i4tr`, `1iz5x4t` vs `yzb90`, `y4`, `7yz5ror`, `6yz1`, `pwrtyzt`) - read: both `y` and `i` decode to `o`, while `y` in `5iywgx` (`[voyage]`) stands for clear `y` (marked as a hole rather than introducing polyphony); checked: image, decode, transcription.
- `o3pw7x` (6097 w6, `impace`) - read: `[impatience]` (telegraphic truncation after `brûle`, parallel to `trist`, `rencontr`, `espr`, `btot`, `ltr`, `ecrz`, `vdrs`, `sovrs`); `3 = m` is independently locked by the phonetic digit pairing `1/2 = s/z, 3/4 = m/n, 5/6 = v/f, 7/8 = c/q, 9 = l`.

- `6` (6097 w15, `6yz1`) - read: `fous`; checked: image, decode. The sign is used once. Navarro Leiva reads `vous`, with 6 as a second sign for V; F rests on the digit pairs (5/6 = v/f) only. `3 = m` and `2 = z` are also used once each.

## Remaining gaps

- too-short: 3 telegraphic truncations (`[triste]`, `[impatience]`, `[rencontre]`) and 1 clear-`y` word (`[voyage]`); plaintext letters `d, h, j, k, w, x` do not occur in the cipher words of this single notice.

## Escalation

- [x] print: checked Didier Müller's public BnF Gallica crop `18910605-243S.jpg` sign by sign.
- [x] known-keys: checked all 94 existing `targets/figaro*/key.tsv` tables in `origin/main` (no match; new key).
- [x] siblings: searched `origin/main` and GitHub PRs for `243S`, `6097`, and `18910605` (0 hits). The maintainers' review found the notice in Navarro Leiva's repository.
- [n/a] clear-pages: short newspaper classified notice with no clear companion.
