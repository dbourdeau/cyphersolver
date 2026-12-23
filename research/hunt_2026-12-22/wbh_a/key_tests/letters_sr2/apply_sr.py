"""Second reader of the letter records, 22 Dec 2026: apply corrections to ready.json by title (reload, edit, save at once),
and write verified_letters.json. Inputs: oc.json-like data below, logs of run.py (order test) and shared.py (shared-order screen)."""
import json,re,glob,os,sys
LANE='C:/Users/dbour/cypher-hunt500b/research/hunt_2026-12-22/wbh_a/'
HERE=LANE+'key_tests/letters_sr2/'
SNAP=json.load(open(HERE+'snapshot_titles.json',encoding='utf8'))   # rec -> title as the records stood when the check began
OC=json.load(open(HERE+'oc.json',encoding='utf8'))
AGREE=json.load(open(HERE+'agree.json',encoding='utf8'))
# hand-aligned openings/closings where the passes differ in grouping
OC_FIX={
 'r45':('yddee ranke/vanke aapte oscoa osaei','itttm greya tledr/tledv k (the k in pass A only)'),
 'r51':('(anx go) ovlees/odees onsee oultc/oulte osumv','ykpso anqz euhvo tv??'),
 'r53':('aiswe ronas isdvi/isdoi nnhxr ekaog/ekaoz','nnhsv rnehn/riehn eovex'),
 'r65':('(one group missed) qhsds tvain ivnrm tsonn','mainq sphpx mesou/mcoru eh'),
 'r73':('änew yeaow (pass A) / yeror (pass B), then solwi/solvi rkolt atubr','hanla/banla tdäpp/tdapp yiuaä/yiuai sn/su'),
}
# order test results
ORD={}
for f in glob.glob(HERE+'log_*.txt'):
    for l in open(f,encoding='utf8'):
        m=re.match(r"(r\d\d) L (\d+) cells (\d+) top \[\((-?[\d.]+), '([^']+)'.*null max (-?[\d.]+)",l)
        if m: ORD.setdefault(m[1],[]).append((int(m[2]),float(m[4]),m[5],float(m[6])))
SHARED=json.load(open(HERE+'shared_result.json',encoding='utf8')) if os.path.exists(HERE+'shared_result.json') else {}
NOTE_SIG={  # order-test excesses that were followed up (decodes read; rigid one-gap fit against 40 shuffled orders)
 'r58':' The drift fit with the order of catalogue 9210 (salambo1920no546) came well above the shuffled maximum; its decode shows scattered Russian-looking fragments but does not read, the score swings between neighbouring cell counts (scanL.py), and a rigid fit with one gap (gapfit.py) beats 40 shuffled orders (-55.8 against -78.6) but gives no readable rows. A shared order with 9210 is possible and is not shown.',
 'r59':' The drift fit with the order of targets/chicherin1920no7950 came well above the shuffled maximum (80.6 against 38.0), but the decode does not read and the rigid one-gap fit is below the shuffled controls (gap_r59.txt): not supported.',
 'r69':' The drift fit with the order of targets/kopp1920no627 came well above the shuffled maximum (87.2 against 50.3), but the decode does not read and the rigid one-gap fit is below the shuffled controls (gap_r69.txt): not supported.',
 'r07':' At 877 cells the order of kopp1920no385 came above the shuffled maximum (40.1 against 22.7); at the indicated 889 cells it falls to the noise, and the decode does not read.',
}
def keycheck(st):
    rows=ORD.get(st,[])
    parts=[]
    for L,b,nm,nul in sorted(rows):
        parts.append(f"{L} cells: best {nm.split(':')[0]} {b:.1f}, shuffled maximum {nul:.1f}")
    t=("Tested 22 December 2026 by the second reader: the two-pass consensus text (letters on which the passes differ scored as unknown; "
       "key_tests/letters_sr2/test_texts.json) against all 172 column orders and inverses held in targets/*/key*.json, with column drift, "
       "against 170 shuffled held orders (wbh_b order_test/second_reader/run2.py, run by key_tests/letters_sr2/run.py; log_*.txt). "+'; '.join(parts)+'. ')
    exc=[r for r in rows if r[1]>r[3]]
    if st in NOTE_SIG: t+=NOTE_SIG[st].strip()+' '
    elif exc: t+='The small excesses over the shuffled maximum are of the size seen on the negative control (5.1) and the decodes were read: not Russian. '
    else: t+='No held order comes above the shuffled maximum. '
    t+='Not read. '
    sh=SHARED.get(st)
    if sh: t+=sh
    return t.strip()
