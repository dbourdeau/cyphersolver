# Notes on figaro1882jul22 (Le Figaro, 1882-07-22, Catalogue #5742)

## Summary

Two uninterrupted mixed-character lines in *Le Figaro* (22 July 1882), using the 1882 *L. R. G.* digit-substitution family (`0=l, 1=t, 2=i, 3=s, 4=a, 5=n, 6=e, 7=r, 8=u, 9=o`, matching `targets/figaro1882jul14` and `targets/figaro1882jul18` from the same month, with remaining French consonants left in clear). The drop-cap `3` (`= s`) is the initial letter of *Serais*. All 77 signs decode cleanly into 16 French words.

## Transcription doubts

- `25282616` (Line 1): Prints digit `2` (`= i`) where French orthography requires lowercase `q`, yielding `iniuiete` literally for *inquiète*. Marked `[inquiete]` in `reading.md` without modifying `key.tsv` (parallel to the `9` for `q` misprint in sibling `targets/figaro1882jul18`).
- `3` (Line 1 drop-cap): Large display numeral `3` (`= s`) begins the first word *Serais* (`3 6 7 4 2 3`).

## Escalation

- **siblings**: Direct sibling of `targets/figaro1882jul14` (#5740, 14 July 1882) and `targets/figaro1882jul18` (#5741, 18 July 1882), all sharing the identical 1882 `8=u, 9=o` variant of the *L. R. G.* key.
- **clear-pages**: All 77 printed signs are sharp and unambiguous in `Didier Müller Gallica crop 18820722.jpg (see sources.tsv)`.
- **known-keys**: Applied the 1882 *L. R. G.* digit-substitution key; matches the prior proposed reading by Daniel Navarro Leiva (`Samedi 22.7.1882 - 18820722.md`).
- **print**: Verified against Didier Müller's Gallica facsimile crop (`18820722.jpg`); documented `25282616` (`iniuiete` -> *inquiète*).
- **key-rebuild**: Verified every digit and consonant independently without overfitting.
- **retry**: Not needed; first-pass application decoded all 16 words cleanly.
- **physical**: No physical archival visit needed; the Gallica crop resolves every character.
