import json
B="https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr="
def row(**k):
    pa=k['pa'];srch=k['searches']
    r=dict(place=k['place'],language="Italian",region="Italy",seen="image",
     source="Visual paging of BNCF Ginori Conti 29, sweep_2026-12-19_ginori_conti_paging",
     needs_archive_scan="no",access_note="BNCF Teca viewer, public, no login; images by plain HTTP (curl), one size only (825-1,160 px)",
     prior_art="open as far as checked (19 Dec 2026: known.py on the shelfmark, Manus not describing this piece as cipher; no edition, DECODE, Tomokiyo or Lasry hit found)",
     year=k['year'],date=k['date'],title=k['title'],correspondents=k['corr'],period="15th century",
     shelfmark=k['shelf'],folio_note=k['folio'],cls="C",status=k['status'],why=k['why'],importance=3,solvability=k.get('solv',3),difficulty=3,
     score_note="Scored from the image",verify=k['verify'],
     links=[{"label":"BNCF Teca image","href":B+k['img']},{"label":"BNCF Teca volume","href":B+k['idr']},{"label":"Manus record","href":"https://manus.iccu.sbn.it/o/manus-api/title?id="+k['manus']}],
     ark="",scored="vetted",repository="bncf")
    v=dict(seen=dict(kind="scan",where=k['where'],extent=k['extent'],cipher=k['cipher']),
      prior_art=pa,key_check=k['key'],duplicates=k['dup'],searches=srch,verdict=k['verdict'],date="2026-12-19",by="dbourdeau with Claude (Ginori Conti paging)")
    if 'closed' in k: v['closed']=k['closed']; r['closed']=k['closed']
    r['vetting']=v
    return r
def pa(who,ed_extra=""):
    return dict(
     decode="decode_search.py %s (19 Dec 2026): no record for this correspondent or for Ginori Conti; not on DECODE."%who,
     tomokiyo="Tomokiyo's italian.htm and Lasry's GL.htm (fetched 18 Dec 2026, grepped again 19 Dec for the names and the year): no hit.",
     lasry="GL.htm has no item for this correspondent or year; Lasry's Florentine items are Acciaiuoli 1478 and a 1597 Guicciardini letter.",
     edition="No printed edition found: private curial/diplomatic letters to Michelozzi/Bonsi of the 1480s-90s are not in Desjardins-Canestrini (France) or Machiavelli, Legazioni (1498 on); the Lorenzo de' Medici Lettere end 1492 and print Lorenzo's own letters. "+ed_extra,
     literature="Web search 19 Dec 2026 (see searches): only the BNCF Inventario topografico (Michelozzi papers described in Manus) and the Warwick Lettere database; nothing on this letter or a decipherment.")
def srch(q1,k):
    return [dict(query="known.py '%s'"%k,result="no hit for this letter; the hits are the neighbouring catalogue entries named in 'duplicates'"),
     dict(query="decode_search.py "+q1,result="no relevant DECODE record"),
     dict(query="WebSearch "+q1+" lettera cifra Ginori Conti",result="BNCF inventory and Warwick database only; nothing on this letter"),
     dict(query="inspection of the leaf and its neighbours for a key or gloss",result="see seen.cipher")]
rows=[]
# Antonio da Colle 41r
def colle(seq,img,cr,date,folio,cipher,extent,title):
    return row(place="Rome",year=1491,date=date,title=title,corr="Antonio da Colle -> Niccolo Michelozzi",
     shelf="Florence, Biblioteca nazionale centrale, Ginori Conti 29.91.d (cc. 27-46), c. %s (Manus record 612819; BNCF inv. 3422135-3422140)"%cr,
     folio=folio,status="Not described as cipher in Manus; found by visual paging 19 Dec 2026. Same hand, place and months as catalogue 11298 (c. 40r, 27 Jan 1491).",
     why="Another letter of the same series as catalogue 11298 with runs of the same sign set (division sign, digits, Greek-like letters), so the runs of cc. 40r, %s and others can be read together."%cr,
     verify="Transcribe the runs of cc. 40r, 41r, 44r together (one hand, one system), look for repeated groups; clear context gives cribs (Rome, castellan, Perugia).",
     img=img,idr="BNCF0003832102",manus="612819",
     where="BNCF Ginori Conti 29.91.d (Teca idr BNCF0003832102, seq. %d), c. %s viewed 19 Dec 2026 at full size and in enlarged crops"%(seq,cr),
     extent=extent,cipher=cipher,
     key="No key held; the key of catalogue 11298 (c. 40r) is also unsolved. The 29.114.a Florentine key sheets were not opened. Not tested.",
     dup="Same series as catalogue 11298 (c. 40r-v) but a different leaf and a different letter; known.py 'Ginori Conti 29.91.d' returns only 11297/11298.",
     pa=pa("'Antonio da Colle', 'Ginori'"),searches=srch("'Antonio da Colle'","Ginori Conti 29.91.d"),verdict="open")
