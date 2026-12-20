# Vetting, Muthana03 (2026-12-20, batch d)

Seven leads vetted under `research/VET.md`, reserved in issue #2878. Muthana03 ran the batch with Claude Code
(Anthropic Opus 5.5), with no sub-agents. `python research/vet.py --check vetting.json` prints `result: pass`. Each
lead has its own note in `notes/<id>.md`. No person has checked these findings.

**Revised 21 Dec 2026 after review (rebased on main):** the 2221 block is dropped: main's wave 5 pass of 19 Dec closed
2221 as `not_cipher` (the letter is clear; the ten numbers are in the endorsement of the annexed copy), our notes agree
that the letter is clear, and main's verdict stands (`notes/2221.md` is kept). 2222, 2220 and 3971 are recorded as
`{"unvetted": "Too short to analyse: N groups ..."}`, the form main used when it held 2220 and 2222 on 19 Dec, with the
full blocks kept in `blocks_held.json`. `python research/vet.py --check vetting.json` prints `result: pass` on the
rebased branch.

| Lead | Verdict | In short |
|---|---|---|
| 2222 | unvetted (too short to analyse: 4 groups) | Kata Bornemissza to Teleki, 6 July 1658 (Teleki I no. 191). Seen in print: four code groups quoted bare ('020, 550207, 4y04, 9100'), footnoted 'Megfejtetlen titkos írásjelek'. Very small. |
| 2220 | unvetted (too short to analyse: 2 groups) | Teleki to Kászoni, 24 Sept 1663 (Teleki II no. 417). Only two cipher words, '02gba4bc gng4g6fn', marked undeciphered. The lead's "3 pages, partly cipher" overstates it. |
| 2221 | (dropped; main's not_cipher stands) | Kende to Teleki, 2 Feb 1669 (Teleki IV no. 309). The letter is in clear. The only cipher is a ten-number endorsement on the annexed copy of Teleki's reply (probably a name), marked undeciphered. The lead's title is wrong. |
| 2219 | partly_read | Teleki and Rhédey, 10 and 23 Oct 1678 (Teleki VIII nos. 266, 283). The edition prints the letter-cipher word 'leggonoszabbak' deciphered. Seven name-number tokens (six distinct numbers: 73, 123, 124, 131, 139, 140, from the teleki1678 key) stay unread. They are outside the `targets/teleki1678` tables. |
| 3971 | unvetted (too short to analyse: 13 groups) | Elphinstone, Gawilghur, Dec 1803 (Colebrooke 1884 I p. 106, page image seen). 13 number groups, 'I use your own cypher'. No reading found. The original (BL Mss Eur F128/163) has not been seen. |
| 2217 | unvetted | Ginori Conti 29.137 c. 13r. Seen: four lines of sign cipher, no gloss, but only at the host's 985 px maximum. Lorenzo de' Medici, *Lettere* VI was not opened (archive.org lending copy, login). |
| 10787 | unvetted | 'Loretta's' diary. The only image online is a 600 px photo of one printed page. McCormick, *Love in Code* (1980) was not opened and is the only source for what was read. |

Count as submitted: 4 open, 1 partly_read, 2 unvetted. After the review: 1 partly_read (2219), 5 unvetted (three of them
too short to analyse), 2221 dropped.

Leads dropped before reservation: 11299 and 11295 (vetted in open pull request #2759), 2201 (#2759 records
DigiVatLib has no digitisation), 1426, 1438 and 3963 (Historic Pittsburgh and NYPL answer with an Incapsula check;
QDL and its IIIF host with a Cloudflare check). PARES answered 403 to plain HTTP, so the AHNOB leads were not taken.
Qalamos (lead 2887) answered with a bot check. Gallica and BNE leads were avoided as instructed.

The four blocks first written as open were small: two words, four groups, ten numbers and thirteen numbers. The
maintainer keeps fragments this small out of the catalogue as too short to analyse (see the revision note above). For 2221 and 2220 the lead titles describe much more
cipher than the edition prints.

Routes that worked, with no login: the EME Digitális Archívum DSpace API (`api.eda.eme.ro/server/api`, bitstreams of
*Teleki Mihály levelezése* I-VIII, all public; the item pages are a JavaScript app), the MTA REAL-d PDF of Láng 2015,
archive.org downloads, the BNCF Teca `readBook`/`showImg` endpoints, Cryptiana, Schmeh's blog, and the DECODE search
script.

Targets checked before each verdict (`git ls-tree upstream/main targets/` grepped for the surnames and shelfmarks, with
NOTES read for any hit). Only `targets/teleki1678` came up. It covers catalogue 2218, letters of Jan-Mar 1678, so it
holds none of these documents. Its key table was used as `key_held` for 2219.

What is left:
- 2217: open Lorenzo de' Medici, *Lettere* VI at the Ginori Conti 29.137 pieces of 1481.
- 10787: open McCormick 1980 p. 167.
- 3971: view BL Mss Eur F128/163 for a gloss by the recipient.
- 2219: a key for the 1678 name numbers (123-140) would close the remaining part.
