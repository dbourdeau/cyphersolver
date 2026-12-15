import json
D={r['reference_ssi']:r for r in json.load(open('raw/merged_all.json',encoding='utf8'))}
def link(ref,label=None):
    return {"label":label or ("BL catalogue "+ref),"href":"https://searcharchives.bl.uk/catalog/"+D[ref]['id']}
SRC="sweep_2026-12-02_india2"
NOPE="none found in a web search of the Ref (2 Dec 2026); known.py no hit; DECODE, Tomokiyo and Lasry lists not searched"
def row(**k):
    base=dict(region="Other",source=SRC,seen="catalogue description only",
      score_note="Scored from the BL catalogue record during the 2 Dec 2026 India pass 3 sweep (research/sweep_2026-12-02_india2/a_british_library/); not viewed",
      needs_archive_scan="yes",access_note="Not digitised on searcharchives.bl.uk (Digitised Content field empty, 2 Dec 2026); reading room or scan order.")
    base.update(k); return base
R=[]
R.append(row(year=1768,date="Aug-Nov 1768",title="Bengal-Bombay Government correspondence, 'mostly in cypher' (IOR/H/332 pp. 665-7)",
 correspondents="Bengal Government <-> Bombay Government",place="Calcutta / Bombay",language="English (presumed)",period="1701-1800",
 shelfmark="British Library, IOR/H/332 (Home Miscellaneous, 'Papers concerning Bombay', 2 vols), item (13) pp. 665-7",
 folio_note="pp. 665-7 (3 pp.); whole volume 1708-1768",cls="C",
 status="Catalogue: '(13) pp. 665-7, Correspondence between Bengal and Bombay Governments, August to November 1768, Mostly in Cypher.' No decipherment or key mentioned in the record.",
 why="Inter-presidency cipher traffic of the late Clive/Verelst period (Hyder Ali and Maratha affairs); no other 1768 inter-presidency cipher is known.",
 importance=2,solvability=2,difficulty=3,verify="Order IOR/H/332 pp. 665-7; look for the 1768 Company cypher (compare Mss Eur G37/7/20 lists of 1757 and IOR/Z/E/4/35/D136 'Cypher to be used in matters of consequence' 1768-83).",
 links=[link('IOR/H/332')],prior_art="none found in BL catalogue full-text queries 'cypher' (2 Dec 2026); web search not run for this row; DECODE, Tomokiyo, Lasry not searched"))
R.append(row(year=1762,date="1761-1763 (Carnac draft 1762)",title="William Ellis (Patna) to Brig-Gen John Carnac, some letters in code, with the key and a draft Carnac letter in code",
 correspondents="William Ellis (Patna) -> John Carnac; Carnac draft",place="Patna",language="English",period="1701-1800",
 shelfmark="British Library, Mss Eur F128/31 (letters, 'Some letters in Code: for key see No.68') and Mss Eur F128/68 ('Key to code (see letters from Ellis), together with draft letter by Carnac in code (1762)')",
 folio_note="Extent not stated in either record; which letters are in code is not stated",cls="B",
 status="Catalogue says the key is filed in the same collection (F128/68). Neither record says a decipherment exists. Sutton Court Collection, Carnac letters received.",
 why="Patna was the hub of the Mir Qasim crisis (1761-63); a key plus coded letters in the same collection allows a full reading and a test of the key on the draft.",
 importance=3,solvability=4,difficulty=2,verify="Order F128/31 and /68; transcribe the coded letters and apply the key; compare with Carnac's published correspondence (Carnac 1760-1769, British Online Archives).",
 links=[link('Mss Eur F128/31'),link('Mss Eur F128/68')],prior_art="none found in a web search (2 Dec 2026: Ellis, Carnac, Sutton Court, cipher); known.py no hit; DECODE, Tomokiyo, Lasry not searched"))
