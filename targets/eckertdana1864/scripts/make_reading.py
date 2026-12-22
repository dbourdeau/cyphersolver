"""make_reading.py: work/reading.txt (what the decoder gives) -> reading/telegrams_*.md (sentences), and the two-part
copies of the transcription and the decode. Every edit is listed below; none changes a book value.
Run from the target folder after scripts/decode.py."""
import re,csv
R=[(m[1],m[2]) for m in re.finditer(r'== (D\d\d)[^\n]*\n(.*?)\n\n',open('work/reading.txt').read(),re.S)]
PRINT={r['telegram']:r for r in csv.DictReader(open('print_status.tsv'),delimiter='\t')}
HEAD={r[0]:r[1:] for r in ([x.strip() for x in l[2:].split('|')] for l in open('work/coded_telegrams.txt') if l.startswith('#T'))}
CNT={r['telegram']:r for r in csv.DictReader(open('work/counts.tsv'),delimiter='\t')}
TO={'D01':'the Secretary of War to C. A. Dana, Chattanooga','D02':'the Secretary of War to C. A. Dana, Chattanooga','D03':'the Secretary of War to C. A. Dana, Chattanooga','D04':'P. H. Watson to C. A. Dana, Chattanooga','D05':'Dana to Grant (the code word is Halleck in the book)','D14':'Dana to Rosecrans','D16':'Dana to Rawlins, City Point','D18':'Dana to Colonel W. M. Dunn, Louisville','D20':'Dana to Dix'}
WHEN={'D01':'19 Nov 1863','D02':'19 Nov 1863','D03':'19 Nov 1863','D04':'27 Nov 1863','D05':'17 Jan 1864, 1 p.m.','D06':'11 July 1864, 10 p.m.','D07':'12 July 1864, 9.30 a.m.','D08':'12 July 1864, 11.30 a.m.','D09':'13 July 1864, 10.30 a.m.','D10':'14 July 1864, 11 a.m.','D11':'14 July 1864, 10 p.m.','D12':'15 July 1864, 10 a.m.','D13':'15 July 1864, 11.30 a.m.','D14':'20 July 1864','D15':'23 July 1864, 2.30 p.m.','D16':'24 July 1864, 9 p.m.','D17':'9.30 p.m., no day in the ledger (29 July 1864 in print)','D18':'30 July 1864, 11.30 a.m.','D19':'30 July 1864','D20':'2 Aug 1864, 12.30 p.m.'}
# edits for sense and spelling; none changes a book value
ED=[('A.M. Today, drove','A.M. today, drove'),('12 20 for Major','12 noon, the 20th, for Major'),('Washington Nov. 19 10 A.M. C. A. Dana','Washington, 19th November, 10 A.M. C. A. Dana'),('Washington Nov. 19th 2 P.M. For','Washington, 19th November, 2 P.M. For'),('Washington Nov. 19th 8.30 P.M. For','Washington, 19th November, 8.30 P.M. For'),('P.M. 14 for Grant','P.M., the 14th, for Grant'),('9 P.M. 24 for','9 P.M., the 24th, for'),('11:30 a.m. 30 for','11:30 a.m., the 30th, for'),('12th inst arrived','12th instant arrived'),('28th inst. Major','28th instant. Major'),('the 12 inst arrived','the 12th instant arrived'),('the 28 inst. Major','the 28th instant. Major'),('in the middle Department','in the Middle Department'),('against the Newspapers in west Virginia','against the newspapers in West Virginia'),('P.M. Of yesterday','P.M. of yesterday'),('P.M. To take','P.M. to take'),('that captain George','that Captain George'),('Breckinridge moved immy after','Breckinridge moved immediately after'),('in the Mng','in the morning'),('burned this mng','burned this morning'),('the chf command','the chief command'),('all his trn safe','all his train safe'),('A daily trn was','A daily train was'),('running to Culp.','running to Culpeper.'),('got to HF today','got to Harpers Ferry today'),('Leesburg yesty','Leesburg yesterday,'),('4 00 men','400 men'),('spite of all our to intercept','spite of all our [word left out in the ledger; the print has "efforts"] to intercept'),('2,4[..]88 strong','2,488 [the word for hundred is left out in the ledger] strong'),('W. F. Smith name','W. F. Smith\'s name'),('about a 1,000','about 1,000'),('guards for relieve the','guards to relieve the'),('The Amt of','The amount of'),('the 19 A C','the 19 Army Corps'),('the 19 corps','the 19th Corps'),('the 19 Corps','the 19th Corps'),('the 19 Army Corps','the 19th Army Corps'),('the 8 corps','the 8th Corps'),('the 12 inst','the 12th inst.'),('the 28 inst','the 28th inst'),('on the 4 instant','on the 4th instant'),('the rebel in this vicinity','the rebel[s] in this vicinity'),('We have report from','We have report[s] from'),('various parters as','various parties as'),('The irregular in the','The irregular[s] in the'),('an Egregious failure, Relieved','an egregious failure, relieved'),('Wright Started back','Wright started back'),('the Combined forces','the combined forces'),('straggling Character','straggling character'),('National Guard, destroyed','National Guard[s], destroyed'),('Early Breckinridge &','Early, Breckinridge &'),('attacked Gunpowder bridge','attacked Gunpowder Bridge'),('Lowells cavalry','Lowell\'s cavalry'),('Ashbys Gap','Ashby\'s Gap'),('Edwards ferry','Edwards Ferry'),('Grant. No attack','[For] Grant. No attack'),('Son of G B Lamar','son of G. B. Lamar'),('is in New York He','is in New York. He'),('John Seitz a baker','John Seitz, a baker'),('$','')]
# stops and commas the clerk left out, for the reader
PUNCT=[('Your dispatches of yesterday are received I am','Your dispatches of yesterday are received. I am'),('safely back my anxiety','safely back; my anxiety'),('during the winter continue your','during the winter. Continue your'),('dispatches mentioned Secretary of War Your dates','dispatches mentioned. Secretary of War. Your dates'),('frequently as possible always','frequently as possible, always'),('to Mrs D New York','to Mrs. D., New York'),('hands of the enemy and as','hands of the enemy, and as'),('too full Secretary of War forwarded','too full. Secretary of War. Forwarded'),('ought to do whey is','ought to do, why [whey in the ledger] is'),('instead of to me Does','instead of to me? Does'),('additional aid Do you','additional aid? Do you'),('that can be done. An','that can be done? An'),('or even a month and','or even a month, and'),(' sig Secretary of War','. Signed, Secretary of War'),('C. A. Dana Your','C. A. Dana. Your'),('C. A. Dana There','C. A. Dana. There'),('C. A. Dana If','C. A. Dana. If'),
('is absent & the President is sick but both','is absent and the President is sick, but both'),('esteem them highly not merely','esteem them highly, not merely'),('they are reliable but for','they are reliable, but for'),('they describe paragraph The patient Endurance','they describe. The patient endurance'),('Commanders','commanders'),('hero-worshippers P.','hero-worshippers. P.'),
('Jany 17 For Halleck Will','January 17. For Halleck. Will'),('the Dept will','the Department will'),('without your free consent but','without your free consent, but'),('cavalry Bureau','Cavalry Bureau'),('cavalry Arm everywhere efficient You','cavalry arm everywhere efficient. You'),('come directly He','come directly. He'),('chief of the Bureau Please','chief of the Bureau. Please'),
('Washington July 11 10 P.M. For','Washington, July 11, 10 p.m. For'),('torn up Gov','torn up. Gov'),('his own corps Gillmore','his own corps. Gillmore'),('19th Corps They','19th Corps. They'),('his own doorstep Major','his own doorstep. Major'),('Edwards Ferry, The','Edwards Ferry. The'),('West Virginia, We','West Virginia. We'),('captured with him, I hear','captured with him. I hear'),('entire line, McCook','entire line. McCook'),('City Point The pursuit','City Point. The pursuit'),
('Grant 930 Pm No rebels','Grant, 9.30 p.m. No rebels'),('across the Potomac On Wed','across the Potomac. On Wed'),('grinding grain A daily','grinding grain. A daily'),('from there Wright got','from there. Wright got'),('train safe Gen Halleck','train safe. General Halleck'),("Wright's wagons Moseby","Wright's wagons. Moseby"),("Conrad's ferry ample","Conrad's Ferry. Ample"),('both places No news','both places. No news'),('or Canby C.','or Canby. C.'),
('Louisville An order','Louisville. An order'),('indispensable By order','indispensable. By order'),('Secretary of War C. A. Dana','Secretary of War. C. A. Dana'),('12.30 Grant of the','12.30. Grant. Of the'),('fragments of commands. No complete organization has yet arrived C A Dana','fragments of commands. No complete organization has yet arrived. C. A. Dana'),('at once arrested By order','at once arrested. By order'),(' (signed) C. A. Dana','. Signed, C. A. Dana'),('mislaid it could not','mislaid; it could not'),('Major General C. A.','Major General. C. A.'),('4.30 P.M. to take','4.30 p.m. to take')]
HOLE=re.compile(r'\[\? \w+\]')
ONES='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS='x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
def words(n):
    if n<20: return ONES[n]
    if n<100: return TENS[n//10]+('-'+ONES[n%10] if n%10 else '')
    if n<1000: return ONES[n//100]+' hundred'+(' and '+words(n%100) if n%100 else '')
    return words(n//1000)+' thousand'+(' '+words(n%1000) if n%1000 else '')
ORD={'4th':'fourth','8th':'eighth','12th':'twelfth','14th':'fourteenth','20th':'twentieth','24th':'twenty-fourth','30th':'thirtieth','19th':'nineteenth','28th':'twenty-eighth'}
def spell(x):
    x=re.sub(r'\b(\d+)[.:](\d\d)\b',lambda m:ONES[int(m[1])]+(' '+words(int(m[2])) if m[2]!='00' else ''),x)
    x=re.sub(r'\b(\d+th)\b',lambda m:ORD[m[1]],x)
    x=re.sub(r'\b\d[\d,]*\d\b|\b\d\b',lambda m:words(int(m[0].replace(',',''))),x)
    return x.replace(' P.M.',' p.m.').replace(' A.M.',' a.m.').replace(' & ',' and ')
OPEN={'D01','D02','D03'}
out={'read':[],'19nov1863':[]}
for t,x in R:
    x=HOLE.sub('[...]',x)
    for a,b in ED:
        if a!='$': x=x.replace(a,b)
    for a,b in PUNCT: x=x.replace(a,b)
    x=spell(x).replace('from two to four hundred','from two to four hundred')
    x=re.sub(r'\s+',' ',x).strip().replace('..','.') if '[...]' not in x else re.sub(r'\s+',' ',x).strip()
    x=re.sub(r'(^|(?<![apm])\. |\? )([a-z])',lambda m:m[1]+m[2].upper(),x)
    if x[-1] not in '.?': x+='.'
    h=HEAD[t]; c=CNT[t]; inf=''
    if t in OPEN:               # John, Judah = Washington, inferred from its place: a hole
        assert x.startswith('Washington, ') and c['read_inferred']=='1'
        x='[Washington]'+x[len('Washington'):]; inf=', inferred and counted as a hole 1'
    out['19nov1863' if t in OPEN else 'read']+=[f'## {t}. {TO.get(t,"Dana to Grant")}, {WHEN[t]} (ledger {h[0]}; code words {c["cipher_words"]}, without a value {c["holes"]}{inf}; print: {PRINT[t]["print"]})','',x,'']
NOTE={'19nov1863':'The code book of D01-D03 has not been found. The values of their code words come from clear texts of the same telegrams: the Official Records and, for D03, Stanton\'s own draft. "[Washington]" at the head of each is inferred from its place in the heading and counted as a hole: 19 of 22 code words read.\n\n'}
for k,v in out.items():
    open(f'reading/telegrams_{k}.md','w').write('# The coded telegrams of the "Dana" ledger (mssEC 35)\n\n'+NOTE.get(k,'')+'\n'.join(v))
    for src,dst,pat,g in (('work/coded_telegrams.txt','transcription',r'(?m)^(?=#T )',3),('work/reading.txt','decode',r'(?m)^(?=== D)',3)):
        bl=[b for b in re.split(pat,open(src).read()) if re.match(r'(#T|==) D\d\d',b)]
        open(f'work/{dst}_{k}.txt','w').write(''.join(b for b in bl if (b[3:6] in OPEN)==(k=='19nov1863')))
