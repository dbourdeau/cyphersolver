"""Word table of the Amherst letter: every cipher word group of decryption_amherst_1759-06-29.txt with its reading.
status: read = the decode is the word as written (period spellings kept: cannoe, carryed, Bouquainuille, Tionderoga,
        u for v, i for j); join = read, but the copyist ran two or three words into one group (word division only);
        split = one group holding a read word and a slipped one (days + suw); counted as one read, one hole;
        slip = the decode differs from the word the sense wants by one or two signs (a hole in the counts);
        hole = no word recovered (a hole).
Counts are by plaintext words: a join group counts as its words. Writes words_amherst_1759-06-29.tsv and prints counts.
Run: python -I targets/amherst1759/scripts/words.py"""
from pathlib import Path
T = Path(__file__).resolve().parent.parent
# (page, line, group number from 1): (reading, status, note)
FIX = {
 ('p0457', 1, 5): ('Rangers', 'slip', 'rangors: o for e'),
 ('p0457', 2, 1): ('light', 'slip', 'lighml: six signs for light; phase slip'),
 ('p0457', 2, 2): ('[infantry]', 'hole', 'dlawhoms: eight signs, garbled; infantry is the sense (Amherst, Journal 21 June 1759)'),
 ('p0457', 2, 3): ('grenadiers', 'slip', 'cmemadiers: two signs off'),
 ('p0457', 2, 5): ('batt[alions]', 'read', 'batt: abbreviation as written'),
 ('p0457', 3, 6): ('provincials', 'slip', 'prouinnciuls: one sign added, one off'),
 ('p0457', 4, 4): ('rest except', 'join', ''),
 ('p0457', 6, 3): ('Edward', 'slip', 'ndward: n for e'),
 ('p0457', 6, 8): ('that', 'slip', 'thht: h for a'),
 ('p0457', 7, 2): ('to this', 'join', ''),
 ('p0457', 10, 3): ('have all', 'join', ''),
 ('p0457', 11, 1): ('to pass the', 'join', ''),
 ('p0457', 14, 3): ('prisoners', 'join', 'prison ers: one word split in two groups; counted once'),
 ('p0457', 14, 4): ('', 'skip', 'second half of prisoners'),
 ('p0457', 14, 6): ('Quebec', 'slip', 'queyec: one sign off (y for b)'),
 ('p0457', 15, 6): ('first', 'join', 'f irst: one word split in two groups; counted once'),
 ('p0457', 15, 7): ('', 'skip', 'second half of first'),
 ('p0457', 16, 1): ('May', 'slip', 'mab: b for y'),
 ('p0457', 16, 5): ('prisoners', 'slip', 'prisoneis: i for r'),
 ('p0457', 16, 6): ('[...]', 'hole', 'ull: not a word; sense unclear'),
 ('p0457', 17, 8): ('days saw', 'split', 'dayssuw: days (read) + suw for saw (u for a, a slip); the reading supplies [they], which is not in the cipher'),
 ('p0457', 18, 1): ('a', 'slip', 'k for a'),
 ('p0457', 18, 2): ('[fleet]', 'hole', 'lqkkpf: six signs, garbled; fleet is the sense (Journal: a fleet of fourteen ships)'),
 ('p0457', 18, 8): ('[be]', 'hole', 'ye: two signs; be is the sense'),
 ('p0458', 1, 1): ('', 'skip', 'catchword the repeated at the head of page 458 (p0457 l19)'),
 ('p0458', 1, 3): ('Bougainville', 'read', 'bouquainuille: period spelling (Amherst, Journal: Bouguainville)'),
 ('p0458', 2, 7): ('safe', 'slip', 'wafe: w for s'),
 ('p0458', 4, 2): ('much', 'slip', 'mmach: five signs for much; the phase changes inside this group'),
 ('p0458', 4, 4): ('whole', 'slip', 'whohe: h for l'),
 ('p0458', 5, 3): ('marched', 'slip', 'murched: u for a'),
 ('p0458', 5, 5): ("St John's", 'read', 'saint iohns'),
 ('p0458', 5, 6): ('', 'skip', 'second half of St Johns'),
 ('p0458', 5, 8): ('be equally', 'join', ''),
 ('p0458', 6, 5): ('Ticonderoga', 'read', 'tionderoga: period spelling (Amherst, Journal: Tienderoga)'),
 ('p0458', 6, 7): ('this', 'slip', 'thib: b for s'),
 ('p0458', 7, 1): ('time they', 'join', ''),
 ('p0458', 7, 2): ('will', 'slip', 'sill: s for w'),
 ('p0458', 7, 3): ('be', 'slip', 'ye: y for b'),
 ('p0458', 8, 1): ('be carryed', 'join', ''),
 ('p0458', 8, 3): ('and', 'read', ''),
 ('p0458', 8, 4): ('try to', 'join', ''),
 ('p0458', 8, 5): ('defend', 'slip', 'de&end: & for f'),
 ('p0458', 10, 1): ('a man', 'join', ''),
 ('p0458', 10, 6): ('make us', 'join', ''),
 ('p0458', 11, 5): ('Canada', 'join', 'cana d a: one word in three groups; counted once'),
 ('p0458', 11, 6): ('', 'skip', 'part of Canada'),
 ('p0458', 11, 7): ('', 'skip', 'part of Canada'),
 ('p0457', 19, 1): ('the', 'read', 'catchword at the foot of page 457, = first word of 458'),
}
rows = ['page\tline\tgroup\tdecode\treading\tstatus\tnote']
words = read = holes = 0
for line in (T / 'decryption_amherst_1759-06-29.txt').read_text().splitlines():
    if line.startswith('#'): continue
    lab, text = line.split(': ', 1)
    pg, ln = lab.split()[0], int(lab.split()[1][1:])
    for gi, dec in enumerate(text.split(), 1):
        reading, status, note = FIX.get((pg, ln, gi), (dec, 'read', ''))
        rows.append(f'{pg}\t{ln}\t{gi}\t{dec}\t{reading}\t{status}\t{note}')
        if status == 'skip': continue
        n = len(reading.replace("St John's", 'StJohns').split())
        words += n
        if status in ('read', 'join'): read += n
        elif status == 'split': read += 1; holes += n - 1
        else: holes += n
with open(T / 'words_amherst_1759-06-29.tsv', 'w', newline='\n') as f:
    f.write('\n'.join(rows) + '\n')
slips = sum(1 for r in rows[1:] if r.split(chr(9))[5] in ('slip', 'split'))
nowords = sum(1 for r in rows[1:] if r.split(chr(9))[5] == 'hole')
print(f'cipher words {words}, read {read}, holes {holes} (words a sign or two off: {slips}; no word: {nowords}), share {read/words:.3f}')
