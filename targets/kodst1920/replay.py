"""Key replay for kodst1920, and a self-check of the folder.

    python3 docs/_replay.py kodst1920 --check     # the repository's replay: reading against key output
    python3 targets/kodst1920/replay.py           # this file: hashes, decryptions, key coverage, word counts

The cipher text of each telegram is the body of texts/<doc>_sheet.txt (groups after the indicator; struck groups,
clear text and annotations left out). sheet_keys.tsv gives the digit substitution of each part (cipher digit -> frame
digit); key.tsv gives the value of each frame unit. The code does not mark word division (a unit can be a word, a
stem, an ending or a syllable), so DIVIDED is False and words are counted over the words of the reading.
"""
import os, re, sys, json, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = ('6731', '6730', '6806', '6841', '6655', '6756', '7020', '7169', '6559', '7168', '6850', '6843', '6732', '6258', '6408', '6419', '7039', '7034', '6678', '6405', '6388', '6367', '6396', '6311', '7035', '6435', '6481', '6410', '6305', '6378', '6394', '6434', '6444', '6478', '6488', '6494', '6497', '6553', '6588', '6662', '7021', '7024', '7033', '7037', '7057', '7160', '7161', '7172', '6736', '6742', '6744', '6747', '6795', '6807', '6808', '6830', '6831', '6309', '6358', '6369', '6370', '6375', '6381', '6391', '6480', '6493', '6496', '6505', '6510', '6579', '6789', '6802', '6809', '6849', '7032', '6733', '6739', '6745', '6750', '6752', '6754', '6835', '6846', '6851', '6402', '6449', '6511', '6551', '6560', '6573', '6659', '6725', '6749', '6796', '6798', '6799', '6800', '6844', '7005', '7013', '7022', '7058', '7166', '6376', '6753', '6303', '6312', '6397', '6432', '6578', '7019', '7170', '6270', '6314', '6363', '6393', '6403', '6420', '6467', '6504', '6566', '6587', '6686', '6691', '7014', '7016', '6491', '6267', '6306', '6308', '6317', '6359', '6361', '6390', '6399', '6401', '6412', '6429', '6437', '6443', '6465', '6476', '6649', '6656', '6657', '6683', '7008', '7010', '7025', '6323', '6360', '6264', '6307', '6357', '6368', '6411', '6426', '6447', '6500', '6555', '6557', '6652', '6658', '6668', '6687', '7163', '6265', '6272', '6298', '6377', '6389', '6395', '6398', '6417', '6425', '6516', '6550', '6576', '6581', '6583', '6584', '6653', '6666', '6679', '6684', '6685', '6690', '7009', '7011', '7029', '6474', '6660', '6681', '6682', '6439', '7030', '6289', '6290', '6295', '6324', '6418', '6423', '6442', '7162', '6400', '6406', '6548', '6651', '6661', '6680', '7060', '6371')
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv, sheet_keys.tsv', 'transcription': 'texts/<doc>_sheet.txt', 'reading': 'texts/<doc>_reading.md'}


def _read(name):
    return open(os.path.join(HERE, name), encoding='utf-8').read().replace('\r', '')


def _tsv(name):
    rows = [l.split('\t') for l in _read(name).split('\n') if l.strip() and not l.startswith('#')]
    return [dict(zip(rows[0], r)) for r in rows[1:]]


def key():
    return {r['unit']: (r['value'] or None) for r in _tsv('key.tsv')}


def sheet_keys():
    return {r['doc']: r for r in _tsv('sheet_keys.tsv')}


