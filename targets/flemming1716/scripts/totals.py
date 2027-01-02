"""totals.py: the counted readings of flemming1716 by the repository's measure (research/reading_audit/v10_relabel.py,
whose 'words' are the words read; cipher words = words + holes). First figure: from the image alone. Second figure: with
the words of context_words.tsv, whose doubtful sign has shapes written down by both blind readers before decoding, of
which one makes sense in the sentence (NOTES.md, Doubtful signs; listed for the fourteen older readings only). Third figure:
with the values of key v4, fourth with those of key v5 (count_v4.py). The last four columns of counts take every name or number code as one word, whatever its
value spells out (count.py), where the repository's measure counts le-Roi-de-Prusse as four words. Run from targets/flemming1716/ in a checkout that has
research/reading_audit/."""
import csv, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE.parent.parent / 'research' / 'reading_audit'))
import v10_relabel as v10
OLD = ['reading/03-0137.md', 'reading/03-0139.md', 'reading/03-0147.md', 'reading/03-0313.md', 'reading/03-0331.md',
       'reading/03-0390.md', 'reading/04-0096.md', 'reading/04-0248.md',
       'manteuffel-aug1716b/reading/03-0321.md', 'manteuffel-aug1716b/reading/03-0356.md',
       'manteuffel-aug1716b/reading/03-0363.md', 'manteuffel-aug1716b/reading/03-0368.md',
       'reading/04-0109.md', 'reading/04-0117.md']
# counted for the first time on 1 Jan 2027: papers decoded before with key v1, then papers never transcribed twice before
EARLIER = ['reading/%s.md' % d for d in ('03-0065 03-0082 03-0202 03-0204 03-0216 03-0222 03-0249 03-0257 03-0311 03-0318 '
                                         '03-0399 04-0035 04-0062 04-0078 04-0164').split()] + ['manteuffel-aug1716b/reading/03-0377.md']
# transcribed for the first time on 1 Jan 2027; the first five are second copies, enciphered separately, of papers counted elsewhere
SECOND = ['reading/%s.md' % d for d in ('03-0392 03-0394 03-0396 04-0030 04-0131').split()]
NEW = ['reading/%s.md' % d for d in ('03-0146 03-0365 03-0370 03-0378 04-0027 04-0028 04-0066 04-0103 04-0107 04-0111 04-0113 04-0122 04-0130 04-0140').split()]
# transcribed in the night of 1 to 2 Jan 2027, none of them a second copy of a counted paper; passages of 03-0099 and 03-0168 stood in june/ before
# first copies and pages that the inventory of 1 Jan had overlooked, found and transcribed on 2 Jan 2027
TEN = ['reading/%s.md' % d for d in ('03-0038 03-0041 03-0079 03-0081 03-0087 03-0153 03-0229 03-0381 03-0388 04-0016 04-0018 04-0020').split()]
NEW2 = sorted('reading/' + p.name for p in (HERE / 'reading').glob('*.md') if 'reading/' + p.name not in OLD + EARLIER + NEW + SECOND + TEN)
sys.path.insert(0, str(HERE / 'scripts'))
from count_v4 import added
from count import own_count


def line(S):
    return '%d\t%s\t| per code: %d\t%s' % (S[0], '\t'.join('%d (%.3f)' % (x, x / S[0]) for x in S[1:5]), S[5], '\t'.join('%d (%.3f)' % (x, x / S[5]) for x in S[6:]))


context = {r['reading']: int(r['words_counted_with_context']) for r in csv.DictReader(open(HERE / 'context_words.tsv', encoding='utf-8'), delimiter='\t')}
print('reading\tcipher_words\tread_image\tread_with_context\tread_with_key_v4\tread_with_key_v5\tper_code_words\tper_code_read\tper_code_with_key_v4\tper_code_with_key_v5\tshare\tper_code_share')
G = [0] * 9
for name, group in (('the fourteen counted before', OLD), ('earlier papers, counted with key v3', EARLIER), ('new on 1 Jan 2027', NEW), ('new on 1 Jan 2027, second copies', SECOND), ('new on 2 Jan 2027', NEW2), ('overlooked before, 2 Jan 2027', TEN)):
    S = [0] * 9
    for f in group:
        t = (HERE / f).read_text(encoding='utf-8')
        m = v10.measure_text(t, v10.declaration(t))
        row = [m['words'] + m['holes'], m['words'], m['words'] + context.get(f, 0), m['words'] + len(added(HERE / f)), m['words'] + len(added(HERE / f, True))]
        cw, ch = own_count(t)
        row += [cw, cw - ch, cw - ch + len(added(HERE / f)), cw - ch + len(added(HERE / f, True))]
        print('\t'.join([f] + [str(x) for x in row] + ['%.3f' % (row[1] / row[0]), '%.3f' % (row[6] / row[5])]))
        S = [x + y for x, y in zip(S, row)]
    print('## %s (%d)\t%s' % (name, len(group), line(S)))
    G = [x + y for x, y in zip(G, S)]
print('## ALL\t%s' % line(G))