R.append(row(year=1777,date="1775-1802 (First Maratha War 1775-82)",title="Hornby, Mostyn and Lewis letters, partly written in code (Bombay and Poona)",
 correspondents="William Hornby, Thomas Mostyn, William Lewis (and Warren Hastings)",place="Bombay / Poona",language="English",period="1701-1800",
 shelfmark="British Library, Mss Eur C221 (William Hornby papers, 7 files: C221/1 Hastings-Lewis; /2 Hornby to Lewis at Poona; /3 Lewis to Hornby; /4 Mostyn to Lewis; /5-/7 not read)",
 folio_note="Which files carry code is not stated; Purchased 20 May 1969",cls="C",
 status="Fonds description: 'Collection of letters, partly written in code ... relating to the first Maratha War.' No key or decipherment mentioned.",
 why="Governor of Bombay and his Poona agents during the Raghunath Rao affair; Mostyn's diary is edited, his coded letters apparently not.",
 importance=3,solvability=2,difficulty=3,verify="Open the C221 sub-file descriptions on the BL catalogue; order the Mostyn files; check Forrest's Selections and the Mostyn diary for printed plain text of the same dispatches.",
 links=[link('Mss Eur C221')],prior_art="none found in a web search (2 Dec 2026: Hornby, Mostyn, Lewis, C221, cipher); known.py no hit; DECODE, Tomokiyo, Lasry not searched"))
R.append(row(year=1799,date="Jul 1798 - Jun 1800",title="Mornington (Wellesley) to Dundas despatches mainly in cipher, key filed with them (Mss Eur D623)",
 correspondents="Richard Wellesley, Earl of Mornington -> Henry Dundas (and Neil Edmonstone)",place="Fort William, Calcutta / Fort St George",language="English",period="1701-1800",
 shelfmark="British Library, Mss Eur D623: items /5, /10, /11 (cipher partly decoded), /22, /23, /24 (memorandum in cipher), /27, /28 (Edmonstone on Tipu's records), /30, /35, /36; key at /41 ('Two copies of key to Lord Mornington's cipher')",
 folio_note="Each item 'mainly in cipher' or 'partly in cipher'; /4 and /11 also note decoding",cls="A",
 status="Key held in the same fonds. Some items are noted as partly decoded (/10 'has been decod...', /11); the others carry no decipherment note. Kirkpatrick papers Mss Eur F228/65 holds a despatch of 8 Jul 1798 'with decypher'. The despatches were printed in clear (Martin) in part; not checked.",
 why="Secret Governor-General despatches on Seringapatam, Hyderabad and the settlement of Mysore 1798-1800; a held key makes this a known-key reading and a test of a key-applied method.",
 importance=3,solvability=4,difficulty=1,verify="Order D623; apply /41 to /22, /23, /24, /27, /28, /30, /35, /36; compare with Martin's Despatches of the Marquess Wellesley and F228/65.",
 links=[link('Mss Eur D623'),link('Mss Eur D623/41'),link('Mss Eur F228/65')],prior_art="none found in a web search (2 Dec 2026); no printed key found; known.py: D623/4 appears only in research/sweep_2026-11-14_africa_british_southafrica as 'not a lead'; DECODE, Tomokiyo, Lasry not searched"))
R.append(row(year=1757,date="29 Oct 1757",title="Luke Scrafton (Murshidabad) to Clive, payment of the troops, partly in cypher (Clive Collection)",
 correspondents="Luke Scrafton -> Robert Clive (probably)",place="Murshidabad",language="English",period="1701-1800",
 shelfmark="British Library, Mss Eur G37/23/3 ff.71-72",folio_note="2 folios, 'Partly in cypher'",cls="B",
 status="Catalogue: 'Dated at Moorshedabad, concerning payment of the troops. Partly in cypher.' No decipherment noted. Sibling items in G37/8/4 are leads 1608 and 1939; the 1757 cypher lists are in G37/7/20.",
 why="Same cipher family as the Plassey-period Watts letters; the G37/7/20 lists and the Watts cipher/translation pairs (G37/8/4 ff.2-53) can supply cribs.",
 importance=3,solvability=3,difficulty=2,verify="View G37/23/3 ff.71-72; compare cipher groups with G37/8/4 ff.2-53.",
 links=[link('Mss Eur G37/23/3 ff.71-72')],prior_art="known.py: G37 siblings are catalogue 1608/1609 and lead 1939 (this folio not listed in them); web search not run for this item; DECODE, Tomokiyo, Lasry not searched"))