rows.append(colle(81,"BNCF0003832183","41r","Rome, February 1491 (day not read)","c. 41r: clear letter with a run of about 4 lines of mixed signs near the foot",
 "Short runs of mixed signs (the division sign, digits, Greek-like and Latin-looking letters) inside a clear Italian letter of the same hand, ending '...Rome, Feb. 1491'. About three runs of 15-30 signs in the last 8 lines; no gloss between lines or in the margins.",
 "c. 41r: about 25 lines, clear except about three cipher runs in the last 8 lines (about 70 signs in all)",
 "Ser Antonio da Colle to Niccolo Michelozzi (Rome, Feb 1491): clear letter with cipher runs at the foot, no decipherment"))
rows.append(colle(87,"BNCF0003832189","44r","Rome, 1491 (between c. 43r of March and c. 45r of June 1491; day not read)","c. 44r: clear letter with about 6 cipher runs, two of them 1-2 lines long, mid-page",
 "Runs of ciphertext in the sign set of c. 40r (digits, the division sign, Latin letters and Greek-like forms) set in clear context (Roman news); the longest run fills about 1.5 lines mid-page. No gloss.",
 "c. 44r: about 30 lines, clear except about six cipher runs, together about 150 signs",
 "Ser Antonio da Colle to Niccolo Michelozzi (Rome, 1491): clear letter with about six cipher runs, no decipherment"))
# Martelli
def mart(seq,img,cr,date,folio,cipher,extent,title,glossed=False,extra=""):
    k=dict(place="Rome",year=1496,date=date,title=title,corr="Carlo Martelli (signs 'Amicus noster', Rome) -> Domenico Bonsi",
     shelf="Florence, Biblioteca nazionale centrale, Ginori Conti 29.91.e (cc. 47-64), c. %s (Manus record 612825; BNCF inv. 3422142-3422159)"%cr,
     folio=folio,status="Not described as cipher in Manus; found by visual paging 19 Dec 2026. Same hand, correspondent and year as catalogue 11297 (c. 62r, 15 Oct 1496, a Greek-looking single alphabet)."+extra,
     why="Another cipher passage of the Martelli-Bonsi letters of 1496 in the same letter-like sign set as catalogue 11297 (c. 62r): the clear surroundings give cribs and the two or three pieces together form a longer text for the same key.",
     verify="Transcribe the runs of cc. 49r, 60r, 62r, 64r (and 54r with its glosses) together; test whether c. 54r's marginal glosses ('papa', 'Savoia') fix any signs.",
     img=img,idr="BNCF0003832102",manus="612825",
     where="BNCF Ginori Conti 29.91.e (Teca idr BNCF0003832102, seq. %d), c. %s viewed 19 Dec 2026 at full size and in enlarged crops"%(seq,cr),
     extent=extent,cipher=cipher,
     key="No key held. Catalogue 11297 (c. 62r) is the same system and unsolved; for c. 54r the interlinear and marginal glosses give a few words. Not tested.",
     dup="Same series as catalogue 11297 (c. 62r-v) but a different leaf and letter; known.py 'Ginori Conti 29.91.e' returns only 11297/11298.",
     pa=pa("'Martelli', 'Bonsi'","Not in the 29.91 catalogue entries by leaf."),searches=srch("'Martelli' 'Bonsi'","Ginori Conti 29.91.e"),verdict="open")
    return k
