# Settlement rule for the doubtful groups of 695/05 files 0081-0094 (written 20 Dec 2026 before any decoding of these pages)

Reader A (lead agent, Claude Opus 5.5) and reader B (blind helper, Claude Opus 5.5) transcribed every page
(A/, B/); scripts/merge.py merged them (merged/). A merged group still in braces is settled here, on the image only:
1. The settler (the lead agent) looks at the page at native resolution, and at an enlarged crop where needed, and
   writes what the ink shows: one of the readings in the braces, or a third value if the ink plainly shows one.
2. A group is settled only if the image decides it (the stroke through a number is seen or plainly absent; the digit
   shape is unambiguous). Otherwise it stays in braces and is a hole in the decode (decoded as ?).
3. No decode, key lookup or sense of the passage is used. The settler has not decoded any of these pages and does
   not open the key file before settlement is complete and hashed.
4. A heavy deletion stroke (several groups crossed out together, or a blot covering a group, unlike the single thin
   line of the key's struck numbers) is recorded as ~N (deleted by the clerk; dropped in the decode).
5. Each decision is one line of settle/SETTLE.tsv: page, token index, merged value, settled value, what the image shows.
Then settle/apply.py writes settled/<page>_settled.tsv; the hashes of A/, B/, merged/ and settled/ go in
freeze/MANIFEST_kirchmann.sha256 (RFC 3161 stamp if the service answers) before the decode.
