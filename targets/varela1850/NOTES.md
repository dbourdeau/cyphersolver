# varela1850: Benito Varela to Manuel Moreira de Castro, Asunción, 13 February 1850 (Catalogue #1500)

Status: read in part (10 of 21 cipher words strictly literal, 47.6%; 12 of 21 = 57.1% including `declarac[i]on` and `ocupa[c]ion`; alphabetic odd-number cipher system recovered ciphertext-only, remaining 6 standalone code numbers/symbols and 3 scan-dependent tokens blocked by offline ANA server and missing codebook).

Catalogue #1500 (Class C, first break).

## Document & archive

- **Archive & shelfmark:** Archivo Nacional de Asunción (ANA), Archivo Histórico de la República del Paraguay (AHRP), Colección Río Branco, `ANA-AHRP-PY-558-1-31`, item 13 (ex Biblioteca Nacional do Rio de Janeiro `I-29,25,23` no. 13; stamped sheets 586–587, PDF images 41–42).
- **Correspondents & date:** Benito Varela (Paraguayan Minister of Foreign Affairs under President Carlos Antonio López) to Manuel Moreira de Castro (Paraguayan Consul General and later Plenipotentiary in Rio de Janeiro), Asunción, 13 February 1850.
- **Source & scan availability:**
  - ANA catalogue record: <https://riobranco.archivonacional.gov.py/index.php/correspondencia-entre-el-ministro-de-relaciones-exteriores-de-la-republica-del-paraguay-y-el-senor-manuel-moreira-de-castro-primeramente-consul-y-despues-plenipotenciario-del-paraguay>
  - ANA PDF (`ANA-AHRP-PY_-_558-1-31.compressed.pdf`, 98 images): <https://riobranco.archivonacional.gov.py/uploads/r/archivo-nacional-de-asuncion/8/3/5/8353484cf68d7a80d9ddbfe3c3bee098b13c26efaa58f1bacbc368e0c6755294/ANA-AHRP-PY_-_558-1-31.compressed.pdf>
  - **Transcription source used:** Because `riobranco.archivonacional.gov.py` and `archivonacional.gov.py` failed DNS resolution on 24 December 2026 (including via `8.8.8.8`, and no Wayback snapshot exists), this break works directly from the project's committed vetting transcription in `research/latam_vetting/1500_sample.txt` (transcribed from the ANA PDF on 28 Oct 2026). No scan images are committed.

## Summary & historical context

Writing from Asunción on 13 February 1850 during the height of tensions between Paraguay, the Empire of Brazil, and Juan Manuel de Rosas's Argentine Confederation, Foreign Minister Benito Varela comments on:
1. An English contract (*contrata*), Montevideo, *Leite*, and payment of *pesos*.
2. Troop concentrations and the prospect of an *ocupación* of [Río] Grande (Rio Grande do Sul), mocking `[25]` (contextually fitting Juan Manuel de Rosas) if he dreams of occupying Rio Grande.
3. Press reports (*los impresos*) concerning **Olinda** (Pedro de Araújo Lima, Marquês de Olinda, Brazilian Prime Minister and Foreign Minister until 8 October 1849) and `[1]`, expressing surprise that **Paulino** (Paulino José Soares de Sousa, later Visconde do Uruguai, who succeeded Olinda as Brazilian Foreign Minister in October 1849) should feel embarrassed by Olinda's earlier *declaración* to `[1]` regarding the *ocupación* of [Río] Grande, and concluding that he is tainted by *perfidia ministerial*.

Both named Brazilian statesmen (**Olinda** and **Paulino**) match the exact cabinet transition in Rio de Janeiro four months before Varela's letter of 13 February 1850.

## Cipher system & key

A **regular odd-number alphabetical substitution cipher** combined with standalone person/word code numbers (and an even-number code `98` plus a barred-circle symbol):

1. **Vowels (`1, 3, 5, 7, 9`):** cyclic shift `1 = u, 3 = a, 5 = e, 7 = i, 9 = o`.
2. **Consonants (`11, 13, ..., 49`, step `+2`):** exact 19th-century Spanish consonant alphabet (`b, c, d, f, g, h, j, k, l, ll, m, n, ñ, p, q, r, s, t, v, [x/y/z]`, omitting `ch` and including `k, ll, ñ, q`). Every one of the 9 confirmed consonants (`13=c, 15=d, 27=l, 31=m, 33=n, 37=p, 41=r, 43=s, 45=t`) aligns with `11 + 2 * idx` with zero exceptions.
3. **Standalone / higher codes (open):** `C:1` (2×), `C:25` (2×), `C:116` (1×), `C:BARRED_CIRCLE` (1×), and even number `98` inside Run 12 (`ministerial [98] de [21.19]`).

The complete key table is in [`key.tsv`](key.tsv).

## Cryptanalysis & statistical control

Recovered **ciphertext-only** from `research/latam_vetting/1500_sample.txt` without any external key, crib sheet, or decipherment:
1. Run 5 (`9.13.1.37.3.13.7.9.33` before `de [Rio?] Grande`) matched the exact Spanish pattern `o c u p a c i o n` (`9=o, 13=c, 1=u, 37=p, 3=a, 7=i, 33=n`).
2. Propagating those 7 values into Run 6/9 (`o [27] i n [15] a` = **Olinda**), Run 7 (`p a u [27] i n o` = **Paulino**), Run 8 (`[15][5] c [27] a [41] a c o n` = **declarac[i]on**), Run 11 (`[15][5]` = **de**), Run 1 (`c o n [45][41] a [45] a` = **contrata**), Run 3 (`l e i t e` = **Leite**), Run 4 (`p e [43] o [43]` = **pesos**), and Run 12 (`[31] i n i s t e r i a l` = **ministerial**) recovered all 14 occurring letters and exposed the exact mathematical rule (`1..9` = vowels `u,a,e,i,o`; `11..49` = odd-step Spanish consonants).

