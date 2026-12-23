# Johann Joachim von Rusdorff to Axel Oxenstierna, London, February 1625 (Riksarkivet E 701, DECODE R4336-R4337)

Outcome (21 Oct 2026): **key recovered from ciphertext-only by George Lasry** (PR 72). Two Latin letters, all
cipher tokens carry a value except two codes; 24 code readings are tentative. Write-up: docs/rusdorff1625.html.

Split on 21 Oct 2026 from [`targets/rusdorff1628/`](../rusdorff1628/NOTES.md) under the one-key rule. The other three
Rusdorff records in the volume (R4333-R4335) are a different cipher, with their own entry: R4333 is German and uses
numbers 8-13 and 100-107, which this table does not have, and DECODE lists R4334 and R4335 as "Alphabet".

## The documents

Riksarkivet, Oxenstiernska samlingen, Oxenstierna af Södermöre Ser. B, E 701 (letters of Rusdorff to Axel
Oxenstierna). DECODE R4336 "Riksarkivet_Rusdorff_Oxenstierna_1628-4" (2 images) and R4337 "-1628-5" (3 images); both
catalogued "1628", The Hague, Non-decrypted. The letters themselves are dated in London:

- R4336, images 1-2: London, 15/25 February 1625. The subscription runs past the photographed page.
- R4337, images 1-2: London, 26 February 1625 old style, signed Rusdorff (code 760). These are the second and third
  pages.
