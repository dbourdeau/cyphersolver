"""Seven more clear texts beside Hong forms, against key.tsv of 27 Dec 2026 (fourteen pairs).
python3 pairs.py : writes values.tsv, counts.tsv, decodes.txt and prints the control. key.tsv and the transcriptions are read, not changed.
A pair = (name, clear text, groups as written, {excluded code or '#position': reason}); code i is character i.
□ = the form has a code there and the copy or print has no character."""
import os, re, collections
H = os.path.dirname(os.path.abspath(__file__)); T = os.path.join(H, '..', '..')
def rd(p): return open(p, encoding='utf-8').read().splitlines()
KEY = {l.split('\t')[0]: l.split('\t')[1:3] for l in rd(T + '/key.tsv') if l[:4].isdigit()}
def main_groups(c): return ' '.join(l for l in rd(T + '/transcription-%s.txt' % c) if l.strip() and l[0] not in '#=')
def forms():
    d, n = {}, None
    for l in rd(H + '/forms.txt'):
        if l.startswith('= '): n = l[2:].split(' | ')[0]; d[n] = ''
        elif n and l[:1] != '#' and not l.startswith('note'): d[n] += l + '\n'
    return {n: [re.sub(r'\s', '', s) for s in re.sub(r'\[.*?\]', '|', t, flags=re.S).split('|')] for n, t in d.items()}
F = forms()
PAIRS = [
 ('8567', '祥今日銷假回和請代奏餘續陳祥佳', main_groups('8567'), {318: 'form 0318, but 續 is 5318 (C): one figure doubtful or a slip'}),
 ('8568', '駐使事已遵陽電接洽又駐使預會應有敕諭如頒發儘會畢前寄到不遲祥陌', main_groups('8568'), {
   6845: 'form 6845, print 駐; 駐 is 7845 (C, and code 11 of this same form); 6845 is 誥 (C)',
   2119: 'form 2119, but 洽 is 2417 (C, V2-120) and 2419 in V3-206: figures doubtful',
   300: 'form 0300, but 前 is 0305 (C, four places)', 279: 'form 0279, but 到 is 0299: figure doubtful'}),
 ('8569', '和會需員可否由大部向法部商調員外施紹常飭令遵陸速來參贊會務至盼祥軫', main_groups('8569'), {}),
 ('V8-009', '奉沁電飭派萬國行船會員本擬派學生陳瀚范其光以未畢業力辭現擬派本署二等通譯鄭延禧仍囑兩生幫同考察除電郵傳部外蔭歌', F['V8-009'][0], {
   2709: '瀚 is 2709 here and 2700 in V8-015: one of the two is a slip, not known which',
   4424: 'copy has 畢; 4424 is 略 (C, qing1909t331) and 畢 is 4423 (C)',
   '#30': 'group written with four figures (5242): code 242? incomplete'}),
 ('V8-015', '俄京行船會五月初三開會初九閉會各政府所派會員均蒙俄主接見繙譯鄭延禧比館來員劉錫昌並在列鄭繙譯暨學生陳瀚偕各會員前往波羅的海等處攷察工程昨已蕆事回森報告等件容後彙寄除電郵傳部外蔭效', F['V8-015'][0], {
   3511: 'first figure looks 3; 行 is 5511 (C)', '#31': 'last figure of 653? not certain',
   2731: 'copy has 比; 2731 is 止 (C, qing1909t331): conflict, see NOTES.md',
   7310: 'copy has 錫; 錫 is 7291 twice in V4-021', 2700: '瀚 is 2700 here and 2709 in V8-009'}),
 ('V4-021', '□□□□□比京萬國行船公會上年鈞署知照派員經派繙譯官劉錫昌入會咨明在案頃該會稱本年公會在俄京舉行請各國會員赴會擬即飭劉錫昌前往此外如另行派人赴會研究行船及河道海岸工程各問題照章應繳會費二十五佛郎可充暫時會員乞鈞署就近咨會郵傳部為叩鐸漾', F['V4-021'][0], {
   **{'#%d' % i: 'no character on the copy for this code' for i in range(1, 6)},
   2731: 'copy has 比; 2731 is 止 (C, qing1909t331): conflict, see NOTES.md'}),
 ('V6-033', '□□農業會頭等認款本年應交義銀二萬四千呂耳祈飭滬道撥交義豐銀行電滙誥江', F['V6-033'][0], {
   '#1': 'not printed', '#2': 'not printed',
   '#13': 'figure changed by the Bureau note of the day (64484 to 74484): 0664 as delivered, 0674 as corrected; not used as a witness'}),
]
# figures changed by a blind second reader (plate.tsv): telegram, group, figure, old, new
PLATE = [l.split('\t') for l in rd(H + '/plate.tsv') if l[:4].isdigit()]
def cut(s):
    cs = [s[i:i+4] for i in range(0, len(s), 4)]
    while cs and (len(cs[-1]) < 4 or cs[-1] == '0000'): cs.pop()
    return cs
