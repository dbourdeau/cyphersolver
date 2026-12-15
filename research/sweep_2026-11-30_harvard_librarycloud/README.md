# Harvard LibraryCloud (Houghton Library and Harvard manuscripts) sweep (30 Nov 2026)

The first end-to-end run of the `/sweep` skill (`.claude/skills/sweep/`, lead harness `research/harness/`), by Daniel
Bourdeau with Claude Opus 5.5 (planner and checks), Claude Haiku (triage, prior art), Claude Sonnet (rank, leaf,
vet) and Claude Opus (skeptic, not reached). In all: 18 agents, about 1.4M subagent tokens, about 60 requests to
api.lib.harvard.edu, and no block from that host.

**Why this source.** Earlier sweeps found every Harvard host returning 403 (`research/us_blocked`, the 2 Nov
Chrome pass). HOLLIS for Archival Discovery was swept once in a browser (finding aids, 18 terms, about 170 distinct
records), and the DPLA sweep only regex-filtered Harvard's catalogue records. LibraryCloud (`api.lib.harvard.edu`)
now answers with a browser User-Agent and can be filtered to Houghton and to manuscripts: item-level records not
swept before.

## Route

- `GET https://api.lib.harvard.edu/v2/items.json?q=<term>&repository=Houghton%20Library&limit=100&start=<n>`, and the
  same with `isManuscript=true` (manuscripts anywhere at Harvard). The API answers JSON (MODS) to curl and to a
  browser User-Agent, and **403 to Python's default User-Agent**. Adapter: `research/harness/adapters/librarycloud.py`.
- **Phrases are not honoured.** Quoted words are ORed, so `"in code"` returns 1.59M. Terms are stemmed: `cipher`,
  `ciphers`, `ciphered` and `"in cipher"` give the same 161 records.
- `physicalDescription.form` separates print from manuscript, so printed books are dropped in code (316 of 444).
- **Digitised count:** finding-aid components (`hou0…c…` ids) carry no raw-object url even when Houghton has
  scanned the folder, so the adapter marks its count unreliable (`DIGITIZED_RELIABLE = False`) and every queued row
  gets a leaf agent. One component (n44) was in fact scanned (ids.lib.harvard.edu IIIF).
- **Blocked:** `hollisarchives.lib.harvard.edu` (the finding-aid pages) now answers scripts with an AWS WAF challenge
  (HTTP 202, `x-amzn-waf-action: challenge`). It needs the Chrome lane; it was not bypassed.

## Terms and hits (sum of the two filters)

`cipher` 161, `chiffr*` 136, `cryptogra*` 69, `cypher` 41, `nomenclator` 34, `cifr*` 24, `steganograph*` 16,
`cifra` 15, `decipher*` 9, `decypher*` 6. Dropped after the count: `ciphers`, `ciphered`, `"in cipher"` (same
stemmed set), `"in code"` (1.59M, ORed), and `cifrata`, `cifrado`, `"secret writing"`, `"secret alphabet"` (0).

## Funnel

| Stage | Who | Out |
|---|---|---|
| harvest | adapter | 444 distinct records |
| rules | code | 328 dropped: 316 printed, 12 after 1950 |
| triage | Haiku, 3 batches | keep 78, key 2, drop 36 (all 36 read by hand: ciphering, i.e. arithmetic, books; monograms on bindings; figured bass; a composer named Cifra; none wrong) |
| dedup | code | 4 known: the Bazaine letter (catalogue), the Georgia correspondence and the Parker daybooks (leads) |
| rank | Sonnet | A 23, B 3, C 48 |
| stages 4–7 | workflow | 5 queued → 1 closed, 4 unvetted, 0 open |

**Tier A not queued: 20 files of the Georgian government in exile** (Houghton, Georgia (Republic) records,
1914–1958: "letters in cipher", "cipher telegrams", 1921–1930s). The whole series is already **lead 1286**. Dedup
did not catch these because finding-aid components carry no shelfmark to match. They are listed in `review.md` as
the item-level breakdown of lead 1286, for whoever vets it.

## Finds

- **n182, Charles Edward Stuart, 25 letters signed "Malloch", 1744** (to an unspecified recipient, possibly the comte
  d'Argenson; Houghton, finding-aid component hou03184c00836): unvetted. The description names only a cipher name;
  whether the letters carry ciphertext is unknown until someone sees them. The finding-aid page is behind the WAF.
  The Windsor Stuart Papers calendar for 1744 was not opened. The best lead of the run.
- **n79, Holls to Stanford Newell, 18 Apr [1899], a copy of a cipher telegram with two transcriptions** (Holls
  papers, hou01314c00145): unvetted. The two transcriptions are probably its decipherment; FRUS 1899 was not opened.
- **n365, "Lettres de S.A.R. de S. au Marquis de Bagnasco", 1693?** (Houghton Stolberg Kz 15): unvetted. The
  catalogue calls the 18 letters apparently fictitious steganographic examples to Haas, *Steganographie nouvelle*
  (Kassel 1693), so no enciphered text is confirmed.
- **n69, "Unidentified (ms. cipher & notes in Latin)"** (hou01543c14086): unvetted. It sits in a printed-book
  provenance file, so it is probably an owner's note on a book.
- **n44, Adee papers, "Telegram received in cipher", London, 12 Mar 1900**: closed. The scan (seen at 1800 px, and
  checked by the main session) is the typed clear text of the telegram ("British Government not probably able
  publish China correspondence…", signed White); no ciphertext survives.
- Key leads (2): n336 (August II of Braunschweig-Lüneburg, a compendium, presumably his *Cryptomenytices*
  material) and n339 (della Porta, on secret notation).

## What is left

- **The Chrome lane for `hollisarchives.lib.harvard.edu`**: n182 first (the Malloch letters; look for a digital
  object), then n79 and n69, and the 20 Georgian files for lead 1286.
- Tier B and C rows (51), unqueued; tier C is almost all modern or about cipher.
- Editions: the Windsor Stuart Papers calendar (1744), FRUS 1899, Haas 1693.
- Other Harvard repositories through LibraryCloud (Baker, Schlesinger, the Law School's manuscripts) were covered
  only by `isManuscript=true`. A `repository=` pass for each would be more complete.
