# Independent blind verification — `brochado1701a` (22 December 2026)

- **Verifier:** Jakub Frąckiewicz (`kubafracek`)
- **AI disclosure:** AI-assisted verification using **Gemini Helium High** (orchestrated by **Gemini Neon**). No human palaeographer checked the readings.
- **Blind-order caveat:** The blind transcription was written and SHA-256-hashed before checking out or reading any file under `targets/brochado1701a/`. However, the blind order rests on our own record, because the SHA-256 digest is first published together with the comparison result in this PR.
- **Primary source:** Academia das Ciências de Lisboa, Biblioteca, Manuscritos, Série Azul 554 — [`ma0554_md.pdf`](https://biblioteca.acad-ciencias.pt/pacweb/files/ma0554_md.pdf):
  - `17010330` (30 March 1701): MS ff. 42r–42v, [PDF pp. 45–46](https://biblioteca.acad-ciencias.pt/pacweb/files/ma0554_md.pdf#page=45)
  - `17010406` (6 April 1701): MS f. 46r, [PDF p. 49](https://biblioteca.acad-ciencias.pt/pacweb/files/ma0554_md.pdf#page=49)
  - `17020426` (26 April 1702): MS f. 225r, [PDF p. 228](https://biblioteca.acad-ciencias.pt/pacweb/files/ma0554_md.pdf#page=228)
  - `17020731` (31 July 1702): MS f. 272r, [PDF p. 275](https://biblioteca.acad-ciencias.pt/pacweb/files/ma0554_md.pdf#page=275)
- **Images:** No scan crops are included in this repository, respecting the Academia das Ciências de Lisboa reuse rules (`Regulamento de obtenção e utilização de imagens`, 2 November 2023).

## Frozen blind transcription

- File: [`blind_transcription.txt`](blind_transcription.txt) (strict Unix LF, `.gitattributes` `-text`)
- Size: `2695` bytes
- SHA-256 (LF): `49f22efb7631002e571af313620fba5952e22821298efe3acdb497a9dbad2dad`
- Scope: All **309** cipher code groups across all **four** letters of `brochado1701a` (previously, [`evidence/blind-comparison.json`](../evidence/blind-comparison.json) checked 59 groups in block 2 of `17010406` only).

## Exact script-verified agreement

Run `python targets/brochado1701a/verification_kubafracek/compare_blind_kubafracek.py` from the repository root (stdlib-only; verifies the LF SHA-256 digest before comparing and replays `keys/A.REVIEWED_KEY.json` on both streams).

Normalization removes only the blind doubt marker `?` and the scribal colon punctuation `:` preserved on two `1:` tokens in `17020426`.

| Letter | PDF page(s) | Groups | Raw exact | Normalized (strip `?`, `:`) | Blind `?` |
|---|---|---:|---:|---:|---:|
| `17010330` | pp. 45–46 | 85 | 85/85 (100.00%) | 85/85 (100.00%) | 0 |
| `17010406` | p. 49 | 125 | 124/125 (99.20%) | 125/125 (100.00%) | 1 |
| `17020426` | p. 228 | 50 | 48/50 (96.00%) | 50/50 (100.00%) | 0 |
| `17020731` | p. 275 | 49 | 47/49 (95.92%) | 47/49 (95.92%) | 0 |
| **Total** | **5 pages** | **309** | **304/309 (98.38%)** | **307/309 (99.35%)** | **1** |

## Mismatches and 1000-dpi raw-ink adjudication

Existing repo transcriptions, keys, readings, translations, replay files, and scores are left unchanged by this verification PR. Both mismatches occur in `17020731` (PDF p. 275, MS f. 272r):

| Letter | Position (repo line) | Blind | Repo | Decode (blind vs repo) | 1000-dpi ink adjudication |
|---|---|---:|---:|---|---|
| `17020731` | #2 (`275R.1-2`) | `36` | `56` | `namheboaperanos` vs `nimheboaperanos` | **Ink supports blind reading `36` (`a`) — genuine repo transcription error.** The digit shows a rounded upper arch, central left-pointing cusp, and curved lower belly matching `36` on line 2 of the same page, unlike `56` on line 3 (angled top bar and open belly). `41 36 46` decodes to **`nam`** (*não*, "not"), reading *"(e esta nova já) **nam** he boa pera nos"* — matching the existing English translation (*"is not good for us"*) and resolving the repo's sole open `[?nim]` slot in `17020731`. |
| `17020731` | #26 (`275R.3-5`) | `26` | `16` | `oficarmosncutros` vs `oficarmosneutros` | **Ink supports blind reading `26` (`c`) — probable scribal encipherment slip.** Between straight-stemmed `41.` and `101.`, the clerk wrote the exact same arched-top, swooping-left, flat-bottom cursive `2` as in `26.` at the start of line 4 (with its base stroke ligatured into the `6`), distinct from straight `1` in `16.` on lines 1 and 8. Literally `41 26 101 106 96 71 81` decodes to `ncutros`; in Portuguese context the intended word is unmistakably *neutros* ("neutral"), so the repo's `16` reflects silent editorial normalization (or misreading the ligatured cursive `2` as `1`). |

> **Maintainers' note, 22 December 2026 (AI review of PR #3111).** #2 is accepted: the scan has `36`, and our transcription is corrected. #26 is not accepted: the scan has `16`, a straight `1` joined to the `6`, as at the start of line 8. `neutros` stands and the writer made no slip there.

## Decode comparison (`keys/A.REVIEWED_KEY.json`)

- `17010330` (85 groups, 11 lines): **exact match** on every line (`[170]e[169]esperam`, `asigne`, `ligacom[166]`, `esperouer`, `muntocedonesta`, `asprocuracois`, `foram`, `[170]e`, `[169]`, `torci`, `corteseafoga`).
- `17010406` (125 groups, 7 lines): **exact match** on every line (`humproiectodeliga`, `seasignou`, `nesacorte`, `europa`, `ouuir`, `contranosouingatiuo[139]`, `nanosaterraperanosdefendermosdegrandesfrotasedemuntasbombas`).
- `17020426` (50 groups, 8 lines): **exact match** on every line (`fisera`, `[166]`, `dezeia`, `auniam`, `arainha`, `honradopartidoemque`, `esta`, `[170]`).
- `17020731` (49 groups, 3 lines):
  - `275R.1-2`: repo `nimheboaperanos` vs blind **`namheboaperanos`** (mismatch #2: `56` vs `36`).
  - `275R.3-5`: repo `oficarmosneutros` vs blind **`oficarmosncutros`** (mismatch #26: `16` vs `26`).
  - `275R.6-8`: **exact match** (`dossocorrospedidos`).

## Transcription doubts

- **`17010406`, #1 (`49R.1-2`, blind `1?`):** Marked doubtful in the blind pass because of a small ink foot at the bottom-left of the stroke after `com.`. At 1000 dpi it is a single narrow `1` (`h`), reading `hum` (*um*) in `com hum proiecto de liga` (echoing the preceding cleartext `hum proprio`). Resolves cleanly to the repo's `1`.
- **`17020426`, `228R.3b` and `228R.4` (blind `1:`):** In both `41. 1: 36.` (*rainha*) and `com 1: 71. 41. 96. 36.` (*honrado*), the scribe wrote a crisp vertical colon `:` after digit `1` instead of a single dot. At 800 dpi neither mark represents an extra digit; both are scribal separator variants and normalize cleanly to `1`.
- **`17010330`, `46L.10-11` (`16`):** The repo's `## Transcription doubts` notes an apparent overwriting on `16` in the final cipher run. At 1000 dpi `16` at the end of `46L.10` shows a slightly hooked `1` and a clean `6`; no replacement numeral is supported, confirming `16` (`e`) in *corte se afoga*.
- **`17020731`, #26 (`275R.3-5`, `26` vs `16`):** Documented above — the raw ink clearly reads `26` (`c`), best explained as a one-digit scribal slip for `16` (`e`) in intended *neutros*. Recommended for a diplomatic footnote or `[emend. 16]` note in a future maintainer edit rather than silently changing the raw transcription.
- **Unresolved codes and single-occurrence letters:** This blind transcription independently confirms the exact digits of all open nomenclator codes (`139`, `166`, `169`, `170`) and tentative values (`61`, `91` in `17020426`), but does not supply new key material to resolve them.
