# andre1874journal1901: Le Journal personal notices headed 1874. and signed André, July 1901 (two notices)

Status: **read**
Key state: recovered

Not in the catalogue. Previously listed as an unread lead in `research/french_papers_2026-12-29/candidates.json` (issue #4886). *Le Journal* (Paris), *Petite Correspondance*, BnF JOD-220. No archival scan is redistributed here.

- 13 July 1901, p. 8, [bpt6k7624127n](https://gallica.bnf.fr/ark:/12148/bpt6k7624127n/f8.item): 11 of 12 cipher words exact (1 doubled-letter misprint *gblcbbt* -> *revieen* for *reviens*), read
- 28 July 1901, p. 6, [bpt6k7624142b](https://gallica.bnf.fr/ark:/12148/bpt6k7624142b/f6.item): 18 of 18 cipher words exact, read

29 of 30 cipher words read verbatim from the recovered key (96.7%), 0 unmarked diffs. Method: key recovered from ciphertext-only (`first_break: true`).

## Found before

No earlier reading was found in this repository, on Didier Müller's *Le Figaro* list, or on the web. The two notices were first logged as unread in Bryce Adams's sweep of French newspapers (`research/french_papers_2026-12-29/candidates.json`, issue #4886), where it was hypothesized that the high frequency of `b` (27%) might indicate a polyphonic vowel sign. Visual inspection of the BnF scans and ciphertext-only simulated annealing show instead that the cipher is a strict 1-to-1 monoalphabetic substitution in which `b` stands solely for French `e` (30 of 110 letters = 27.3%) and the writer uses phonetic French spelling omitting silent final letters and doubled consonants (*mignone*, *soufre*, *doner*, *levre*, *tou*, *pense*, *von*, *ver*, *e*, *teme*, *bel*, *cheri*, *ecri*, *revi.*, *vit*, *membrase*).

## The key

Strict 20-letter 1-to-1 monoalphabetic substitution (`key.json`):

```
Plain:  a b c d e f g h i j l m n o p r s t u v
Cipher: f i z m b k r h c v u e t y q g p d a l
```

Six plaintext letters (`k, q, w, x, y, z`) do not occur in the two notices.

## Why the key is right

- **Joint key across both notices:** One 20-letter 1-to-1 monoalphabetic bijection recovered from the two notices together (110 ciphertext letters across 30 words, 16 symbols shared between both notices and 4 additional symbols `h, i, q, z` in the 28 July notice) decodes 29 of 30 cipher words verbatim (96.7%) into connected phonetic French, with one doubled-letter misprint (*gblcbbt* -> *revieen*).
- **Control 1 (2,000 random 20-letter bijections on frozen repo French LMs):**
  - `fr-modern.o4.ns`: real = `-2.2842`, random = `-8.0974 ± 0.9273`, `z = +6.27`, `0/2,000` beats.
  - `fr-modern.o5.sp`: real = `-2.4700`, random = `-9.0496 ± 0.8588`, `z = +7.66`, `0/2,000` beats.
- **Control 2 (25 matched synthetic gibberish ciphertexts with identical word lengths and symbol frequency distribution, solved by the same SA optimizer on `fr-modern.o5.sp`):**
  - `fr-modern.o5.sp`: real = `-2.4700`, synthetic SA mean = `-4.7230 ± 0.2062` (max `-4.3657`), `z = +10.93`, `0/25` beats.

## Scan verification and transcription corrections

Both notices were visually verified at 3x zoom against the native full-resolution BnF Gallica IIIF page images (`bpt6k7624127n/f8` and `bpt6k7624142b/f6`). Two corrections were made to the preliminary transcription in `research/french_papers_2026-12-29/candidates.json` (which noted that 13 July 1901 had not yet been checked against the BnF scan):

- 13 July 1901: `dyo` -> `dyc` (clearly printed `c`, decoding to *toi* in *et soufre de toi*).
- 28 July 1901: trailing stop after `ebeigfpb` is a comma (`ebeigfpb,`), not a period.

## Transcription doubts

- `dyc` (13 July) - read: dyc, where the first copy (issue #4886) had `dyo`; checked: image, decode; the contributor's reading at 3x zoom, *toi*
- comma after `ebeigfpb` (28 July) - read: a comma, where the first copy had a stop; checked: image, decode; no letter changes
- `gblcbbt` (13 July) - read: gblcbbt, *revieen*; checked: image, decode; a letter too many as printed, a hole

The scans were compared by the contributor only; the review did not open them.

## Remaining gaps

- *gblcbbt* (*revieen* for *reviens*) in 13 July 1901 — blocker: misprint / writer doubling of `b` (`e`) in the printed notice.

## Escalation

- [x] siblings: both notices headed `1874.` and signed `André` in July 1901 are read with the single shared key.
- [n/a] clear-pages: no clear copy is known.
- [x] known-keys: checked against all French newspaper keys in `targets/` and `research/`.
- [x] print: checked `targets/`, `catalogue.json`, `research/`, Müller's *Le Figaro* list, open GitHub issues/PRs, and web search.
- [x] key-rebuild: all 20 occurring letters are bijectively determined.
- [x] retry: verified every word against the 3x BnF scans; `gblc. bt lcd ebeigfpb` gives *revi. en vit membrase*, that is *reviens vite m'embrasser* (*reviens* printed as two words with a stop).

## Credit

- Bryce Adams (`bryceadams`): initial unread lead in `research/french_papers_2026-12-29/candidates.json` (issue #4886, CC BY 4.0).
- João Costa (`joaocpst-code`, https://github.com/joaocpst-code; Zenodo archive https://doi.org/10.5281/zenodo.25771989), Independent Researcher, with Antigravity (Gemini Neon): 3x BnF scan verification, ciphertext-only key recovery, readings, translations, replay/control scripts (CC BY 4.0 for data/docs; MIT for scripts).
