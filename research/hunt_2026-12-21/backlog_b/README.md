# Backlog, second half (21 Dec 2026)

Source: `research/leads.json`. The 410 leads with no verdict, or with `open`, `hold`, `pending` or `unvetted`, were sorted by id; this lane took the second 205 (ids 2473 to 11395). The 19 `held*.json` files of earlier sweeps were also gone through; `held.json` has one row per group, with `from_file`. Files here: `ready.json`, `held.json`.

## What was done

Every lead's own note and the 16 Nov 2026 vetting proposals (`research/vetting_2026-11-16_*/proposals.json`, never merged) were read. Sources were reopened only where a check looked able to change the answer. In `held.json`, `basis` says how far each lead was checked.

| Route | Result on 21 Dec 2026 |
|---|---|
| Hungarian National Archives database (MNL) | Works by script. No images. |
| DAVEL, Archives cantonales vaudoises | Works by script now. The language field says `Crypté`. |
| Sotheby's lot page | Works. Two of eleven pages shown. |
| Internet Archive | Fiedler's volumes and the Modena PDF opened. Briefly offline during the session. |
| Wikimedia Commons, Late Qing conference archives (facsimile) | Works. Four telegram pages viewed. |
| Hadtörténelmi Közlemények 2012/4 (epa.oszk.hu) | Works. |
| PARES, BnF Archives et manuscrits | 403 to scripts. Stopped; earlier readings of the records were used. |
| Archivio di Stato di Modena | Connection closed. The Internet Archive copy was used. |
| Archivio di Stato di Napoli | JavaScript shell only. |
| Cambridge ArchiveSearch, Archives Hub | 403. Stopped. |

DECODE, Tomokiyo and Lasry were checked in the copies kept in the repository, not on the live sites.

## Second pass, same day

114 held leads had been left on their earlier note. The `basis` field in `held.json` now says what was done with each.

| What was done | Leads |
|---|---|
| Record, edition or image reopened | 48 (3 now ready, 4 closed, 41 held) |
| Named check tried by search or edition; the source text was not reached | 19 held |
| Site tried; it refused or did not answer | 21 held |
| Not tried: login, check page, photo order, PARES, BnF, or needs a specialist reader | 26 held |

- **San Juan telegram, 1917 (7041), ready.** Compared with the Department of Justice word code on ww1ciphers.com: it is that code. The published spelling key gives Karlsruhe and Kronprinz; eight code words have known meanings. The telegram itself is not read there or in its file.
- **Madras council to Clive, 1758-59 (3961), ready.** Two letters the British Library calls partly in cypher; not in the 1759 edition.
- **Macartney and council to Anderson, 1782 (3954), ready.** Cut down to ff. 102-105, the folios the catalogue names. Davies's 1950 edition of Macartney's letters was not opened.
- **Closed.** 2660 is a code, with no message. 3948 is covered by `targets/jessen1704` and its three catalogue entries. 3978 and 4229 were read at the time.
- **Madero, 1910 (7281), stays ready.** The edition is on the Internet Archive (`afim-epistolario-t-2`). It prints both passages with no reading, and its technical note leaves the letters to Sara Pérez de Madero unsolved.
- **Baku radio message (9548).** The Station 11 copy has pencilled letters under the first lines, so it was partly read at the time.

The Italian state archives of Florence, Genoa and Modena gave no reply all day, which blocks eight leads.

## New evidence

- **Louis XIV to d'Aumont, 1667 (7052).** First page viewed: rows of numbers with nothing between the lines.
- **Este to Manfredi, 1395.** Held on 6 Dec because the facsimile had not been seen. Seen now; Cremonini says it is still unread. It has no lead id.
- **Four Qing telegrams, 1907 and 1909.** Held on 7 Dec in case a public code explained them. Their siblings have since entered the catalogue on the same evidence (7143-7151, 8567-8573), so these are ready too. Pages viewed: bare number groups. No lead ids.
- **Rákóczi archive (2488).** Split by writer: Dániel, Fierville and Szent-Ivány are ready. Klement's letter of 18 Sept 1711 is held: Fiedler, *Actenstücke* II (1858), no. 102, prints his report of that date in clear, and the archive has two different texts of that date.
- **Wrisberg to Saint-Saphorin (2776).** Narrowed to seven pieces. DAVEL marks five more correspondents of the same man as `Crypté`; they are in `held.json` because the records do not say which letters are in cipher.
- **BnF rows (2727, 2729, 2730).** Each cut down to one correspondence. The duke of Nevers's own minutes were left out, since they may be the clear drafts.

## For whoever merges

- Dell'Orsa to Ottavio Farnese (11379, 11380, 11382) is the same correspondence as lane `italy`'s Toledo entry. Add the leaves there.
- 2489 belongs with catalogue 2475.
- Lead 2586 also lists GStA Rep. 64 Nr. 935, now used by 2496.
- Most ready records are not online. They rest on the archive's wording, and a decipherment on the leaf cannot be excluded.
- The two Westphalian files cannot be ordered before 31 May 2029.
- `check.py` reports duplicates only against a record's own lead.

## Left to do

- Compare Osuna 1579 (2702) with the CODOIN volumes.
- Read the Spanish ministry page that may show the Caracena letter (2704).
- Find *Letters to Grant Richards* (1952) for the Rolfe cipher letter (2812). Two searches failed.
- Open Davies, *Private Correspondence of Lord Macartney* (1950), for the letters to Anderson (3954).
- Ask Lausanne which Whitworth, Robethon, Robinson, Schaub and Auersperg letters are in cipher.