R.append(row(year=1758,date="19 Sep 1758 and 27 Jun 1759",title="Madras Select Committee (Pigot and others) to Clive and the Fort William Select Committee, partly in cypher",
 correspondents="George Pigot, Stringer Lawrence, Henry Powney, Robert Orme, Robert Palk (Fort St George) -> Clive / Select Committee, Fort William",place="Fort St George (Madras)",language="English",period="1701-1800",
 shelfmark="British Library, Mss Eur G37/25/2 f.67 (19 Sep 1758) and Mss Eur G37/26/6 ff.34-35 (duplicate, [27] Jun 1759, news from Europe)",
 folio_note="f.67 one folio; ff.34-35 two folios; both 'Partly in cypher'",cls="C",
 status="Catalogue wording only. No key or decipherment mentioned; it is not stated that the Madras cypher is the Bengal 1757 cypher.",
 why="Madras-Bengal Select Committee cipher during the Seven Years' War; Orme's papers (Mss Eur Orme India XIII) hold a Drake cypher alphabet of 1757 as a possible key.",
 importance=2,solvability=2,difficulty=3,verify="View the folios; compare with Orme India XIII p. 3717 (Drake alphabet) and G37/7/20.",
 links=[link('Mss Eur G37/25/2 f.67'),link('Mss Eur G37/26/6 ff.34-35')],prior_art="web search not run; known.py G37: not listed; DECODE, Tomokiyo, Lasry not searched"))
R.append(row(year=1757,date="undated",title="Two photostat letters in an undetermined language, 'possibly either a very idiosyncratic shorthand or possibly a cypher' (Clive Collection)",
 correspondents="unknown",place="unknown",language="unknown",period="unknown",
 shelfmark="British Library, Mss Eur G37/9/2 (financial papers and items relating to India)",folio_note="1 file, 2 folios (photostats)",cls="C",
 status="Catalogue: not Persian or any South East Asian language; 'might possibly be either a very idiosyncratic shorthand or possibly a cypher'. Language and script fields say Undetermined.",
 why="Possibly a cipher or private shorthand of Clive's circle; very short, so low odds.",
 importance=2,solvability=1,difficulty=4,verify="View the two photostats; test for a Latin-letter substitution.",
 links=[link('Mss Eur G37/9/2')],prior_art="web search not run; known.py G37 does not list this item; DECODE, Tomokiyo, Lasry not searched"))
R.append(row(year=1800,date="1785-1804 (Vol. I)",title="Harford Jones, Resident at Basra and Baghdad: despatches to Dundas, 'part of the material is in cypher'",
 correspondents="Harford Jones -> Henry Dundas (Board of Control)",place="Basra / Baghdad",language="English",period="1701-1800",
 shelfmark="British Library, Add MS 41767-41768 (Melville Papers lot 232; ff. 342 and 214)",folio_note="Vol. I 1785-1804, Vol. II 1807-1820; folios with cypher not stated",cls="B",
 status="Catalogue: 'Part of the material is in cypher.' Sibling IOR/L/PS/9/76/49 (cipher copy of 17 Dec 1798) has a decoded copy at /51; the 1802 letters /212 and /217 are catalogue lead 'jones1802'. Add MS 41767-68 is named only as a sibling in targets/jones1802/NOTES.md.",
 why="Same correspondent and cipher as the jones1802 target, with a key and decoded copies in IOR/L/PS/9/76 to test against.",
 importance=3,solvability=3,difficulty=2,verify="Order or view the volumes; find the cypher folios; compare with IOR/L/PS/9/76/49 and /51.",
 links=[link('Add MS 41767-41768')],prior_art="none found in BL catalogue; web search not run; known.py: only targets/jones1802/NOTES.md; DECODE, Tomokiyo, Lasry not searched"))
