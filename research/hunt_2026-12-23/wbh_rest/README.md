# Lane wbh_rest: CAW-WBH I.301.8 files not delivered to the 22 December lanes

Vetted 23 December 2026 by Claude Opus 5.6 (swarm lane wbh_rest). This lane used no network. The PDFs came one at a time from the
coordinator's downloader into the scratch folder `wbh2/`. All links are the archived PDF URLs the coordinator uses.

`build_records.py` writes `ready.json`, `messages.json`, `attach.json` and `held.json` from its own text and from
`attach_src.json`, `held_src.json` and `low_number_transcription.txt`. `PYTHONUTF8=1 python research/hunt_2026-12-23/check.py wbh_rest` prints `result: pass`.

## Method

For each file, the catalogue entries and sweep folders that cite each PDF page were listed first, using a page index built
from `catalogue.json`, `research/leads.json` and the sweep folders. Every page was then looked at on 5x3 contact sheets,
and each cipher page not already entered was zoomed. Digit-pair messages were tested with all 51 pair tables held in
`targets/` (NATISK, TRUD, OREOL, ANCHAR, SWET, SOLNZE, RESPUBLIKA and the others), each at 100 additive shifts and both
phases, against a Russian 4-gram score and permuted controls. Four-digit messages were tested with the SOLNZE C1-C4 tables.
Groups were looked up in the catalogue, the leads and the target transcriptions. `research/archive_sweep_2026-10/known.py`
was run for each record, and the DECODE dump in `research/catalogue_harvest/decode/` was grepped for the fonds: no I.301 records.
Tomokiyo, Lasry and the literature were not checked (no network). The 1919 records were compared with
`research/vetting_2026-12-12_dbourdeau/ww1.json`, which has no group or reference of theirs; the site's deciphered lists were not consulted.

## Files paged whole (PDF pages)

