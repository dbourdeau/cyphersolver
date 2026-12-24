# Worklog: targets/varela1850 (Catalogue #1500)

## 2026-12-24
- Verified catalogue #1500 (`ANA-AHRP-PY-558-1-31`, item 13, Benito Varela -> Manuel Moreira de Castro, 13 Feb 1850) has zero open/closed PRs or targets in `dbourdeau/cyphersolver`.
- Attempted to fetch the ANA PDF (`ANA-AHRP-PY_-_558-1-31.compressed.pdf`) from `riobranco.archivonacional.gov.py`, alternate ANA domains, and Wayback Machine; DNS failed to resolve and no Wayback snapshot was found, so analysis proceeded transparently from the repository's committed vetting transcription (`research/latam_vetting/1500_sample.txt`).
- Noticed almost all run numbers are odd integers `1..49` (25 slots = Spanish alphabet). Matched Run 5 (`9.13.1.37.3.13.7.9.33`) to `ocupacion`, uncovering the exact cipher table: odd vowels `1,3,5,7,9 = u,a,e,i,o` and odd consonants `11..49` step `+2` in Spanish alphabetical order (`b..z` with `k, ll, ñ, q`, without `ch`).
- Decoded 10 cipher words strictly literally (`contrata`, `Leite`, `pesos`, `ocupacion`, `Olinda` ×2, `Paulino`, `de` ×2, `ministerial`) plus 2 single-letter transcription-doubt words (`declarac[i]on`, `ocupa[c]ion`), confirming the exact Oct 1849 Olinda → Paulino Brazilian Foreign Ministry transition four months before the letter's date.
- Ran offline 2,000-permutation control (`control_test.py`) against `lang/lexicons/es.json.gz`: 4-gram LM `z = +7.91`, exact lexicon hits `z = +6.66` (`0/2000` beats, `p < 0.0005`), and `9/9` exact consonant alignment (`p = 2.76e-6`).
- Left all 5 standalone/even code entries (`C:1`, `C:25`, `C:116`, `C:BARRED_CIRCLE`, `98`) and scan-dependent runs (`49.9.35`, `21.19`) honestly marked as open holes with outside blockers (`needs-archive-scan`, `no-key-material`).
- Ran all local CypherSolver validation gates.
