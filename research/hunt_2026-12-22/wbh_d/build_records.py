import json
from pathlib import Path
H=Path(__file__).resolve().parent
U="https://web.archive.org/web/%sid_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_%s.pdf#page=%d"
A=U%("20200703140347","650_2",23); B=U%("20200704050706","642_3",3)
C=U%("20200704052417","647_1",109); D=U%("20200704052417","647_1",110)
def rec(**k):
    v=k.pop("vet"); link=k["links"][0]["href"]
    r=dict(counted=True,language=k.pop("language"),region="Central Europe",period="1901-1950",access="image",seen="image",needs_archive_scan="no",scored="vetted",
      source="Central Military Archive, Military Historical Bureau, Warsaw (CAW-WBH), fonds I.301.8, Second Department of the Polish High Command, radio and cipher files.",**k)
    r["vetting"]=dict(date="2026-12-22",by="Claude Opus 5.6 swarm, lane wbh_d",verdict="open",seen=dict(kind="scan",where=link,extent=v.pop("extent"),cipher=v.pop("cipher")),**v)
    return r
ctA="8683 9149 8257 2760 5379 0824 4144 8489 8489 6145 9253 9243 7915 7914 0822 6034 1824 3826 5769 0824 4378 0825 3038 2505 3487 1822 8910 5053 8148 6716 4480 0764 5144 8489 8489 6945 0764 0812 9034 6487 4488 4253 1918 8036 1693 (przeszkoda, interference) 3378 2033 2482"
ctB="utrk rhje dfig juws copn piws hiix lsmf mynb wegw pors ques sack swem moec cmpf trufv brce rgqj ecef exefp anfs iduz hsod qlin qmcq woav jrhg hbb"
ready=[
rec(title="Soviet four-digit radiogram no. 28 from 2CHP through 9KP, 7 August 1920",year=1920,date="7 August 1920",
 correspondents="Soviet field radio 2CHP, through 9KP (Polish spelling of the calls); intercepted by a Polish station",place="Polish-Soviet front; intercept forwarded to Warsaw",language="Russian expected",
 shelfmark="CAW-WBH, NDWP Division II, I.301.8.650, part 2, f. 139 (sheet no. 1275), lower message",
 folio_note="PDF p. 23, lower block, handwritten in ink. Heading: no. 28, 55 groups, 08.07 0103; the station service line gives 60 groups and 7/8 13.40. 48 four-digit groups are written, with interference marked before the last three. First five 8683 9149 8257 2760 5379; last five 8036 1693 3378 2033 2482. The third digit of 1824 and of 3378 is doubtful.",
 cls="B",importance=3,solvability=2,difficulty=4,
 status="Open as far as checked. No reading on the sheet or on the sheets before and after it.",
 why="A complete four-digit message, sent during the Soviet advance on Warsaw. The bureau solved the five-digit NATISK message above it on the same sheet and left this one blank.",
 score_note="48 legible groups with internal repeats (8489 8489 twice, 0824 twice, 0764 twice). Groups 9149, 6145, 1824 and 0824 also stand in the unread message of 2 August 1920, catalogue 6976, so the two can be attacked together.",
 verify="Compare with the four-digit address groups that open NATISK messages in the same file: PDF pp. 21-22 begin 8693 9149 7256 2377 4197 and leave those five groups without a gloss.",
 links=[dict(label="CAW-WBH I.301.8.650 part 2, PDF p. 23",href=A)],
 vet=dict(extent="The whole lower message on PDF p. 23, read at enlarged size; PDF pp. 21, 22 and 24 looked at for a decipherment.",cipher=ctA,
  prior_art=dict(decode="No match for the shelfmark, the calls or the date in the repository's DECODE harvest.",tomokiyo="One web search for Cryptiana with Soviet four-digit radiograms of 1920; no such page returned. Site not read page by page.",lasry="No match in the repository notes. No separate search made.",
   edition="No printed edition of this message found. Nowik's appendices not checked.",literature="Nowik's two volumes and Grajek's HistoCrypt paper on the war's codebreaking documents came up in the searches; neither was opened."),
  key_check="The office's five-digit NATISK key does not fit four-digit groups and was not applied. No four-digit table for August 1920 is known in the repository; none was tested.",
  duplicates="known.py and a group lookup over the 1,315 catalogued and lead records from this archive: no record with this sequence. Catalogue 6976 (2 August 1920) shares single groups but is a different message.",
  searches=[dict(query='"8683 9149" OR "2760 5379" OR "0824 4144" szyfr sierpień 1920',result="Only general pages on Polish radio intelligence; no such groups."),
   dict(query="Soviet radio four-digit code July August 1920 address preamble NATISK Nowik Kowalewski 2chp 9kp",result="General articles on Kowalewski and the Cipher Bureau; no reading of this message.")])),
rec(title="Knapp to Opnav Washington, US Navy code message 3157, sent through Lyon, November 1919",year=1919,date="19-20 November 1919",
 correspondents="Knapp (probably Rear Admiral Harry S. Knapp, US naval forces in Europe) to Opnav, Washington",place="Sent by Lyon radio; intercepted at Kraków",language="English expected",
 shelfmark="CAW-WBH, NDWP Division II, I.301.8.642, part 3, f. 261, Kraków radio station item P. 113",
 folio_note="PDF p. 3, upper item, typed. Received 20/XI at 19.40, 'Washington from Lyon'. 29 letter groups, 117 letters, nearly all of four letters, between the clear words 'for duc period 3157' and '105619 3157=Knap'. First five utrk rhje dfig juws copn; last five qlin qmcq woav jrhg hbb. The group trufv is overtyped and doubtful; exefp has five letters and hbb three.",
 cls="B",importance=3,solvability=1,difficulty=5,
 status="Open as far as checked. No reading on the sheet; PDF p. 4 copies only the clear item P. 114 below it.",
 why="An American naval code message caught by a Polish station. The office marked it with a question mark and filed it with press radio.",
 score_note="One short message in what looks like an enciphered four-letter code book, so it is unlikely to fall without the book or a paraphrase in the US Navy files.",
 verify="Look for Knapp's cable 3157 of 19 November 1919 in the US naval forces in European waters files (NARA RG 45) and for the code book. The year follows the neighbouring items on PDF pp. 1-8: Yudenich's defeat, Noske as minister, and the fall of Omsk.",
 links=[dict(label="CAW-WBH I.301.8.642 part 3, PDF p. 3",href=B)],
 vet=dict(extent="The whole upper item on PDF p. 3, read at enlarged size; PDF pp. 1, 2, 4, 5, 6 and 8 looked at for a decipherment and for the year.",cipher=ctB,
  prior_art=dict(decode="Knapp and Opnav searched in the repository's DECODE harvest: no match.",tomokiyo="One web search for Cryptiana with US Navy codes of 1917-1920; no such page returned. Site not read page by page.",lasry="No match in the repository notes. No separate search made.",
   edition="The Naval History and Heritage Command's documentary histories print other Knapp cables of 1919; a web search did not find no. 3157. The volumes were not read through.",literature="ww1ciphers.com: Knapp, Opnav, utrk and Lyon searched in the message list and the naval, non-German and unidentified pages, with no match."),
  key_check="No US Navy code book of 1919 is held in the repository. No key was tested.",
  duplicates="known.py on the shelfmark, on Knapp and Opnav, and on the date: no record of this message.",
  searches=[dict(query='Admiral Harry S. Knapp London cable to Opnav November 1919 "3157" Stanav Naval History and Heritage Command',result="Knapp cables of June 1919 and a Stanav message of 1 November 1919; not this one."),
   dict(query='1919 U.S. Navy radio cipher telegram "Opnav Washington" Knapp Lyon radio unsolved cryptogram ww1ciphers cryptiana',result="General histories of US naval cryptology; no reading.")])),
]
held=[
dict(title="Tasker, Paris, to Klopstock, American Legation, Warsaw, code telegram on army shirts and blankets, spring 1920",shelfmark="CAW-WBH I.301.8.647, part 1, f. 107 (PDF p. 109)",link=C,
 reason="Reads with a public code, Bentley's Complete Phrase Code (archive.org, bentleyscomplete00bentuoft and the 1921 printing). Each ten-letter word is two code words. Reading: New York has telegraphed (uhuhl, written utuhl) following: 100,000 (moojl) United States army shirts, pure wool, 16 dollars 80 cents per dozen; 40,000 75 per cent (ocfke) wool blankets, 3 (lecva) dollars 75 cents each, c. & f. (doweg) Danzig, subject to our confirmation. Tasker. Five code words are corrected by one or two letters from the clerk's pencil copy: uhuhl, moojl, ocfke, lecva, doweg."),
dict(title="Tasker, Paris, to Klopstock, American Legation, Warsaw, second code telegram, 1920",shelfmark="CAW-WBH I.301.8.647, part 1, f. 108 (PDF p. 110)",link=D,
 reason="Same correspondents and same public code (Bentley's Complete Phrase Code), so not an open cipher. Only partly decoded here. Found as written: kukib New York, elgaz Direct, umbuk Through, tugny Stop(s), umbaf Threatening (to), tyumz Sue us (me) (for), rebyh Settle with, ukmab That they (he), owpug Refuse(s) to. The other words are miscopied in a faint pencil copy ('Odpis') or misread here; no connected text was obtained."),
]
json.dump(ready,open(H/"ready.json","w",encoding="utf8"),ensure_ascii=False,indent=1)
json.dump(held,open(H/"held.json","w",encoding="utf8"),ensure_ascii=False,indent=1)