| File | Pages | Result |
|---|---|---|
| 628/1 | 1-100 | Records: p. 59 (Budapest to Moscow, reference 20240) and pp. 55 + 64 (two Moscow five-digit fragments). Others are entered (7063, 7065, 7069, 7070, rakovsky1919) or in clear. |
| 631/1, 631/2 | 1-101, 1-100 | The bureau's notebooks of recovered key tables; no open message. |
| 632/2 | 1-130 | Typed Polish translations of read telegrams; no ciphertext. |
| 648/1, 648/2 | 1-130, 1-130 | NATISK, July 1920, glossed or with the key held; the April 1920 system, glossed; pp. 82-84 and 86-87 are in the bureau’s key no. 34, "Fortuna" (`fortuna_key34.md`, issue #3708); p. 85 = 7081. Nothing new. |
| 650/1 | 1-117 | Typed and handwritten Polish translations ("Tłumaczenie szyfrogramu"), 1920-1922; no ciphertext. |
| 651/2 | 1-60 | p. 58 attached to 12177; p. 59, two NATISK messages read (held). |
| 652/2 | 1-164 | Polish General Staff telegrams (Kod St I); nothing new. Pp. 161 and 164 were seen only on the contact sheet. |
| 654/2 | 1-140 | pp. 31-32: digit-pair substitution, key recovered here (held, see below); p. 51 RESPUBLIKA, key named (held); glossed radio-service code pp. 1-16, 82; Series G pp. 17-43 (key held); Bragin-Tehran 1923, glossed. |
| 654/1 | 1-140 | Glossed radio-service code sheets of June 1920; p. 67 UKR-RAK Series G message read with the held square (held); pp. 61-66 Series G, partly glossed; pp. 27-28 (ATH five-figure) and 30 (four-figure ending in clear Russian) not assessed; an earlier version of this row called them Polish own traffic, which was wrong. |
| 664/1 | 1-140 | Kawalerja volume (key held): glossed and pencil receptions (held). pp. 127-136, 5CH to 7CO of 23 Dec 1920, about 300 groups (sheets 686/I-X, with p. 102), no reading found with the Kawalerja table and the additives tried: ready record. pp. 104-107 (SER nr 286, six-figure mixed with clear Russian) not assessed; p. 120 attached to 9603. |
| 664/2 | 1-140 | 5CH/5ZU to 7CO six-figure traffic of 23 Dec 1920 (added to the 664/1 record); Kawalerja and KLUB copies (held); p. 81 Kinval nr 2 read with the held key (held); p. 79 Kinval nr pervyj (attach 9539); pp. 84-86 'Kirkod' five-figure, two messages of Nov 1922 and 5 Feb 1923 (record); p. 140 'Komanda' four-figure, March (1921 inferred) (record). Not assessed: pp. 11-12 (four-figure RAK de 7CO, 24 Dec 1920), pp. 21-26, 31-32 (Soviet six- and five-figure receptions). |
| 664/3 | 1-60 (pp. 61-142 not viewed; Kwadrat traffic cited by kwadrat1921) | pp. 1-2 the rest of 'Komanda' (record); pp. 3-11 Kometa 1922 and pp. 35-52 Komunar 1921, both read by the bureau (held); pp. 13-31 six-figure messages of 17 Nov 1920: already catalogue 9537 (attach); an earlier draft made them a new record, withdrawn. p. 28 belongs to another, five-figure message. |
| 658/2 | 1-140 | Bura/Burja three-figure traffic of Jan-Feb 1921 (not Kaspij, as an earlier version said), read and translated by the bureau (held); pp. 4-12 a five-figure Mykolaiv-Moscow message of May 1921 with the bureau's translation. Nothing for the catalogue. |
| 665/1 | 1-45, 46-60, 76-90, 121-140 viewed (61-75, 91-120 not viewed; most cited) | pp. 19-24 'Kuzniec' six-figure message no. 119/k.d., Dec 1920, additive stripped by the bureau (held after the second reader: key recovered and read; the bureau's pencil Russian and Polish translation are on pp. 22-24); Kwadrat p. 28 and KLUB, Kiwer, Kinval, Kawalerja, Kaspij receptions (held). p. 29 (Rowne 25 Nov 1921, 5ZN to 3BV no. 49, six-figure, pencil pair notes) not assessed. |
| 665/2 | 1-140 | Kaspij (held, mostly glossed), Kawalerja worked sheets pp. 94-96 and glossed April five-figure pp. 52-58 (held); attachments to 12174 (pp. 21-24, the REG-HRK Moroz messages), 8536 (Karabin copies), 11283, 9544, 9550. Not assessed: pp. 65-66 (six-figure groups mixed with clear Russian, 'tok sevastopolja 3 janvarja 1921 goda nr 118/12/ch', to Moscow; perhaps the Karabin style, not tested); pp. 82, 100-104 faint pencil five-figure copies not legible at sheet scale. p. 46 is clear text. |
| 667/2 | contact sheets 001, 031, 046, 121, 181 (others not viewed) | TRUD five-figure traffic, July 1920 (held, targets/trud1920); pp. 181-188 glossed letter cipher (held; p. 187 = 6954). |
| 666/1 | 1-140 | Vienna attache lists (pp. 1-31) and OREOL receptions of 24-26 May 1920 with interlinear decipherment: held (targets/oreol1920). |
| 666/2 | contact sheets 001, 061, 136 only | OREOL, May 1920, the source of targets/oreol1920: held. Rest not viewed. |
| 657/1 | 1-140 | pp. 117-119 attached to 9594; pp. 33 and 81 read with the 654/2 key (held); p. 5 glossed (held). The rest are entered (6194, 9591-9596, 10644) or glossed. |
| 663/2 | 1-166 | Record: Kopp's low-number code (pp. 10, 56-57). PALLADA pages attached to 6852; p. 130 attached to 9219; witnesses of 9119, 9125, 9135, 9137, 9144, 9147, 9218, 9221 (direction Moscow to Berlin, Karakhan, 25 March 1921 no. 644/3), 6880 and 1281. |
| 667/1 | 1-140 | OREOL pp. 3-99 (key held); TRUD pp. 100-140, several read with the held table (held). 6956, 6957 and lead 8969 are entered. |
| 669/1 | 1-140 | Record: p. 87 four-digit 3GA radiogram. NATISK pages read or glossed (held). 6979 and 6981 are entered. |
| 671/1 | 1-140 | p. 97 attached to 6987. 6983-6988 and 6993 are entered. |

## Finds

- **Ready (4):** the 3GA four-digit radiogram of mid-August 1920 (669/1 p. 87); Kopp's low-number code of March 1921 (two
  messages, 184 groups, every group two numbers not above 13 and 31: 663/2 pp. 10, 56-57); Budapest to Moscow, reference
  20240, fifth part, 22 July 1919 (628/1 p. 59, a transposition with its own reference number, so judged its own key); two
  Moscow five-digit fragments of 20 and 22 July 1919 (628/1 pp. 55, 64; grouped by the same uneven use of digits, not proven to share a key).
- **Key recovered here:** 654/2 pp. 31-32 (no. 108/chf, 2 February 1922) is a simple substitution of digit pairs. A solve
  against a Russian 4-gram model gives 26 pair values and readable Russian about telephone and telegraph links and the
  Sudzhuk spit. The same key reads 657/1 p. 33 (a horizon visibility report, 6 February 1922) and in part 657/1 p. 81
  (Sevastopol, 20 January 1922). It is listed under held, not as an open lead, and could become a target folder.
  Catalogue 7091 (no. 69/chf, March 1922) does not read with this key.
- **Radio-service code of June-July 1920:** the bureau's glossed sheets in 654/2 (pp. 1-16, 82) give these values: 9687=1,
  2474/2414=2, 1032=3, 3795=4, 6849=5, 7320=6, 8953=7, 0211=8, 4166=9, 5508=0, 8688=рад, 8689=пят, 9956=арм, 9958=арми,
  0323=ска, 7323=о, 1689=е, 6324=ла, 2500=в, 0218=с, 3478=июня, 0509=радиостанция, 7952=номер, 7953=ночи, 7794=ов,
  6215=комиссар, 6955=кр, 5790/5792/5795=точка, 7501=начрадио, 6165=ко, 6166=ком, 4798=час, 0684/0687=т(а), 1954=д,
  0031=ста, 3951=з, 3506=сми/сии, 6471=на, 8794=пред, 2036=всюду, 3792=и, 8844=пос, 8797=пре. Catalogue 6983, 6987, 6988
  and 6992 use this code and may be readable from these values. This was not tried here.
- 6976, 12177 and 651/2 p. 58 share one four-digit code (the 3GA code of August 1920).

## What is left

Delivered but not paged by this lane: 667/2 (beyond five contact sheets), 666/2 (except three sheets), 667/2, 668/2, 670/2,
671/2, 672/2, 628/3, 631/3, 632/3, 648/3, 649/3, 653/3, 655/3, 664/3 pp. 61-142, 672/3, 640/4, 628/4, 653/4, 657/4, 631/4, 654/4, 655/4 (all delivered by 02:40 on 23 Dec). Contact sheets of 668/2 were made but not read. 665/1 sheets 061, 091 and 106 not viewed. The lane stopped here because its working context ran out, not because the downloader stopped: the log showed no 'refused' or 'done'. Not
delivered at the time of writing: 663/1 (404) and the others in the wbh_b, wbh_c and wbh_d lists.
Not tried: the 1919 records against the keys of `targets/kun1919` and `targets/rakovsky1919` (the 20240 text starts late
and has gaps, so its column length is unknown); the four-digit 3GA radiogram against the radio-service code above.


Process note: the `searches` entries 'known.py ...' on the 664/1-2, Kirkod, Komanda and Kuzniec records were written before known.py had been run; it was then run (23 Dec) for 5ch, kirkod, komanda, kuzniec, polpred and 686/I, with no hit outside this lane's own README.

## Second reader, 23 Dec 2026

All 8 ready records and the 14 attachments were checked against the scans (`verified.json`). 'Kuzniec' (665/1 pp. 19-24)
moved to held: the pair table was rebuilt from the bureau's stripped differences and reads the message, and the sheets
carry the bureau's own pencil Russian (pp. 22, 24) and Polish translation (p. 23). Corrected: 5CH is 5LCH, and the
traffic is a message in parts (parts 4-7 in 664/2); 628/1 p. 55 is 18 July 1919, not 20 July; two Kopp group readings
and the format counts; the Kirkod folios and the size of message b; the Komanda direction (4UEH to 4ICH). `build_records.py`
was not rerun and does not carry these corrections: do not regenerate the JSON from it.
