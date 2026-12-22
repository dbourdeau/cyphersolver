# Catalogue 11373 — independent third-pass transcription and cross-letter audit

Credit: [@shimakaze-maker](https://github.com/shimakaze-maker). AI-assisted research: Antigravity / Gemini Neon Extra High, four specialist agents; GPT assisted preparing this PR and independently recounted token tiers. Follow-up to #2979 and the corrections merged in #3038, not a first historical decipherment or a ciphertext-only break. Existing contemporaneous decipherment: BnF fr. 15568 f. 69r; Brice Dudout's project work in #2925 precedes our independent find.

## Sources
- Target and contemporary decipherment: [BnF fr. 15568, view 76](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f76.item), [view 77](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f77.item).
- Tomokiyo source letter: [BnF fr. 15567, view 78](https://gallica.bnf.fr/ark:/12148/btv1b90639282/f78.item), views 77–79.
- Sister letter: [BnF fr. 15566, view 86](https://gallica.bnf.fr/ark:/12148/btv1b9063929g/f86.item), views 85–87.
- [Tomokiyo's reconstructed key](https://cryptiana.web.fc2.com/code/henryiii.htm). Corrected the two swapped ARKs in #2979.
- Native images retrieved from BnF OpenAPI IIIF v3; no images included. The reports record folios, lines, witnesses and crop locations for independent inspection.

## Proposed corrections, not accepted readings
The upstream `key.tsv` comparison (blob 8684730ac25ea59fc0ef88421fa56d762043ccbf) is in `key_diff.tsv` and detailed row-by-row in `key_reconciled.tsv`. In particular the swarm proposes 7z/7zE as a null (fr. 15567 f. 71r l. 13); EQ null; a=pour; a separate 4 for Mais; f=b; VE=faire. B8 is relabelled DM=o on two internal occurrences, not independently attested in the sister letters. BB=prince de Condé is a single occurrence inferred from f. 69r, not a cross-letter confirmed value. The unslashed h_g=g is attested in the sisters, not active in this target. Keep ?, 9Q, AL unmapped; retain other uncertain evidence tiers. These are proposed readings for human manuscript review, not a claim of new first decipherment.

## Reproduction
Run `python verify_decode.py` from this folder (Python 3); it reads the supplied TSVs and regenerates decode_pass3.txt, reading_pass3.md and verify_metrics.json. The path has been made portable for this submission. Original run reported no unmarked edits; the token tier recount independently gives 281 cross-letter, 4 twice-attested intra-document, 4 f.69r singletons, 3 unresolved, total 292. The original script's word counts are 66/76 (strict cross-letter), 74/76 (all reconciled), or 75/76 if the scribal blot is excluded. No claim that the changed word segmentation is directly comparable to #2979's 77/78. Word counts and paleographic readings still require maintainer review. All contributions remain in this separate directory; no upstream key/reading/profile overwritten.

The `work/` paths in the source reports refer to this folder; image crops referenced there are not included. Reports give image coordinates and source folios. `WORKLOG.md` records the local study before this PR.