r=row(**mart(97,"BNCF0003832199","49r","Rome, 26 June 1496 ('xxvj junii 96')","c. 49r: clear letter with about 4 lines of letter cipher in the lower third",
 "Four lines (about 140 signs) of Greek-looking letter signs with a few digits, set inside clear Italian with clear words ('Duca', 'la expeditione', 'la spesa'); a second short run just after. Dated and signed in clear. No gloss.",
 "c. 49r: about 40 lines, clear except two runs in the last 12 lines, about 4 lines of cipher in all",
 "Carlo Martelli to Domenico Bonsi (Rome, 26 June 1496): clear letter with about 4 lines of letter cipher, no decipherment"))
rows.append(r)
r=row(**mart(107,"BNCF0003832209","54r","Rome, 8 Aug 1496","c. 54r: about 38 lines of clear Italian with 5 cipher runs, interlinear and marginal glosses in a second hand over some runs",
 "Five runs of Greek-looking letter signs (1-1.5 lines each), several with a short gloss written above or in the left margin ('papa', 'che Savoia', 'Duca di Savoia al Cardinale', 'ambasciatori'); the glosses cover only some of the runs and are not a full decipherment.",
 "c. 54r: about 38 lines, 5 cipher runs (about 110 signs), a handful of glossed words",
 "Carlo Martelli to Domenico Bonsi (Rome, 8 Aug 1496): letter with five cipher runs, partly glossed in a second hand",
 extra=" Glosses on this leaf make it a source of sign values for 62r and the others."))
r['vetting']['verdict']='partly_read';r['vetting']['closed']="Only a few words of five runs are glossed in a second hand on the leaf itself (papa, Savoia, Duca di Savoia al Cardinale ...); the rest is unread and no full decipherment exists. Useful as key evidence for catalogue 11297, not a reading."
r['closed']=r['vetting']['closed'];rows.append(r)
r=row(**mart(119,"BNCF0003832221","60r","Rome, between 11 Sept and 13 Oct 1496 (c. 59r is 11 Sept, c. 61r 13 Oct; day not read)","c. 60r: clear letter with two cipher runs of 1-2 lines in the lower third",
 "Two runs (about 2 and 1.5 lines, some 90 signs) in the same Greek-looking letter signs, each introduced by clear 'alla supp(lica)' ('questa sera', 'a tempo'); no gloss.",
 "c. 60r: about 38 lines, two cipher runs, about 90 signs",
 "Carlo Martelli to Domenico Bonsi (Rome, Sept-Oct 1496): clear letter with two cipher runs, no decipherment"))
rows.append(r)
r=row(**mart(127,"BNCF0003832229","64r","Rome, after 22 Oct 1496 (c. 63r is 22 Oct; month and day of this leaf not securely read, '26')","c. 64r: clear letter with a block of 4-5 lines of cipher about two-thirds down, then a clear postscript",
 "A block of 4 lines (about 170 signs) of Greek-looking letter signs set in a clear letter about the Neapolitan affairs ('la suppl.'); a postscript below in a second ink is clear Italian. No gloss.",
 "c. 64r: about 25 lines, one cipher block of about 4 lines",
 "Carlo Martelli to Domenico Bonsi (Rome, late Oct 1496): letter with a 4-line cipher block, no decipherment"))
