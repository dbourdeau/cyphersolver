"""Builds candidates.json for this sweep: one row per key or cipher system. Run once from this folder."""
import json
D='2026-12-26'; BY='dbourdeau with Claude (Opus 5.6)'
IIIF='https://openapi.bnf.fr/iiif/image/v3/ark:/12148/%s/f%d/full/max/0/default.jpg'
FIG='https://www.apprendre-en-ligne.net/crypto/Figaro/%s/%s.jpg'
G='https://gallica.bnf.fr/ark:/12148/%s/f%d.item'
ECHO_LIT='Web searches of 26 Dec 2026 found nothing on ciphers in this newspaper; three posts by Klaus Schmeh on French newspaper ads do not mention it. The 2024 paper by Dunin, Müller and Schmeh could not be downloaded, so it was not checked.'
FIG_LIT="Reinhard's list of readings, as held here, gives none for these notices. The 2024 paper by Dunin, Müller and Schmeh could not be downloaded, so it was not checked."
SOLVER='Simple substitution, forwards and backwards, scored with letter statistics from the abbreviated notices of the same column; the same program read test texts of this length and other series in the column.'
def row(**k):
    k.setdefault('language','French (presumed)');k.setdefault('region','France');k.setdefault('place','Paris, France')
    k.setdefault('cls','C');k.setdefault('importance',2);k.setdefault('seen','image');k.setdefault('access','image')
    k.setdefault('needs_archive_scan','no');k.setdefault('repository','bnf');return k
def vet(where,extent,cipher,edition,lit,key,dup):
    return dict(date=D,by=BY,verdict='open',seen=dict(kind='scan',where=where,extent=extent,cipher=cipher),
      prior_art=dict(decode='DECODE record search of 26 Dec 2026: no records for Echo de Paris, Écho, Figaro or newspaper.',
      tomokiyo="Cryptiana's list of unsolved ciphers does not mention it (page read 26 Dec 2026); its other pages were not checked.",
      lasry='Not checked: no list by George Lasry covering newspaper notices was consulted.',edition=edition,literature=lit),
      key_check=key,duplicates=dup)
