# Free Europe Committee telex NYC-128, New York to Munich, 27 July 1955: coded control balances (Blinken OSA, HU OSA 298-1-2, record 45952; catalogue 7130)

Status: checked on the archive scans 15 Dec 2026 (section below); proposed read. Round-33 review, 10 Dec 2026: All 87 code words of the eleven amounts decode with a 34-word digit
table and the amounts check arithmetically to the cent, but nothing could be compared with the archive from here: the
Blinken OSA hosts (fec.osaarchivum.org, iiif.archivum.org) are refused by this session's network proxy, so the
telex, the eight pen-decoded sibling telexes that give most of the table, and the clear reply MUN-196 are the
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
- Values from contemporary pen decodings on eight sibling telexes (MUN-9, -11, -12, -13, -220, -250, NYC-103, -112) and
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

## Checked on the archive scans (William L. L. Williams V, 15 Dec 2026)

The Blinken OSA hosts answered from this session (fec.osaarchivum.org record pages, iiif.archivum.org images). Claude
compared the contributor's files with the scans. Google Gemini had flagged the hosts as reachable. No images are committed.

- **NYC-128** (record 45952, `fec/92/92_0456_01`, full size 1491 x 2085): `transcription.txt` matches the telex word for
  word, all 87 code words included. The telex bears the stamp « Received in CIPHER ».
- **MUN-196** (record 41425, `fec/95/95_0110_01`): Koller's uncoded reply of 28 July 1955 gives « DIFFERENCE OF
  ONESEVENZERO PD TWOTWO » and « THE ONEFOURFIVE PD EIGHTTHREE C SLANT M ». These are DIFF = $170.22 (SLAVE SINHA PAUL
  AND MOGUL BURNS) and B = $145.83 (SLAVE KIRBY MILNE AND TUAN EBAN).
- **MUN-9** (record 46650, `fec/94/94_0478_01`): the pencil decoding beside the telex gives « Dollars 100,000 » for LOBO
  SLAVE ARZA and « 1,800,000 » for SANCHO HOWE TUAN ARZA (LOBO $, SLAVE 1, SANCHO 1, TUAN 8, ARZA 00,000, HOWE million).
- **MUN-146** (record 41357, `fec/95/95_0085a_01`): the operating figure reads LOBO MILNE HOWE WEBB BECKER ZABRE MOGUL LEON
  PINTO BECKER EBAN HOLM AND BURNS ZUST PEREZ, as in `KEY.md`. This is the figure behind the third identity, which fixes
  WEBB, PINTO and HOLM.
- **MUN-153** (record 41472, `fec/94/94_1084_01`): the five amounts and the total read as in `KEY.md`. 31,200 + 7,500 +
  16,700 + 10,000 + 13,600 = 79,000 holds, giving PIKE 6, REIGN 1 and WIUM 9.
- **Blind check** (sheet MF, `williams_blindcheck_20261215/`; key stored with its SHA-256 before the sheet went out):
  William L. L. Williams V read six boxed items blind, 6/6. They were the two clear amounts in MUN-196, the two pencil
  figures in MUN-9, and the two NYC-128 code strings for $170.22 and $145.83. The same sheet carried five items for
  mazzini1859_lugano.

Count: 87 code words of 87 decode, 0 holes. All four identities hold to the cent. The three witnesses they rest on
(MUN-196, MUN-146, MUN-153) are now checked on the image. The seven values fixed by arithmetic (HOLM, PINTO, WADE, VARMA,
MILLS, YARON, WEBB) still rest on that arithmetic, but every term of it is now checked on the scans. Proposed: read.

## Count

87 cipher words (code words, PEREZ included), 0 holes by the contributor's files; confirmed against the scans on 15 Dec 2026 (section above).

## Transcription doubts

- none listed by the contributor (two blind readers agree on every word); checked on the image on 15 Dec 2026: the telex matches `transcription.txt` word for word (section above).

## Remaining gaps

- Telex NYC-128 against the scan and the sibling witnesses (MUN-196, MUN-9, MUN-146, MUN-153): done on 15 Dec 2026, closed (section above); the Blinken OSA hosts answered
- Cipher snip for the page: done 18 Dec 2026, closed; `docs/fec1955_telex.jpg` is cut from the scan `fec/92/92_0456_01` (full size 1491 x 2085) fetched in the session of 15 Dec 2026

## Escalation

- [x] siblings: the contributor used eight pen-decoded telexes and two replies of the same series
- [x] clear-pages: MUN-196 gives two of the amounts in clear (contributor's transcription)
- [n/a] known-keys: not applicable beyond the series; no printed FEC code known
- [ ] print: not searched (a FEC code from print is still unchecked)
- [x] key-rebuild: every code word of NYC-128 has a value
- [x] retry: the image check of 15 Dec 2026 closed the three listed items; no hole remains