### Reproducible offline control (`control_test.py`)

Running `python targets/varela1850/control_test.py` against `lang/lexicons/es.json.gz` (2,000 random bijective permutations of the 14 confirmed odd-number letters, seed `20261224`, evaluated on the 11 literal confirmed words = 71 tokens):
- **4-gram Spanish character LM:** `-2.6868` vs. null `-5.3270 ± 0.3336` (**`z = +7.91`**, `0/2000` beats, `p < 0.0005`).
- **Exact lexicon matches:** `5/11` (excluding proper names *Olinda*, *Paulino*, *Leite*, literal *declaracon*, and *ministerial* absent from `es.json.gz`) vs. null `0.29 ± 0.71` (**`z = +6.66`**, `0/2000` beats, `p < 0.0005`).
- **Alphabetical structure test:** `9/9` confirmed consonants match `11 + 2 * idx(es_cons)` exactly; monotonic alphabetical ordering alone has chance probability `1 / 9! = 2.76 × 10^-6`.

## Transcription, decryption, reading, and translation

- Transcription (from `research/latam_vetting/1500_sample.txt`): [`transcription.txt`](transcription.txt)
- Deterministic decoder: [`decode.py`](decode.py)
- Unedited raw key output: [`decryption.txt`](decryption.txt)
- Spanish reading in context: [`reading_es.md`](reading_es.md)
- English translation: [`translation_en.md`](translation_en.md)
- Validation pairs: [`validation.tsv`](validation.tsv)

## Prior art check

1. **Catalogue vetting (28 Oct 2026, `research/latam_vetting/vet_1500.json`):** ANA catalogue states the cipher passages could not be identified; no DECODE, Cryptiana, Lasry, edition, or Paraguayan cryptography study mentions a reading or key.
2. **Additional check (24 Dec 2026):** Searched `dbourdeau/cyphersolver` open/closed issues, PRs, and `targets/` for `1500` and `varela`; zero prior solutions or claims found.

## Transcription doubts

Because the ANA PDF server did not resolve on 24 Dec 2026, all transcription doubts are inherited from `research/latam_vetting/1500_sample.txt` (which explicitly flagged `13/19`, `41/45`, and `3/9` as visually close):
- `19` (Image 42, Run 10, pos. 6: `9.13.1.37.3.19.7.9.33`) - read: `c` (`ocupa[c]ion`); checked: decode, vetting note (`1500_sample.txt` flags `13/19` doubt; Run 5 spells the same word with `13`, `ocupacion`); counted as a hole until checked on the scan.
- missing `7` (Image 42, Run 8, between `13` and `9`: `15.5.13.27.3.41.3.13.9.33`) - read: `declarac[i]on`; checked: decode; raw output is `declaracon`; counted as a hole until checked on the scan to see whether `7` was omitted by the scribe or in `1500_sample.txt`.
- `49.9.35` (Image 41, Run 2, between `Ingles` and `Montevideo`) - read: `[...]`; checked: decode; under the inferred alphabet this gives `(z)o(ñ)`, pointing to a transcription misread (e.g. `con` `13.9.33` or `por` `37.9.41`) or a 3-number code; left open until scan re-check.
- `21.19` (Image 42, Run 12 tail after `ministerial [98] de`) - read: `[...]`; checked: decode; gives `(h)(g)` under the inferred alphabet; left open until scan re-check.

## Remaining gaps

- `49.9.35` (Run 2), `21.19` (Run 12 tail), missing `7` in `declarac[i]on` (Run 8), and `19` vs `13` in `ocupa[c]ion` (Run 10) — blocker `needs-archive-scan` (`riobranco.archivonacional.gov.py` DNS unavailable on 24 Dec 2026; scan re-check required).
- Standalone and higher code numbers `C:25` (2×), `C:1` (2×), `C:116` (1×), `C:BARRED_CIRCLE` (1×), and even code `98` (Run 12) — blocker `no-key-material` (each occurs 1–2× with no surviving codebook; `C:25` contextually fits Rosas and `C:1` fits an Argentine/foreign envoy such as Guido, left bracketed).

## Escalation

- Checked `research/latam_vetting/` (`1500_sample.txt`, `vet_1500.json`), Wayback Machine (`archive.org/wayback/available`), and alternate ANA hosts (`riobranco.archivonacional.gov.py`, `archivonacional.gov.py`, `atom.archivonacional.gov.py`) plus `8.8.8.8` DNS on 24 Dec 2026: ANA domain currently unresolvable and unarchived.
- Once ANA returns online, inspecting PDF images 41–42 (sheets 586–587) should immediately resolve Run 2 (`49.9.35`), Run 8 (`declarac[i]on`), Run 10 (`ocupa[c]ion`), and Run 12's tail (`21.19`), and scanning the rest of the 98-image PDF may turn up additional ciphered items or clear copies clarifying codes `1`, `25`, `98`, and `116`.

## Credits

- **Jakub Frąckiewicz (`kubafracek`)**: ciphertext-only recovery of the odd-number Spanish alphabetical key, deterministic decoder, offline permutation control, Spanish reading, and English translation (24 Dec 2026), assisted by **Gemini** (Google DeepMind).
- **Project LatAm vetting session (28 Oct 2026)**: original transcription of item 13 from the ANA PDF (`research/latam_vetting/1500_sample.txt`).
