# Michał Jan Borch to Chancellor Jan Jędrzej Józef Borch (Naples, 17 February 1778) - Catalogue #4554

**Status:** Partial decipherment (875/886 = 98.76% of tokens overall; 381/391 = 97.44% of the unread remainder; 11 unconfirmed singletons left open as `[?code]`).

## Summary and Provenance Separation
This 4-page French numerical cipher letter (`Lviv, Vasyl Stefanyk National Scientific Library of Ukraine, fond 13, rkps 90, fols. 317-320v`, Ossolineum DE-22283, facsimile `pp. 585-590`) contains two separated provenance layers:
1. **Wrapper-deciphered section (`p. 585 L14-L18`, `p. 586`, `p. 587`):** Deciphered by the contemporary recipient on the inside of the torn address wrapper (`fol. 320r`, `p. 589`), cited by Jarosław Kurkowski (*Analecta* R. XXX: 2021, z. 2, p. 260 n. 170). Credited as `read from existing decipherment` (`494/495 = 99.80%` aligned).
2. **Unread remainder (`p. 585 L01-L13` and quarantined holdout `p. 588 L01-L18`):** No published decipherment was found in Kurkowski (2021), AGAD *Miscellanea* t. 24, Noyes (2021), DECODE, or Cryptiana. Key recovered based on adjacent plaintext (`p. 589`), verified same-codex 22 July 1777 interlinear crib (`rkps 90`, `pp. 518-519`, confirming `233 = Turin`), and alphabetical syllabary bracketing (`680..910`: Spearman `rho = 0.9467`, Kendall `tau = 0.8952`, `9,999`-perm `p = 0.0001`).

## v2 Codebook Additions and Post-Hoc Disclosure
- All Stage-04 `v1` files (`transcription_v1.txt`, `key_v1.tsv`, `unedited_decode.txt`, `verification/*v1*`, `PRE_HOLDOUT_SHA256SUMS.txt*`) remain byte-for-byte untouched.
- `transcription_v2.txt` corrects one overwritten digit (`p586_L21` tok 14 `658 -> 608`, logged in `v1_to_v2_diff.tsv`, `886 == 886` parity).
- `key_v2.tsv` (`155` codes) removes unattested `169 = raux` (leaving `[?169]` open; note Borch's `269` slip in `660.269.826.888 = ge-[na]-ra-ux` on `p585_L14` matching wrapper line 5 `ge naraux`), adds 5 wrapper-attested codes (`603=av`, `843=so`, `661=fi`, `112=m`, `688=be`), adds `233=turin` from `pp. 518-519`, and adds 6 **post-hoc** codes derived using `p. 588` (`234=u` 3x, `582=il` 2x, `625=go` 2x, `818=pu` bracketed `814 < 818 < 823`, `633=ga`, `635=ch`).
- Zero silent emendations: all 11 unmapped tokens appear verbatim as `[?code]` inside `reading.md`.

## Historical Content of the Unread Passages
- **Unread Opening (`p. 585 L01-L13`):** Borch reports a court scandal before leaving Naples: Pernigoti impertinently passed himself off as a Polish Lieutenant-General, requested court *entrées*, and was refused; Prince Sułkowski, who genuinely held that rank, was also refused by the First Secretary of State, prompting Borch's own bid for *entrées* via Queen Maria Carolina.
- **Unread Holdout (`p. 588 L01-L18`):** Borch warns his father that Naples customs are very strict and gives instructions for conveying diamonds requested from his mother: conceal them in a small box, have François write when one day's journey from Turin, and Borch will meet him under the pretext of a walk so that, being known, he will avoid inspection and heavy duties.

## Verification
- **Pre-Registered RFC 3161 Holdout H1 (`verification/RESULT_v1.json`, `p. 588`, `224` groups, `9,999` controls, DigiCert TSA):** Frozen `key_v1.tsv` achieved `207/224` (`92.41%`) zero-shot coverage, `lex = 0.6522` vs best control `0.4302` (`mean = 0.2181`, `z = 8.46`, `0/9,999`, `p = 0.0001`). Official verdict: **`NOT VALIDATED`** (`0.6522 < 0.6802` bar = `0.4302 + 0.25`).
- **Pre-Registered RFC 3161 Holdout H2 Retry (`verification/RESULT_v2.json`, untouched sibling `#4555` `pp. 633-634`, `695` groups, `9,999` controls, DigiCert TSA):** Frozen `key_v2.tsv` achieved `83.31%` zero-shot coverage, `lex = 0.5410` vs best control `0.3085` (`mean = 0.1769`, `z = 10.79`, `0/9,999`, `p = 0.0001`). Official verdict: **`NOT VALIDATED`** (`0.5410 < 0.5585` bar = `0.3085 + 0.25`).
- **`tools/holdout/check.py`:** `2 result(s) checked. result: valid`.
- **Statistical Validation (`docs/_validate.py`, `fr-modern`, `v2`):** Full 4 pages `pass` (`--control` fails/weak); unread remainder alone `pass` (`--control` fails/underdetermined).
- **Reading Check (`docs/_check_reading.py`, `fr.json.gz`):** `readable` (`clean_share = 0.719`, `23/32` clean sentences, `lang = fr`, `shape = reading`).

## Transcription doubts
- `608` (`p586_L21` tok 14) - read: `608` (`it` in *fait*, corrected from `658` in `v1` to `608` in `v2`); checked: image, decode, transcription; 6x zoom crop (`reports/DOUBTFUL_DIGITS_FOR_USER.png`) shows author's dark-ink `0` overwrite over `5` (Pass A read `668`, Pass B read `658`).

## Remaining gaps
- 11 single-occurrence unconfirmed nomenclator/syllable codes (`695, xe, 961, 80, 169, 824, 362, 20, 238, 666, 84`) - blocker: open-codes; left open as `[?code]` in `decode_v2.txt` and `reading.md` without a contemporary full key sheet.

## Escalation
- [x] siblings - swept `rkps 90` front matter (`pp. 1-16`), rear endleaves (`pp. 860-869`), and `pp. 560-615`; tested frozen `key_v2.tsv` zero-shot on sibling `#4555` (`pp. 633-634`) and verified same-codex 22 July 1777 interlinear crib (`pp. 518-519`).
- [x] clear-pages - inspected wrapper `pp. 589-590` and separated its contemporary partial decipherment in `outcome.parts`.
- [x] known-keys - checked same-codex `pp. 518-519` crib and confirmed exact key identity (`233 = Turin`).
- [x] print - downloaded and searched Kurkowski (2021, *Analecta* XXX/2), AGAD *Miscellanea* t. 24, and Noyes (2021, *BJAH* 22).
- [x] key-rebuild - aligned `p. 589` wrapper, verified `pp. 518-519` crib, and exploited alphabetical syllabary bracketing (`680..910`).
- [x] retry - re-evaluated all 886 tokens with `key_v2.tsv` and left 11 unconfirmed singletons open.
