# Le Matin, Petite correspondance, "M. M." / "M." notices, 13 and 19 January 1895 (catalogues 9646, 9647)

Status: no write-up (duplicate of lematin1895m, which has the page; 15 Dec 2026). The same two notices, key and transcription; kept for the contributor's separate solution (PR #2301, minimumnz).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Status: read in part (14 Dec 2026). Key recovered from ciphertext-only; key state: recovered (monoalphabetic substitution with `x`/`z` both mapping to *u*, 19 active cipher letters).

Two consecutive personal notices in the *Petite correspondance* column of *Le Matin* (Paris), p. 4, col. 1 (bottom-left):
- **13 January 1895 (catalogue 9646)**: Gallica [bpt6k556120v](https://gallica.bnf.fr/ark:/12148/bpt6k556120v), view f4 (`openapi.bnf.fr` IIIF).
- **19 January 1895 (catalogue 9647)**: Gallica [bpt6k5561264](https://gallica.bnf.fr/ark:/12148/bpt6k5561264), view f4 (`openapi.bnf.fr` IIIF).

Public BnF IIIF views consulted; no ordered reproductions or private agreements were involved; no scans are committed.

## Texts and readings

- **13 January 1895 (catalogue 9646)**: 25 cipher words (110 letters), 21 verbatim under `key.tsv` (**84.0%**; 4 holes: `re[ç]u`, `lett[r]es`, `lett[r]e`, `a[d]orée`).
  > M. M. J'ai re[ç]u tes 2 lett[r]es et écrit dans numéro du 2 janvier. J'attendais moi-même nouvelle lett[r]e avec fièvre. Je suis toujours tout à toi, a[d]orée.
- **19 January 1895 (catalogue 9647)**: 27 cipher words (109 letters), 23 verbatim under `key.tsv` (**85.2%**; 4 holes: `nu[m]éros`, `lett[r]e`, `diman[c]he`, `vo[i]r`).
  > M. Es-tu malade ? As-tu lu nu[m]éros 3 et 13 janvier et lett[r]e de lundi au Président ? Je lui écris encore aujourd'hui. J'irai diman[c]he te vo[i]r. Je t'aime.

Combined: 44 of 52 cipher words verbatim (84.6%), 217 of 219 cipher letters mapped by `key.tsv` (two single-occurrence typesetting slips `u` in `sufjee` and `q` in `pfqj` are left unassigned). Both notices build 100% coherent French sentences; they are classed **read in part** because each notice has 4 word-level holes (above the 95% read bar and the 2-hole short-text floor).

## System and key

Simple monoalphabetic substitution (`key.tsv`, 19 cipher letters for 18 plaintext letters), with word division, punctuation, capitals, headings (`M. M.`, `M.`), and Arabic numerals (`2`, `3`, `13`) kept in clear; apostrophes and accents are omitted in the cipher. Plaintext `u` is printed as `x` six times and `z` once (`jebz`) on 13 Jan, and as `z` all eight times on 19 Jan (likely cursive `z`/`x` variation between the two compositors, or a homophone for `u`).

| Plain | a | c | d | e | f | h | i | j | l | m | n | o | p | r | s | t | u | v |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | s | h | n | e | g | b | l | o | k | r | a | f | d | j | v | y | x, z | p |

The writer omits `j` (*r*) in `keyyev` (*lettres*) and `keyye` (*lettre*, twice across both issues) consistently. Five single-letter printing/handwriting slips appear in the newspaper type: `b` for `h` (*c*/*ç*) in `jebz`, turned `n` -> `u` in `sufjee` (*adorée*), `k` for `r` (*m*) in `azkejfv` (*numéros*), `n` for `h` (*c*) in `nlrsanbe` (*dimanche*), and `q` for `l` (*i*) in `pfqj` (*voir*).

## How the key was found

1. `Oe yslre.` closing the 19 Jan notice matches *Je t'aime* (`o=j, e=e, y=t, s=a, l=i, r=m`).
2. `osaplej` following dates `2` (13 Jan) and `3 ey 13` (19 Jan) matches *janvier* (`a=n, p=v, j=r`).
3. Substituting those 9 letters into 13 Jan immediately exposes `J'ai re_u tes 2 _ettes et e_rit _ans _umero _u 2 janvier`, yielding the remaining 10 cipher letters (`n=d, x/z=u, f=o, h=c, k=l, v=s, g=f, d=p, b=h`).

No plaintext and no existing key was used (ciphertext-only break).

## Verification

- **Statistical validation (`python3 docs/_validate.py lematin1895mm`)**: 217 mapped tokens, 19 types (11.42 tokens/type), model `fr-modern`: reading `-2.189` per letter vs. random keys `-6.615` (sd `0.645`, max `-5.078`, **z = 6.9**, p = 0.005, n = 200) and shuffled refit `-3.839` (sd `0.117`, max `-3.675`, **z = 14.1**). An independent random-start annealer on the real text reaches `-2.189`. **Verdict: pass.**
- **Key replay (`python3 docs/_replay.py lematin1895mm`)**: reproduces every mechanical letter and isolates only the 8 marked slips.

## Transcription doubts

- `yfxofxjv` (1895-01-13, line 3) - read: `yfxofxjv` (*toujours*); checked: image (3× zoom of BnF IIIF crop), decode; letter 6 is an `x` identical to letter 3 (`x`), not `s`.
- `keyyev` / `keyye` (1895-01-13 lines 1 & 3; 1895-01-19 line 2) - read: `keyyev`, `keyye` (5/6 letters, no `j`); checked: image (3× zoom), decode; printed without `j` (*r*) in all three places.
- `jebz` (1895-01-13, line 1) - read: `jebz`; checked: image (3× zoom), decode; clearly printed `b` and `z`, where `h` (*c*/*ç*) is wanted for *reçu* (`b` = *h* on 19 Jan).
- `sufjee` (1895-01-13, line 4) - read: `sufjee`; checked: image (3× zoom), decode; clearly printed `u` (turned `n` = *d*) for *adorée*.
- `azkejfv` (1895-01-19, line 1) - read: `azkejfv`; checked: image (3× zoom), decode; clearly printed `k` (*l*) where `r` (*m*) is wanted for *numéros*.
- `nlrsanbe` (1895-01-19, line 3) - read: `nlrsanbe`; checked: image (3× zoom), decode; clearly printed `n` (*d*) where `h` (*c*) is wanted for *dimanche*.
- `pfqj` (1895-01-19, line 3) - read: `pfqj`; checked: image (3× zoom), decode; clearly printed `q` where `l` (*i*) is wanted for *voir*.

## Prior art

Catalogue vetting (13 Dec 2026) found no match in DECODE, Cryptiana, Lasry's keys, HistoCrypt, or Cryptologia. No reading accompanies either notice in the BnF Europeana OCR export. `prior_solution` is `"unknown"`.

## Remaining gaps

- 8 printed/writer slips across the two notices (`re[ç]u`, `lett[r]es`, `lett[r]e` ×2, `a[d]orée`, `nu[m]éros`, `diman[c]he`, `vo[i]r`) - blocker: too-short; each notice has fewer than 40 words, so the slips cannot be separated from the text by statistics alone (the print is legible: the slips are in the newspaper type itself, confirmed on 3× zooms of the Gallica facsimiles, so no better scan removes them).
- Referenced earlier issues of *Le Matin* (2 January and 3 January 1895) - blocker: not-attempted; not in the catalogue and not yet checked on Gallica.

## Escalation

- [x] siblings: 13 Jan (9646) and 19 Jan (9647) share the same key and were solved together; 2 Jan and 3 Jan issues referenced in the texts are not yet checked
- [x] clear-pages: clear headings (`M. M.`, `M.`) and dates (`2`, `3`, `13`) supplied context
- [n/a] known-keys: none needed; key recovered ciphertext-only
- [x] print: both notices transcribed directly from 3× zooms of the Gallica facsimiles
- [n/a] key-rebuild: all 19 active cipher letters recovered and statistically validated (`z = 6.9` / `14.1`, `verdict: pass`)
- [n/a] retry: all 8 slips verified in the printed type on 3× zooms
