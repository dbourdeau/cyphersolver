# Hunt of 22 Dec 2026: brief for a lane agent

Goal of the run: 1,000 further, honestly vetted entries for `catalogue.json` (unsolved historical ciphertexts, to 1950).
**Read `research/hunt_2026-12-21/BRIEF.md` first: its rules on what qualifies, vetting, output and conduct all apply here**, with these changes.

- Write only in `research/hunt_2026-12-22/<lane>/`. Checker: `PYTHONUTF8=1 python research/hunt_2026-12-22/check.py <lane>`.
- `vetting.date` is "2026-12-22"; `vetting.by` is "Claude Opus 5.6 swarm, lane <lane>".
- The catalogue now has 8,060 entries, the 586 of 21 Dec included. known.py and check.py read the current files.
- There is no quota. The run may fall short of 1,000 and that will be reported. Never split, pad or relax a rule to raise a count.
- An item needs enough ciphertext to work on: at least about 25 cipher letters or 10 code groups, unless the item is of special interest. Shorter: held.
- One entry per message. Before entering an intercept or telegram, compare its groups with every message already in the catalogue and in your lane
  (transcribe the opening and closing groups; retransmissions, relays, later parts and second copies are the same message).
- Look at the neighbouring pages for a decipherment, translation or clear copy before calling anything unread. Copies of messages the office itself
  deciphered do not count.
- A record says what you saw. Transcribe at least the first and last five groups in `folio_note` or `vetting.seen.cipher`; mark doubtful digits.
  Never state a check you did not make; "not checked" is a proper answer. Checks made once for a whole series may be stated as such, saying so.
- If a public or held key reads it, it goes to `held.json` with the reading.
- Slow work: split it into independent parts and run them side by side, politely, without loading the machine heavily (at most 3 processes per lane).
  Render PDF pages at the lowest size that still reads; use contact sheets to triage, then open single pages.
- Per lane at most one image-heavy step at a time. Save after every 10 records, so that nothing is lost at a rate limit.
- Requests to one host: only one lane uses it. If another lane's host is needed, leave it and note it.
- Page through everything in your lane until it is exhausted or a host refuses. "What is left" must be exact (ids or page ranges).

## Closed hosts (added during the run)
- web.archive.org: 429 to lane ukraine_russia on 22 Dec 2026. Closed to every lane; the shared WBH downloader was stopped. It had completed no file:
  the 47 PDFs in use were fetched on 21 Dec.

## One entry per key (Daniel Bourdeau, 22 Dec 2026)
Asked whether the 428 messages of M316 rolls 40-48 (catalogue 669) should be entered one by one, Daniel answered: "Only if they contain separate keys".
Messages of that traffic are therefore grouped by codebook, table or cipher system. The coordinator applies the same to the Polish copies of the same
traffic (lane wbh_a). Message-level lists are kept as messages.json in each lane.
- Wikisource (429), Persée (403) and the Florence State Archive (robots.txt; about 35 requests made): closed after lane print. That lane sent about 20
  requests to Wikisource after its first 429 and fetched one Persée PDF after its first 403.

## 1914-1919 messages (Daniel, 22 Dec 2026)

Daniel: "we can find WW1 ones without having to ask george". 1914-1919 finds no longer wait for George Lasry's answer.
Still no script, browser or fetch request to ww1ciphers.com (its terms bar automated retrieval). Instead, for each record:
1. compare with the stored copies of its undeciphered/unidentified lists (`research/vetting_2026-12-12_dbourdeau/ww1.json`);
2. run a web search limited to the domain ww1ciphers.com for the roll, ship or office and date;
3. search the literature and the same file for a clear text.
Write what was run and what it returned. The search engine indexes few of the site's pages, so always add: "the site's
deciphered lists were not consulted". Never write that the site has no decipherment. Replace `pending_check` with this text.
