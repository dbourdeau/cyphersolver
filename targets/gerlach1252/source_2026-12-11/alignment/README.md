# Alignment check (table 1 of SOURCE_IDENTIFICATION.md), added at the maintainer's request on PR #1832

- CHECK_v1_0.md: method and results (aligned passage = Smith-Waterman local alignment score >= 14; 14 set from the controls, whose maximum is 13). CHECK_v1_0b.md: the independent check's disagreements with the first agent.
- scripts/align4.py (final run; align3.py is the same with threshold 10), scripts/table.py (section table), scripts/ngram.py (4-word runs), scripts/pages_fig.py (builds fig_leaves.json from the archive.org OCR of Figulus 1608, item 10220431bsb), scripts/extract_gerlach.py (per-page first-pass decode).
- gerlach_reading_pages.json: Gerlach reading text split by page, the input to both counts (sha256 34d73403da523a20cf5f5c09534a6279ac0eddceea0ace5f22d559a4053b3a14). Built in our working session from reading_p20-178_de.md; the builder script was not kept, so the file itself is committed.
- fig_leaves.json: per-leaf OCR text of the 1608 print. align4.json/align4.log: the run of record. table_reading.md: its section table.
- Reproduce: python3 -I scripts/align4.py ... then python3 -I scripts/table.py align4.json (see CHECK_v1_0.md, Method).

Checks were done with AI tools; no person checked each record by hand.
