# Brief: DECODE records added since the 30 Oct 2026 harvest, 19 Dec 2026

Repo root `C:/Users/dbour/cypher/.claude/worktrees/sad-bun-df3048`. The harvest in
`research/catalogue_harvest/decode/list.json` stops at record id 10198. Find every DECODE record with a higher id
(and any public-list record not in list.json), and vet the ciphertexts that are not decrypted.

Access: read `research/sweep_2026-12-18_decode_residue/BRIEF.md` (Access section: cookie
`C:/Users/dbour/cypher/targets/bordeaux/decode/cookie.txt`, JWT from `RecordsView/<id>`, `api/view/Records/<id>`,
files from `filesrv/?file=...`, full images often PDF: render with pymupdf). Probe ids upward from 10199 one at a
time (1-2 s apart); stop after 60 consecutive misses. Write `new_records.json` (id, type, status, owner, title,
shelfmark, images) as you go. Never commit or copy images into the repo (scratchpad folder `decode_new`).

For each ciphertext record (type 1) not marked Decrypted:
- Check coverage first: `python research/archive_sweep_2026-10/known.py '<shelfmark>'` and grep `R<id>` in catalogue.json,
  research/leads.json, targets/, research/. Covered: note it in `log.md` and move on.
- Else see the images at legible size; look for plaintext over or beside the cipher and on neighbouring records of
  the same owner; note keys (record type 2) of the same owner.
- One row per letter or per key (one key per entry) in `candidates.json` in the candidates format of
  `research/sweep_2026-12-18_decode_residue/candidates_A.json`, with `decode_ids` and a full `vetting` block
  (date "2026-12-19", by "dbourdeau with Claude (DECODE new records)", seen.kind "scan", at least three searches,
  prior art specific to the record: DECODE record text and its publications field, Tomokiyo, Lasry GL.htm, the
  edition, web search). Verdicts: open only for bare ciphertext with no decipherment anywhere found; read /
  partly_read / not_cipher / duplicate with `closed`.
- Check open rows with `PYTHONUTF8=1 python -c "import sys,json;sys.path.insert(0,'docs');from _check_catalogue import vetting_problems as p;r=json.load(open('research/sweep_2026-12-19_decode_new/candidates.json',encoding='utf-8'));[print(x['title'][:50],p(x)) for x in r if x.get('vetting',{}).get('verdict')=='open']"`; each must print `[]`.

No git, no build, never edit catalogue.json or research/leads.json. Write files after each record. Report in under
250 words: ids probed, records found, rows open/closed, what blocked.
