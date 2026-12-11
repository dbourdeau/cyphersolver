"""Word division and strict count of the Texeira 1670 cipher (11 Dec 2026). Input: replay/decode.out (his key on his D).
Each chain is one word unless joined to the next (a word broken at the line end) or listed below. Dotted groups
(29.21 = h.e. and the like) count as one word each. Status: R read, H hole. Choices are written out here, one per chain,
with the reason; the output is ../reading.txt."""
import os
here = os.path.dirname(os.path.abspath(__file__))
rows = [l.rstrip('\n').split('\t') for l in open(os.path.join(here, 'decode.out'), encoding='utf-8')]
# overrides: id -> (status, word, note); a word ending in '=' is joined with the next chain
OV = {
 '10.6': ('R', 'saker', 'D 77365?92155 has no keyed reading; the image shows 77 3[1] 59 21 [8]5 (36 and 55 are not pairs of the table: every pair ends in an odd digit and 55 has no value); the only keyed fill is saker'),
 '10.8': ('R', 'hans', "unsure 3 (D); as transcribed"),
 '10.9': ('H', 'excellentu', '25 occurs once and its value u is a guess of the solver; the word is Excellentz/Excellence, not read'),
 '10.11': ('R', 'giöre', 'unsure digit; as transcribed'),
 '11.2': ('R', 'wäsendet', 'unsure digit; as transcribed'),
 '11.5': ('H', 'hoad', 'hwad would be 29 53 31 19; D has 83 (o), adjudicated 8 against 5; writer slip or misreading'),
 '11.9': ('R', 'dee', ''),
 '11.10': ('R', 'wn=', 'line end: wnderstrwckne'),
 '12.1': ('R', 'derstrwckne', ''),
 '12.2': ('H', 'radlr', 'no keyed fill gives rader (85 31 19 21 85); image not settled here'),
 '12.5': ('R', 'breef', 'unsure digit; as transcribed'),
 '12.6': ('H', 'nemb.', '712167511.7: 71 21 67 51 = nemb and a dotted tail; abbreviation (nemligen?) not settled'),
 '12.10': ('H', 'i=', 'line end, joined with 13.1'),
 '13.1': ('H', 'ste_let', '15 digits, 93 has no value; i stellet? not settled'),
 '13.5': ('R', 'h.e.', 'dotted group'), '13.10': ('R', 'h.k.m.', 'dotted group'),
 '13.8': ('R', 'icke', 'unsure digit, 59 k as transcribed'),
 '14.1': ('R', 'hwartil', 'unsure digit; as transcribed'), '14.2': ('R', 'h.e.', 'dotted group'),
 '14.3': ('R', 'doch', 'unsure digit; as transcribed'), '14.4': ('R', 'icke', 'unsure digit; as transcribed'),
 '15.2': ('R', 'den', 'unsure digit; as transcribed'), '15.4': ('R', 'pwncten', 'unsure digit 4: 15 c (the same word as 15.9)'),
 '15.5': ('R', 'förmäles', 'unsure digit; as transcribed'),
 '16.5': ('H', 'contr___c__', 'odd length (21 digits); no keyed reading'),
 '16.8': ('R', 'angående', 'unsure digit; as transcribed'),
 '16.9': ('R', 'cor=', 'line end: correspondencen'),
 '17.1': ('R', 'respondencen', 'unsure digit; as transcribed'),
 '17.5': ('R', 'icke', 'unsure digit; as transcribed'),
 '17.7': ('H', 'mind_e', '55 has no value; mindre would need 85 for 55, a digit not marked unsure'),
 '18.1': ('H', '_oöma', 'no fill gives a word in context'),
 '18.7': ('R', 'h.k.m.', 'dotted group'),
 '18.8': ('R', 'blifwa', 'unsure digit; as transcribed'),
 '19.1': ('R', 'maintinerat', 'one illegible digit; 61 t (maintinerat) fits blifwa maintinerat'),
 '19.4': ('R', 'förföliare', 'unsure digit; as transcribed'),
 '19.6': ('R', 'kwnde', 'unsure digit; as transcribed'),
 '19.8': ('R', 'myc=', 'line end: mycket'), '20.1': ('R', 'ket', 'unsure digit; as transcribed'),
 '20.5': ('R', 'wid', 'unsure digit 4 (9/4 doubt in D): 53 w gives wid (wid all oförmodelig händelse); as transcribed, lid'),
 '20.8': ('R', 'händelse', 'unsure digit; as transcribed'),
 '21.3': ('H', '#59.51?', 'illegible digit, dotted group not settled (k.b.?)'),
 '21.6': ('R', 'h.k.m.', 'dotted group, unsure 59'),
 '22.8': ('R', 'k.b.', 'dotted group, unsure 59; k.b. as in 27.3'),
 '22.11': ('R', 'ett', 'two unsure digits; ett is the reading as transcribed (om ett och annat)'),
 '23.2': ('H', 'föi__i____', 'no keyed reading'),
 '24.2': ('H', '######', 'six illegible digits'),
 '24.8': ('H', 'befodrat', 'befordrat lacks r; not counted'),
 '24.9': ('R', 'söker', 'unsure digit; as transcribed'),
 '24.13': ('R', 'stöta', 'unsure digit; as transcribed'),
 '25.3': ('R', 'ifrån', 'unsure digit: 71 n gives ifrån; as transcribed ifråe'),
 '25.10': ('H', '_ecom_ans', 'no keyed reading'),
 '26.1': ('H', 'e_', 'illegible digit'),
 '26.2': ('R', 'gåt', ''),
 '26.3': ('H', 'sam___e', 'illegible digit, no keyed reading'),
 '26.4': ('H', 'öåste', 'måste would be 67 31; two pairs differ'),
 '26.8': ('R', 'sowlagera', 'unsure digit; as transcribed'),
 '27.2': ('R', 'tiänere', 'unsure digit; as transcribed'),
 '27.3': ('R', 'k.b.', 'dotted group'),
 '27.4': ('R', 'hiälp', 'unsure digit 5: 97 p gives hiälp; as transcribed hiälö'),
 '27.7': ('R', 'maintinera', 'unsure digit; as transcribed'),
 '28.1': ('H', 'con_actet', 'illegible digit; contractet would need a further pair'),
 '28.3': ('R', 'hafwer', 'unsure digit; as transcribed'),
 '28.4': ('R', 'k.m.', 'dotted group'),
 '28.7': ('R', 'gen', 'Gen[eral], as the clear opening of the letter writes "Gen: Gouw:"'),
 '29.1': ('R', 'goww', 'Gouw[erneur], as in the clear opening'),
 '29.2': ('H', 'isen', 'no sense here'),
 '29.5': ('R', 'tillagd', 'unsure digit; as transcribed'),
 '29.6': ('R', 'h.erich', 'dotted group h. + erich'),
 '29.9': ('R', 'lofwan=', 'line end: lofwandes'), '30.1': ('R', 'des', 'unsure digit; as transcribed'),
 '30.2': ('R', 'h.e.', 'dotted group'),
}
out = ['# Texeira 1670: Kvant\'s key on his transcription D, cut into words and counted here (11 Dec 2026).',
       '# chain id | status (R read, H hole) | word (= joined with the next chain) | note',
       ]
