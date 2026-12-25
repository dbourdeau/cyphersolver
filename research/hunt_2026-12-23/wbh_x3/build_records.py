"""Builds ready.json, messages.json, attach.json and held.json of lane wbh_x3 (python build_records.py)."""
import json
from pathlib import Path
H = Path(__file__).resolve().parent
TS = {"632_3": "20200703133342", "672_2": "20200706005614", "655_5": "20200704035623", "654_6": "20200703135532",
      "653_4": "20200703192750", "654_5": "20200705015216"}
def U(v, p): return f"https://web.archive.org/web/{TS[v]}id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_{v}.pdf#page={p}"
def lab(v, p): a, b = v.split("_"); return f"CAW-WBH I.301.8.{a} part {b}, PDF p. {p}"
SRC = "Central Military Archive, Military Historical Bureau, Warsaw (CAW-WBH), fonds I.301.8, Second Department of the Polish High Command, radio and cipher files."
T = {r[0]: r for r in (l.rstrip("\n").split("|") for l in open(H / "sztgen_transcription.txt", encoding="utf8") if l[0] != "#")}
def ends(p, n=5): g = T[p][4].split(); return " ".join(g[:n]) + " ... " + " ".join(g[-n:])
IDX = dict(query="group lookup (lk.py) over the catalogue, the leads and every target transcription, with first and last groups of each telegram",
           result="no source holds these groups (single chance hits only, on unrelated texts)")
def KN(q, r): return dict(query="known.py " + q, result=r)
PA = dict(decode="Repository copy of the DECODE harvest (research/catalogue_harvest/decode) not matched to these telegrams by group; the lane had no network, so the live DECODE was not searched.",
          tomokiyo="Not checked: no network in this lane.",
          lasry="No Lasry key or reading of these telegrams in the repository notes; not checked further.",
          edition="Not checked: no network in this lane; no printed decipherment is cited in the repository.")
def rec(pages, extent, cipher, key, dup, searches, lit, **k):
    links = [dict(label=lab(v, p), href=U(v, p)) for v, p in pages]
    r = dict(counted=True, region="Central Europe", period="1901-1950", access="image", seen="image", needs_archive_scan="no",
             scored="vetted", source=SRC, links=links, **k)
    r["vetting"] = dict(date="2026-12-23", by="Claude Opus 5.6 swarm, lane wbh_x3", verdict="open",
                        seen=dict(kind="scan", where=links[0]["href"], extent=extent, cipher=cipher),
                        prior_art={**PA, "literature": lit}, key_check=key, duplicates=dup, searches=searches)
    return r

