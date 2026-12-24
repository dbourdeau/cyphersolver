"""Builds ready.json, messages.json, attach.json and held.json of lane wbh_x2 from this file, held_src.txt and attach_src.json."""
import json
from pathlib import Path
H = Path(__file__).resolve().parent
TS = {"664_3": "20200703162619", "664_4": "20200703144208", "665_1": "20200704022234", "657_4": "20200703145000",
      "666_2": "20200704051310", "667_2": "20200703191912", "668_2": "20200703153517", "670_2": "20200704021115", "664_5": "20200704063054"}
def U(v, p): return f"https://web.archive.org/web/{TS[v]}id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_{v}.pdf#page={p}"
def lab(v, p): a, b = v.split("_"); return f"CAW-WBH I.301.8.{a} part {b}, PDF p. {p}"
SRC = ("Central Military Archive, Military Historical Bureau, Warsaw (CAW-WBH), fonds I.301.8, Second Department of the "
       "Polish High Command, radio and cipher files.")
PA = dict(decode="Repository copy of the DECODE harvest (research/catalogue_harvest/decode/) holds no I.301 record; nothing for this message.",
          tomokiyo="Not checked: this lane had no network; the repository's cached notes name no such message.",
          lasry="Not checked beyond the repository (no network); no match in the repository notes.",
          edition="No printed edition of these intercepts is known in the repository notes; not searched further.")
def rec(pages, extent, cipher, key, dup, searches, lit, **k):
    links = [dict(label=lab(v, p), href=U(v, p)) for v, p in pages]
    r = dict(counted=True, language="Russian expected", region="Central Europe", period="1901-1950", access="image", seen="image",
             needs_archive_scan="no", scored="vetted", source=SRC, links=links, **k)
    r["vetting"] = dict(date="2026-12-23", by="Claude Opus 5.6 swarm, lane wbh_x2", verdict="open",
                        seen=dict(kind="scan", where=links[0]["href"], extent=extent, cipher=cipher),
                        prior_art={**PA, "literature": lit}, key_check=key, duplicates=dup, searches=searches)
    return r
