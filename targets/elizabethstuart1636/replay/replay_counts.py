"""Own replay (not the contributor's script) for Viktor Kvant's transcription of Elizabeth of Bohemia's letter of 25 April 1636
(Riksarkivet K 85, issue #1377): counts lines, cipher blocks (the third column, blocks separated by ' | '), the share of
cipher passages that are a bare three-digit number (nomenclator groups such as 122, 111, 121) and the most frequent ones, to
compare with his statistics. Run from the repository root: python -I targets/elizabethstuart1636/replay/replay_counts.py"""
import glob, collections
blocks = []; lines = 0
for f in sorted(glob.glob('targets/elizabethstuart1636/contributor_kvant/D/*.tsv')):
    for l in list(open(f, encoding='utf-8'))[1:]:
        p = l.rstrip('\n').split('\t')
        lines += 1
        if len(p) > 2 and p[2].strip():
            blocks += [b.strip() for b in p[2].split('|') if b.strip()]
bare = collections.Counter(b.rstrip('?') for b in blocks if b.rstrip('?').isdigit() and len(b.rstrip('?')) == 3)
print('lines', lines, '| cipher blocks', len(blocks), '| longer blocks (4 or more characters)', sum(1 for b in blocks if len(b) >= 4))
print('bare three-digit blocks:', sum(bare.values()), 'distinct', len(bare), '| most frequent:', bare.most_common(6))