SPEC={}   # st -> dict of field edits (functions or values), filled below
def S(st,**kw): SPEC[st]=kw
S('r07',
  title='SALAMBO radiogram 536, Berlin 192 w197, indicator 47889 (22 November 1920)',
  correspondents='Viktor Kopp, Berlin (signed on sheet II), to Georgy Chicherin, Moscow',
  shelfmark_add=' and part 5, PDF 127 upper (sheet II of station file 2881)',
  link_add=('WBH I.301.8.660, part 5, PDF page 127 (sheet II)','https://web.archive.org/web/20200703135346id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_5.pdf#page=127'),
  fn='Station file 2881, received 24 November 1920 at 12.18 by Faustmann (heading poz to msp). Sheet I is part 1, PDF 25; sheet II, marked II and "ciąg dalszy" with the same file number, is part 5, PDF 127 upper, where the message ends "47889 stop - Kopp ar" (the 7 is crossed); catalogue 9203, which starts below it, calls this tail 42889. The preamble spells only four figures (4 7 8 9); with the closing the indicator is 47889, and its last three figures, 889, match the 877 letters transcribed (about 889 cells with the letters marked as lost), so the message is complete on the two sheets. Funkspruch number read 536 by both passes. The operator bars u and leaves n unbarred, so the first group is nrkak, not urkak.')
S('r19',fn_pre='Preamble: "No 83 Moskau w 100 le 6/7 21-22, radio zarke wneschtorg Berlin", indicator spelled 0 1 3 2 2 - 4 3 7 9 2; closing "01322 - 43792 - 6 iula nr 2457 stom amiakov (Stomonyakov as copied) nr 4074/S", received by plut. Wasilewski. The first group "ragon" may be the system word RAION as heard; both passes keep it as a group.',
  fn_drop=['Outgoing numbers 2457 and 4071.','Spoken figures 0 1 3 2 2 – 4 3 7 4 9 2 as copied.'],
  correspondents='Moscow (signed "stom amiakov" as copied, nr 2457) to Zarke, Vneshtorg, Berlin')
S('r20',fn_pre='Preamble: "oxe de ptg nr. 2009 w 197 29/5 18.30, Litvinoff russian representative copenhagen, number seven hundred and sixty five marta" and the indicator 9 4 8 6 8; closing "94868 29 may 1920 number 1590 - tcherin". The last three figures, 868, match the 869 letters: complete. The sheet before it (part 2, PDF 33) is an empty Polish cover "OPRACOWANIE szyfru ... używanego przez Marka [?], ... Kopenhaga": no work on it.',
  fn_drop=['Ends at the top part of p. 35 with 29 May 1920, number 1590.'])
S('r21',fn_pre='Preamble "4öü à Ogü - 13 nr 1. - 68 gr = 0529 r 1830 r" (both passes read the first call sign 4öü or 40ü, not Odü); after group 17 the operator notes "(qrm od wildorga)", interference, and 61 groups are written against 68 announced.',
  title='Syllabic code-word radiogram, 4öü (as copied) to Ogü, 68 groups announced (29 May 1920), system not determined',
  correspondents='station 4öü or 40ü (as copied) to station Ogü (call signs, not identified)')
S('r24',fn_pre='The groups follow the spelled indicator 0 1 0 0 4 - 5 1 9 4 7 and the word "rayon"; the first cipher group is sudgr (or sudqr), not mdgr. The pencilled "Persk..." on the sheet belongs to the message above (nr 1919 to the Persian legation).')
S('r26',fn_pre='Preamble "de moscou nr 113 w 56 - berlin wneschtorg", indicator 0 0 7 0 2 - 1 6 2 spelled in part (closing 00702 21642, 6 julija nr 465), received by plut. Magdziarz.')
S('r33',title='RAION radiogram w42 (serial not copied), 01223-20723, Voikov 1962 (29 April 1921)',
  fn_pre='Preamble "de moscou nr. w 42 le 29/4 18.5": the serial number is left blank and 42 is the word count. The spelled indicator lacks one "dva" (0 1 2 3 - 2 0 7 2 3); the closing gives 01223 20723. Thirteen groups (the last, vt, two letters).',
  fn_drop=['Upper letter message, 12 groups (about 60 letters).'])