def parts(doc):
    groups = []
    for line in _read(f'texts/{doc}_sheet.txt').split('\n'):
        if line.startswith(('#', '@')):
            continue
        line = re.sub(r'\{[^}]*\}', ' ', line)
        line = re.sub(r'\[struck [^\]]*\]', ' ', line)
        line = line.split('@')[0]
        # Preserve the supplied zero on the page. Regroup only after removing the indicator.
        if doc == '7169':
            line = line.replace('7[2|3]42', '7242').replace('67021419', '6702 1419')
        if doc == '6655':
            line = line.replace('18[0]08', '18008')
        if doc == '6559':
            line = line.replace('9077[1|0]', '90771')
        groups.extend(line.split())
    width = 5 if doc in ('6655', '6559', '6258', '6408', '6419', '6678', '6405', '6388', '6367', '6396', '6311', '6410', '6305', '6378', '6394', '6444', '6662', '6309', '6358', '6369', '6370', '6375', '6381', '6391', '6579', '6402', '6659', '6376', '6303', '6312', '6397', '6578', '6270', '6314', '6363', '6393', '6403', '6420', '6566', '6686', '6691', '6267', '6306', '6308', '6317', '6359', '6361', '6390', '6399', '6401', '6412', '6443', '6649', '6656', '6657', '6683', '6323', '6360', '6264', '6307', '6357', '6368', '6411', '6426', '6447', '6557', '6652', '6658', '6668', '6687', '6265', '6272', '6298', '6377', '6389', '6395', '6398', '6417', '6425', '6576', '6581', '6583', '6584', '6653', '6666', '6679', '6684', '6685', '6690', '6660', '6681', '6682', '6289', '6290', '6295', '6324', '6418', '6423', '6442', '6400', '6406', '6651', '6661', '6680', '6371') else 4
    # // precedes a change group or a new transmission's indicator.
    blocks = [[]]
    for g in groups:
        if g == '//':
            blocks.append([])
        elif not re.fullmatch(r'[0-9?]+', g) or len(g) != width:
            raise ValueError(f'{doc}: check the group transcription')
        else:
            blocks[-1].append(g)
    keys = sheet_keys()
    labels = [doc] + [f'{doc}.{i}' for i in range(2, len(blocks) + 1)]
    if set(labels) != {k for k in keys if k == doc or k.startswith(doc + '.')}:
        raise ValueError(f'{doc}: part count differs from sheet_keys.tsv')
    for label, block in zip(labels, blocks):
        k = keys[label]
        if len(block) < 2 or block[0] != k['indicator'] or sorted(k['tau']) != list('0123456789'):
            raise ValueError(f'{label}: invalid indicator or substitution')
        gs = regroup(label, ''.join(block[1:]))
        if len(blocks) > 1 and len(gs) != int(k['body_groups']):
            raise ValueError(f'{label}: wrong part length')
        yield label, block[0], gs, k['tau']


def regroup(doc, stream):
    # A part's residue never joins the following part.
    tail = {'6258': '614', '6408': '294', '6367': '4', '6410': '5', '6444': '274', '6369': '96', '6375': '10', '6579': '5', '6402': '60', '6659': '38', '6376': '62', '6303': '257', '6312': '74', '6397': '427', '6578': '427', '6314': '8', '6363': '40', '6403': '597', '6420': '761', '6686': '54', '6267': '45', '6306': '971', '6308': '631', '6359': '683', '6361': '2', '6399': '239', '6412': '4', '6443': '2', '6649': '32', '6656': '034', '6323': '1', '6307': '0', '6447': '845', '6652': '561', '6658': '5', '6668': '475', '6687': '3', '6265': '24', '6298': '9', '6377': '306', '6389': '542', '6395': '4', '6398': '50', '6425': '943', '6653': '42', '6666': '4', '6684': '260', '6685': '551', '6660': '93', '6681': '43', '6681.2': '375', '6682': '6', '6682.2': '1', '6289': '6', '6290': '056', '6295': '10', '6418.2': '475', '6423': '731', '6423.2': '59', '6442.3': '4', '6442.4': '719', '6400': '835', '6406': '738', '6651': '431', '6680': '0', '6371': '5'}.get(doc)
    if tail:
        if not stream.endswith(tail):
            raise ValueError(f'{doc}: unexpected terminal digits')
        stream = stream[:-len(tail)]
    if len(stream) % 4:
        raise ValueError(f'{doc}: incomplete four-digit unit')
    return [stream[i:i+4] for i in range(0, len(stream), 4)]


def body(label):
    """Fit one part at a time, using only legible units."""
    for name, ind, gs, _ in parts(label.split('.')[0]):
        if name == label:
            return ind, [g for g in gs if '?' not in g]
    raise ValueError(f'{label}: unknown part')


def units(doc):
    us = []
    for label, ind, gs, tau in parts(doc):
        if label == doc:
            first = ind
        # Leave every unknown digit in place. No wildcard lookup in key.tsv.
        table = str.maketrans('0123456789', tau)
        us.extend((g, g.translate(table)) for g in gs)
    return first, us


def lasry_overlay():
    """Values of George Lasry (ww1ciphers.com) that a second telegram confirms, applied to their document only.
    key.tsv and the decryption files are unchanged by them."""
    if not os.path.exists(os.path.join(HERE, 'lasry_verification.tsv')):
        return {}
    out = {}
    for r in _tsv('lasry_verification.tsv'):
        if r['verdict'] in ('key', 'consistency'):
            out.setdefault(r['doc'], {})[r['frame_unit']] = r['his_value']
    return out


def mechanical():
    K = key()
    over = lasry_overlay()
    out = []
    for doc in DOCS:
        _, us = units(doc)
        k = dict(K, **over.get(doc, {}))
        out.append((doc, [[(u, k.get(u))] for _, u in us]))
    return out