rows.append(r)
# Ugolini 21r
r=row(place="Bracciano",year=1485,date="26 Nov 1485 ('Brachiani xxvj Novembris 1485')",
 title="Baccio Ugolini (Bracciano) to Niccolo Michelozzi: one cipher line with an interlinear gloss of its first words",
 corr="Baccio Ugolini -> Niccolo Michelozzi",shelf="Florence, Biblioteca nazionale centrale, Ginori Conti 29.18, c. 21r (Manus record 609885; BNCF inv. 3392906)",
 folio="c. 21r viewed: clear letter of about 25 lines with one line of cipher signs and a gloss written above its first words",
 status="Manus gives no description of cipher for 29.18; the 18 Dec sweep excluded the volume as 'with interlinear decipherment'. This leaf is the only one with cipher found in the 47 leaves (94 images), checked 19 Dec 2026.",
 why="Pair of a cipher line and its beginning gloss in a letter from the Orsini camp; too short to solve, kept as a record of the volume's one cipher passage.",
 verify="None needed beyond transcribing the line against the gloss 'la pratica del non rompere el stato dovra pur ...'.",
 img="BNCF0003828266",idr="BNCF0003828225",manus="609885",solv=1,
 where="BNCF Ginori Conti 29.18 (Teca idr BNCF0003828225, seq. 41), c. 21r viewed 19 Dec 2026 at full size; all 94 images of the volume paged",
 extent="One cipher line of about 35 signs, set between clear lines, about two-thirds down the page",
 cipher="One line of Greek-looking and Latin letter signs with digits; above its first words a gloss in the same hand reads 'la pratica del non rompere el stato dovra pur' (the rest of the line is not glossed). The other 46 leaves, Baccio Ugolini's letters from Rome, Bracciano and Naples 1485-93, are clear.",
 key="No key held; one line, too short to solve; the gloss gives only the opening words.",
 dup="known.py 'Ginori Conti 29.18': only the 18 Dec README note excluding the volume; no catalogue or lead entry. Leads 2215 and 2378 are other Ugolini documents (29.141, Lorenzo to Ugolini 1486).",
 pa=pa("'Baccio Ugolini', 'Bracciano'"),searches=srch("'Baccio Ugolini' Bracciano 1485","Ginori Conti 29.18"),verdict="partly_read")
r['vetting']['closed']="The cipher line is glossed only at its start ('la pratica del non rompere el stato dovra pur'); one line, no further text to read."
r['closed']=r['vetting']['closed'];rows.append(r)

rows.append(row(place="Naples",year=1492,date="27 July 1492 ('Neapoli die xxvij julij 1492')",
 title="Piero Alamanni (Naples) to Niccolo Michelozzi: clear letter with one cipher line before the postscript",
 corr="Piero Alamanni -> Niccolo Michelozzi",shelf="Florence, Biblioteca nazionale centrale, Ginori Conti 29.104, c. 12r (Manus record 610402; BNCF inv. 3422597)",
 folio="c. 12r viewed: about 14 clear lines, then one line of cipher signs, then 3 clear lines and the signature 'Pe. de Alamanis eques'",
 status="Not the leaf of catalogue 2216 (cc. 5r-6v, Rome, 24 Feb 1492); Manus does not mention cipher on c. 12r. Found by visual paging 19 Dec 2026.",
 why="Same writer and volume as catalogue 2216 but a different letter, five months later and from Naples; the clear text discusses the new cardinal's visit to Rome and the Turkish fear, and says 'potere usare la Cifera' just before the cipher line, so the line probably holds the confidential part.",
 verify="Transcribe the line with the signs of 2216 (c. 5v, about 55 signs) and try one system: Greek-like letters, pi, plus and division signs.",
 img="BNCF0003826390",idr="BNCF0003826367",manus="610402",solv=2,
 where="BNCF Ginori Conti 29.104 (Teca idr BNCF0003826367, seq. 23), c. 12r viewed 19 Dec 2026 at full size",
 extent="One line of about 37 signs after the dateline; the leaf is otherwise clear",
 cipher="One line of Greek-like letters, pi, plus and division signs, with digits, between the date and the last clear sentences ('et mi gta nolo dimentichiate'); no gloss on or beside it. The same sign style as the three runs of catalogue 2216 (c. 5v).",
 key="No key held; 2216's signs are unsolved; the 29.114.a key sheets were not opened. One line is too short to solve alone.",
 dup="known.py 'Ginori Conti 29.104' returns catalogue 2216 (cc. 5r-6v, a different letter, Rome 24 Feb 1492) and lead 2217 (29.137); no entry for c. 12r.",
 pa=pa("'Alamanni'"),searches=srch("'Piero Alamanni' Napoli 1492","Ginori Conti 29.104"),verdict="open"))

