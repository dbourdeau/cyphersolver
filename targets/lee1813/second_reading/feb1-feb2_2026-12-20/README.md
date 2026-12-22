# Second reading of 1 and 2 February 1813: files of 20 December 2026

These are the files behind section 14 of `NOTES.md`. In the rule, the calls and the file lists, `output/shoreup_2026-12-20` is our working folder; its relevant files are here. Files with a recorded hash are unchanged.

| File | What it is |
|---|---|
| `RULE_lee1813_settlement.md`, `.sha256`, `RULE.tsq`, `RULE.tsr` | the settling rule, its hash, and the FreeTSA stamp of 23:09:03 UTC, before the comparison |
| `blind_T2_1813-02-01.txt`, `blind_T2_1813-02-02.txt`, `blind_T2.sha256` | the blind reader's transcription, frozen before it was compared |
| `T1/` | the transcriptions filed at that time (upstream 66e1fec1d66), with their hashes |
| `compare.py`, `compare_T1_T2.txt` | the alignment script and its output; only the folder paths in the script were changed |
| `CALLS_lee1813.tsv`, `.sha256` | the comparing agent's calls, hashed before the settled numerals were decoded |
| `CALLS_addendum_AG19.tsv`, `CHECK_AG19_and_five_calls.md` | AG 19, settled later by a third call, and the checking agent's five repeated calls |

The crops named in the calls (`settle/*.png`) are not filed. They are cut from NARA T164, roll 3, frames 0106 and 0107, at the places the calls give.

To repeat, in this folder:

```
sha256sum -c RULE_lee1813_settlement.sha256 CALLS_lee1813.sha256 blind_T2.sha256
(cd T1 && sha256sum -c T1_upstream_66e1fec1d66.sha256)
python3 compare.py 1813-02-01 1813-02-02 | diff - compare_T1_T2.txt
openssl ts -verify -data RULE_lee1813_settlement.md -in RULE.tsr -CAfile ../../../musty1864/verification/freetsa_cacert.pem -untrusted ../../../musty1864/verification/freetsa_tsa.crt
```

The last line needs OpenSSL 3; the LibreSSL shipped with macOS rejects FreeTSA receipts.
