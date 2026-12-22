# Stamps for the four letters of 0026R-0036L and 0070R-0079L

RFC 3161 receipts from FreeTSA (`*.tsq` query, `*.tsr` reply; check with `openssl ts -reply -in X.tsr -text`). The manifests were written in the
working folder, so their paths differ from the package: `A/<page>.tsv` and `../H/<page>.tsv` are `A/` and `H/` here; `../settled_c55/<page>.tsv` is
`settled/`; `../RULE_C55.md`, `../calls.tsv` and `../RULE_NEW.md` are in the folder above. `MANIFEST_H2.sha256` also lists H's readings of the G pages
(0046R-0064L, 0080R), which are not part of this package; `../scripts/align.py` and `../scripts/build_settled.py` (the settlement build) are not included either.

| Receipt | What | Time (GMT) |
|---|---|---|
| new_rule | RULE_NEW.md and H's brief | 21 Dec 2026 23:20:34 |
| H2 | reader H (blind) | 21 Dec 2026 23:42:00 |
| A | reader A | 21 Dec 2026 23:48:47 |
| settled_c55 | RULE_C55.md, calls.tsv, settled files | 22 Dec 2026 00:14:31 |
| settled_c55b | the same after the build fault on 0071L was mended | 22 Dec 2026 00:18:37 |