def reading_text(doc):
    t = _read(f'texts/{doc}_reading.md')
    m = re.search(r'^## Reading[^\n]*\n(.*?)(?=^## |\Z)', t, re.S | re.M)
    return m.group(1).strip()


def reading():
    return {doc: reading_text(doc) for doc in DOCS}


def count(text):
    """(cipher words, holes) as the repository's read measure counts them (research/reading_audit/v10_relabel.py):
    a token with a bracket (a supplied or changed letter, or an unread group) is one hole; in the other tokens every
    run of letters is a word (W.P. is two, numbers are none). cipher words = words + holes."""
    holes = words = 0
    for tok in text.split():
        if '[' in tok:
            holes += 1
        else:
            words += len(re.findall(r'[^\W\d_]+', tok))
    return words + holes, holes


def decryption_lines(doc):
    K = key()
    sk = sheet_keys()[doc]
    struck = {int(x) for x in sk['struck'].split(',') if x and x != '-'}
    # the struck groups are not in the body of the transcription; rebuild the numbering the decryption file uses
    lines, n = [], 0
    ind, us = units(doc)
    pos = 0
    for g, u in us:
        pos += 1
        while pos in struck:
            lines.append(None)
            pos += 1
        n += 1
        lines.append((str(n), g, u, K.get(u) or '[no value]'))
    return ind, lines


def check():
    bad = []
    # 1. hashes, carriage returns removed
    for l in _read('SHA256SUMS').split('\n'):
        if not l.strip():
            continue
        h, name = l.split(None, 1)
        name = name.lstrip('*')
        got = hashlib.sha256(_read(name).encode('utf-8')).hexdigest()
        if got != h:
            bad.append(f'hash differs: {name}')
    # 2. decryption files are the key output
    K = key()
    if any('?' in u for u in K):
        bad.append('an unread unit cannot be a key entry')
    for doc in DOCS:
        ind, lines = decryption_lines(doc)
        rows = [l.split('\t') for l in _read(f'texts/{doc}_decryption.txt').split('\n') if l and not l.startswith('#')]
        rows = [r for r in rows if r[0] != '-']
        want = [l for l in lines if l is not None]
        if [tuple(r) for r in rows] != want:
            bad.append(f'{doc}: decryption file is not the key output')
        if sheet_keys()[doc]['indicator'] != ind:
            bad.append(f'{doc}: indicator differs from sheet_keys.tsv')
        missing = [u for _, u in units(doc)[1] if '?' not in u and u not in K]
        if missing:
            bad.append(f'{doc}: units without a key value: {missing}')
    # 3. counts against the profile (key-alone + outgoing-draft clear_words_2026-12-30.tsv;
    #    fraction_read counts only texts with state read or read in part, i.e. >= 60%)
    prof = json.loads(_read('profile.json'))
    texts = {t['doc']: t for t in prof['outcome']['texts']}
    draft_added = {}
    cw_path = os.path.join(HERE, 'clear_words_2026-12-30.tsv')
    if os.path.exists(cw_path):
        for r in _tsv('clear_words_2026-12-30.tsv'):
            if r.get('decision') == 'counted':
                d = r['place'].split(':', 1)[0]
                draft_added[d] = draft_added.get(d, 0) + 1
    tw = th = th_draft = rw = rh_draft = 0
    for doc in DOCS:
        w, h = count(reading_text(doc))
        hd = h - draft_added.get(doc, 0)
        tw += w; th += h; th_draft += hd
        t = texts[doc]
        if t.get('state', 'read') in ('read', 'read in part'):
            rw += w; rh_draft += hd
        print(f'{doc}: {w} words, {h} key holes / {hd} with drafts, read share {(w - hd) / w:.3f} '
              f'(profile: {t["cipher_words"]}, {t["holes"]}, {t["read_share"]}, {t.get("state")})')
        if (t['cipher_words'], t['holes']) != (w, hd) or abs(t['read_share'] - round((w - hd) / w, 3)) > 0.0005:
            bad.append(f'{doc}: counts differ from profile.json')
    fr_all = round((tw - th) / tw, 3)
    fr_read = round((rw - rh_draft) / rw, 3) if rw else 0.0
    print(f'all sheets: {tw} words, {th} key holes ({fr_all}) / {th_draft} with drafts; '
          f'counted reading texts: {rw - rh_draft}/{rw} ({fr_read}, profile fraction_read {prof["outcome"]["fraction_read"]})')
    if abs(prof['outcome']['fraction_read'] - fr_read) > 0.0005:
        bad.append('fraction_read differs from the counts')
    for b in bad:
        print('PROBLEM:', b)
    print('result:', 'ok' if not bad else f'{len(bad)} problem(s)')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(check())