C102 = '10.2 | R | iag | not in D (the adjudicator kept no chain here); the image shows 3_127 under the flourish of the line above: the only keyed fill 35 31 27 = iag'
for r in rows:
    cid = r[0] + '.' + r[1]
    if cid in OV:
        st, w, note = OV[cid]
    else:
        w = r[3]; st = 'R'; note = ''
        assert '[' not in w and '|' not in w, cid
    out.append('%s | %s | %s | %s' % (cid, st, w, note))
    if cid == '10.1': out.append(C102)
open(os.path.join(here, '../reading.txt'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
# count: a joined word counts once, with the status of its pieces (H if any piece is H)
words = []; cur = None
for l in out[2:]:
    cid, st, w, note = [x.strip() for x in l.split('|', 3)]
    if cur:
        cur = (cur[0] + w.rstrip('='), 'H' if 'H' in (cur[1], st) else 'R')
    else:
        cur = (w.rstrip('='), st)
    if not w.endswith('='):
        words.append(cur); cur = None
tot = len(words); h = sum(1 for w in words if w[1] == 'H')
print('chains %d (D 188 + 10.2 from the image); words %d; holes %d; read %d (%.1f%%)' % (len(out) - 2, tot, h, tot - h, 100.0 * (tot - h) / tot))
print('read words:', ' '.join(w for w, s in words if s == 'R'))
print('holes:', ' '.join(w for w, s in words if s == 'H'))
