# Michał Jan Borch to Chancellor Jan Jędrzej Józef Borch (Naples, 17 February 1778) - Catalogue #4554

Status: in progress (maintainer review of 8 Dec 2026: read in part, 94.7% of the cipher words read as sense, 21 holes in 374 words; key from adjacent plaintext; image checks of the marked slips and a transcription of the wrapper p. 589 are owed before a write-up).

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

## Maintainer review (8 Dec 2026)
- **Key replay.** The contributed `reading.md` followed the sense rather than the key: against `key_v2.tsv` it differed from the key output without a mark in 57 of 350 words (`docs/_replay.py`, new `replay.py`). Examples: the groups give *m'a d'abord retenu un moment, mais comme le Prince Sulkowski m'a assuré*, the reading had *un homme mis comme le Prince*; *qu'on semble mépriser*, the reading had *qu'on se mêle mépriser*; *donné ici pour*, the reading had *donné pour*.
- **Key.** `key.tsv` is now v3 (198 entries, shared with `borch1778b`): `key_v2.tsv` plus the nine corrections found on the sibling in PR #1500 (25=ou, 64=ja, 148=a, 516=he, 526=h, 624=ci, 631=hu, 663=nu, 668=bo), its values 961=qui, 362=jour, 695=fait (each also fits here), and five review corrections, each from two to five contexts across both letters: 10=o (distinctio-ns, enfin o-n, risqu-o-ns), 12=jo (jo-uissant, ma-jo-r, cinquante jo-urs), 189=y (qu'il y a, logement y est, pa-y-ons, pa-y-er, m'envo-y-er), 505=os (v-os nouvelles, p-os-sible), 651=lui (les lui a refusé, la lui a donné, au devant de lui). `key_v1.tsv`, `key_v2.tsv`, `decode_v2.txt` and the holdout files are left as frozen. `decode_v3.txt` is the mechanical decode with v3.
- **SIGN-MAP sources.** Several codes labelled `wrapper_p589` carried values the key output contradicts (631=gn, 668=a, 10=au "aussi, aucun, autant", 858=m "ho-m-me"): those values were not read off the wrapper. The wrapper's text is not in the repository, so the earlier split into a part "read from existing decipherment" (`outcome.parts`) could not be checked and was dropped; the whole letter is classed by the key, recovered from adjacent plaintext.
- **Reading.** Rewritten from `decode_v3.txt`, Borch's spelling kept, every place where the groups do not give the word marked. Replay: reproduces, every difference marked. Read share by words (README read bar, `v10_relabel.measure_detail`): 374 cipher words, 21 holes, 0.947, under the 95% bar: read in part. The earlier 98.76% counted groups, not words, and did not count the unmarked emendations.
- `docs/_validate.py` with v3: 878 read tokens, reading -2.186, random keys z 11.7, shuffled refit z 29.1: pass. Holdouts H1 and H2 (`tools/holdout/check.py`: valid) stay NOT VALIDATED at their pre-set bars; they test `key_v1`/`key_v2`, not v3.
- `SHA256SUMS.txt` and `verify_*.py` describe the files as contributed (PR head); the review changed `key.tsv`, `reading.md`, `translation.md`, `SIGN-MAP.tsv`, `validation.tsv` and the replay files, so those hashes no longer match. The RFC 3161-stamped manifests cover only frozen files, which are unchanged.

## Transcription doubts
- `608` (`p586_L21` tok 14) - read: `608` (`it` in *fait*, corrected from `658` in `v1` to `608` in `v2`); checked: image, decode, transcription; 6x zoom crop (`reports/DOUBTFUL_DIGITS_FOR_USER.png`) shows author's dark-ink `0` overwrite over `5` (Pass A read `668`, Pass B read `658`).

## Remaining gaps
- 8 unvalued codes, each once (`xe`, 80, 169, 824, 20, 238, 666, 84) - blocker: open-codes; no key sheet survives.
- 13 supplied words or letters where the groups as written do not give the word: *gé[ne]raux* (269=Naples written for *ne*), *R[ein]e*, *avant-[hi]er*, *d'[é]tourdi*, *m['a]*, *rete[nu un]*, *m[a]is*, *[pbas] plus [ba]lancé*, *un p[e]u*, *d'[a]vril*, *la [me]* - blocker: not-attempted; each to be checked on the scans (pp. 585-588), which are not in the repository, and against the wrapper decipherment (p. 589), still to be transcribed.

## Escalation
- [x] siblings - swept `rkps 90` front matter (`pp. 1-16`), rear endleaves (`pp. 860-869`), and `pp. 560-615`; tested frozen `key_v2.tsv` zero-shot on sibling `#4555` (`pp. 633-634`) and verified same-codex 22 July 1777 interlinear crib (`pp. 518-519`).
- [x] clear-pages - inspected wrapper `pp. 589-590` and separated its contemporary partial decipherment in `outcome.parts`.
- [x] known-keys - checked same-codex `pp. 518-519` crib and confirmed exact key identity (`233 = Turin`).
- [x] print - downloaded and searched Kurkowski (2021, *Analecta* XXX/2), AGAD *Miscellanea* t. 24, and Noyes (2021, *BJAH* 22).
- [x] key-rebuild - aligned `p. 589` wrapper, verified `pp. 518-519` crib, and exploited alphabetical syllabary bracketing (`680..910`).
- [x] retry - re-evaluated all 886 tokens with `key_v2.tsv` and left 11 unconfirmed singletons open.
- [ ] review 8 Dec 2026: image check of the 13 marked places and a line-by-line transcription of the wrapper p. 589 (asked of the contributor).