R.append(row(year=1800,date="10 and 15 Aug 1800",title="John Malcolm (Shiraz) to Harford Jones, with an abstract 'partially in cypher' and a letter in cypher attached",
 correspondents="Capt. John Malcolm -> Harford Jones, Resident at Baghdad",place="Shiraz",language="English",period="1701-1800",
 shelfmark="British Library, IOR/L/PS/9/76/134",folio_note="1 item, 4 folios",cls="B",
 status="Catalogue: 'Attached are: An abstract of a letter from an informant to Malcolm concerning the King's campaign in Khorassan, partially in cypher; A letter in cypher.' No decipherment noted. Images are online on QDL (link below; QDL is Cloudflare-blocked to scripts, so not opened).",
 why="Persian campaign news of 1800 sent from the Bengal envoy; sibling of the Jones 1802 cypher letters (/212, /217) and of /49 with its decoded copy.",
 importance=2,solvability=3,difficulty=2,verify="Needs browser: open the QDL record, read the cipher folios, compare with the /49 and /51 pair.",
 links=[link('IOR/L/PS/9/76/134'),{"label":"QDL IOR/L/PS/9/76/134","href":D['IOR/L/PS/9/76/134']['viewer']}],needs_archive_scan="no",access_note="Images on QDL (www.qdl.qa), which blocks scripts; needs browser",
 prior_art="targets/jones1802/NOTES.md names it as a new sibling lead only; no reading found; web search not run; DECODE, Tomokiyo, Lasry not searched"))
R.append(row(year=1857,date="12 Sep and 29 Sep 1857 (?)",title="Indian Mutiny papers: a telegram in code from the Political Agent at Gwalior to Calcutta, and a scrap of paper in code",
 correspondents="Political Agent, Gwalior -> Calcutta (forwarded by Macpherson to Gen. Mill, Cawnpore); scrap unattributed",place="Gwalior / Cawnpore",language="English (presumed)",period="1801-1900",
 shelfmark="British Library, Mss Eur C124/14 (message to General Mill) and C124/37 (scrap in code dated 29 Sept, with a Pall Mall Gazette extract on Col. Mowray Thomson)",
 folio_note="Both items short; extent 'Unspecified'",cls="C",
 status="Catalogue wording only: 'a telegram in code' and 'Scrap of paper in code'. No decipherment mentioned. The 1857 telegraph code was O'Shaughnessy's vocabulary (IOR/Z/E/4/30/O79 and related index entries), which may be the system.",
 why="Mutiny telegraph traffic from Gwalior (Sindhia's capital) in September 1857; very short texts, so low odds, but a known vocabulary exists.",
 importance=2,solvability=2,difficulty=3,verify="View both items; see whether the code is words or number groups.",
 links=[link('Mss Eur C124/14'),link('Mss Eur C124/37')],prior_art="web search not run; known.py: no hit; DECODE, Tomokiyo, Lasry not searched"))
R.append(row(year=1853,date="1853-1854",title="Papers in cipher from Herat forwarded through Sind about a European at Herat; papers from Herat 'impossible to be deciphered'",
 correspondents="Sind authorities / Seth Chimmun Doss -> Bombay Government (Court of Directors despatch)",place="Herat / Sind",language="unknown",period="1801-1900",
 shelfmark="British Library, IOR/Z/E/4/24/S416 and /S235 (Index to India and Bengal Despatches, 1 entry each); related material: IOR/E/4/821 p. 1421",
 folio_note="Index entries only; the papers themselves are not identified",cls="C",
 status="Index entry S416: 'Sind, Intelligence of presence of European at Herat with papers in cipher forwarded through'. S235: 'Seth Chimmun Doss, papers received from Herat by impossible to be deciphered'. The despatch in IOR/E/4/821 p.1421 is not seen; whether the cipher papers survive in the Board's Collections (IOR/F/4) is not known.",
 why="Great Game intelligence of 1853-54 (the presence of a European at Herat) in a cipher its recipients could not read.",
 importance=2,solvability=1,difficulty=4,verify="Read IOR/E/4/821 p.1421; search IOR/F/4 and the Sind and Bombay Secret proceedings for the enclosure.",
 links=[link('IOR/Z/E/4/24/S416'),link('IOR/Z/E/4/24/S235')],prior_art="none found in BL catalogue; web search not run; known.py no hit; DECODE, Tomokiyo, Lasry not searched"))
