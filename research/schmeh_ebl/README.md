# Klaus Schmeh's Encrypted Book List: the unsolved books (2026-12-15)

The [Encrypted Book List](https://scienceblogs.de/klausis-krypto-kolumne/klaus-schmehs-list-of-encrypted-books/)
(EBL) has 129 entries, 00001–00129, read on 15 Dec 2026. The page is frozen like the rest of Cipherbrain, so its
status flags are as of 2022 or earlier. Daniel Bourdeau asked for the unsolved ones to go into the catalogue, and
this folder takes them through the vetting gate. Claude session of 15 Dec 2026 (Claude Opus 5.5), with two research
subagents for the web checks. I viewed the cipher images of the four promoted books myself.

## What was taken

Of the 129 entries, 35 are flagged unbroken, unsolved, partly solved or "?", or carry an "only small part decrypted"
note (Rinzi). Thirteen of them are historical, or are books that could be ciphers:

| EBL | Book | Lead / entry | Outcome |
|---|---|---|---|
| 00002 | Codex Rohonci | none | Left out: a famous target (`FAMOUS` in `docs/_check_writeup.py`), kept out of the catalogue like Voynich |
| 00003 | James Hampton's notebook | **#10779** | **Promoted** |
| 00014 | Blitz ciphers | **#10780** | **Promoted**. Authenticity unsettled; recorded in the entry |
| 00088 | Ernest Rinzi's journal | **#10781** | **Promoted**. Gaffney's key is in print but reads only about seven lines (`key_held`) |
| 00113 | Guy de Cointet, *A Few Drawings* (1975) | **#10782** | **Promoted**. The EBL index calls it "Quelle/Source"; the entry and the posts call it *A Few Drawings* |
| 00101 | Erich Pieper's diary | #10783 | Closed, read: Gerry Haynaly, Jan 2020. The EBL flag is stale |
| 00112 | Guy de Cointet, *A Captain from Portugal?* | #10784 | Closed, read: Cipherbrain readers, 2021–22 |
| 00055 | Joseph Rosseel's diary (EBL "Russeel") | #10785 | Closed, not a cipher: shorthand |
| 00081 | Masonic Rebus Book | #10786 | Closed, not a cipher: picture rebus |
| 00065 | Anonymous cipher diary, MHS Ms. Sbd-133 | #2081 (existing) | Already a lead, closed `not_cipher` (shorthand) on 16 Nov 2026; not re-added |
| 00024 | "Loretta's" diary | #10787 | Lead, not vetted: the only source is McCormick, *Love in Code* (1980), not online |
| 00102 | Europa Redux manuscript | #10788 | Lead, not vetted: whether it is a cipher is unsettled, and the present owner is unknown |
| 00106 | Ludwig Göbel's notebook | #10789 | Lead, not vetted: probably Morse practice text. Held as on 8 Dec 2026 (`research/sweep_2026-12-08_scans1000_progress/`) |

The other 22 flagged entries were left out of the catalogue:
- **Modern online puzzles or art:** Penitentia, Ricardus, Book of Woo, Vick Industries, Cicada 3301 Rune Book, 21st Century Voynich, Sketchbook Codex, Tengri 137, Dorn, Arcturus.
- **Settled:** Codex Seraphinianus (asemic, on the author's word) and the Rilke cryptogram (typewriter practice). See `research/top50/NOTES.md`.
- **Private recent diaries with no ciphertext online:** Natasha Holme's, Neil's, manic_fuzz's, the unknown woman's, the Romanian diary, the VK manuscript, the 2015 unknown diary, the Monoco manuscript.
- **Cylob cryptogram:** private sheet.
- **Voynich:** famous target.

## Checks

- **Seen.**
  - Hampton p70 (Stamp's scans of the AAA microfilm).
  - Blitz leaf 15308037860 (Cipher Mysteries).
  - Rinzi page 1 (Cipherbrain 2017).
  - The de Cointet 13×13 grid (still from the Air de Paris video, Cipherbrain 2022).
  - Each was viewed in full; the image URLs are in the vetting blocks. The images were kept in the session scratchpad only.
- **DECODE.** `research/sweep_2026-11-11_german/decode_search.py` on Hampton, Hamptonese, Blitz, Rinzi, Cointet, Illinois and "Museum of Modern Art". No record. The Hampton hits are Hampton Court letters of 1559.
- **Tomokiyo and Lasry.** Cryptiana `unsolved.htm` and `GL.htm` were fetched on 15 Dec 2026 and grepped for every name. The only hit is "Hampton Court" in GL.htm.
- **Duplicates.** `known.py` on the names, owners and shelfmarks. Results:
  - Hampton: a mention in `research/us_wars` (left out there as post-1950).
  - Blitz: the HCPortal index record.
  - Rinzi: `research/dpla_smithsonian` (left out in Nov 2026 as broken; the 3 Nov rule on keys lets the unread bulk in).
  - Pieper and Göbel: the 8 Dec progress notes.
  - The MHS diary: lead #2081.
- **Literature.** The Cipherbrain posts and comment threads, Cipher Mysteries, HistoCrypt 2019 (Rinzi) and Stamp and Le 2005 (Hampton), plus web searches for later decipherments. The sources are linked in each entry.

## Files

- `candidates.json`: the eleven rows, merged by `research/archive_sweep_2026-10/merge.py --write` (ids 10779–10789).
- `vet.py`: writes the vetting blocks into `research/leads.json`. It was run before `--promote` and `--close`.
- `repositories.json` gained three holders: `saam`, `uiuc-rbml` and `moma`.
