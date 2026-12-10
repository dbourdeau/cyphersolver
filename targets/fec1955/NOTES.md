# Free Europe Committee telex NYC-128, New York to Munich, 27 July 1955: coded control balances (Blinken OSA, HU OSA 298-1-2, record 45952; catalogue 7130)

Status: in progress (round-33 review, 10 Dec 2026). All 87 code words of the eleven amounts decode with a 34-word digit
table and the amounts check arithmetically to the cent, but nothing could be compared with the archive from here: the
Blinken OSA hosts (fec.osaarchivum.org, iiif.archivum.org) are refused by this session's network proxy, so the
telex, the nine pen-decoded sibling telexes that give most of the table, and the clear reply MUN-196 are the
contributor's transcriptions only. A proxy refusal is not an outside blocker; with the hosts allowed this can be
checked and written up.

Vera and Donald Blinken Open Society Archives, Budapest, HU OSA 298-1-2 (Free Europe Committee, President's Office,
encrypted telex communication), NYC-128, 27 July 1955, Augustine (New York) to Koller (Munich), record 45952, frame
92/92_0456_01 (`https://fec.osaarchivum.org/record/45952/`). Clear English telex with the dollar amounts in code words.

**Contributed by Viktor Kvant (GitHub Precatio, ORCID 0009-0005-3886-6007, Tydverk), PR #1703 and issue #1704,
10 Dec 2026**, with AI agents. Files kept as sent: `README.md`, `KEY.md`, `SOURCES.md`, `transcription.txt`,
`blind_pass1_reader_a.txt`, `blind_pass1_reader_b.txt`, `key.tsv`, `decryption.txt`, `reading.tsv`, `reading.md`,
`relabel_checks.md`, `verify_replay.py`, `verification/` (one pre-registered held-out test, RFC 3161 token).

## What the contributor reports

- A digit code of 1955: three code words per digit (0 PAUL RAZA ZUST, 1 REIGN SANCHO SLAVE, 2 BURNS MOGUL ORYX, 3 DAHL
  EBAN HOLM, 4 KIRBY MILLS ZABRE, 5 MILNE OSIER PINTO, 6 PIKE, 7 SINHA SMART THYE, 8 TUAN VARMA WADE, 9 WEBB WIUM
  YARON), PEREZ after the cents, unit words LOBO ($), BECKER (hundred), LEON (thousand), ARZA (00,000), HOWE (million);
  replaced on 29 Nov 1955 (NYC-182).
- Values from contemporary pen decodings on nine sibling telexes (MUN-9, -11, -12, -13, -220, -250, NYC-103, -112) and
  a coded five-term sum in MUN-153, the clear amounts $145.83 and $170.22 in Koller's reply MUN-196 (28 July 1955), and
  the coded Munich figure of MUN-146.
- NYC-128: eleven amounts, 87 code words, all decoded; A - B = C ($31,588.18 - $145.83 = $31,442.35) and
  CF_MU - CF_NY = DIFF ($5,942,387.37 - $5,942,217.15 = $170.22) hold to the cent.
- Held-out test (RFC 3161, `tools/holdout`): `group` metric on pen-decoded MUN-10 and MUN-5, 11 groups: 1.000, best
  control 0.545, validated.

## Checked at the review

- `python tools/holdout/check.py fec1955`: 1 result valid (order shown by the RFC 3161 token). `verify_replay.py`: 87 of
  87 code words, the four identities true, 0 mismatches.
- Key provenance from `key.tsv`: 7 values (HOLM, PINTO, WADE, VARMA, MILLS, YARON, WEBB) are fixed only by arithmetic on
  NYC-128 itself and the coded MUN-146, not by a pen decoding or a clear amount. The identities constrain them well
  (B and DIFF are given in clear in MUN-196), but they are derived from the text they read. The held-out test covers 11
  groups of 10 code words, three of them (HOLM, PINTO, PIKE) among the arithmetically derived ones.
- Not checked: the telex image, the sibling pen decodings, MUN-196 and MUN-146 (hosts refused here).

## Count

87 cipher words (code words, PEREZ included), 0 holes by the contributor's files; to be confirmed on the image.

## Transcription doubts

- none listed by the contributor (two blind readers agree on every word); not checked on the image here (host refused).

## Remaining gaps

- Telex NYC-128 against the scan - blocker: workable; iiif.archivum.org refused by this session's network proxy
- Sibling witnesses (pen decodings, MUN-196 clear amounts, MUN-146) - blocker: workable; fec.osaarchivum.org refused here
- Cipher snip for the page - blocker: workable; same hosts

## Escalation

- [x] siblings: the contributor used nine pen-decoded telexes and two replies of the same series
- [x] clear-pages: MUN-196 gives two of the amounts in clear (contributor's transcription)
- [ ] known-keys: not applicable beyond the series; no printed FEC code known
- [ ] print: not searched
- [x] key-rebuild: every code word of NYC-128 has a value
- [ ] retry: after the image check