R.append(row(year=1800,date="1797-1805",title="Dundas to Mornington (Wellesley), private and secret letters 'some few being in cypher' (Wellesley Papers)",
 correspondents="Henry Dundas -> Richard Wellesley, Earl of Mornington",place="London -> Calcutta",language="English",period="1701-1800",
 shelfmark="British Library, Add MS 37274-37275 (Wellesley Papers vols. I-II; ff. 368, 386)",folio_note="Folios with cypher not stated",cls="B",
 status="Catalogue: 'original private and secret and confidential dispatches and letters of Dundas (some few being in cypher)'. Counterpart cipher of Mss Eur D623 (key at D623/41), which is the Mornington end of the same exchange.",
 why="The London end of the 1798-1800 Dundas-Wellesley cipher; with D623/41 a held key is likely to apply.",
 importance=3,solvability=3,difficulty=2,verify="View the volumes; list the cypher letters; try the D623/41 key.",
 links=[link('Add MS 37274-37275')],prior_art="none found in BL catalogue; web search 2 Dec 2026 found NLS MS.1062 (Contents of Mr Dundas's letters to Wellesley, login needed); DECODE, Tomokiyo, Lasry not searched",needs_archive_scan="unknown",access_note="Add MS volumes are sometimes digitised; the catalogue record shows no image link (2 Dec 2026)"))
json.dump(R,open('candidates.json','w',encoding='utf8'),indent=1,ensure_ascii=False)
K=[
 {"system":"Mornington/Wellesley cipher 1798-1800","what":"Two copies of the key","where":"BL Mss Eur D623/41","link":D['Mss Eur D623/41']['id'],"seen":"catalogue description only"},
 {"system":"Carnac/Ellis code 1761-62","what":"Key to code with draft Carnac letter in code","where":"BL Mss Eur F128/68","link":D['Mss Eur F128/68']['id'],"seen":"catalogue description only"},
 {"system":"Archibald Campbell cipher (Madras governor), c1785","what":"Explanation of the cipher, 3 folios","where":"BL Mss Eur D654","link":D['Mss Eur D654']['id'],"seen":"catalogue description only"},
 {"system":"Tipu Sultan's cipher found at Seringapatam","what":"Key to a Cypher found at Seringapatam, p. 47 (printed Asiatic Annual Register 1802, p. 137)","where":"BL IOR/H/293 (Nawabs of Arcot and Tipu)","link":"https://searcharchives.bl.uk/catalog/","seen":"catalogue description only"},
 {"system":"Ghulam Ali Khan letter","what":"Translation by Edmonstone with Key to the Cypher, pp. 571-3","where":"BL IOR/H/248 item (16)","link":"","seen":"catalogue description only"},
 {"system":"Drake's Calcutta cypher 1757","what":"Cypher Alphabet used by Drake, 17 May 1757, p. 3717","where":"BL Mss Eur Orme India XIII","link":"","seen":"catalogue description only"},
 {"system":"Madras Select Committee cypher 1767","what":"Copy of the cypher sent to Capt. George Brown, p. 5 (not used in the letters)","where":"BL Mss Eur Orme OV.78","link":"","seen":"catalogue description only"},
 {"system":"Hughes, East Indies squadron 1782-83","what":"Figures written over words in a letter of 23 Jan 1783, a partial key","where":"BL IOR/H/168","link":"","seen":"catalogue description only (already known, passes 1-2)"},
 {"system":"Clive Collection 1757 cipher lists","what":"Lists of cyphers, 11 folios, with notes on use","where":"BL Mss Eur G37/7/20 ff.1-11 (already in catalogue 1608)","link":"","seen":"catalogue description only"},
 {"system":"Persian-language treatise 'Ramz va isharaha-yi Alamgiri'","what":"Persian text, 42 ff. (two copies) and 7 ff.; title means 'Signs and secret signs of Alamgir'. Content not seen; could be a code or only a mystical text","where":"BL IO Islamic 4003, 4004, 4042","link":"","seen":"title only"}]
for k in K:
    if k['link'].endswith('/catalog/') or k['link']=='' : k['link']=''
    elif not k['link'].startswith('http'): k['link']='https://searcharchives.bl.uk/catalog/'+k['link']
json.dump(K,open('key_leads.json','w',encoding='utf8'),indent=1,ensure_ascii=False)
print(len(R),len(K))
