# Protocol, 24 Dec 2026: is the first Höpken-Carlson code of 1735-38 (R0003581) the code of 1739 (R0003582)?

Written and hashed before any count. Everything comes from files already in the repository or in open PR #3553; no image is opened.
Already seen by us before writing: the NOTES of both folders (58 of 122 the same), the first lines of the tables, and that 1684 is
"alliance" in hopken1739/key.tsv and in PR #3553. So 1684 alone proves nothing new here.

## Tables
- K35 = hopken1735/contributor_kvant/nyckel_full.tsv (Kvant, glosses of R0003581), without empty and <NULL> values.
- K35+ = K35 with the 101 values of PR #3553 (KubaFracek, glosses of 173R-177L and 334R-356 of R0003581) put over it.
- G39 = values shown by a gloss of R0003582 only: (1) hopken1739 addendum_2026-12-21_williams/key_final.tsv rows whose source is
  "gloss 248R-253R"; else (2) prabal_addendum/key_swedish.tsv, tier swedish_gloss, not carried over; else (3)
  addendum_2026-12-02/key_corrected.tsv without [?] and unresolved. Left out: Williams rows "K" (pooled with R0003581) and bare_inferred.

## Folding
strict: lower case, accents and underscores off, u=v=w. loose: strict, and y=j=i, c=q=k, z=s, doubled letters as one.
Classes for two values: same (loose), nested (one contains the other, loose), different.

## Measures
M1. Codes in both tables: same / nested / different for K35 x G39 and for K35+ x G39; the same split for the changed codes and the new
codes of #3553. Control: values of G39 permuted among its codes, 1,000 times, seed 1.
M2 (main). G39 alone, which never saw R0003581, applied to the words of gloss_compare.tsv of #3553 (groups of the blind transcription
against the period gloss; words whose gloss is "-" left out). A word is exact when the joined values of its groups equal the gloss (loose);
letters written behind a group (+x) are added; a group without a value makes the word not exact. Same count for K35, and for K35+ (fitted
on these pages, so no test). Control: values of G39 permuted, 1,000 times, seed 1.

## Decision, fixed now
"One code" is supported if M2 exact >= 50% of the glossed words and >= best shuffle + 30 points, AND M1 same (K35+ x G39) >= 80%.
Anything else is reported as not shown. All "different" codes of M1 are listed whatever the result.