def codes(cat, plate=False):
    g = main_groups(cat).split()
    if plate:
        for c, n, f, old, new, res in PLATE:
            if c == cat and res == 'changed':
                n, f = int(n) - 1, int(f) - 1; assert g[n][f] == old, (c, n, g[n]); g[n] = g[n][:f] + new + g[n][f+1:]
    return cut(''.join(g))
def rows():
    for name, clear, groups, ex in PAIRS:
        s = ''.join(groups.split()); cs = [s[i:i+4] for i in range(0, len(s), 4)]
        assert set(''.join(cs[len(clear):])) <= {'0'}, name
        for i, ch in enumerate(clear, 1):
            c = cs[i-1]; yield name, i, c, ch, ex.get('#%d' % i) or (ex.get(int(c)) if c.isdigit() else 'figure not read')
ALL = list(rows()); VAL = collections.defaultdict(lambda: collections.defaultdict(list))
for n, i, c, ch, bad in ALL:
    if not bad: VAL[c][ch].append(f'{n}#{i}')
SAME = {('滙', '匯')}
NEW = {}
for c, d in sorted(VAL.items()):
    assert len(d) == 1, (c, dict(d)); (ch, w), = d.items(); v, g = KEY.get(c, ('', ''))
    if g == 'C': assert v == ch or (ch, v) in SAME, (c, v, ch); continue
    NEW[c] = (ch, (v + ' ' + g).strip() or 'none', w)
# 8568 code 1: form 6845 (誥), print 駐 = 7845. A slip on the form: never counted, shown as a hole
SLIP = {('8568', '6845')}
def cut_slip(cat, plate=False): return ['slip' if (cat, c) in SLIP else c for c in codes(cat, plate) if c != '3163']
def grade(c, new): return 'C' if new and c in NEW else KEY.get(c, ('', '-'))[1]
if __name__ == '__main__':
    with open(H + '/values.tsv', 'w', encoding='utf-8') as f:
        f.write('code\tchar\tin key.tsv\tplaces\twitnesses\n')
        for c, (ch, old, w) in NEW.items(): f.write(f"{c}\t{ch}\t{old}\t{len(w)}\t{','.join(w)}\n")
    print('positions', len(ALL), 'with a value', sum(not r[4] for r in ALL), 'codes', len(VAL), '| values not grade C before', len(NEW), 'one place only', sum(len(x[2]) == 1 for x in NEW.values()))
    print('control: grade C and P values of key.tsv against the clear texts it was not made from')
    for n in dict.fromkeys(r[0] for r in ALL):
        for G in 'CP':
            t = [r for r in ALL if r[0] == n and r[3] != '□' and KEY.get(r[2], ('', ''))[1] == G]
            bad = [f'{r[1]}:{r[2]} key {KEY[r[2]][0]} text {r[3]}' for r in t if KEY[r[2]][0] != r[3] and (r[3], KEY[r[2]][0]) not in SAME]
            print(' ', n, G, f'{len(t)-len(bad)}/{len(t)}', '; '.join(bad))
    with open(H + '/counts.tsv', 'w', encoding='utf-8') as f, open(H + '/decodes.txt', 'w', encoding='utf-8') as D:
        f.write('telegram\tcodes\tkey.tsv\t+ new values\t+ figures of plate.tsv\n'); D.write('# plain = grade C; {} probable; ‹code› no value. With the new values and the five figures of plate.tsv\n')
        for cat in ('8567', '8568', '8569', '8570', '8571', '8573', '8574'):
            a, b = cut_slip(cat), cut_slip(cat, True)
            r = [cat, len(a), sum(grade(c, 0) == 'C' for c in a), sum(grade(c, 1) == 'C' for c in a), sum(grade(c, 1) == 'C' for c in b)]
            f.write('\t'.join(map(str, r)) + '\n'); print(*r)
            D.write(f'= {cat}\n' + ''.join('洪' if c == '3163' else f'‹{c}›' if (cat, c) in SLIP else NEW[c][0] if c in NEW else KEY[c][0] if grade(c, 0) == 'C' else '{%s}' % KEY[c][0] if c in KEY else f'‹{c}›' for c in codes(cat, True)) + '\n')