IDX = "group lookup over the catalogue, the leads, the target folders and the other hunt lanes (local index, lk.py)"
ready = [
 rec([("664_3", 112), ("664_3", 113), ("664_3", 106)],
     "664/3 pp. 112-113 (one message, about 110 groups) and p. 106 (one message, about 70 groups, partly lost to interference), viewed on contact sheets and at 1,100-1,250 px across.",
     "p. 112: rak de 5 sn nr 8302 + oastx = 079495 226324 328547 004720 954755 662420 644504 280675 ... p. 113 ends 375366 784823 615255 046368 853643 9.87703 288920 087474 088551 356461 = d 08 na 2 oastx stop nr 1568. "
     "p. 106: frdow 2 ejarm 987 13/11 18 10 = przeszkoda z poczatku = .6466 824167 724778 705146 635791 49327 241672 ... 615817 456572 516536 .4695 .71..5 672672 527427 69... przeszkoda do konca.",
     "Kwadrat (targets/kwadrat1921): the held table with its rule (subtract the first and last digits from the inner pairs) gives no Russian on 69 groups of pp. 112-113 or 36 groups of p. 106; "
     "pair IC 1.1 and 1.0 against 4.6 on the Kwadrat message of 17 November on p. 104 of the same file, which reads. Every other choice of two key digits, pair order and sign of the same rule (1,440 variants) stays at 1.8 or below. "
     "Series G square (targets/seriesg1922), the Kubaniec (164320/023461), Kuzniec/Kursk (310542/245013) and Kawalerja (034251/015243) additives: pair IC 1.1-1.2, no reading (Series G tried on the first 16 groups of each).",
     "Not cited by any catalogue entry or lead (the cited pages of 664/3 are 53-61, 70-78, 86-92, 109, 128-140). research/audit_2026-12-13_wbh664_kwadrat lists radios 599, 600, 602, 606 and 607, none of them nr 8302 or relay 987. "
     "No shared opening or closing groups with other messages in the file.",
     [dict(query=IDX + ": 079495 226324 328547 004720 954755 356461 088551 and 824167 724778 705146 635791 241672 883151", result="no source with these groups"),
      dict(query='known.py "I.301.8.664" "8302" "27 November 1921"', result="no record of this message (hits only for an unrelated POLKA no. 8302)"),
      dict(query='known.py "I.301.8.664" "987" "13 November 1921"', result="no record of this message (hits for unrelated 13 November 1921 Lwów radios)")],
     "Not checked: no network. The Polish literature on the 1921 radio intelligence was not consulted.",
     title="Soviet six-figure radiograms in the RAK network outside the Kwadrat table, November 1921 (RAK to 5SN no. 8302; Second Army relay 987)",
     year=1921, date="13 and 26-27 November 1921 (Polish relay headings)",
     correspondents="RAK to 5SN, 'sledite' multi-address no. 8302 (Lwów reception 1511, 27 November, plut. Heidrich); an unnamed message relayed by the Polish Second Army as no. 987 on 13 November",
     place="Soviet Ukrainian radio network (RAK = Kharkov, probable); Polish stations at Lwów and with the Second Army",
     shelfmark="CAW-WBH, NDWP Division II, I.301.8.664, part 3, PDF pp. 106, 112-113",
     folio_note="Two typed relays pasted on 'Adnotacje' forms, in the Kwadrat volume. p. 112 carries a faint pencil note in the top corner that looks like 'nie ...' beside 'Kwadr.' (not read with certainty). Both messages have no gloss, unlike the Kwadrat sheets around them.",
     cls="B", importance=3, solvability=3, difficulty=3,
     status="Open as far as checked. No gloss, no translation found in the volume, and the held Kwadrat and Series G keys do not read them.",
     why="Six-figure traffic of the RAK network in the same weeks as the Kwadrat system that the bureau broke; about 180 groups in two messages.",
     score_note="Grouped as one record because both are six-figure RAK-network messages of November 1921 that fail the same tests; the evidence for one key is only that, so they may be two. Judged separate from Kwadrat by the pair-IC test above (a different table with the Kwadrat rule would still give a high IC).",
     verify="Transcribe both messages in full from the 1,600 px images; look in I.301.8.631 (the bureau's key notebooks) for a table of late November 1921; try the bureau's other six-figure keys of 1921."),
 rec([("664_3", 114), ("664_3", 115)],
     "664/3 pp. 114-115, two pasted typed receptions (about 100 and 75 groups), viewed on the contact sheet and at 1,100 px across.",
     "p. 114: dok brzesc 98 17/12 21 1353 = 6 hg rak = sledite 2 oast = 063661 590685 633611 569337 854485 882344 024481 558902 ... 858153 566395 378153 695885 072385 107885 076978 522726 884427 073611 933656. "
     "p. 115: 633785 594481 781455 279906 892303 272611 379521 818753 ... 448178 996399 551169 789577 998127 9503.. 219989 693623 = u 22 a rak stop przyjal rozanowski stop dn 14/12 21 r o godz 0830.",
     "Kwadrat table and rule (targets/kwadrat1921): no reading, pair IC 1.0 (4.6 on the readable Kwadrat message p. 104); the best of 1,440 variants of the rule reaches 1.2. Series G square: no reading on the first 16 groups of each. "
     "Kubaniec, Kuzniec/Kursk and Kawalerja additives: pair IC 1.4-1.6. Raw digit pairs (second-third and fourth-fifth digits) give IC 3.3 with only 45 distinct values in 222, so the digits are not uniform; no system identified.",
     "Not cited by any catalogue entry or lead. Group 693623 occurs in both receptions (p. 114 row 9 and the end of p. 115) and 279989/219989 recur, which is the evidence for putting them in one system; the dates (17 and 14 December) and addressees (6HG and station 22) differ, so they are two messages.",
     [dict(query=IDX + ": 063661 590685 633611 569337 693623 279989 633785 594481 219989", result="no source with these groups"),
      dict(query='known.py "I.301.8.664" "6hg" "December 1921"', result="no record of this message")],
     "Not checked: no network.",
     title="Soviet six-figure radiograms RAK to 6HG and to station 22, intercepted at Brest, 14 and 17 December 1921",
     year=1921, date="14 and 17 December 1921 (Polish reception notes)",
     correspondents="RAK to 6HG ('sledite', section 2) and RAK to station 22; Polish station at Brest (dok brzesc 98; receipt by Rozanowski, station commander Goniok, no. 68/p)",
     place="Soviet Ukrainian radio network; Polish station at Brest",
     shelfmark="CAW-WBH, NDWP Division II, I.301.8.664, part 3, PDF pp. 114-115",
     folio_note="Pasted strips on Polish 'Depesza' forms; the bureau wrote 'Kwadr...' in the top corner of p. 114. No gloss. Many groups are preceded by tick marks of the typist, not counted.",
     cls="B", importance=3, solvability=3, difficulty=3,
     status="Open as far as checked: no gloss, and the held Kwadrat and Series G keys do not read it.",
     why="About 175 groups in a system the bureau filed with Kwadrat but which does not read with the Kwadrat table; the non-uniform pair counts suggest a weak system.",
     score_note="One record for the two messages because they share group 693623 and the 279989/219989 pattern. Judged a different key from the November record on pp. 106-113 because its raw pair IC (3.3) is much higher than theirs (1.5-2.1).",
     verify="Transcribe both receptions in full; tabulate positional digit frequencies; compare with the bureau's December 1921 tables in I.301.8.631."),
 rec([("665_1", 71)],
     "665/1 p. 71, one handwritten Polish copy of 68 groups, viewed on the contact sheet and at 800 px across.",
     "z Dow. 3 Armji nr 585 dn 6/XII; L.dz. 1493; 9 dr a 9 pz = ..... 482748 415535 553071 466695 510157 535742 332156 418916 472544 446622 ... 452956 53722 451300 325237 453464 485871 343466 125022 602770 567924 332470 26 (przeszkoda) = stop slychac dobrze A6 dnia 5/XII godz 10.10 grup 68.",
     "Key in the collection: the bureau's 'Kursk' sheets in I.301.8.664 part 4 (PDF pp. 54 and 60) decipher two messages of 9 December 1920 with the same address '9 dr a 9 sz' by subtracting 310542 and 245013 alternately and reading pairs with a table they write out in part. With those additives this message gives pair IC 2.4 (1.8 without), so it is probably the same system; the table was not rebuilt here, so it is not read. Not in targets/.",
     "Not cited by any catalogue entry or lead (the cited pages of 665/1 include 7-8, 15-35, 40-70, 73-74, 77 and 92-128, not 71). Different from the two glossed Kursk messages of 9 December (they open 395115 600745 and 365529 561476).",
     [dict(query=IDX + ": 482748 415535 553071 510157 535742 527241 510859 550855 447416", result="no source with these groups"),
      dict(query='catalogue and targets searched for "Kursk"', result="no entry or target for the Kursk system; the 664/4 folder is uncited")],
     "Not checked: no network.",
     title="'Kursk' system: Soviet six-figure radiogram to 9 DR, copied by the Polish Third Army, 5-6 December 1920",
     year=1920, date="received 5 December 1920 at 10:10; forwarded 6 December (Third Army no. 585)",
     correspondents="Soviet station 9PZ (?) to 9DR, the address the bureau filed under 'Kursk'; Polish station A6, Third Army cipher section",
     place="Soviet western front; Polish Third Army",
     shelfmark="CAW-WBH, NDWP Division II, I.301.8.665, part 1, PDF p. 71",
     folio_note="Handwritten on squared paper by the telegraphist (signed Herbst?); two gaps marked 'przeszkoda'. No gloss. The same address heads the glossed 'Kursk' sheets in 664/4.",
     cls="B", importance=3, solvability=4, difficulty=2,
     status="Open: not glossed. The system's additives and part of its table are on the bureau's sheets in 664/4, so it should be readable.",
     why="A message in a system broken by the Polish bureau whose key survives in the same collection, but which nobody has read.",
     score_note="Judged a key of its own and not the same as the wbh_rest 'Kuzniec' record: the bureau filed Kursk and Kuzniec in separate named folders, although the two share the additives 310542/245013; the tables may coincide, which would join them.",
     verify="Rebuild the Kursk pair table from the glossed groups on 664/4 pp. 54 and 60 (and the Kuzniec sheet p. 51), then decipher this message."),
]
held = [dict(title=t, shelfmark=f"CAW-WBH I.301.8.{v.split('_')[0]}, part {v.split('_')[1]}, PDF p. {p}", link=U(v, int(p)), reason=r)
        for v, p, t, r in (l.split("|") for l in (H / "held_src.txt").read_text(encoding="utf8").splitlines() if l.strip())]
