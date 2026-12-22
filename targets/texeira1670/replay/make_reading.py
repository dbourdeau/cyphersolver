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
 '10.11': ('R', 'giöra', 'checked on the full-size scan (22 Dec 2026): the chain ends 85 31, giöra; D has 21 (giöre)'),
 '11.2': ('R', 'wäsendet', 'unsure digit; as transcribed'),
 '11.5': ('R', 'hwad', 'checked on the full-size scan (21 Dec 2026, review of PR #2620): 29 53 31 19 = hwad, a clear 5; D has 83 (o), adjudicated 8 against 5'),
 '11.9': ('R', 'dee', ''),
 '11.10': ('R', 'wn=', 'line end: wnderstrwckne'),
 '12.1': ('R', 'derstrwckne', ''),
 '12.2': ('H', 'radlr', 'checked on 2,528 px scan (17 Dec 2026): image clearly reads 85 31 19 43 85 (radlr), a scribal slip of 43 (l) for 21 (e) in rader; kept as hole'),
 '12.5': ('R', 'breef', 'unsure digit; as transcribed'),
 '12.6': ('R', 'nembl:', 'checked on 2,528 px scan (17 Dec 2026): image clearly reads 71 21 67 51 43: (nembl:, standard abbreviation of nembligen; colon flourish misread as 1.7 in D)'),
 '12.10': ('R', 'i=', 'line end, joined with 13.1 (i stellet)'),
 '13.1': ('R', 'stellet', 'checked on 2,528 px scan (17 Dec 2026): 14 digits 77 61 21 43 43 21 61 = stellet (first 43 misread as invalid 93 and 21 as 2?1 in D)'),
 '13.5': ('R', 'h.e.', 'dotted group'), '13.10': ('R', 'h.k.m.', 'dotted group'),
 '13.8': ('R', 'icke', 'unsure digit, 59 k as transcribed'),
 '14.1': ('R', 'hwartil', 'unsure digit; as transcribed'), '14.2': ('R', 'h.e.', 'dotted group'),
 '14.3': ('R', 'doch', 'unsure digit; as transcribed'), '14.4': ('R', 'icke', 'unsure digit; as transcribed'),
 '15.2': ('R', 'den', 'unsure digit; as transcribed'), '15.4': ('R', 'pwncten', 'unsure digit 4: 15 c (the same word as 15.9)'),
 '15.5': ('R', 'förmäles', 'unsure digit; as transcribed'),
 '16.5': ('R', 'controlewr', 'checked on 2,528 px scan (17 Dec 2026): 20 digits 15 83 71 61 85 83 43 21 53 85 = controlewr (all 10 pairs valid; D had 21 odd digits)'),
 '16.8': ('R', 'angående', 'unsure digit; as transcribed'),
 '16.9': ('R', 'cor=', 'line end: correspondencen'),
 '17.1': ('R', 'respondencen', 'unsure digit; as transcribed'),
 '17.5': ('R', 'icke', 'unsure digit; as transcribed'),
 '17.7': ('R', 'mindre', 'checked on 2,528 px scan (17 Dec 2026): 67 35 71 19 85 21 = mindre (clear 8 in 85, identical to 83 in desto immediately to the left; misread as invalid 55 in D)'),
 '18.1': ('R', 'komma', 'checked on 2,528 px scan (17 Dec 2026): 59 83 67 67 31 = komma (efter komma min skylligheet; clear 59 and 67 misread as invalid 39 and 57 in D)'),
 '18.7': ('R', 'h.k.m.', 'dotted group'),
 '18.8': ('R', 'blifwa', 'unsure digit; as transcribed'),
 '19.1': ('H', 'maintiner_t', 'recounted 22 Dec 2026 as a hole: 85 3_ 61, the second digit of the pair before the last is under an ink blot; 31 (a) gives maintinerat, but the digit cannot be seen'),
 '19.4': ('R', 'förföliare', 'unsure digit; as transcribed'),
 '19.6': ('R', 'kwnde', 'unsure digit; as transcribed'),
 '19.8': ('R', 'myc=', 'line end: mycket'), '20.1': ('R', 'ket', 'unsure digit; as transcribed'),
 '20.5': ('H', 'lid', "checked on the full-size scan (21 Dec 2026, review of PR #2620): 43 35 19 = lid, the first digit touching an ink blot; writer's slip for wid (53; wid all oförmodelig händelse); kept as hole"),
 '20.8': ('R', 'händelse', 'unsure digit; as transcribed'),
 '21.3': ('R', 'k.b.', 'checked on 2,528 px scan (17 Dec 2026): dotted group 59.51. = k.b. stands unobstructed to the right of a cancelled blot'),
 '21.6': ('R', 'h.k.m.', 'dotted group, unsure 59'),
 '22.8': ('R', 'k.b.', 'dotted group, unsure 59; k.b. as in 27.3'),
 '22.11': ('R', 'ett', 'two unsure digits; ett is the reading as transcribed (om ett och annat)'),
 '23.2': ('R', 'förelöper', 'checked on 2,528 px scan (17 Dec 2026): 18 digits 23 57 85 21 43 57 97 21 85 = förelöper (som förelöper; all 9 pairs clear and valid)'),
 '24.2': ('H', '######', 'checked on 2,528 px scan (17 Dec 2026): heavily struck through/cancelled in original ink, genuinely illegible'),
 '24.8': ('H', 'befodrat', 'befordrat lacks r; not counted'),
 '24.9': ('R', 'söker', 'unsure digit; as transcribed'),
 '24.13': ('R', 'stöta', 'unsure digit; as transcribed'),
 '25.3': ('R', 'ifrån', 'checked on the full-size scan (21 Dec 2026, review of PR #2620): a blot over the pair before the last 1; 71 n fits and gives ifrån; as transcribed ifråe'),
 '25.10': ('R', 'recompans', 'checked on 2,528 px scan (17 Dec 2026): 18 digits 85 21 15 83 67 97 31 71 77 = recompans (clear 85 and 97 misread as invalid 55 and 99 in D)'),
 '26.1': ('R', 'et', 'checked on 2,528 px scan (17 Dec 2026): clear 21 61 = et (et gåt samwete måste)'),
 '26.2': ('R', 'gåt', 'et gåt samwete (a good conscience)'),
 '26.3': ('R', 'samwete', 'checked on 2,528 px scan (17 Dec 2026): 14 digits 77 31 67 53 21 61 21 = samwete (all 7 pairs clear and unobstructed)'),
 '26.4': ('R', 'måste', 'checked on 2,528 px scan (17 Dec 2026): 67 17 77 61 21 = måste (clear 67 = m, identical to 67 in samwete; 17 = å)'),
 '26.8': ('R', 'sowlagera', 'unsure digit; as transcribed'),
 '27.2': ('R', 'tiänare', 'checked on the full-size scan (22 Dec 2026): 61 35 13 71 31 85 21 = tiänare; D has 21 for 31 (tiänere)'),
 '27.3': ('R', 'k.b.', 'dotted group'),
 '27.4': ('H', 'hiälö', "checked on the full-size scan (21 Dec 2026, review of PR #2620): 29 35 13 43 57 = hiälö, a clear 57; writer's slip for hiälp (97); kept as hole, like 12.2"),
 '27.7': ('R', 'maintinera', 'unsure digit; as transcribed'),
 '28.1': ('H', 'con_actet', 'checked on 2,528 px scan (17 Dec 2026): 15 83 71 61 [smudged 85] 31 15 61 21 61 = contractet, brown ink smudge covers 85 (r); kept conservatively as hole'),
 '28.3': ('R', 'hafwer', 'unsure digit; as transcribed'),
 '28.4': ('R', 'k.m.', 'dotted group'),
 '28.7': ('R', 'gen', 'Gen[eral], as the clear opening of the letter writes "Gen: Gouw:"'),
 '29.1': ('R', 'goww', 'Gouw[erneur], as in the clear opening'),
 '29.2': ('R', 'igen', 'checked on 2,528 px scan (17 Dec 2026): clear 35 27 21 71 = igen (identical to 30.5 igen directly below; 27 = g misread as 77 = s in D)'),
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
