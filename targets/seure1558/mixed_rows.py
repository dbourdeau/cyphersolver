"""Trace proposed row-end supplements in 41 and 43 in both other copies.

The contexts below are hand-selected. Check them against Robinson's files
and enumerate what the existing key can actually emit in one position.
"""
import re
import unicodedata

from collate import ROOT, key, labels, minimum, pairs, ref, streams


def clear(doc, view):
    raw = (ROOT / f'texts/no{doc}_reading.md').read_text(encoding='utf8')
    # Exclude blockquoted cipher readings and the later separate clear copy.
    if view == '82L':
        start = raw.index('De quoy l’Espaigne')
        end = raw.index('>', start)
    else:
        start = raw.index('gentilhomme Castellan de fort bon entendement')
        end = raw.index('> et peu avant', start)
    passage = raw[start:end]
    assert '>' not in passage
    return re.sub('[^a-z]', '', unicodedata.normalize('NFD', passage.lower()))


def locate(doc, passage, token):
    # Return sign coordinates in the matched passage, including syllabic signs.
    prefix, suffix = passage.split('_')
    whole = prefix + token + suffix
    assert streams[doc].count(whole) == 1, (doc, whole)
    start = streams[doc].index(whole) + len(prefix)
    ids = list(dict.fromkeys(labels[doc][start:start+len(token)]))
    pieces = [pairs[r][1][j-1] for r, j in ids]
    assert ''.join(pieces) == token
    return ' '.join(f'{r}.{j}={pairs[r][0][j-1]}' for r, j in ids)


# Underscores locate the proposed letters within independently checked contexts.
# The vertical bar at 83L 5 is the previous contextual par.
checks = {
    '78L': [
        (2, 'maintenanuiro', 'auperou', 'y', ('uisro_auperou', 'uiro_auperou')),
        (3, 'esdictes', 'lesdepaeur', 'is', ('esdictes_sdepaeur', 'esdictes_lesdepaeur')),
        (22, 'entreeulxneu', 'iamais', 'st', ('eulxneu_iamais', 'eulxeneu_iamais')),
    ],
    '82L': [
        (6, 'comeilzpe', 'soient', 'n', 'commeilzpe_soient'),
        (7, 'dictzsub', 'ectzqui', 'i', 'lesdictzsub_ectz'),
        (8, 'etdelaro', 'helleeu', 'c', 'delaro_helle'),
        (9, 'encorestroy', 'nauires', 's', 'encorestroy_navires'),
        (12, 'quiyestoient', 'lzeusent', 'qui', 'quiyestoient_lzeussent'),
    ],
    '83L': [
        (3, 'entendeme', 'tmais', 'n', 'entendeme_tmais'),
        (4, 'decededura', 'tlemoys', 'n', 'decededura_t'),
        (5, 'nome|', 'aprincese', 'l', 'par_aprincesse'),
        (7, 'homebie', 'entendu', 'n', 'hommebie_entendu'),
        (10, 'etpeuauant', 'laenpartira', 'ce', ('etpeuauant_laen', 'etpeuauant_leen')),
        (20, 'depresente', 'galice', 'n', ('depresente_palice', 'depresente_galice')),
        (24, 'ontpoincta', 'egeoran', 'ssi', ('ontpoincta_egeoran', 'ontpointa_egeoren')),
        (25, 'nozuoysins', 'oientenuoye', 'au', ('nozuoisins_oient', 'nozuoysins_oient')),
        (26, 'milleho', 'escomeilz', 'm', ('milleho_escommeilz', 'milleho_escomeilz')),
    ],
}
out = ['gap\tleft\tproposal[?]\tright\tmin_signs\tone_sign_options\twitness_1\twitness_2']
for view, rows in checks.items():
    src, other = ('41', '43') if view == '78L' else ('43', '41')
    prefix = '41a-41' if src == '41' else '43mid-43mid-' + view
    for row, left, right, supply, contexts in rows:
        target = left + '?' + right
        assert streams[src].count(target) == 1, target
        pos = streams[src].index(target) + len(left)
        gap = ref(src, pos)
        assert gap.startswith(f'{prefix}-{row}.')
        matches = []
        for i, doc in enumerate((other, '44')):
            if isinstance(contexts, str):
                whole = contexts.replace('_', supply)
                assert clear(doc, view).count(whole) == 1, whole
                matches.append(doc + ' clear ' + whole)
            else:
                matches.append(locate(doc, contexts[i], supply))
        ids = sorted(s for s, v in key.items() if supply in v.split('/'))
        out.append('\t'.join((gap, left, supply, right, str(minimum(supply)),
                               ','.join(ids) or '-', *matches)))
(ROOT / 'mixed_rows.tsv').write_text('\n'.join(out) + '\n', encoding='utf8')

# Audit the proposed N against every existing occurrence, including cancellations.
assert key['N'] == 'qui'
positions = [(row, i, sign, value) for row, (signs, values) in pairs.items()
             for i, (sign, value) in enumerate(zip(signs, values, strict=True), 1)]
audit = ['position\tsign\toutput\trow_reading_with_site_in_braces']
for j, (row, i, sign, value) in enumerate(positions):
    if sign not in ('N', '?43mid.82L.12.22'):
        continue
    if sign == 'N':
        assert value == ('∅' if positions[j+1][2] == 'tri' else 'qui')
    else:
        assert value == '[...]' and positions[j+1][2] != 'tri'
        value = '[?qui]'
    reading = pairs[row][1].copy()
    reading[i-1] = '{' + value + '}'
    audit.append('\t'.join((f'{row}.{i}', sign, value,
                            ''.join(v for v in reading if v != '∅'))))
assert len(audit) == 82
(ROOT / 'n_review.tsv').write_text('\n'.join(audit) + '\n', encoding='utf8')

covered = [line.split()[0] for file in ('parallel.tsv','mixed_rows.tsv')
           for line in (ROOT / file).read_text().splitlines()[1:]]
unread = {f'{r}.{i}' for r, i, sign, v in positions if v == '[...]' and sign.startswith('?')}
assert len(set(covered)) == len(covered) == 25 and len(unread) == 27
assert set(covered) <= unread
print('Other damaged positions:', sorted(unread - set(covered)))