ready = [
 rec([("632_3", 54), ("632_3", 56), ("632_3", 61), ("632_3", 68), ("632_3", 70), ("632_3", 72)],
  "All twenty sheets, PDF pp. 54-73 (pencil folios 311-330), read at 1,000 px; pp. 53 and 74 and the rest of the part paged on contact sheets. 18 telegrams (pp. 54-56, 58-72) and one worksheet (p. 57) belong to this system; p. 73 is a different system (separate record).",
  "p. 54 (Moscow, no. 482): " + ends("54") + "; p. 70 (Moscow, no. 390): " + ends("70") + "; p. 72 (Bucharest, no. 399): " + ends("72") + ". Every group of the 566 transcribed has five different digits and no zero.",
  "Kod St I (targets/kodst1920): the vocabulary fit (fit.py search, 10! digit permutations against frame_counts.tsv, four-digit re-division) on pp. 66 and 69 gave margins 1.5 and 2.4 and scores below the shuffled nulls; no fit. The groups cannot be Kod St I groups as written: those use 0 and repeated digits. No other Polish key of the 1920s is held in the repository. Digit-position statistics over 566 groups (pairs and triples of positions, against 200 random sets of distinct-digit groups) show no structure beyond chance (largest z 2.5 of 20 tests).",
  "No catalogue entry or lead cites I.301.8.632 part 3 pp. 54-73; only target notes cite other pages of the part. 'Militpologne' and 'rzymdwa' occur in the catalogue only for the 1920 General Staff telegrams of I.301.8.640 (Kod St I); none shares a group with these sheets. Repeats inside the set: 18 groups recur, e.g. 58472, 16489 and 57986 twice in no. 467, 57241 in nos. 482 and 380, 94726 in nos. 496 and 481, 51946 in nos. 477 and 406 (about 11 such repeats are expected by chance among 566 groups drawn from the 15,120 distinct-digit groups). The worksheet p. 57 boxes 25739, 43527 and 76143, groups of no. 405 (p. 71).",
  [IDX, KN('"I.301.8.632" "Militpologne" "1929"', "Militpologne: only the 1920 I.301.8.640 telegrams; 1929: an unrelated Hakodate entry"),
   KN('"Sztab Główny" "rzymdwato" "S.T.O."', "no hits"),
   dict(query="catalogue.json: entries whose recorded groups are mostly five different non-zero digits", result="one entry (6572, telegram 39701a to Belgrade, 1 September 1920) and its groups include 66802, so not this system")],
  "Not checked: no network in this lane. Literature on Polish military attachés and the cipher office of the 1920s not consulted.",
  title="Polish General Staff cipher telegrams to the military attachés, Department II Ref. S, October-November (year not stated)",
  year=1921, date="1 October to 7 November, year not stated on the sheets (the printed form reads '192 r.'; year 1921 is the earliest compatible, see score_note)",
  correspondents="Polish General Staff (Sztab Główny, Department II, cipher office 'Ref. S', registers L.376-505/II.S.T.O.) to the military attachés ('Militpologne') at Moscow, Bucharest, Tokyo, Belgrade, Paris (86), Helsinki and Berlin",
  place="Warsaw to Polish legations abroad", language="Polish expected",
  shelfmark="CAW-WBH, NDWP Division II, I.301.8.632, part 3, PDF pp. 54-72 (pencil folios 311-329), Ref. S telegrams to the military attachés",
  folio_note="Typed sent copies, one telegram a sheet, stamped 'WYSŁANO Szt. Gen. Oddz. II' with clock and day, 'Ref. S', and signed 'Sztab Główny L.nnn/II.S.T.O.'; the heading 'Sztgen nnn rzymdwato' (II T.O.) and often 'statissime'. Pencil numbering of the groups and boxes round repeated groups only; no plaintext or gloss on pp. 53-74. p. 56 (no. 455) has an overtyped second group; p. 61 row-initial digits supplied from a margin note.",
  cls="B", importance=3, solvability=2, difficulty=4,
  status="Open as far as checked: no reading on the sheets, no matching draft found in the part, and the held 1920 General Staff code does not fit.",
  why="566 groups in 18 dated telegrams of one Polish diplomatic-military system of the early 1920s, with stated destinations and register numbers, and repeated groups across telegrams to different posts.",
  score_note="Judged one system: same office, form, heading and the distinct-digit, zero-free group shape on all 18 sheets; the year comes only from the posts (Moscow and Tokyo attachés) and register numbers far below those of autumn 1920 (46000-53000 in I.301.8.640), so 1921 is a lower bound, not a reading of the sheets. Five distinct digits from 1-9 make 15,120 groups, enough for a one-part code; a transposition was not tested.",
  verify="Open the twenty sheets, collate the transcription in research/hunt_2026-12-23/wbh_x3/sztgen_transcription.txt, and look in I.301.8.632 and the neighbouring files for the drafts (register L.376-505/II.S.T.O.) or a code book of distinct-digit groups."),
 rec([("632_3", 73)],
  "PDF p. 73 read at 1,000 px with the eighteen telegrams of the same office on pp. 54-72.",
  T["73"][4],
  "Kod St I (targets/kodst1920) vocabulary fit on the 22 groups re-divided into 27, 26 and 25 four-digit units (dropping 0-1 groups at each end): best margins 0.2-2.7, scores at or below the shuffled nulls; no fit by the target's rule. No other key held.",
  "Not cited by any catalogue entry or lead; no group found elsewhere by lookup (single chance hits only).",
  [IDX, KN('"Sztab Główny" "rzymdwato" "S.T.O."', "no hits")],
  "Not checked: no network in this lane. Literature on the Polish cipher office of the 1920s not consulted.",
  title="Polish General Staff telegram no. 376 to the military attaché at Bucharest, 1 October (year not stated), five-figure groups with zeros",
  year=1921, date="1 October (stamp; day partly legible), year not stated (printed form '192 r.'; 1921 the earliest compatible year)",
  correspondents="Polish General Staff (Sztab Główny L.376/II.S.T.O., Ref. S) to the military attaché ('Militpologne') at Bucharest",
  place="Warsaw to Bucharest", language="Polish expected",
  shelfmark="CAW-WBH, NDWP Division II, I.301.8.632, part 3, PDF p. 73 (pencil folio 330), telegram L.376/II.S.T.O.",
  folio_note="Typed sent copy, same form and stamps as pp. 54-72 ('Sztgen 376 rzymdwato statissime'). 22 five-figure groups. Unlike the other eighteen telegrams the groups use 0 and repeated digits (16 of 22).",
  cls="C", importance=2, solvability=2, difficulty=4,
  status="Open as far as checked: no reading on the sheet; the held 1920 code does not fit.",
  why="The earliest telegram of the series and the only one in another group shape: either a second system of the same office or the 1920 code family.",
  score_note="Judged a separate system from pp. 54-72 by the group shape alone (zeros and repeats in 16 of 22 groups, none in 566 groups of the others). Short: 22 groups.",
  verify="Compare with the five-figure Kod St I telegrams of late 1920 (I.301.8.640) for a common group shape and look for the draft of L.376/II.S.T.O."),
]