S('r43',fn_pre='The two receptions are p5_074-075 (15 December, Grajkowski, with about seven groups lost to interference) and p6_054 + p6_075 (16 December, Faustmann); the second was used for the tests.')
S('r44',fn_pre='Closing "ox 1 8 37968 nr 10638 ... 1010 thie december": outgoing number read 10638 by both passes.',fn_drop=['Outgoing number read between 10630 and 10639.'])
S('r50',fn_pre='Closing "kop 45228 29 noiabria nr 977" as copied ("kop" may be the last group); the spelled indicator is 4 4 2 2 8.')
S('r51',fn_pre='The text starts with a broken group "anx go" (or "aux qo") before ovlees (pass B reads odees); the operator queried two groups and repeated them.')
S('r52',fn_pre='The indicator is spelled with six figures, 0 5 9 5 3 9, as copied.')
S('r53',fn_pre='Signed "narkomindelu" (as copied), outgoing number 11112; the operator queried nnhso and repeated it as nnhsv.')
S('r54',date='27 November 1920',title='SALAMBO radiogram 362, Moscow 475 w57, Karakhan (27 November 1920)',
  fn_pre='Closing "70183 27 november 1920 nr 9104 - karahan": both passes read the day 27.',fn_drop=['late November 1920 (day read 22, 24 or 27)'])
S('r55',fn_pre='Closing "44820 r 23 dezember 1920 nr 11513" in both passes (last figure altered; 11519 possible).',fn_drop=['Outgoing number 11519.'])
S('r56',title='SALAMBO radiogram 432 of 6 December 1920, repeated as Moscow 325 w171 on 23 December',
  fn_pre='Preamble "nr 325 w 171 23/12 kopp berlin luetzow ufer eins povtoriaem nash nr 432 salambo" and the indicator spelled 9 8 7 5 0; the closing figures read 98750 (pass A) or 93750 (pass B), then "6 dezember 1920 nr 10320 tchitscherin". Received 24 December at 11.00. A first transmission of no. 432 was not found in this file or the catalogue.')
S('r58',fn_pre='Closing "h 21971 kopp ar" (pass B reads 21970).')
S('r59',fn_pre='Marked as a repeat in the preamble; only four indicator figures are spelled and no figure group closes it ("kopp ar ar sk 0948").')
S('r60',fn_pre='The Funkspruch number is copied 06 or 86 (first figure altered).')
S('r61',fn_pre='Closing "dezember 15 nummer 7232 lomonossoff" (pass A reads 7292).')
S('r62',fn_pre='Part 6, PDF 93-94 (file 5288) hold a second reception of no. 245 from the sheets before ours; the later sheets of file 5288 were not checked for a second copy of no. 247.')
S('r64',fn_pre='p6_109 closes "06970 1 oktober 1920 nummer 6330", p6_112 "06970 18 oktober 1920 nummer 6340"; the text test used p6_109.')
S('r65',fn_pre='The first group was missed by the operator (dashes), so the text opens with the second.')
S('r68',fn_pre='The spelled indicator is incomplete (pass A: 4 ? 7 9 7; pass B: 4 8 9 7). The closing figures are written 44?92: the third figure (2 or 7) and the last are doubtful. The letter count (about 804 cells) fits 797 or 792 as the cell count, not 292.',
  fn_drop=['The indicator is copied 4 7 9 7, but the closing group reads 44292.'])
S('r69',fn_pre='Received 20 November 1920 at 11.18 by Faustmann (pass A reads the month VI); 438 letters against the indicated 437 cells, so the message is complete on this sheet although the heading is on a lost sheet.')
S('r70',fn_pre='Word count read w207 (pass A) or w204 (pass B).')
S('r71',fn_pre='Addressed to Kopp, Berlin, Unter den Linden 11; receptions p7_051 (16 November, Faustmann) and p7_061 (17 November, Heidrich); p7_051 was used for the tests.')
S('r72',title='SALAMBO radiogram 351, Moscow 307 w65 (18 November 1920)',
  fn_pre='Preamble "307 w 65 - berlin lützowufer 1 - kopp nr 351 salambo deviat chetyre dva tri nol": the SALAMBO number is 351 (both passes and this reader), not 357; 8953 is the outgoing number in the closing.',
  fn_drop=['Serial read 357 or 351.'])