r=row(place="Blois",year=1507,date="25 Nov 1507",
 title="Giovanni Ridolfi, orator at Blois, to Piero Soderini: letter mostly in cipher, with a handful of words glossed above the line",
 corr="Giovanni Ridolfi -> Piero Soderini, gonfaloniere",shelf="Florence, Biblioteca nazionale centrale, Ginori Conti 29.111, cc. 1r-2v (Manus record 610820; BNCF inv. 3422805)",
 folio="c. 1r: clear opening ('Illustrissime Princeps...'), then about 30 lines of cipher signs with short glosses above some words; c. 2r-v continue",
 status="The sibling of catalogue 11291 (cc. 3r-4v, the wholly enciphered letter of 20 Jan 1508). The 18 Dec README listed these leaves as 'with interlinear decipherment, used as key source'; the paging of 19 Dec shows the gloss is partial.",
 why="Source of sign values for catalogue 11291 (same hand, same system, same recurring word-group); a ciphertext-only attack on cc. 1-2 and 3-4 together has the glossed words as cribs.",
 verify="Transcribe cc. 1r-2v with the glosses, count sign frequencies, build a partial key from the glossed words, apply to 11291.",
 img="BNCF0003826828",idr="BNCF0003826827",manus="610820",solv=4,
 where="BNCF Ginori Conti 29.111 (Teca idr BNCF0003826827, seq. 1-4), c. 1r viewed 19 Dec 2026 at full size; cc. 1v, 2r-v at thumbnail scale",
 extent="cc. 1r-2v: about 70 lines of letter cipher; glosses are short words or names written above single signs groups, not a line-by-line decipherment",
 cipher="Sign cipher of Latin-looking letters, digits, crosses and loops with one recurring long group; the writer's clear lines ('Princeps', 'Thomaso', 'Florence') are inserted; a second hand writes a few words above the cipher (for example the first lines). No complete interlinear decipherment is on c. 1r.",
 key="Glosses on c. 1r give a few words; no key table; not tested.",
 dup="Catalogue 11291 is cc. 3r-4v of the same folder (a different letter, 20 Jan 1508); these leaves (cc. 1r-2v) are not in the catalogue or leads.",
 pa=pa("'Ridolfi', 'Soderini'","Desjardins prints Ridolfi's later despatches from 1509, not this letter of Nov 1507 (see catalogue 11291)."),searches=srch("'Ridolfi' Blois 1507","Ginori Conti 29.111"),verdict="partly_read")
r['vetting']['closed']="Only a few words are glossed above the cipher in a second hand; the letter is not read, but the glosses are crib material for catalogue 11291."
r['closed']=r['vetting']['closed'];rows.append(r)

r=row(place="Florence",year=1483,date="Nov 1483 ('Dat. ... Novembris 1483, Florentie'; day not read)",
 title="Lorenzo de' Medici to Niccolo Michelozzi: letter largely in cipher, with a second hand's glosses over part of it",
 corr="Lorenzo de' Medici -> Niccolo Michelozzi",shelf="Florence, Biblioteca nazionale centrale, Ginori Conti 29.125, c. 2r (Manus record 611076; BNCF inv. 3423023)",
 folio="c. 2r viewed at full size: about 24 lines, about 15 of them cipher (symbols, letters, digits, division signs), with words glossed above some runs in a small hand",
 status="Sibling of leads 2212-2214 (29.125bis, 29.132, 29.136: Lorenzo's ciphered letters to Michelozzi); the 18 Dec README listed 29.125 as 'with interlinear decipherment'. The paging shows the glosses cover only some words: partial.",
 why="Lorenzo's own cipher letter to Michelozzi with partial glosses, in the system of leads 2212-2214; the glossed words are cribs for those leads. A printed edition may give the plain text.",
 verify="Check Lorenzo de' Medici, Lettere (the volume for Nov 1483) for the letter in print or with its decipherment; otherwise transcribe and use the glosses as cribs for 2212-2214.",
 img="BNCF0003827476",idr="BNCF0003827473",manus="611076",solv=4,
 where="BNCF Ginori Conti 29.125 (Teca idr BNCF0003827473, seq. 3), c. 2r viewed 19 Dec 2026 at full size; the other leaves (cc. 1r, 3r-9v) are clear",
 extent="c. 2r: about 15 lines of cipher with short interlinear glosses over some runs; the rest of the leaf and signature clear",
 cipher="Sign cipher of letters, pi-like signs, digits, plus and division signs; second-hand glosses over some runs; no complete decipherment. Same sign family as the other Lorenzo letters of the fund.",
 key="No key table held; the 29.114.a key sheets (Florentine chancery) were not tried on this letter. Not tested.",
 dup="Leads 2212, 2213, 2214 are 29.132, 29.125bis, 29.136 (other letters); no entry for 29.125 c. 2r.",
 pa=pa("'Lorenzo de' Medici' 1483","Lorenzo de' Medici, Lettere: the Nov 1483 volume was not searched (no full text online); to be checked."),searches=srch("'Lorenzo de' Medici' Michelozzi 1483","Ginori Conti 29.125"),verdict="partly_read")