messages = [{"record": ready[0]["title"], "messages": [
  {"date": f"{T[p][3]} (stamp)", "pages": f"632/3 p. {p}", "note": f"no. {T[p][1]} to {T[p][2]}, {len(T[p][4].split())} groups; opens {' '.join(T[p][4].split()[:3])}, ends {' '.join(T[p][4].split()[-2:])}"}
  for p in sorted(T, key=int) if p != "73"] + [
  {"date": "undated", "pages": "632/3 p. 57", "note": "analyst's worksheet '16 do 18', dotted partial groups with 25739, 43527 and 76143 of no. 405 (p. 71) boxed; no letters"}]},
  {"record": ready[1]["title"], "messages": [{"date": "1 October", "pages": "632/3 p. 73", "note": "no. 376 to Bucharest, 22 groups"}]}]

attach = [
 dict(id=12177, title="Four-digit radiogram 7RU to 4PN, 10 August 1920, 22:50, Polish 6th Army relay 1364, 47 groups (opening not received)",
      evidence="Shares 9253, 1824, 2505, 0825, 1822, 8148, 7915 and 3487 with 12177; same code as 6976 and 6995 (6995 is on p. 11 of the same run and shares 1822, 5254, 4374). Groups: 9253 1824 5690 0919 2505 ... 7141 6910 5919 0143.",
      shelfmark="CAW-WBH I.301.8.672, part 2, PDF pp. 12 (lower) and 13", link=U("672_2", 12)),
 dict(id=9540, title="Second reception of Foreign commissariat dispatch no. 6974, 3 August 1921: Polish radio platoon IV (heavy), L.dz. 1724/w, received 13 September 1921",
      evidence="The same message as 9540 (653/4 pp. 35-36, the typed Hughes copy of this sheet): heading 'tgr a bak - nr 103 chifr zana' (the typed copy reads 'treza bak nr 103 chifr zana'), opening 89655 990.3 89466 25055 58921 4949 79054, ending 50482 75535 87857, '3 augusta nr 6974 narkomindel mrawxan stop pol nr 28 stop 13/9 0110 stop plut. Zgmarski stop L.dz. 1724/w'; 169 groups, mostly five-figure with four-figure groups between. This is the operator's pencil copy and gives digits the typed copy lost (p. 36 '56086 273' against '56066'). The signature, typed 'mrawxan', is probably Mravyan (Armenian foreign commissar in 1921): an inference, not checked. A 19-digit run (4420676830248568960) recurs at a distance of 27 digits, and 57077 63033 0 at 71. The 51 held pair tables (NATISK, TRUD, OREOL, ANCHAR, SWET, SOLNZE and others) at all shifts gave no reading (best -3.33 against a permuted control of -3.29).",
      shelfmark="CAW-WBH I.301.8.655, part 5, PDF p. 78 (and p. 79, the back of the sheet, marked 'Kontrolowano', leaf 558)", link=U("655_5", 78)),
]

held = [
 dict(title="Sevastopol radiogram no. 503, 'reg de rat', 17 February 1922, 131 groups, fleet report (654/6 p. 117)",
      shelfmark="CAW-WBH I.301.8.654, part 6, PDF p. 117 (leaf 808), Równe direction-finding station K2, L.dz. 115/p",
      link=U("654_6", 117),
      reason="Read on the sheet: the bureau's interlinear covers rows 1-6 (сводка о стоящих судах в зап отделе к 24 часам 10 февраля 1922 года ...). With the pair values of that gloss and phase 1 of the digits the rest reads here too (... прибывшего в порт Одессы греческого парохода Мариетта и итальянского катера Юпитер ... порт Очаков ... катера Вилково), so not open. The same key reads catalogue 6961 (see the README)."),
 dict(title="Five-figure radiogram 7UA to 9KP, relay 1532, 12 August 1920, 23:40, 14 groups (672/2 p. 57)",
      shelfmark="CAW-WBH I.301.8.672, part 2, PDF p. 57 (upper)", link=U("672_2", 57),
      reason="Too short (14 groups, several repeated: 739443, 321218); pencil letters stand above some groups. NATISK test: best 66% of pairs in the table against 67% for shuffled text, no reading. Groups: 821937 432132 4321432 344997 037000 ... 321218 321218 006004."),
 dict(title="Mozyr to Minsk five-figure telegram 672, 16 April 1920 (654/5 p. 5)",
      shelfmark="CAW-WBH I.301.8.654, part 5, PDF p. 5", link=U("654_5", 5),
      reason="Read between the lines in pencil Cyrillic by the bureau on the sheet (the whole message; crossed through in red). Opens 1930 71191 01632 14223 13104."),
]

for n, o in (("ready", ready), ("messages", messages), ("attach", attach), ("held", held)):
    (H / f"{n}.json").write_text(json.dumps(o, ensure_ascii=False, indent=1) + "\n", encoding="utf8")
print(len(ready), "ready;", len(attach), "attach;", len(held), "held")
