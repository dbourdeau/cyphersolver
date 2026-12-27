import json,os
base=dict(correspondents="unknown",region="Other",period="unknown",seen="image",source="Ancient ciphers sweep",needs_archive_scan="no",decode_ids=[],
 access_note="Free photograph from the Electronic Babylonian Library (eBL): www.ebl.lmu.de/api/fragments/<number>/photo; no login")
CCP={"label":"Cuneiform Commentaries Project 3.1.u7 (Pearce 2016), note 1: list of the numerical omen tablets","href":"https://ccp.yale.edu/P461117"}
def e(n): return {"label":"eBL record and photograph, "+n.replace('.',' '),"href":"https://www.ebl.lmu.de/library/"+n}
chk="checked 27 Dec 2026: web searches on the museum numbers and on Gadd, Hunger, Pearce and Ossendrijver; CCP 3.1.u7; eBL record; known.py (no hit); DECODE (no hit for cuneiform or Babylon). Not opened: Pearce's thesis (1982), Gadd 1967, Hunger 1969"
R=[]
R.append(dict(base,year=-300,date="Neo- or Late Babylonian script, 1st millennium BC (sorting year only)",
 title="Babylonian astrological omens with numbers written for signs, and a table of numbers and signs (BM 30432+)",
 place="Babylon (collection 76-11-17)",language="Akkadian and Sumerian logograms",
 shelfmark="London, British Museum, BM 30432 + 32593 + 32594 + 32595 + 32658 + 32712 + 32721 + 32722 + 32725 + 32735 + unnumbered fragments (1876,1117.159+)",
 folio_note="Both faces, large tablet joined from many pieces. Omens on the obverse and upper reverse; at the foot of the reverse a ruled table that sets numbers beside signs, about 9 rows in several columns. How many groups are numerical was not counted.",
 cls="A",status="Unpublished according to CCP 3.1.u7. eBL (27 Dec 2026) has a photograph but no transliteration; its description reads 'with cryptographic use of numbers for signs, together with a key(?)'. Photograph seen: the table with numbers is there. Pearce discusses the tablet in her 1982 thesis (eBL cites pp. 12, 106, 146, 148), which was not opened.",
 why="Would add the oldest number cipher with its own key on the same tablet, and the text that the commentary BM 30336 explains or one close to it.",
 importance=3,solvability=3,difficulty=4,score_note="Scored from the photograph; needs someone who reads Late Babylonian cuneiform",
 verify="Open Pearce 1982; ask whether an edition is in preparation; transliterate the table first, then test its values and those of BM 30336 on the omens.",
 links=[e("BM.30432"),CCP],prior_art="open as far as seen, "+chk))
R.append(dict(base,year=-600,date="Neo-Babylonian script; the colophon of BM 92685 names Ashurbanipal (668-631 BC) in a filiation (sorting year only)",
 title="Conjunction omens with the condition written only in numbers (BM 92684, BM 92685, BM 41523)",
 place="Babylon",language="Akkadian",shelfmark="London, British Museum, BM 92684 (DT 72), BM 92685 (DT 78), BM 41523 (81-6-25,136)",
 folio_note="BM 92685: 48 omen lines of the type '3 5 2 1 12 4 30 1', then the apodosis in ordinary writing. BM 41523: first number 7 where legible, same pattern. BM 92684: same layout.",
 cls="A",status="Partly read. Published by Gadd (JCS 21, 1967, 52-63) and Hunger (AOAT 1, 1969, 133-145). According to search extracts from Ossendrijver (2025), Hunger identified 12, 11.30, 7, 4 and 3 as Jupiter, Venus, Mercury, Saturn and Mars, the third number is probably the zodiacal sign, and '4 31' (4 30 1) probably a verb for conjunction. The values 5 and 1 were not found explained. The book itself was not opened (host 403).",
 why="Shows how a scribe replaced a whole omen condition by numbers; the numbers belong to no known number system.",
 importance=2,solvability=2,difficulty=4,score_note="Scored from the eBL transliteration of BM 92685 and three photographs. Every line repeats the same frame, so statistics cannot settle 5, 1 and 4 30 1; a key such as the table on BM 30432+ might",
 verify="Read Hunger 1969, Hunger ZA 64 (1974) 43-45 and Ossendrijver 2025; compare 5, 1 and 4 30 1 with the table on BM 30432+.",
 links=[e("BM.92685"),e("BM.92684"),e("BM.41523"),CCP],prior_art="partly read, "+chk))
R.append(dict(base,year=-300,date="Neo-Babylonian script according to eBL (sorting year only)",
 title="Fragment listed among the omens written in numbers (BM 54288+54737)",place="Sippar collection (82-5-22)",language="Akkadian",
 shelfmark="London, British Museum, BM 54288 + 54737 (1882,0522.440+)",
 folio_note="Obverse almost wholly abraded; reverse has parts of about 12 lines, the first four beginning with numerals.",
 cls="A",status="Unpublished according to CCP 3.1.u7, which lists it among omen tablets with numerical writings, after Pearce 1982. eBL: photograph, no transliteration, description 'astronomical'. Photograph seen; whether the numerals are cipher or astronomical data was not settled.",
 why="Possible sibling of BM 30432+.",importance=1,solvability=2,difficulty=4,score_note="Scored from the photograph; may drop out once transliterated",
 verify="Open Pearce 1982, p. 131; transliterate the reverse.",links=[e("BM.54288"),CCP],prior_art="open as far as seen, "+chk))
R.append(dict(base,year=-300,date="Neo-Babylonian script according to eBL (sorting year only)",
 title="Eclipse and planet omens listed among the omens written in numbers (BM 40475)",place="Babylon",language="Akkadian",
 shelfmark="London, British Museum, BM 40475 (1881,0428.14)",folio_note="Two faces, about 25 lines each, right half, with colophon. The photograph shows mostly ordinary writing; the cipher groups were not located.",
 cls="A",status="Unpublished according to CCP 3.1.u7, which lists it among omen tablets with numerical writings, after Pearce 1982. eBL: photograph, no transliteration ('unusual type; colophon; cf. 30336, 30432').",
 why="Possible sibling of BM 30432+, with a colophon that could date the group.",importance=2,solvability=2,difficulty=4,score_note="Scored from the photograph; the amount of cipher is unknown",
 verify="Open Pearce 1982, pp. 12, 131, 146; transliterate.",links=[e("BM.40475"),CCP],prior_art="open as far as seen, "+chk))
json.dump(R,open(os.path.join(os.path.dirname(__file__),'..','candidates.json'),'w',encoding='utf8'),ensure_ascii=False,indent=1);print(len(R))