r['vetting']['closed']="Glosses above some runs give only a few words; no full decipherment on the leaf. The letter is not read."
r['closed']=r['vetting']['closed'];rows.append(r)

def lor(img,cr,inv,date,folio,cipher,extent,title,why_extra=""):
    r=row(place="Florence",year=1484,date=date,title=title,corr="Lorenzo de' Medici -> Niccolo Michelozzi (with the League's camp)",
     shelf="Florence, Biblioteca nazionale centrale, Ginori Conti 29.125bis, %s (Manus record 611086; BNCF inv. %s)"%(cr,inv),
     folio=folio,status="Same volume and correspondents as lead 2213 (cc. 5r-6v, 28 Jul 1484, printed deciphered in Lettere VII nos. 701/701A); a different letter on a different leaf. Found by visual paging 19 Dec 2026."+why_extra,
     why="Lorenzo's cipher letter to Michelozzi in the War of Ferrara (summer 1484), with interlinear glosses over many runs: a partial key for the lead 2213 system and possibly in print in Lettere VII.",
     verify="Check Lorenzo de' Medici, Lettere VII (ed. Mallett, 1998) for this letter in its sequence (Jul-Aug 1484) and compare the decipherment; otherwise transcribe runs against their glosses.",
     img=img,idr="BNCF0003827454",manus="611086",solv=4,
     where="BNCF Ginori Conti 29.125bis (Teca idr BNCF0003827454), %s viewed 19 Dec 2026 at full size"%cr,
     extent=extent,cipher=cipher,
     key="No key table held; the interlinear glosses give many words but are in small hand and partial. Not tested.",
     dup="Lead 2213 is cc. 5r-6v of the same volume (28 Jul 1484); this is %s, a separate letter; no entry for it."%cr,
     pa=pa("'Lorenzo de' Medici' 1484","Lorenzo de' Medici, Lettere VII (1482-84, ed. Mallett) probably prints it (lead 2213 is nos. 701/701A); not searched in the volume."),searches=srch("'Lorenzo de' Medici' Michelozzi 1484","Ginori Conti 29.125bis"),verdict="partly_read")
    r['vetting']['closed']="Many runs carry small interlinear glosses in a second hand, but the leaf is not wholly glossed and no complete decipherment is on it; the letter may be printed in Lettere VII (not checked)."
    r['closed']=r['vetting']['closed'];return r
rows.append(lor("BNCF0003827467","c. 7r-v","3423031","Late July 1484 (date line not legible on the stained c. 7r; between 28 Jul and 1 Aug)",
 "c. 7r viewed: stained leaf, about 30 lines, the lower two-thirds cipher with small glosses",
 "Sign cipher (Greek-like letters, division and plus signs, digits) in long runs filling most lines of the lower two-thirds; small glosses written above many runs; the first lines are clear text.",
 "c. 7r: about 30 lines, about 20 of cipher","Lorenzo de' Medici to Niccolo Michelozzi (July 1484): letter largely in cipher, glossed above the runs"))
rows.append(lor("BNCF0003827469","c. 8r-v","3423032","1 Aug 1484 ('Florentie die primo augusti 1484')",
 "c. 8r viewed: about 40 lines, about 28 of cipher with interlinear glosses over many runs; c. 8v: clear closing lines and the date",
 "Same sign cipher; most lines are runs of signs with a gloss line above in a smaller hand; clear connecting words between.",
 "c. 8r: about 40 lines, about 28 of cipher; c. 8v: 8 clear lines","Lorenzo de' Medici to Niccolo Michelozzi (1 Aug 1484): letter largely in cipher, glossed above the runs"))