- R4337, image 3: the first page of the 26 February letter (on Bellin and the French offer of 500,000 livres). It was
  first taken for the beginning of a third letter. "Si retinent" at its foot runs on into "illi scopum" at the head of image 1, and
  the printed letter VII has the same order (Brice Dudout, issue #3064, 22 Dec 2026).

Rusdorff was the Palatine envoy in London 1622-1627; DECODE's "The Hague 1628" is the volume's later date.

## The key (George Lasry)

Homophonic letter table plus a one-part nomenclator (`lasry2026/ctts/key.txt`, picture
`lasry2026/cryptiana/images/rusdorff1625_key.png`).

- Letters: 24 letters, three two-digit homophones each, 24 apart (A = 16, 40, 64). Consecutive letters 4 apart in
  runs of six: A-F 16-36, G-M 17-37, N-S 18-38, T-Z 19-39. 23 = U/V; W 27, Y 35, Z 39 unused here; X = 31.
- Codes: three-digit, 187-760, alphabetical by meaning (187 Britannicus? ... 418 Gallia, 428 Germania, 517 Legatus,
  526 Londini, 620 Palatinatus, 631 Parlamentum, 678 Propositio, 738 Rex Galliae, 740 Rex Magnae Britanniae,
  744 Rex, 745 Rex Daniae, 746 Rex Sueciae, 760 Rusdorff). Latin endings are written in clear beside a code
  (`678 bus` = propositionibus).
- Only key words are enciphered; most of the Latin is clear.

## How it was obtained

George Lasry transcribed the five images in CTTS (CrypTool Transcriber and Solver), took the initial letter table
from CTTS's built-in cryptanalysis and completed it with the 24-step rule; the codes were recovered with Claude Opus
5.5 from context and the clear endings, checked against the alphabetical order of the nomenclator. He edited and
translated the Latin (`lasry2026/CONTRIBUTION.md`, Cryptiana-style entry in `lasry2026/cryptiana/`).

Checked here (21 Oct 2026):
- `decode.py` re-applies `key.txt` to the CTTS transcription and reproduces the counts: 438 cipher tokens, 376 letter
  signs (all assigned), 62 codes (36 confident, 24 tentative, 2 unknown). R4336 183 tokens, R4337 255.
- `docs/_validate.py` (model `la`, letter signs only, codes left out): reading -1.997 per letter, random keys
  -5.200 (z 7.4), key fitted to shuffled text -2.724 (z 28.5), annealer on the real text -2.545. Verdict: pass.

## Prior solution (checked 21 Oct 2026)

A printed version in clear was found after the key had been recovered (Brice Dudout, issue #3064, 22 Dec 2026): *Mémoires et
négociations secrètes de Mr. de Rusdorf*, ed. E. W. Cuhn, vol. II (Leipzig 1789), letters VI (pp. 27-31, 15 February 1625) and
VII (pp. 31-35, 26 February 1625), BSB bsb10717033. It is a reworked text, not a transcript: the same matter and order, many
of the same phrases. It supports 670 = Principes (not Proceres) and 302 = directio, and 744 is the King of Denmark where it
appears in R4336. In letter VI the new proposals and the change of mind are those of the King of Denmark, so the summary
"secret Swedish proposals" was wrong. At R4337 image 1 the print has "circumspecto obnisu"; the page has "obnisu" too, where the
edited Latin has "Domin...". Codes 628 and 701 are not settled by it. Checked against the print in the review of 22 Dec 2026.

Checked on 21 Oct 2026, before that:
- DECODE R4336/R4337: Non-decrypted, images only, no documents attached.
- Nothing on Cryptoole (XX1628-11), Cryptiana, or in Waldispühl & Kopal (their Oxenstierna paper is Heusner 1637).
- Kröger, *Johann von Rusdorf, kurpfälzischer Gesandter und Staatsmann* (1876; archive.org bub_gb_3NwPAAAAYAAJ,
  pp. 9-10): Rusdorf's papers, four folio volumes, are at the Landesbibliothek Kassel (now UB Kassel); vol. 3
  "exclusively" holds his correspondence with Oxenstierna 1624-1628 and was unprinted in 1876. It probably carries
  the clear text of these letters. **Not consulted; not found digitised.** It would confirm or correct the 24
  tentative codes and fill 628 and 701.
- Loen, *Consilia et negotia politica* (1725), comes from the Munich Camerarius papers. Cuhn's volume II (1789) was first set
  aside as other correspondence; it prints both letters (above).
- Riksarkivet's Oxenstierna letter database sits behind a CAPTCHA; not searched.
- Key material found 19 Dec 2026, not yet tried here: a worked cipher-and-plain copy of the "Resolution donnee en Gallia a Mr Bellin" (1625; two-digit letter homophones 16-86, three-digit codes 2xx-7xx) in Riksarkivet, Skrivelser till konungen, 1133.07/29, R0002224 images 85-88 ([research/sweep_2026-12-19_riksarkivet_skrivelser/key_leads.json](../../research/sweep_2026-12-19_riksarkivet_skrivelser/key_leads.json), PR #2834). It may settle 628 and 701.

## Remaining gaps
- codes 628 and 701 (one occurrence each) - blocker: no-key-material; alphabetical ranges Palatinatus-Papista and Propositio-Regnum, no second occurrence; the Kassel copybook would settle them
- subscription of the 15/25 February letter - blocker: needs-physical-access; not among the DECODE photographs of E 701

## Escalation
- [x] siblings: R4333-R4335 in the same volume opened; another cipher (R4333 German, numbers 8-13 and 100-107 outside this table)
- [x] clear-pages: none on the five images; no interlinear decipherment
- [x] known-keys: no other Rusdorff or Palatine key on DECODE fits the 16-87 table; the 70 Chifferklaver låda II keys are Swedish chancery keys of other correspondents
- [x] print: Kröger 1876 read; Loen 1725 is other correspondence; Cuhn 1789, vol. II, pp. 27-35 prints a reworked version of both letters (issue #3064); the Kassel copybook (vol. 3) is unprinted and not digitised
- [x] key-rebuild: the nomenclator's alphabetical order brackets every code; 628 and 701 stay open with one occurrence each
- [n/a] retry: no extended key beyond George's; nothing new to rerun

## Files
- `lasry2026/` — George Lasry's contribution (PR 72): CONTRIBUTION.md, CTTS project files, Cryptiana entry and images.
- `decode.py` — mechanical decipherment and counts from the CTTS transcription and key.
- `validation.tsv` — letter-sign pairs for `docs/_validate.py`.
- `profile.json`
---

## Update (22 Dec 2026): Contemporary Bellin 1625 Key Material and Newly Discovered Bare London Dispatch of 9/19 April 1625 (`R0002224`)

Following the 19 Dec 2026 key-material lead noted above (`Riksarkivet, Skrivelser till konungen, SE/RA/1133/1133.07/~/29`, `R0002224`, Public Domain Mark 1.0), full-resolution IIIF inspection of images `00085R-00091L` yielded two additions under the one-key rule (preserving all of George Lasry's `R4336-R4337` files and credits intact):

### 1. Contemporary Key Verification & Corrections (`key_bellin_1625.tsv`, `R0002224` images `00085R-00089L`)

Images `00085R-00087L` (*"Resolutio Donnee en Galea a Mr Bellin"*) and `00087R-00089L` (endorsed *"Hiebei communizirte abschriftt, samt aus der M[r. Bellin] Ziffern zu deziffriren"*) form a line-for-line glossed/bare twin pair in the exact same `3x24` (`+24`) homophonic letter matrix (`16-87`) and alphabetical 3-digit nomenclator as `lasry2026/ctts/key.txt`. Extracting all 72 letter homophones and 40 contemporarily glossed 3-digit codes (`119-872`) settles several tentative entries from `R4336-R4337` (while leaving `628` and `701` absent from the Bellin text):

- **Three letters previously unused in `R4336-R4337` are now directly attested:** `27 = w` (*Weser*, `00088L` L02), `35 = y` and `59 = y` (*Roys*, `00088L` L12; *pays*, `00088L` L04; *Roy* x4 on `00090R-00091L`), and `39 = z` (*quatorze*, `00087R` L16; *zele*, `00091L` L03).
- **Direct corrections to tentative codes in `lasry2026/ctts/key.txt`:**
  - `258`: Lasry `consilia?` -> contemporary gloss **`Contribuer`** (`00085R` L06 *Contribuere*), fitting `R4337 P3` (*"et sua [258] promittit. Mentio jam facta fuit m/500 librarum turnensium"*).
  - `636`: Lasry `princeps?` -> contemporary gloss **`Paix` (`Pax`)** (`00086R` L18, L21 *payx*), fitting `R4336 P1` (*"Palatinatu et [636] restituendis"* = restoring the Palatinate and Peace).
  - `670`: Lasry `proceres?` -> contemporary gloss **`Princes` (`Principes`)** (`00086R` L11, L15; `00087L` L13 *Princes*).
- **Tentative codes confirmed by contemporary glosses:** `238 = Confoederation`, `240 = Confoederats`, `363 = Electeur de Brandebourg`, alongside `418 = Galie` (France), `428 = Allemagne`, `517 = Ambassadeur`, `620 = Palatinat`, `738 = Roy de France`, `740 = Roy d'Angleterre`, `746 = Roy de Suede`.
- **Kings `744`-`746`:** the Bellin copy glosses `744` *Roy de Danmark* (`00086L` L17), `746` *Roy de Suede* three times and `745` *Roy de Suede* once. `744` = King of Denmark also fits `R4336`, where the first solution has *Rex*: the version of the letter printed in 1789 (*Mémoires et négociations secrètes de Mr. de Rusdorf*, ed. Cuhn, vol. II, p. 29) has *Dani animus* and *quae Danus postulat* at the two places. `745` is the King of Denmark in `R4336` too (*Rex Daniae*); its single gloss *Suede* in the Bellin copy is probably a slip for `746`. George Lasry's files are left as they are.

### 2. Newly Discovered Bare French London Dispatch of 9/19 April 1625 (`R0002224` images `00089R-00091L`)

Immediately following the Bellin Resolution sits a **completely bare, unglossed French dispatch** from London dated `Londres ce 19/9 Avril.` [1625] (13 days after King James I's death and King Charles I's accession), addressed to *"Madame"* (Queen Elizabeth of Bohemia, *"De Vre Alte."*). Cipher passages occupy the final paragraph of `00090R` and the top of `00091L` (**17 spelled-out homophonic words = 107 letter tokens** + **16 nomenclator tokens**, **33 cipher words/codes total**; **24/33 = 72.7%** read cleanly from `key_bellin_1625.tsv`, `read in part`).

- **Pre-registered blind holdout validation (prior to unification into `rusdorff1625`):** Before viewing `00090R-00091L` or running any decryption on it, two independent blind AI reader sessions transcribed `00090R-00091L` (`120/122` cipher groups exact match), and the 72-cell `+24` letter table from `00085R-00089L` plus the raw blind transcription and independent repo lexicon (`lang/lexicons/fr.json.gz`, 43,518 words) were frozen and pushed to `Precatio/cyphersolver@ec5385baf7c` (branch `rusdorff1625_london`) before running `tools/holdout/measure.py` once (`Precatio/cyphersolver@86ff91a65b2`): `107` groups, coverage `0.9813`, `lex` score `0.8190` vs `200` shuffled controls best `0.1905`, mean `0.0495 +/- 0.0466` (`z = +16.53`, `0/200`, `p = 0.005`, bar `0.45`) -> **`VALIDATED`**. (Not copied into `targets/rusdorff1625/verification/` because the frozen manifest commit records the pre-unification path.)
- **Deterministic replay:** `python3 targets/rusdorff1625/verify_1625_04_09.py` verifies `decryption_1625_04_09.txt` (17/17 spelled words, 107/107 letter tokens, 7/16 nomenclator tokens) and 7 sample Bellin glosses including `w`, `y`, and `z`.

## Transcription doubts (`R0002224` 00090R-00091L)

Two independent AI reader sessions (Reader A and Reader B) transcribed `00090R-00091L` blind from 4K Riksarkivet IIIF scans (`120/122` cipher groups agreed before adjudication). No human eye-check was performed.

- `[3/8]6` (`00090R` L05, in `80, [3/8]6, 74, 40, 71, 62, 56, 58.`) - read: `86`; checked: image, decode, transcription; both blind readers flagged `[3/8]6`; 6x zoom shows closed lower loop and pinched waist of `8` (`86 = s`, decoding `espouser`; the fourth group was first read `40` and is `70 = o`, with the same open 7 as in the next group `71`: review of PR #3076).
- `6[4/7]` (`00090R` L06, in `37, 6[4/7], 28, 16, 61, 80.`) - read: `64`; checked: image, decode, transcription; Reader A read `64` cleanly, Reader B flagged `6[4/7]` favoring `4`; 6x zoom confirms horizontal crossbar of `4` (`64 = a`, decoding `madame`).
- `16` (`00090R` L08, in `20, 23, 29, 25, 18, 17, 21, 16, 37.`) - read: `16`; checked: image, decode; both blind readers read `15`, but the last figure has the tall stroke of a 6 (review of PR #3076), so `bukingham` stands as written. The blind holdout above was measured on the earlier transcription and is not changed.
- `316` (`00090R` L08, `le 316. de Bukingham`) - read: `316`; checked: image, transcription; both blind readers and 6x zoom confirm `316` (not `356`, the `DUX` code in `lasry2026`; either an alternate code or copyist slip `1` for `5`, left as hole `[?316]`).

## Remaining gaps (`R0002224` 00090R-00091L)

- 7 distinct unglossed nomenclator codes across 9 occurrences on `00090R-00091L` (`114` x2, `263` x2, `316`, `455`, `542`, `626`, `677^res`) - blocker: no-key-material; not attested on `00085R-00089L` (alphabetical/historical candidates noted in `translation_1625_04_09.md` only).
