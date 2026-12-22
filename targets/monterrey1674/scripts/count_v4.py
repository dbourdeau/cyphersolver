"""Read share of the monterrey1674 documents counted in profile.json (20 Dec 2026 recount). Where a clear of the time
renders a cipher letter, its reading is the clear-based one (reading/<doc>_clear_reading.md, scripts/make_clear_reading.py);
elsewhere the key v3 reading of 3-6 Dec stands (scripts/count.py logic). A hole (departure or unread stretch) counts as one
word. Usage (from the target folder): python3 -I scripts/count_v4.py"""
import re
KEYED = [('9 May (ff. 156-157)', '0509'), ('29 Jun (f. 188)', '0629'), ('April, probably 27th (f. 337r-v)', '04xx'),
         ('September, day lost (f. 247)', '09xx_f247'), ('29 Apr, end of the letter (image 343 R)', 'undated_343R'),
         ('May, f. 332r', '0505')]
CLEAR = [('16 Sep (ff. 174, 176-177), from the translation f. 175r', '0916'), ('23 Sep, copy 2, from the decipherment f. 281', '0923'),
         ('1 Sep memorandum in French, from the clear f. 166', '0901')]
tot_s = tot_h = 0
print('document | strict words | holes | words | read share | basis')
for label, f in KEYED:
    r = open(f'reading/{f}_reading.md', encoding='utf-8').read()
    m = re.search(r'\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|', r)
    if m: s, d, u = int(m.group(7)), int(m.group(8)), int(m.group(9))
    else: s, d, u = (int(re.search(rf'\| {x} \(mine\) \| (\d+) \|', r).group(1)) for x in ('strict words', 'words with a departure', 'unread stretches'))
    tot_s += s; tot_h += d + u
    print(f'{label} | {s} | {d + u} | {s + d + u} | {s / (s + d + u):.3f} | key v3')
for label, f in CLEAR:
    m = re.search(r'Count: strict words (\d+); holes (\d+); unread stretches (\d+)', open(f'reading/{f}_clear_reading.md', encoding='utf-8').read())
    s, h = int(m.group(1)), int(m.group(2)) + int(m.group(3)); tot_s += s; tot_h += h
    print(f'{label} | {s} | {h} | {s + h} | {s / (s + h):.3f} | clear of the time')
print(f'total | {tot_s} | {tot_h} | {tot_s + tot_h} | {tot_s / (tot_s + tot_h):.3f}')