def l132(img,cr,inv,date,year,cipher,extent,title,folio):
    r=row(place="Florence",year=year,date=date,title=title,corr="Lorenzo de' Medici -> Niccolo Michelozzi (Rome)",
     shelf="Florence, Biblioteca nazionale centrale, Ginori Conti 29.132, %s (Manus record 611112; BNCF inv. %s)"%(cr,inv),
     folio=folio,status="Same volume and correspondents as lead 2212 (cc. 2r-3v, 7 Dec 1489); a different letter on other leaves. Manus names only the first. Found by visual paging 19 Dec 2026. Lead 2212 notes that Lettere XVI (ed. Boninger, 2011) edits letters of this volume, so this one is probably printed, perhaps with its decipherment."+"",
     why="One of the Lorenzo-Michelozzi cipher letters of Dec 1489-Feb 1490 (the Badia di Nicosia, Innocent VIII, Milan and Spain), same hand and system as lead 2212 with glosses over the runs; they read together.",
     verify="Check Lorenzo de' Medici, Lettere XVI (Sept 1489-Feb 1490) for this letter and its decipherment; if printed, close as read from existing decipherment.",
     img=img,idr="BNCF0003827727",manus="611112",solv=4,
     where="BNCF Ginori Conti 29.132 (Teca idr BNCF0003827727), %s viewed 19 Dec 2026 at full size or in enlarged crops"%cr,
     extent=extent,cipher=cipher,
     key="No key table held; small interlinear glosses over many runs give a large part of the plain text. Not tested.",
     dup="Lead 2212 is cc. 2r-3v of this volume (7 Dec 1489); this is %s, a separate letter; no entry for it."%cr,
     pa=pa("'Lorenzo de' Medici' 1489","Lorenzo de' Medici, Lettere XVI (ed. Boninger, 2011) edits letters of this volume (lead 2212); this letter was not located in it (Google Books snippets only)."),searches=srch("'Lorenzo de' Medici' Michelozzi 1489 1490","Ginori Conti 29.132"),verdict="partly_read")
    r['vetting']['closed']="Small interlinear glosses over many runs in a second hand; not wholly glossed and no full decipherment on the leaf; probably printed in Lettere XVI (not located)."
    r['closed']=r['vetting']['closed'];return r
CIPH="Sign cipher (Greek-like letters, pi, plus and division signs, digits) in runs inside clear Italian; small interlinear glosses in a second hand over many runs."
rows.append(l132("BNCF0003827758","cc. 16r-18r","3423138-3423140","25 Dec 1489 ('die xxv decembris 1489' on c. 18r)",1489,
 CIPH+" On c. 16r two short runs; c. 17r about 3 lines; c. 18r about 4 lines near the foot.","about 9 lines of cipher in all over three leaves, otherwise clear",
 "Lorenzo de' Medici to Niccolo Michelozzi (25 Dec 1489): long letter on Milan, Venice and the Spaniards, with cipher runs on three leaves","c. 16r viewed at full size: two short glossed runs; cc. 17r, 18r in enlarged thumbnails: more runs"))
rows.append(l132("BNCF0003827776","c. 25r-v","3423144","End of Dec 1489 (between the letters of 28 Dec on c. 24r and 30 Dec on c. 26r; date line not read)",1489,
 CIPH+" The lower half of c. 25r is cipher (about 11 lines) with interlinear glosses; text continues on c. 25v.","c. 25r: about 11 lines of cipher with glosses; c. 25v: clear with some more runs",
 "Lorenzo de' Medici to Niccolo Michelozzi (end of Dec 1489): letter with 11 lines of glossed cipher on c. 25r","c. 25r viewed in an enlarged crop: the lower third cipher with interlinear glosses"))
rows.append(l132("BNCF0003827788","c. 31r-v","3423148","11 Jan 1490 ('Florentie die xi Jan. 1489', Florentine style)",1490,
 CIPH+" About 10 lines of cipher mid-page on c. 31r (before 'Dovete havere inteso che il Sanseverino ...'); the letter ends on c. 31v with the Badia di Nicosia and 'Don Gregorio'.","c. 31r: about 10 lines of cipher with glosses",
 "Lorenzo de' Medici to Niccolo Michelozzi (11 Jan 1490): letter with 10 lines of glossed cipher on c. 31r","c. 31r viewed in an enlarged crop; c. 31v date read in a crop"))
