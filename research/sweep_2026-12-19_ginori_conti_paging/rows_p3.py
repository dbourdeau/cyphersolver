import json
exec(''.join(open('mkrows.py',encoding='utf8').readlines()[:31]))
U={x['idr']:x for x in json.load(open('units.json',encoding='utf8'))}
def imgid(idr,seq):
    for i,s,n in U[idr]['images']:
        if s==seq: return i
new=[]
def a83(seq,cr,inv,date,year,folio,cipher,extent,gloss,title,solv=3):
    idr="BNCF0003831568"
    r=row(place="Rome",year=year,date=date,title=title,corr="'Aloisius' (signs 'Tuus Aloisius'; surname not read with confidence) -> Niccolo Michelozzi",
     shelf="Florence, Biblioteca nazionale centrale, Ginori Conti 29.83, c. %s (Manus record 612762; BNCF inv. %s)"%(cr,inv),
     folio=folio,status="Manus (record 612762) gives no description for 29.83; no cipher mentioned anywhere I could see. Found by visual paging 19 Dec 2026.",
     why="Ciphered passage with a second hand's interlinear glosses in a Rome letter to Michelozzi of the 1480s; the glossed words are cribs, and cc. 22r-33r (six leaves, 1484-86, one writer) share one sign system, so they can be solved together.",
     verify="Transcribe the sign runs of cc. 22r, 23r, 24r, 26r, 29r, 33r together with the glosses; build the key from the glossed words; the clear context (Roman and Neapolitan news, the Pope, Lorenzo) gives further cribs.",
     img=imgid(idr,seq),idr=idr,manus="612762",solv=solv,
     where="BNCF Ginori Conti 29.83 (Teca idr BNCF0003831568, seq. %d), c. %s viewed 19 Dec 2026 at 520 px and in enlarged crops; all 172 images of the volume paged"%(seq,cr),
     extent=extent,cipher=cipher,
     key="No key held. The glosses on the leaf give a few words; the six leaves of this volume use one sign family (digits, crosses, division and Greek-like signs). Not tested.",
     dup="known.py 'Ginori Conti 29.83' and grep of leads.json and catalogue.json: no entry for this volume. The other 80 or so letters of the volume (1471-1520) are clear.",
     pa=pa("'Aloisius' 'Michelozzi' Rome 1484","The Warwick Lettere database cites Ginori Conti 29 letters to Michelozzi but not these."),
     searches=srch("Aloisius Michelozzi Rome 1484 1485","Ginori Conti 29.83"),verdict="partly_read")
    r['vetting']['closed']=gloss;r['closed']=gloss
    return r
new.append(a83(43,"22r","3421892","Rome, Feb 1484 (day not read with confidence)",1484,
 "c. 22r: clear letter of about 22 lines, then a postscript whose last lines hold short sign groups with a gloss",
 "In the postscript (about 5 lines) two short runs of digits and signs ('4 3 0 0 0', a group of Greek-like signs and digits) sit among clear words, and a small-hand gloss above one reads 'decifratamo'. Mostly numerals; short.",
 "c. 22r: two runs of about 15-25 signs in the postscript",
 "Only the gloss word 'decifratamo' and a few words above the groups; the runs themselves are not read.",
 "'Aloisius' to Niccolo Michelozzi (Rome, Feb 1484): postscript with two short sign groups and a gloss",solv=2))
new.append(a83(45,"23r","3421893","Rome, 5 Mar 1484 ('Rome die 5 Martii 1484')",1484,
 "c. 23r: clear letter of about 25 lines; 3 lines of cipher near the foot with glosses above the lines",
 "Three lines (about 130 signs: digits, crosses, division signs, Greek-like letters) with Latin and Italian glosses written above and between the lines in a smaller hand ('semper dubitavi neque ...', 'quod ...', 'dubitationes me').",
 "c. 23r: 3 cipher lines, about 130 signs, glosses over most of them",
 "Glosses cover phrases of all three lines (Latin and Italian words in a second hand), so most of the passage is rendered in part; no full plain text.",
 "'Aloisius' to Niccolo Michelozzi (Rome, 5 Mar 1484): three cipher lines with interlinear glosses"))
new.append(a83(47,"24r","3421894","Rome, 5 Mar 1484 (same day as c. 23r)",1484,
 "c. 24r: clear letter of about 25 lines with a cipher block of about 5 lines mid-page, interlinear glosses",
 "A block of about 5 lines (about 250 signs) in the same sign family as c. 23r, with glosses in a small hand above and between lines ('amici', 'Zorzo', 'quanto', 'dubitazione', 'summissione ... di pagelli' read in part).",
 "c. 24r: one block of about 5 lines, about 250 signs, with glosses over most lines",
 "Glosses cover many lines in part; no continuous plain text.",
 "'Aloisius' to Niccolo Michelozzi (Rome, 5 Mar 1484): five-line cipher block with interlinear glosses"))
new.append(a83(51,"26r","3421896","Rome, 28 Apr 1485 ('Rome die xxviii aprilis 1485')",1485,
 "c. 26r: clear letter of about 30 lines; a 5-line cipher block two-thirds down, glosses above and beside",
 "Five lines (about 200 signs) of digits, crosses, division signs and Greek-like letters; glosses in Latin ('dispositum de papa pacem bonam', 'nec possit ...', 'eximinibus ...') above and in the margin; clear lines follow about money and Roman news.",
 "c. 26r: one block of 5 lines, about 200 signs, glossed",
 "Glosses give Latin phrases for the lines (peace with the Pope and others, in part); no continuous plain text.",
 "'Aloisius' to Niccolo Michelozzi (Rome, 28 Apr 1485): five-line cipher block with Latin glosses"))
new.append(a83(57,"29r","3421899","Rome, 23 Aug 1485 ('xxiii Aug 1485')",1485,
 "c. 29r: after 'Salutem sis' the cipher begins and runs for 5 lines at the head of the letter, glosses above every line",
 "The letter opens with about 5 lines (about 250 signs) of cipher with an interlinear gloss over each line in a small hand (words such as 'Albanese', 'di quel si parlato', 'offerta tutto vostro' read in part), followed by clear text.",
 "c. 29r: about 5 cipher lines (about 250 signs), each with a gloss",
 "Each line carries a short gloss; the cipher is not read beyond those words.",
 "'Aloisius' to Niccolo Michelozzi (Rome, 23 Aug 1485): letter opening in cipher with a gloss over every line",solv=4))
new.append(a83(65,"33r","3421903","Rome, 10 Nov 1486 ('Rome die x. novembris 1486')",1486,
 "c. 33r: clear letter of about 22 lines; 3 cipher lines in the middle with glosses ('col papa lo demidi', 'mi amico mi dice la intelligentia')",
 "Three lines (about 150 signs) of the same sign family with glosses above and between the lines; clear text before and after.",
 "c. 33r: 3 cipher lines, about 150 signs, glossed",
 "Glosses give a few phrases ('col papa', 'amico ... intelligentia'); no continuous plain text.",
 "'Aloisius' to Niccolo Michelozzi (Rome, 10 Nov 1486): three cipher lines with interlinear glosses"))

old=json.load(open('candidates.json',encoding='utf8'))
assert len(old)==19
tmp=json.dumps(old,ensure_ascii=False,indent=1)
out=old+new
assert json.dumps(out[:19],ensure_ascii=False,indent=1)==tmp
json.dump(out,open('candidates.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(len(out))
