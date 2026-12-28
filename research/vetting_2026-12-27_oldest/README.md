# Vetting, oldest-first leads of the third wave (27 Dec 2026)

dbourdeau with Claude Code, model claude-opus-5-6, in a session that did not find these leads. 31 of the leads 12818-12899, from the
`sweep_2026-12-27_*` folders. Requests for this pass went out as ClaudeBot/1.0 (`scripts/get.py`, which reads robots.txt first) and stopped when a host refused.
Since then, at the user's wish, the scripts send `manuscript-research-script/1.0`. The hosts that refused below were not tried again and stay closed to scripts under any name.

**Result: 27 unvetted, 3 partly read, 1 not cipher, none promoted.** Five of the 27 pass every check but one: nobody has read Tomokiyo's pages
and Lasry's key list (GL.htm) for them, because cryptiana.web.fc2.com answered 503 three times that day. Their complete blocks are in `open_pending.json`.

| Lead | Item | Verdict | Why |
|---|---|---|---|
| 12828 | Bari, silver altar, 1684 | unvetted, **one check left** | 624 letters; two claims of 2003, neither accepted |
| 12867 | Borgund V, N 352 | unvetted, **one check left** | "interpret the runes rightly", then 13 runes without sense |
| 12869 | Lövsund stone, Sö 151 | unvetted, **one check left** | five crosses with strokes; edition and Nordby 2018 have no reading |
| 12878 | Sigtuna bone Sl 91, side B | unvetted, **one check left** | "interpret!", then nine runes; unread in the edition of 2025 |
| 12879 | Vistena stone, Ög 63 | unvetted, **one check left** | the edition: a cipher with an unknown key |
| 12830 | BM 92684, 92685, 41523 | partly read | Hunger 1969 found the planet numbers (known from a citation) |
| 12834 | Sloane 1360 | partly read | "Codex Igo", broken by Armin Krauss, no. 00008 on Schmeh's list |
| 12880 | Gorodishche pendants | partly read | Melnikova 1987 prints a reading; Nordby disputes it |
| 12852 | Monte Cassino Cod. 23 p. 121 | not cipher | Latin note cut down to first letters, with normal suspension marks |
| 12829 | BM 30432+ | unvetted | Pearce 1982 not opened |
| 12831 | BM 54288+54737 | unvetted | numbers seen, cipher not shown; Pearce 1982 |
| 12832 | BM 40475 | unvetted | needs an Assyriologist or Pearce 1982 |
| 12844 | Munich Cod.graec. 288 | unvetted | leaf not seen (403); catalogue vol. 5 (2019) not opened |
| 12854 | Munich Clm 14197 | unvetted | leaf not seen; may be a shortened name |
| 12855 | Bamberg Msc.Can.11 | unvetted | leaf not seen; pen trial not excluded |
| 12892 | Berlin gr. 173 f. 73 | unvetted | leaf not seen; clear parallel in Paris gr. 2316 |
| 12845 | Stockholm bowl | unvetted | may be a fake or a pseudo-script; Waller 2019 not opened |
| 12887 | O.Mon.Epiph. 577 | unvetted | the edition: "either a real, or a pretended cryptogram"; Delattre 2023 not opened |
| 12889 | P.Vindob. K.O. 645 | unvetted | Dzwiza has an edition in progress and names the method |
| 12890 | Berlin P. 3289 | unvetted | no image; Beltz 1983 not opened |
| 12866 | Andreas V, Isle of Man | unvetted | Barnes 2019 not opened |
| 12868 | Narsaq stick, side c | unvetted | tally not excluded; Imer 2017 not opened |
| 12870 | Thames silver mount | unvetted | code or magical gibberish (Page) |
| 12871 | Sutton brooch strip | unvetted | seven signs, not seen |
| 12872 | Vg 208 and Vg 226 | unvetted | substitution, sorcery or nonsense |
| 12873 | Bryggen N B41, side b | unvetted | perhaps an invented rune row, not a message |
| 12874 | Garðar 24 | unvetted | count or imitation not excluded |
| 12875 | Lund scabbard | unvetted | Strid 1982 may read part of it |
| 12876 | Berga stone, Sö 93 | unvetted | "nonsense or secret runes"; Bianchi 2010 not opened |
| 12877 | Gösslunda stone, Vg 19 | unvetted | cipher only suggested; Bianchi 2010 not opened |
| 12881 | Søborg bone | unvetted | Moltke 1985 not opened; tally not excluded |

## What "open" was held to

The signs were seen, the edition presents them as cipher with no better explanation, and the edition or the newest specialist work was opened. A lead
whose own literature doubts that it is a message stays unvetted.

- **To finish the five:** a person opens the pages in a browser (the host refused this pass's script): read `unsolved.htm`, `GL.htm` and the article index on cryptiana.web.fc2.com, replace the two "NOT YET READ" fields in
  `open_pending.json`, then `vet.py --check`, `vet.py --apply` and `_check_catalogue.py --promote`. Do not promote with those fields as they stand:
  `vet.py --check` accepts the file, because it does not read their meaning.
- **Second-hand points:** Hunger 1969 is known from a citation in Ossendrijver; NIyR IV for N 352 and Melnikova 1987 from Nordby 2018. Bari was seen as a
  redrawing and a small poster photograph, not as a sharp photograph of the plate.

## Routes

- **Worked:** eBL, Cuneiform Commentaries Project, Metropolitan Museum, archive.org, Rundata edition PDFs (`rundatapdfssk.blob.core.windows.net`),
  runinskrifter.net, raa.se, omnes.dbseret.com (Monte Cassino), klausschmeh.net, Nordby 2018 on arild-hauge.com.
- **Refused or closed to robots:** Munich image server (also Bamberg), Berlin image host, diva-portal, Groningen repository, ÖNB record pages, scienceblogs.de,
  antikemagie.com, avhandlingar.se, cryptiana.web.fc2.com (503).
- `gh` is not installed here, so open issues and pull requests were not searched for these ids.

## Left

- **Books that settle most of it:** Pearce 1982 (three leads), Bianchi 2010 (two), Imer 2017 (two), Moltke 1985 (two), Barnes 2019, Waller 2019, Delattre 2023.
- **A person's look:** Munich bsb00049972 image 224; Berlin PPN68424277X images 0149-0150; Clm 14197; Bamberg Msc.Can.11.
- **Not a lead yet:** the back of P.Vindob. G 40906 (seen by accident, through a wrong link for K.O. 645) is filled with a few signs in repeated orders.
  Not checked in the literature.
- Leads 12818-12899 not named here were not looked at.