rows.append(l132("BNCF0003827800","c. 37r","3423152","14 Feb 1490 ('Florentie die xiiij februarij 1489', Florentine style; digit read at thumbnail scale)",1490,
 CIPH+" About 6 lines of cipher in the lower third of c. 37r, ending the letter before the signature.","c. 37r: about 6 lines of cipher with glosses",
 "Lorenzo de' Medici to Niccolo Michelozzi (mid-Feb 1490): letter with 6 lines of glossed cipher","c. 37r viewed at 520 px: a block of cipher with small glosses above, near the foot"))
rows.append(l132("BNCF0003827804","c. 39r-v","3423153","Feb 1490 (Florentine 1489; day not securely read)",1490,
 CIPH+" Several runs of 1-3 lines on c. 39r, glosses above; letter continues on c. 39v.","c. 39r: about 8 lines of cipher in runs",
 "Lorenzo de' Medici to Niccolo Michelozzi (Feb 1490): letter with several glossed cipher runs on c. 39r","c. 39r viewed at 520 px: several runs with interlinear glosses"))
rows.append(l132("BNCF0003827808","c. 41r-v","3423154","Feb 1490 (Florentine 1489; day not read)",1490,
 CIPH+" Runs inside the first half of c. 41r with glosses; c. 41v dense.","c. 41r: about 6 lines of cipher in runs",
 "Lorenzo de' Medici to Niccolo Michelozzi (Feb 1490): letter with glossed cipher runs on c. 41r","c. 41r viewed at 520 px: short glossed runs; c. 41v not examined beyond the thumbnail"))

rows.append(row(place="Salzburg",year=1490,date="1 March 1490 ('Ex Salzeburga i Martij 1490')",
 title="Latin letter from Salzburg (1 Mar 1490) with a three-line subscription in a reversed or cipher script",
 corr="Unnamed sender (Salzburg) -> unnamed recipient in Lorenzo de' Medici's circle (Michelozzi papers)",
 shelf="Florence, Biblioteca nazionale centrale, Ginori Conti 29.68 (unit of records 29.68.a-29.68.az), c. 90r (BNCF inv. 3421513)",
 folio="c. 90r: seven-line Latin letter, then three lines of unread script in a different, backward-sloping hand below it",
 status="Not described as cipher anywhere I could see; found by visual paging 19 Dec 2026. The clear letter asks the recipient to urge Lorenzo (the Magnifico) to help and names Pannonia and Germany; sender and addressee not read.",
 why="The three lines below the Latin text are not Latin or Italian: letterforms look like reversed or mirror-written letters with extra loops, a possible cipher subscription or a reversed-script postscript. Short (about 55 signs) but with a dated clear context.",
 verify="Enlarge c. 90r and its verso c. 90v; test mirror-reading and simple substitution on the three lines; compare with other Salzburg/German correspondence in 29.68 for a sender.",
 img="BNCF0003830807",idr="BNCF0003830628",manus="",solv=2,
 where="BNCF Ginori Conti 29.68 (Teca idr BNCF0003830628, seq. 179), c. 90r viewed 19 Dec 2026 at 520 px and in an enlarged crop",
 extent="c. 90r: 7 lines of clear Latin, then 3 lines (about 55 signs) of unread script",
 cipher="Three lines below the letter in a different hand: letterforms resemble reversed or mirror-written Latin letters, no plain-text gloss. Could be a cipher, mirror writing or a foreign-script signature; not established.",
 key="No key held or seen. Not tested.",
 dup="No lead or catalogue entry found for Ginori Conti 29.68 c. 90r; the Teca unit lists many correspondents under 29.68.*.",
 pa=pa("Salzburg 1490 Lorenzo","Not located."),searches=srch("Salzburg 1490 Lorenzo de' Medici letter","Ginori Conti 29.68"),verdict="open"))
json.dump(rows,open('candidates.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(len(rows))