att = []
for a in json.loads((H / "attach_src.json").read_text(encoding="utf8")):
    v, p = a["page"].split("|")
    att.append(dict(id=a["id"], title=a["title"], evidence=a["evidence"], shelfmark=f"CAW-WBH I.301.8.{v.split('_')[0]}, part {v.split('_')[1]}, PDF p. {p}", link=U(v, int(p))))
msgs = [{"record": ready[0]["title"], "messages": [
          {"date": "26-27 November 1921", "pages": "664/3 pp. 112-113", "note": "RAK to 5SN no. 8302; opens 079495 226324 328547; ends 088551 356461 = d 08 na 2 oastx, Lwów 1568"},
          {"date": "13 November 1921, 18:10", "pages": "664/3 p. 106", "note": "Second Army relay 987; opens .6466 824167 724778; ends 672672 527427 69..."}]},
        {"record": ready[1]["title"], "messages": [
          {"date": "17 December 1921, 13:53", "pages": "664/3 p. 114", "note": "6HG rak sledite 2 oast; opens 063661 590685 633611; ends 073611 933656"},
          {"date": "14 December 1921, 08:30", "pages": "664/3 p. 115", "note": "to station 22 from RAK; opens 633785 594481 781455; ends 219989 693623"}]},
        {"record": ready[2]["title"], "messages": [
          {"date": "5 December 1920, 10:10", "pages": "665/1 p. 71", "note": "9 dr a 9 pz, 68 groups; opens 482748 415535; ends 332470 26"}]}]
for n, d in (("ready", ready), ("held", held), ("attach", att), ("messages", msgs)):
    (H / f"{n}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf8")
print(len(ready), "ready,", len(held), "held,", len(att), "attach")
