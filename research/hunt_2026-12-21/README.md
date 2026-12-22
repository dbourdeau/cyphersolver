# Archive hunt, 21 Dec 2026

A sweep in 24 lanes for open ciphertexts not yet in the catalogue. **586 entries promoted**: 249 seen on a scan,
9 seen as printed ciphertext or transcription, 328 not online and entered from the archive's own description. Rules: `BRIEF.md`.

| Lane | Promoted | Scan | Print | Not online | Held | Catalogue ids |
|---|---|---|---|---|---|---|
| [backlog_a](backlog_a/README.md) | 15 | 0 | 0 | 15 | 186 | 1196, 1215, 1217, 1241-1242, 1257, 1262, 1573, 1941, 1990, 2089, 2172-2173, 2398, 2454 |
| [backlog_b](backlog_b/README.md) | 25 | 7 | 1 | 17 | 209 | 2488, 2496, 2502, 2519, 2596, 2609, 2623, 2709, 2727, 2729-2730, 2749, 2776, 3954, 3961, 7041, 7052, 7281, 11399-11405 |
| [baltic_central](baltic_central/README.md) | 16 | 2 | 0 | 14 | 32 | 11406-11421 |
| [cehm](cehm/README.md) | 33 | 33 | 0 | 0 | 109 | 11422-11454 |
| [church](church/README.md) | 4 | 1 | 0 | 3 | 4 | 11455-11458 |
| [commonwealth_asia](commonwealth_asia/README.md) | 4 | 1 | 0 | 3 | 21 | 11459-11462 |
| [digital](digital/README.md) | 41 | 41 | 0 | 0 | 32 | 11463-11503 |
| [fr_nl_de](fr_nl_de/README.md) | 63 | 5 | 0 | 58 | 36 | 11504-11566 |
| [france_depts](france_depts/README.md) | 57 | 0 | 0 | 57 | 40 | 11567-11623 |
| [germany](germany/README.md) | 24 | 1 | 0 | 23 | 47 | 11624-11647 |
| [hcportal](hcportal/README.md) | 9 | 9 | 0 | 0 | 13 | 11648-11656 |
| [iberia_latam](iberia_latam/README.md) | 110 | 108 | 0 | 2 | 91 | 11657-11766 |
| [italy](italy/README.md) | 29 | 0 | 0 | 29 | 56 | 11767-11795 |
| [italy_north](italy_north/README.md) | 29 | 0 | 0 | 29 | 18 | 11796-11824 |
| [latam_spain2](latam_spain2/README.md) | 8 | 8 | 0 | 0 | 6 | 11825-11832 |
| [letter_dbs](letter_dbs/README.md) | 13 | 0 | 6 | 7 | 13 | 11833-11845 |
| [movements](movements/README.md) | 9 | 9 | 0 | 0 | 16 | 11846-11854 |
| [mss_museums](mss_museums/README.md) | 24 | 15 | 0 | 9 | 48 | 11855-11878 |
| [nordic_balkan_alpine](nordic_balkan_alpine/README.md) | 10 | 4 | 0 | 6 | 32 | 11879-11888 |
| [north_america](north_america/README.md) | 5 | 4 | 0 | 1 | 21 | 11889-11893 |
| [poland_slovakia](poland_slovakia/README.md) | 30 | 0 | 0 | 30 | 31 | 11894-11923 |
| [print](print/README.md) | 8 | 0 | 2 | 6 | 21 | 11924-11931 |
| [uk_india](uk_india/README.md) | 18 | 1 | 0 | 17 | 37 | 11932-11949 |
| [velikie](velikie/README.md) | 2 | 0 | 0 | 2 | 9 | 11950-11951 |

## What the count means

- Messages opened one by one on a scan count singly. Where nothing was opened, one correspondence in one cipher is one entry.
- The entries not online rest on finding aids and printed inventories. The leaves were not seen; a decipherment that the description
  does not mention cannot be excluded, and many of the relevant editions were not opened. Each entry says which.
- Messages read during the hunt, with a printed code book, a key on file or a crib, were held and not entered (`held.json` in each lane).

## Access

- Many sources were read by script although their robots.txt disallows the paths. Daniel Bourdeau decided on 21 Dec 2026 to keep these records.
- Several hosts refused or rate-limited the script and are closed to it: see the lane READMEs. In five cases requests went on after a refusal
  (Google Books, the DDB image host, the IISG image host, Francke Halle in Chrome, Regesta Imperii in Chrome). Three Regesta Imperii records wait in
  `letter_dbs/pending_route.json`. An Australian War Memorial record and an Archives nationales scan (Condé 1792) were left out.

## Corrections made to existing entries

`fixups.py`: catalogue 11345 removed (the sender's letter of the next day gives its full text), 568 (five shelfmarks), 2023 (an 1891 edition to check),
2475 (folios of lead 2489 added); leads 11379, 11380 and 11382 folded into the entry for dell'Orsa's letters from the Spanish court.

## Follow-up

`MERGE_NOTES.md` lists candidate keys, messages read in part and write-up candidates. Scripts: `merge.py`, `keep_eol.py`, `finish.py`.