S('r73',fn_pre='Written in Russian Morse letters (ä, ö occur in the groups). "zpnol" is not a cipher group: "segnolx" (sem nol) is part of the spelled indicator 7 0 4 1 2; the closing reads "704 ... t0412" (70412), not 10492. The two passes differ on the first groups (änew yeaow / yeror) and agree on only 75% of letters.')
TITLES_DONE={}
def apply():
    R=json.load(open(LANE+'ready.json',encoding='utf8'))
    T={x['title']:x for x in R}
    ver=[]
    for st,title in sorted(SNAP.items()):
        if title not in T: print('MISSING',st,title); continue
        x=T[title]; sp=SPEC.get(st,{}); ch=[]
        op,cl=(OC_FIX.get(st) or tuple(OC[st][:2]))
        gA,gB=OC[st][2],OC[st][3]
        q=f'Opens {op}. Closes {cl}.'
        fn=x['folio_note']
        fn=re.sub(r'Opens .*?\. Closes .*?(\.(?= System| A letter|$)|$)','',fn).strip()
        for d in sp.get('fn_drop',[]): fn=fn.replace(d,'').strip()
        trans=(f'Transcribed in full twice, independently, by the second reader (22 December 2026): transcripts/{st}.passA.txt and .passB.txt'
               +(' with sheet II in transcripts/r07s2.*' if st=='r07' else '')
               +f'; {gA} and {gB} groups; the passes agree on {AGREE[st]:.0%} of letters (transcripts/{st}.merged.txt marks every difference). Readings given as a/b differ between the passes.')
        fn=((sp['fn']+' '+fn[fn.find('System:'):] if 'fn' in sp and 'System:' in fn else sp['fn']) if 'fn' in sp else sp.get('fn_pre','')+' '+fn)
        fn=(fn+' '+q+' '+trans).replace('  ',' ').strip()
        if fn!=x['folio_note']: x['folio_note']=fn; ch.append('folio_note: openings and closings re-read from two full transcriptions'+(', heading facts corrected' if ('fn' in sp or 'fn_pre' in sp) else ''))
        x['vetting']['seen']['cipher']=q
        x['vetting']['seen']['extent']=re.sub(r'Opening and closing sheets read on page images about 1,000 pixels high; other sheets seen on contact sheets\. Groups are provisional\.',
            'Every sheet transcribed twice in full from page images about 1,800 pixels high (half pages about 1,600 pixels high), 22 December 2026; the two passes and their differences are in transcripts/. Letters stay provisional where the passes differ.',x['vetting']['seen']['extent'])
        if 'transcribed twice' not in x['vetting']['seen']['extent']:
            x['vetting']['seen']['extent']+=' Every sheet transcribed twice in full by the second reader, 22 December 2026 (transcripts/).'
        if 'why' in x and re.search(r'Opens .*?Closes',x['why']):
            x['why']=re.sub(r'Opens .*?\. Closes .*?\d{5}\.|Opens .*?\. Closes [^.]*\.',q,x['why'],count=1)
        for k in ('title','date','correspondents'):
            if k in sp and x.get(k)!=sp[k]: ch.append(f'{k}: "{x.get(k)}" -> "{sp[k]}"'); x[k]=sp[k]
        if 'shelfmark_add' in sp and sp['shelfmark_add'] not in x['shelfmark']:
            x['shelfmark']+=sp['shelfmark_add']; ch.append('shelfmark: sheet II added')
        if 'link_add' in sp and all(l['href']!=sp['link_add'][1] for l in x['links']):
            x['links'].append({'label':sp['link_add'][0],'href':sp['link_add'][1]}); ch.append('link to sheet II added')
        if x.get('messages'):
            for m in x['messages']:
                m['opening']=op; m['closing']=cl
                if 'title' in sp: m['label']=sp['title']
                if st=='r72': m['where']=m['where'].replace('357','351')
                if st=='r07' and '127' not in m['where']: m['where']+='; part 5, PDF 127 upper (sheet II)'
        old=x['vetting']['key_check']; new=keycheck(st)
        if st in ('r24','r33','r34','r46','r50','r69') and 'Tested 22 December 2026. ' in old:
            new=old.split(' Second test')[0].strip()+' (lane test, on the lane\'s own transcription.) '+new
        x['vetting']['key_check']=new; ch.append('key_check: order test rerun on the two-pass transcription'+('; previous "Not tested" replaced' if old.startswith('Not tested') else ''))
        ver.append({'n':R.index(x),'title':x['title'],'snapshot_title':title,'rec':st,'verdict':'corrected','changes':ch,
                    'evidence':f'Scans opened: {", ".join(OC_PAGES[st])}; neighbouring pages (two before, two after) looked at for decipherments, translations and clear copies: none of this message found. Transcripts: transcripts/{st}.*.'})
    out=LANE if '--dry' not in sys.argv else 'C:/Users/dbour/AppData/Local/Temp/claude/s/588975942831/scratchpad/wa2/dry_'
    json.dump(R,open(out+'ready.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
    json.dump(ver,open(out+'verified_letters.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
    print(len(ver),'records written')
OC_PAGES=json.load(open(HERE+'pages.json',encoding='utf8'))
if __name__=='__main__': apply()
