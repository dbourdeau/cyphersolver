# Lane wbh_x2: CAW-WBH I.301.8 files left by wbh_rest (23 December 2026)

Vetted by Claude Opus 5.6 (swarm lane wbh_x2). This lane made no network request. The PDFs were already on disk in the
coordinator's scratch folder `wbh2/`. Links are the archived PDF URLs the coordinator uses.

`build_records.py` writes `ready.json`, `messages.json`, `attach.json` and `held.json` from its own text, `held_src.txt`
and `attach_src.json`. `PYTHONUTF8=1 python research/hunt_2026-12-23/check.py wbh_x2` prints `result: pass`.
`nol.py` decodes digit pairs with the bureau's НОЛЬ table (657/3 p. 19).

## Method

The catalogue entries, leads, targets and sweep folders that cite each PDF page were indexed first (wbh_rest's `idx.py`,
rerun with the 23 December lane folders added). Every page was looked at on contact sheets (15 or 24 a sheet, 40 a sheet
for 664/5). Cipher pages not already entered were enlarged to 700-1,300 px. Key tests used the held tables in `targets/`:
Kwadrat (pair rule and table), Series G (30x30 square), Kubaniec, Krasnyj, Kinval, Kawalerja and the bureau's НОЛЬ table.
For six-figure messages I also measured the index of coincidence of the digit pairs under each held additive, under the
Kwadrat rule and under all 1,440 variants of that rule (`ic.py`, `ic2.py`, `addic.py` in the scratch folder).
The Kwadrat message of 17 November on 664/3 p. 104 reads with the held table and gives IC 4.6. Kursk gives 5.3 with its own additives.

## Files paged (PDF pages)

| File | Pages | Result |
|---|---|---|
| 657/4 | 1-73 | XVI Army delegation papers (xviarmy1921: pp. 1-8, 19, 30-31; 6189, 6191, 6192); 12th Army delegation, Nov 1920, glossed (pp. 34-49); Bragin-Tehran 1923 traffic, glossed, key НОЛЬ (pp. 21-28, 66-73); p. 29 a Caspian five-figure message of 14 March read here with the НОЛЬ table; p. 50 six-figure part II of no. 57 (1922); pp. 51-63 Polish clear translations. All held. |
| 664/3 | 61-141 | Kwadrat (key held). pp. 116-120 UKR-RAK no. 5, Jan 1922, read here with the Series G square (held). **Ready:** pp. 106 + 112-113 and pp. 114-115. p. 110 left open (16 groups seen). p. 142 not viewed. |
| 664/4 | 1-140 | Folders by keyword: Kwadrat (1-40), Kuzniec (41-52), Kursk (53-60), Kurgan (65-71, 9514), Kubaniec (72-84), Krym (85-118), Krasnyj (119-133), Kraków (134-140). All glossed, worked or readable with held keys; see held.json. |
| 664/5 | 1-109 | Kraków end, Koza, Kosa, Korpus/Korma, Konsul, Kniga, Kokarda, Komitet folders. pp. 49 and 54 attached to 11281. The rest are held; Komitet pp. 103-107 deserve a later look. Seen on 40-a-sheet contact sheets plus four enlargements only. |
| 665/1 | 61-120 (the sheets wbh_rest left) | p. 61 attached to 9539 (Kinval II); p. 101 attached to 9560; p. 109/113 Kaspij (8537, held). **Ready:** p. 71 (Kursk). p. 72 (26 Dec, 127 groups, faint pencil, '5nc') was not assessed. |
| 666/2 | 1-140 | OREOL, key held; mostly glossed. Held. |
| 667/2 | 1-189 | TRUD pp. 1-137 (key held, not decoded one by one); glossed letter cipher pp. 138-189. Held. |
| 668/2 | 1-146 | NATISK, July 1920, key held; mostly glossed or crossed. Held. |
| 670/2 | 1-87 | Station reception log (pp. 1-14), then NATISK, glossed or crossed; entered 6975, 6976. Held. |

## Finds

- **Ready (3):** (1) six-figure RAK-network messages of November 1921 that do not read with the Kwadrat table:
  no. 8302 RAK to 5SN (pp. 112-113) and Second Army relay 987 (p. 106). I put them in one record because they fail the
  same tests; that is weak evidence, so they may be two keys. (2) Brest receptions of 14 and 17 December 1921, RAK to 6HG
  and to station 22 (pp. 114-115). They share group 693623. The raw pair IC (3.3) sets them apart from (1).
  (3) 'Kursk', Third Army copy of 5-6 December 1920 (665/1 p. 71). The bureau's glossed Kursk sheets (664/4 pp. 54, 60)
  give the additives 310542/245013 and part of the table. It is judged separate from wbh_rest's Kuzniec record because
  the bureau filed the two in separate folders, although the additives are the same.
- **Attached (3):** 9539 (Kinval II, 665/1 p. 61, not read with the held gamma), 9560 (665/1 p. 101, second copy),
  11281 ('Korma', 664/5 pp. 49 and 54).
- **For the coordinator:** 664/4 p. 51 is a 'Kuzniec' message that the bureau worked with additives 310542/245013. Test
  wbh_rest's Kuzniec record (665/1 pp. 19-24) with them before promoting it. The Kubaniec additives 164320/023461 are also
  the ones in `targets/krasnyj1920/key.json`. 664/4 pp. 123-124 (Fort Aleksandrovskij to Orenburg, 1 March 1922) is a
  simple digit-pair substitution with one glossed row: held, but solvable.

## What is left

- 665/4 (70 pp., delivered 02:40) was not paged; most of its pages are cited (Kaspij, 9551-9559). 664/5 was seen only on
  small contact sheets. 664/3 p. 142 and 665/1 p. 72 were not viewed or assessed.
- The unglossed TRUD, NATISK, OREOL and Kwadrat sheets were not decoded one by one. They are held on the strength of the held keys.
- Not checked (no network): Tomokiyo, Lasry and the literature.

## Second reader, 23 Dec 2026 (lane wbh_x4)

All 3 ready records and the 3 attachments were checked on the scans (`verified.json`). The November record was split: relay 987
(p. 106) almost never uses the digits 0 and 9, and no. 8302 (pp. 112-113) uses them normally, so they are two systems (4 records now).
The bureau pencilled Kwadrat-rule pairs under the first groups of p. 112 and wrote no letters. Brest pp. 114-115 are sheets I and II of one
relay (no. 98), so one message, not two. 'Kursk' (665/1 p. 71) is not read: the additives 310542/245013 fit, but neither the bureau's
Kursk table (664/4 pp. 54, 60) nor the Kuzniec table reads it, and a hill-climb gives only fragments ('...четыре декабря ради...').
The 9560 attachment was dropped (p. 101 is the page 9560 already cites). 9539 is no longer a catalogue entry. `build_records.py` does not carry
these corrections: do not regenerate the JSON from it.