NOED='No edition of the notices is known to us. The newspaper prints no reading beside the cipher.'
R=[
row(year=1901,date='4 June and 27 October 1901',title="L'Écho de Paris personal notices headed S.T., June and October 1901",
 shelfmark="L'Écho de Paris, Correspondance personnelle, S.T., 1901-06-04 and 1901-10-27",correspondents='Unidentified, signing S.T.',period='1901-1950',
 folio_note='Two notices, 78 letters. 4 June 1901, p. 6: YpzzgtpomplgnbcpndtEoyAtoltypoyAtomtpromdE. 27 October 1901, p. 6: pbolOaEalhofunfpoEafomonrpamltEobobf. Grouped by the heading S.T. and by the same run of letters with capitals A, E and O inside it.',
 solvability=3,difficulty=4,status='Unread. No decipherment was found for either notice.',
 why='Earlier S.T. notices (18, 22 and 25 May 1901) are in abbreviated French, so the writer and the style are known.',
 score_note='78 letters is short but enough for a simple cipher; the capitals may be a second set of signs.',
 verify='Look for further S.T. notices in 1901 that the scanned text missed.',
 links=[dict(label='4 June 1901, p. 6',href=G%('bpt6k802926x',6)),dict(label='27 October 1901, p. 6',href=G%('bpt6k803070v',6)),dict(label='Page image, 4 June',href=IIIF%('bpt6k802926x',6)),dict(label='Page image, 27 October',href=IIIF%('bpt6k803070v',6))],
 source="BnF text of L'Écho de Paris, 1884-1938",
 vetting=vet(IIIF%('bpt6k802926x',6)+' and '+IIIF%('bpt6k803070v',6),'Both notices, one printed line each, 78 letters in all.','Letters without word breaks, with capitals inside the run. No reading is printed with them.',NOED,ECHO_LIT,
  SOLVER+' Capitals were tried as separate letters and as the same letters. All 26 shifts and Vigenère and Beaufort keys up to eight letters were also tried. No reading.',
  "No Écho de Paris entry exists in the catalogue or the leads.")),
row(year=1899,date='10 February 1899',title="L'Écho de Paris personal notice headed G.36, 10 February 1899",
 shelfmark="L'Écho de Paris, Correspondance personnelle, G.36, 1899-02-10",correspondents='Unidentified, addressed as G.36',period='1801-1900',
 folio_note='One notice, 61 letters, p. 4: Onu olyddre bairoau urosomol ainycey jydouny yddynp puymfard namounyy. The initial G is cut at the inner margin of the scan.',
 solvability=2,difficulty=4,status='Unread. No decipherment was found.',
 why='The words look pronounceable, with vowels in natural places, which suggests that vowels stand for vowels or that the letters were rearranged.',
 score_note='One short notice; y is 10 of the 61 letters.',
 verify='Check the heading against a paper copy or another scan, and look for a second G.36 notice.',
 links=[dict(label='10 February 1899, p. 4',href=G%('bpt6k8020819',4)),dict(label='Page image',href=IIIF%('bpt6k8020819',4))],
 source="BnF text of L'Écho de Paris, 1884-1938",
 vetting=vet(IIIF%('bpt6k8020819',4),'The whole notice, two printed lines, 61 letters.','Nine words of letters, with word breaks. No reading is printed with them.',NOED,ECHO_LIT,
  SOLVER+' All 26 shifts, separate shifts for vowels and consonants, and Vigenère and Beaufort keys up to eight letters were also tried. The keys of the M. and djzj series of 1896-1899 do not read it. Rearranged letters were not tested.',
  "No Écho de Paris entry exists in the catalogue or the leads.")),
row(year=1879,date='24 and 30 July 1879',title='Le Figaro personal notices headed DIA, 24 and 30 July 1879, digits only',
 shelfmark='Le Figaro (Paris), personal notices, DIA, 1879-07-24 and 1879-07-30 (18790724-DIA, 18790730-DIA)',correspondents='Unidentified, signing DIA',language='numeric code, with French words',period='1801-1900',
 folio_note='Two notices, 89 digits. 24 July: 811634951 : 0181633 821452390384 : 531847019-8090 : 16381370964734?4 035454197480370. 30 July: Je 824811 ai écr. t. les j. et 64805273811. One digit near the end of the first notice is damaged.',
 solvability=3,difficulty=3,status="Didier Müller's index lists both without a reading. The later DIA notices, 14 August 1879 to 30 September 1880, are read there with a different table of digits, commas and letters.",
 why='The same writer changed to a cipher that is read two weeks later, and the 30 July notice sets the digits in a clear French sentence.',
 score_note='Clear words around two of the groups and the later solved notices from the same writer give a way in.',
 verify='Read the damaged digit in the 24 July notice from the Gallica page.',
 links=[dict(label='24 July 1879',href=FIG%('1879','18790724-DIA')),dict(label='30 July 1879',href=FIG%('1879','18790730-DIA')),dict(label="Didier Müller's index",href='https://www.apprendre-en-ligne.net/crypto/Figaro/index.php')],
 source="Didier Müller's index of notices in Le Figaro",
 vetting=vet(FIG%('1879','18790724-DIA')+' and '+FIG%('1879','18790730-DIA'),'Both notices, three printed lines, 89 digits.','Runs of digits, with a few clear French words in the second notice. No reading is printed with them.',
  "Müller's index lists both without a reading. It reads 15 later DIA notices.",FIG_LIT,
  "Müller's table for the DIA notices from 14 August 1879 was tried: 824811 gives otcoee, which is not French. One letter per digit, forwards and backwards, gives no reading. Two-digit and mixed-length codes were not tested.",
  'No entry for these two notices in the catalogue or the leads. The DIA notices from August 1879 are read and use another table, so they are not grouped here.')),
row(year=1899,date='3 October 1899 to 9 June 1900',title='Le Figaro personal notices headed 13, 1899-1900, closing groups in cipher',
 shelfmark='Le Figaro (Paris), personal notices, 13, 1899-10-03 to 1900-06-09 (seven notices with cipher groups)',correspondents='Unidentified, using the number 13',period='1801-1900',
 folio_note='Seven notices in clipped French, each ending in one or two cipher groups, 57 letters: 3 Oct 1899 fjfrw; 20 Oct aftjqdr; 2 Dec jyfrfjfto assotjdqr; 31 Dec oattt; 18 Feb 1900 qdjcqdoaft; 4 Apr frfjot; 9 June qdrqdt. Grouped by the number 13, the style and the same twelve letters.',
 solvability=2,difficulty=4,status="Didier Müller's index lists these without a reading. He notes of a notice of 31 December 1898 that its words are only abbreviated.",
 why='Only twelve different letters appear, and the clear text before each group narrows its meaning.',
 score_note='57 letters in eight short groups, so a reading would be hard to prove.',
 verify='Compare the groups with the 30 or so other notices headed 13, 1897-1900, which have no cipher groups.',
 links=[dict(label=d,href=FIG%(y,f)) for d,y,f in (('3 October 1899','1899','18991003-13'),('20 October 1899','1899','18991020-13'),('2 December 1899','1899','18991202-13'),('31 December 1899','1899','18991231-13'),('18 February 1900','1900','19000218-13'),('4 April 1900','1900','19000404-13'),('9 June 1900','1900','19000609-13'))]+[dict(label="Didier Müller's index",href='https://www.apprendre-en-ligne.net/crypto/Figaro/index.php')],
 source="Didier Müller's index of notices in Le Figaro",
 vetting=vet(FIG%('1899','18991202-13')+' and the six other notices linked','Seven notices, one printed line each; eight cipher groups, 57 letters.','Short groups of letters after clipped French. No reading is printed with them.',
  "Müller's index lists the seven without a reading. Four other notices headed 13 are read there: three of September 1896, headed 13 B, use a cipher with position letters, and one of 31 December 1898 is abbreviated French.",FIG_LIT,
  SOLVER+' All shifts and Vigenère and Beaufort keys up to eight letters were also tried. No reading. The key of the 1896 notices headed 13 B was not tested.',
  'No entry for these notices in the catalogue or the leads.')),
row(year=1888,date='27 November 1888 to 27 February 1889',title='Le Figaro personal notices headed 516, 1888-1889, letter signals',
 shelfmark='Le Figaro (Paris), personal notices, 516, 1888-11-27 to 1889-02-27 (six notices), with 615, 1889-02-12',correspondents='Unidentified, signing MP',language='letter signals, with a few French words',period='1801-1900',
 folio_note='Seven notices built from the same signals. 27 Nov 1888: U L, M, 600, A B C, M P. 19 Dec: A B C, Y, 600, U L, M P. 26 Dec: A B C, Y, 600, M P. 20 Jan 1889: abc, z, 600, ul, mp. 11 Feb: Merci charm. let, A B C, R 600 U L M P. 12 Feb, headed 615: XBZ, R, M P. 27 Feb: A B C, demain, R, 600, M L X, T, M P. Grouped by the repeated signals ABC, 600, UL and MP.',
 solvability=1,difficulty=5,status="Didier Müller's index lists these without a reading. No key to the signals was found.",
 why='The signals look like phrases agreed beforehand, with one letter changing from notice to notice, perhaps for a day or a place.',
 score_note='Agreed signals can be guessed at but hardly proved without the key.',
 verify='A notice headed 117 of 10 December 1888 (V. B. M F 52 A L T B, Z.) may belong here; it shares only the style.',
 links=[dict(label=d,href=FIG%(y,f)) for d,y,f in (('27 November 1888','1888','18881127-516'),('19 December 1888','1888','18881219-516'),('26 December 1888','1888','18881226-516'),('20 January 1889','1889','18890120-516'),('11 February 1889','1889','18890211-516'),('12 February 1889, headed 615','1889','18890212-615'),('27 February 1889','1889','18890227-516'),('10 December 1888, headed 117','1888','18881210-117'))]+[dict(label="Didier Müller's index",href='https://www.apprendre-en-ligne.net/crypto/Figaro/index.php')],
 source="Didier Müller's index of notices in Le Figaro",
 vetting=vet(FIG%('1888','18881127-516')+' and the other notices linked','Seven notices, one printed line each, about 35 signals.','Single letters, letter groups and the number 600, with a few French words. No reading is printed with them.',
  "Müller's index lists the seven without a reading.",FIG_LIT,
  'No key is known. Agreed signals cannot be tested with a letter solver, and none was run.',
  'No entry for these notices in the catalogue or the leads.')),
]
json.dump(R,open('candidates.json','w',encoding='utf8',newline='\r\n'),ensure_ascii=False,indent=1);print(len(R))
