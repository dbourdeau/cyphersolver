# Vetting, dbourdeau (2026-12-05)

Run for dbourdeau by a Claude Code subagent (Claude Opus 5.5), batch `english_print`, following `research/VET.md`.
Leads: 4014 4009 4010 4011 4012 4013 2926 2920 4007 4008 3949 3993 3994, most of them from printed calendars and
editions. The file is `vetting.json`; `python research/vet.py --check` prints `result: pass`.
Result: 5 open, 2 read, 1 duplicate, 5 unvetted.

Open issues and pull requests: `gh` is not installed in this checkout, and the unauthenticated search API hit its rate
limit, so all 31 open issues and PRs were listed through the REST issues endpoint and their titles and bodies grepped for
each id and correspondent. None names these leads. (#1215 matched "3993" only inside a PARES number.)

## Leads

- **4014 Thomas Morgan to Mendoza and to Cardinal Maurescini, Brussels, 26 Feb 1589 (SP 77/5 ff. 12, 14): open.**
  CSP Foreign vol. 23 (BHO) opened at the items: four "passage in cipher, undeciphered" and some symbols. On the same
  page the editor says he found no key for Morgan's letter to the Bishop of Cassano (f. 9, 24 Feb 1588/9, long cipher
  passages). That letter has no lead of its own yet and could be one. Not online (Gale SPO).
- **4009 Guaras to Don John, 15 Feb 1577: duplicate** of `targets/guaras1577` (SP 70/143 f. 93, CSP no. 1264). Kervyn IX
  prints the contemporary decipherment with gaps, and the target rebuilt the key.
- **4010 Sir John Smith to Burghley, Dec 1576: unvetted.** CSP no. 1073 only refers to what he "has written in
  cipher". The next item, no. 1074, "from Sir John Smythe's Cypher", is printed in clear. Only SP 70/141 can show
  whether 1073 itself carries any cipher.
- **4011 Giraldi to the King of Portugal, 4 Jun 1574: open.** CSP 1572-74 no. 1441: "a very long letter in cipher", 29 pp.
  The editor gives no reading, and no study of Giraldes's embassy prints one (Moreta Pedraz 2025 checked).
- **4012 Lethington to Huntly and the arrow letter, Feb 1573: unvetted.** CSP Foreign and CSP Scotland IV were both
  opened. They only report the letters as taken and not deciphered, and neither lists the ciphertexts as items, so
  it is not shown that any survive.
- **4013 "Virtus pro divitiis" to the Lord Admiral, 18 Nov 1558: open.** CSP 1558-59 no. 8 has a postscript in cypher
  and no reading. The editor ascribes the letter to Thomas Randolph from the hand. The postscript's length is not given.
- **2926 Eleven folios of number cipher that Blencowe failed on, 1706: open.** HMC Portland VIII pp. 234-235 was opened.
  Which Add MS 70xxx volume holds the folios is not identified, and Bobin's keys filed beside them have not been tested.
- **2920 Henri IV to Balagny, 15 Jan 1595: unvetted.** Lettres missives IV p. 297 was opened. The footnote about the
  cipher remainder sits under the letter, but whether the Saint-Quentin copy still exists is not known.
- **4007 Arras (Granvelle) to Aquila, 17 Nov 1559: open.** Kervyn II prints four short gaps of dots. The letter is not
  calendared in CSP Spanish vol. 1 and not printed in Weiss, Papiers d'Etat V or VI.
- **4008 Rudolf August to Johann Adolf of Plön, 1676-1703: unvetted.** Birkner 2011 sits behind a bot challenge at SUB
  Hamburg (needs Chrome), and the originals were not seen.
- **3949 Stafford to Burghley, 25 Jan 1584/5: unvetted.** CSP vol. 19 was opened at the item. The AI-only reading in
  `targets/stafford1586` waits for a person with State Papers Online access to check it.
- **3993 Magnus to Wolsey, 19 Apr 1525: read.** The leaves were seen through BL IIIF. A second hand wrote the
  decipherment in clear at the foot of f. 64v and the head of f. 66r. LP IV 1273 reads "deciphered by Tuke", and
  State Papers IV p. 366 prints it. The 14 cipher lines replace "The yong king as he saith ... ayeinst Fraunce". The
  f. 65 alphabet strip has not been applied.
- **3994 Henrietta Maria to Newcastle, 1643: read.** The decipherment is interlined on f. 24r ("En Southfolke", "Norfolke",
  "Huntington", "shire"), and Green 1857 prints the letter.

## Routes

- Worked: BHO free CSP Foreign volumes (plain curl), archive.org full text (CSP Foreign 1558-59 and 1572-74, CSP Scotland
  IV `calendarstatepa00boydgoog`, CSP Spanish 1, HMC Portland VIII, Lettres missives IV, Kervyn II, Weiss V-VI, State
  Papers Henry VIII IV, LP IV(1), Green 1857), Cryptiana `unsolved.htm` and `GL.htm`, and `decode_search.py`. BL
  images worked through the manifest named in the searcharchives.bl.uk record (`bl.digirati.io/iiif/...`). Region crops
  up to 2000 px wide work, but a full page above about 1000 px returns 403.
- Blocked: BHO CSP Scotland is premium (used archive.org instead), and digitalisate.sub.uni-hamburg.de shows a bot
  challenge. TNA SP 52/70/77/78 are on Gale SPO only.

## Left

Leaves of SP 77/5, SP 70 (1558, 1574, 1576) and SP 52 (Gale SPO), the Portland folios (BL), the Saint-Quentin copy,
AGS Estado 812, Birkner 2011 in Chrome, and a person's check of SP 78/13 f. 16r.
