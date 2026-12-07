"""The 1862 code words, from the ledger telegrams set beside their printed texts in the Official Records.

The ledgers (Huntington Library, Eckert Papers) give the telegrams with the code words left in place.
The Official Records print many of the same telegrams in clear. This script

  match  finds each ledger telegram in the printed volumes (shared word 4-grams), aligns the two word
         by word (difflib), and writes out the places where they differ;
  key    turns those places into a table "code word = meaning" with the number of independent telegrams;
  score  tests a frozen key on telegrams that were not used to build it.

Two fillings are kept apart (found on the build part, WORKLOG 6 Dec 2026):
  A  every telegram of February and March 1862, and after that the telegrams printed in the volumes of
     the western theatre (series I vols 7, 8, 10, 16, 17, 52);
  E  the telegrams from April 1862 on that are printed in the eastern volumes (5, 11, 12, 51) or series III.

The split is by ledger date: a telegram dated on a day of the month divisible by 5 belongs to the
held-out part, every other dated telegram to the build part, undated ones to neither (WORKLOG, 6 Dec 2026).
The undated ones were used afterwards for a second test.

Inputs, neither of them in the repository:
  ITEMS  the folder of <pointer>.jsonl files written by ../harvest.py (data/items)
  PRINT  a folder of plain-text files of the Official Records volumes (see README.md for the list)

  python or_align.py match ITEMS PRINT build > m1.json
  python or_align.py key m1.json > key1.tsv
  python or_align.py match ITEMS PRINT build key1.tsv > m2.json     (known code words anchor their neighbours)
  python or_align.py key m1.json m2.json > key.tsv
  python or_align.py match ITEMS PRINT held > matches_held.json
  python or_align.py score matches_held.json key.tsv [least number of telegrams per entry [span cap]]
  python or_align.py match ITEMS PRINT undated > matches_undated.json      (second test)

Only the standard library is used.
"""
import collections
import difflib
import glob
import json
import os
import random
import re
import sys

LEDGERS = {'6796': 'mssEC 01', '3820': 'mssEC 02', '2129': 'mssEC 03', '5126': 'mssEC 15'}

MONTHS = {'jan': 1, 'feb': 2, 'mar': 3, 'mch': 3, 'apr': 4, 'apl': 4, 'may': 5, 'jun': 6, 'jul': 7, 'jly': 7,
          'aug': 8, 'sep': 9, 'oct': 10, 'nov': 11, 'dec': 12}
MON = 'Jan|Feb|Mar|Mch|Apr|Apl|May|Jun|Jul|Jly|Aug|Sep|Oct|Nov|Dec'
DATE = re.compile(r"\b(%s)[a-z]*\.?\s*,?\s*(\d{1,2})(?:st|nd|rd|th|d)?\b"
                  r"|\b(\d{1,2})(?:st|nd|rd|th|d)?\s+(%s)[a-z]*" % (MON, MON), re.I)
HEAD = re.compile(r"^\s*(?:\d{1,2}[ .:]?\d{0,2}\s*[AP] ?M\b.*)?(?:Rec'?d|Received|Sent|Time)\b", re.I)

ABBR = {'genl': 'general', 'gen': 'general', 'maj': 'major', 'brig': 'brigadier', 'col': 'colonel',
        'lt': 'lieutenant', 'lieut': 'lieutenant', 'capt': 'captain', 'regt': 'regiment', 'regts': 'regiments',
        'govt': 'government', 'dept': 'department', 'secy': 'secretary', 'secry': 'secretary', 'sec': 'secretary',
        'hd': 'head', 'qrs': 'quarters', 'prest': 'president', 'pres': 'president', 'recd': 'received',
        'rcvd': 'received', 'inst': 'instant', 'comdg': 'commanding', 'asst': 'assistant', 'adjt': 'adjutant',
        'tenn': 'tennessee', 'ky': 'kentucky', 'mo': 'missouri', 'va': 'virginia', 'pa': 'pennsylvania',
        'penna': 'pennsylvania', 'ills': 'illinois', 'ind': 'indiana', 'md': 'maryland', 'thro': 'through',
        'yr': 'your', 'wd': 'would', 'shd': 'should', 'cd': 'could', 'govr': 'governor', 'gov': 'governor',
        'hon': 'honorable', 'ft': 'fort', 'mt': 'mount', 'div': 'division', 'divn': 'division',
        'arty': 'artillery', 'cav': 'cavalry', 'infy': 'infantry', 'vols': 'volunteers', 'com': 'commodore',
        'today': 'to day', 'tomorrow': 'to morrow', 'tonight': 'to night', 'reinforcements': 're enforcements',
        'reinforcement': 're enforcement', 'reinforce': 're enforce', 'reinforced': 're enforced',
        'railroad': 'rail road', 'headquarters': 'head quarters', 'cannot': 'can not', 'despatch': 'dispatch',
        'despatches': 'dispatches', 'towards': 'toward', 'enemys': 'enemy s', 'jno': 'john', 'wm': 'william',
        'immy': 'immediately', 'gunboats': 'gun boats', 'gunboat': 'gun boat'}

# Words that are never taken as code words: grammar words and titles, where ledger and print differ by
# the copyist's or the editor's wording.
STOP = set('''a an the this that these those his her its their our your my i we you he she it they them us me him
is are was were be been am has have had do does did will would shall should can could may might must not no
and or but if so as at by for from in into of on to up with over under out off near about than then there here
now very all any some such more most much many few other one two three four five six seven eight nine ten
who whom which what when where while also only just yet still ever never again once both each every
general major brigadier colonel captain lieutenant commodore governor secretary president honorable signed
sir etc mr send sent received dispatch telegram'''.split())

TITLES = {'general', 'generals', 'major', 'brigadier', 'lieutenant', 'colonel', 'captain', 'commodore', 'flag',
          'officer', 'hon', 'honorable', 'governor', 'gen', 'maj', 'brig', 'gov', 'mr', 'the', 'of', 'at', 'to',
          'from', 'and', 'a', 'in'}
TAIL = {'s', 'the', 'of', 'at', 'to', 'and', 'a', 'in'}
SUFFIX = ('ments', 'ment', 'ing', 'ed', 'es', 's')


# ---------------------------------------------------------------- telegrams

def find_date(text):
    head = ' '.join(text.split('\n')[:2])
    recd = re.search(r"(?:Rec'?d|Received|Sent)\b(.*)", head, re.I)
    for src in ([recd.group(1)] if recd else []) + [head]:
        m = DATE.search(src)
        if m:
            if m.group(1):
                return MONTHS[m.group(1)[:3].lower()], int(m.group(2))
            return MONTHS[m.group(4)[:3].lower()], int(m.group(3))
    return None


def telegrams(path):
    """Telegrams of one ledger. Blank lines divide them; a first block of a page that has neither a date
    nor a Recd/Sent heading continues the last telegram of the page before."""
    out = []
    for line in open(path, encoding='utf8'):
        p = json.loads(line)
        blocks = [b.strip() for b in re.split(r'\n\s*\n', p['transc'].replace('\r', '')) if b.strip()]
        for k, b in enumerate(blocks):
            d = find_date(b)
            if k == 0 and d is None and not HEAD.match(b) and out:
                out[-1]['text'] += '\n' + b
                out[-1]['pages'].append(p['pagetitle'])
                continue
            out.append(dict(callid=p['callid'], pages=[p['pagetitle']], text=b, date=d))
    last = None
    for n, t in enumerate(out):
        t['n'] = n
        t['part'] = 'undated' if not t['date'] else ('held' if t['date'][1] % 5 == 0 else 'build')
        if t['date']:
            last = t['date']
        elif last:  # second test: an undated telegram is given the date of the dated one before it
            t['date'] = last
        else:
            t['part'] = None
    return out


def tokens(text):
    """[(word as written, word for comparison)]; an abbreviation may stand for two words."""
    out = []
    for w in re.findall(r"[A-Za-z]+|&|\d+", text):
        n = 'and' if w == '&' else ABBR.get(w.lower(), w.lower())
        for part in n.split():
            out.append((w, part))
    return out


# ---------------------------------------------------------------- the printed volumes

class Print:
    N = 4

    def __init__(self, path):
        self.name = os.path.basename(path)
        self.pairs = tokens(open(path, encoding='utf8', errors='ignore').read())
        self.w = [p[1] for p in self.pairs]
        self.idx = collections.defaultdict(list)
        for i in range(len(self.w) - self.N + 1):
            g = self.w[i:i + self.N]
            if sum(map(len, g)) >= 14:
                self.idx[hash(tuple(g))].append(i)

    def locate(self, w):
        """Start of the passage that shares most 4-grams with the word list w, and how many."""
        votes = collections.Counter()
        for i in range(len(w) - self.N + 1):
            g = w[i:i + self.N]
            if sum(map(len, g)) < 14:
                continue
            hits = self.idx.get(hash(tuple(g)))
            if hits and len(hits) <= 6:
                for h in hits:
                    votes[(h - i) // 40] += 1
        if not votes:
            return None, 0
        b, v = votes.most_common(1)[0]
        return max(0, (b - 1) * 40), v + votes.get(b - 1, 0) + votes.get(b + 1, 0)


WEST = ('OR_I_07', 'OR_I_08', 'OR_I_10', 'OR_I_16', 'OR_I_17', 'OR_I_52')


def filling(date, printname):
    """A or E, from the ledger date (month, day) and the name of the printed volume (OR_I_07.txt ...)."""
    if date[0] <= 3 or printname.startswith(WEST):
        return 'A'
    return 'E'


def load_key(path, min_tel=1):
    """{(filling, code word): meaning} from a key table; entries with fewer telegrams than min_tel are left out."""
    key = {}
    for line in open(path, encoding='utf8'):
        if line.startswith('#') or line.startswith('filling') or not line.strip():
            continue
        f = line.rstrip('\n').split('\t')
        if int(f[3]) >= min_tel:
            key[(f[0], f[1].lower())] = f[2]
    return key


def code_of(word, key, fill):
    """The key entry a ledger word stands under: the word itself, or without a final s (Alvords, rampants)."""
    w = word.lower()
    if (fill, w) in key:
        return (fill, w)
    if w.endswith('s') and (fill, w[:-1]) in key:
        return (fill, w[:-1])
    return None


def diff(tel_pairs, pr, start, key=None, fill=None):
    """Align one telegram with the print. Returns (share of ledger words that agree, blocks).

    A block is a place where the two differ: ledger words i1..i2, printed words, and the length of the
    agreeing stretch on either side. With a key, known code words are replaced by their meanings before
    aligning (so that their neighbours are anchored); blocks that still contain one are marked."""
    a, src = [], []
    for i, (orig, n) in enumerate(tel_pairs):
        c = code_of(orig, key, fill) if key else None
        if c:
            for m in tokens(key[c]):
                a.append(m[1]); src.append((i, True))
        else:
            a.append(n); src.append((i, False))
    lo = max(0, start - 20)
    hi = min(len(pr.w), start + 140 + int(len(a) * 1.6))
    b = pr.w[lo:hi]
    ops = difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes()
    eq = sum(i2 - i1 for tag, i1, i2, j1, j2 in ops if tag == 'equal')
    blocks = []
    for k, (tag, i1, i2, j1, j2) in enumerate(ops):
        if tag == 'equal' or tag == 'insert':
            continue
        left = ops[k - 1][2] - ops[k - 1][1] if k and ops[k - 1][0] == 'equal' else 0
        right = ops[k + 1][2] - ops[k + 1][1] if k + 1 < len(ops) and ops[k + 1][0] == 'equal' else 0
        idx = sorted({src[i][0] for i in range(i1, i2)})
        blocks.append(dict(led=[tel_pairs[i][0] for i in idx], known=any(src[i][1] for i in range(i1, i2)),
                           prt=[pr.pairs[lo + j][0] for j in range(j1, j2)], left=left, right=right,
                           ctx=' '.join(a[max(0, i1 - 5):i1]) + ' [ ] ' + ' '.join(a[i2:i2 + 5])))
    # for scoring: every ledger word index -> ('equal', []) or ('differs', printed words of its block)
    where = {}
    for tag, i1, i2, j1, j2 in ops:
        for i in range(i1, i2):
            if tag == 'equal':
                where[src[i][0]] = ('equal', [])
            elif tag in ('replace', 'delete'):
                where[src[i][0]] = ('differs', [pr.pairs[lo + j][0] for j in range(j1, j2)])
    return eq / max(1, len(a)), blocks, where


def cmd_match(items, printdir, part, keyfile=None):
    key = load_key(keyfile, 2) if keyfile else None
    tels = []
    for ptr in LEDGERS:
        for t in telegrams(os.path.join(items, ptr + '.jsonl')):
            if t['part'] == part:
                t['tp'] = tokens(t['text'])
                if len(t['tp']) >= 12:
                    tels.append(t)
    best = {}
    for f in sorted(glob.glob(os.path.join(printdir, '*.txt'))):
        pr = Print(f)
        for n, t in enumerate(tels):
            fill = filling(t['date'], pr.name)
            w = [p[1] for p in t['tp']]
            if key:  # locate with the known code words turned into their meanings
                w = [m[1] for orig, x in t['tp']
                     for m in (tokens(key[code_of(orig, key, fill)]) if code_of(orig, key, fill) else [(orig, x)])]
            s, v = pr.locate(w)
            if s is None or v < 3 or (n in best and best[n]['votes'] >= v):
                continue
            share, blocks, where = diff(t['tp'], pr, s, key, fill)
            best[n] = dict(print=pr.name, at=s, filling=fill, votes=v, share=round(share, 3), blocks=blocks,
                           words=[p[0] for p in t['tp']],
                           places={str(i): where.get(i, ('absent', [])) for i in range(len(t['tp']))})
        del pr
    out = []
    for n, t in enumerate(tels):
        rec = dict(callid=t['callid'], n=t['n'], pages=t['pages'], date=t['date'], nwords=len(t['tp']))
        rec.update(best.get(n, dict(print=None)))
        out.append(rec)
    json.dump(out, sys.stdout)


# ---------------------------------------------------------------- the key

def letters(s):
    return re.sub(r'[^a-z]', '', s.lower())


def clean(prt):
    w = [x.lower() for x in prt]
    while w and w[0] in TITLES:
        w = w[1:]
    while w and w[-1] in TAIL:
        w = w[:-1]
    w = [x for k, x in enumerate(w) if k == 0 or x != w[k - 1]]  # "gunboats" is read as two words twice
    return ' '.join(w)


def subsequence(a, b):
    it = iter(b)
    return all(c in it for c in a)


def same_word(led, meaning):
    """True when the ledger word is the printed word in another spelling, an abbreviation or an initial."""
    a, b = letters(led), letters(meaning)
    if not a or not b or len(a) <= 2:
        return True
    if a == b or a.rstrip('s') == b.rstrip('s') or b.startswith(a) or a.startswith(b):
        return True
    if a[0] == b[0] and subsequence(a, b):
        return True
    return difflib.SequenceMatcher(None, a, b).ratio() >= 0.6


def candidates(matches, min_share=0.6):
    """(code word, meaning, telegram id, ledger, month, context) for every usable place."""
    for x in matches:
        if not x.get('print') or x['share'] < min_share:
            continue
        for b in x['blocks']:
            if b['known'] or len(b['led']) != 1 or not (1 <= len(b['prt']) <= 6):
                continue
            if b['left'] < 2 or b['right'] < 2:
                continue
            led = b['led'][0]
            if led.lower() in STOP or led.isdigit() or ABBR.get(led.lower(), led.lower()) in STOP:
                continue
            m = clean(b['prt'])
            if not m or letters(m) == '' or re.search(r'\d', m):
                continue
            if same_word(led, m) or same_word(ABBR.get(led.lower(), led), m):
                continue
            # a telegram is identified by its place in print, so that copies in two ledgers count once
            yield (x['filling'], led.lower()), m, (x['print'], x['at'] // 200), x['callid'], x['date'][0], b['ctx']


def merge_variants(counter):
    """Printed variants of one meaning (line-break hyphens, OCR): group by their letters."""
    groups = []
    for m, n in counter.most_common():
        for g in groups:
            if difflib.SequenceMatcher(None, letters(g[0]), letters(m)).ratio() >= 0.8:
                g[1] += n
                break
        else:
            groups.append([m, n])
    return groups


DISPLAY = {'re enforcements': 'reinforcements', 're enforcement': 'reinforcement', 're enforce': 'reinforce',
           're enforced': 'reinforced', 'fr mont': 'Fremont', 'gun boats': 'gunboats', 'gun boat': 'gunboat',
           'to day': 'today', 'to morrow': 'tomorrow', 'to night': 'tonight'}


def cmd_key(matchfiles):
    """Key table from one or more match files (the same telegrams aligned without and with known code
    words); a place found in both is counted once."""
    mean = collections.defaultdict(collections.Counter)
    tels = collections.defaultdict(lambda: collections.defaultdict(set))
    seen = collections.defaultdict(set)
    literal = collections.Counter()
    done = set()
    first = True
    for mf in matchfiles:
        matches = json.load(open(mf))
        if first:  # how often a word stands unchanged in the print: an ordinary word, not a code word
            for x in matches:
                if x.get('print') and x['share'] >= 0.6:
                    for i, w in enumerate(x['words']):
                        if x['places'].get(str(i), ('absent', []))[0] == 'equal':
                            literal[(x['filling'], w.lower())] += 1
            first = False
        for code, m, tid, callid, month, ctx in candidates(matches):
            if (code, tid, ctx) in done:
                continue
            done.add((code, tid, ctx))
            mean[code][m] += 1
            tels[code][m].add((tid, ctx))
            seen[code].add((callid, month))
    for code in sorted(mean):  # Alvords, rampants: one entry with Alvord, rampant
        base = (code[0], code[1][:-1])
        if code[1].endswith('s') and base in mean:
            mean[base].update(mean[code])
            for m, s in tels[code].items():
                tels[base][m] |= s
            seen[base] |= seen[code]
            literal[base] += literal[code]
            del mean[code]
    rows = []
    for code, c in mean.items():
        groups = merge_variants(c)
        top = groups[0][0]
        like = [s for m, s in tels[code].items()
                if difflib.SequenceMatcher(None, letters(top), letters(m)).ratio() >= 0.8]
        ntel = len({tid for s in like for tid, ctx in s})
        nplace = len({(tid, ctx.split(' [ ] ')[1]) for s in like for tid, ctx in s})
        if literal[code] >= nplace:
            continue
        others = '; '.join('%s (%d)' % (DISPLAY.get(g[0], g[0]), g[1]) for g in groups[1:])
        where = ', '.join('%s months %s' % (cid, '/'.join(str(mo) for mo in sorted(m for c2, m in seen[code] if c2 == cid)))
                          for cid in sorted({c2 for c2, m in seen[code]}))
        rows.append((code[0], code[1], DISPLAY.get(top, top), ntel, nplace, literal[code], others, where))
    rows.sort(key=lambda r: (r[0], -r[3], r[1]))
    print('filling\tcode_word\tmeaning\ttelegrams\tplaces\tsame_word_in_print\tother_printed_words\tledgers')
    for r in rows:
        print('\t'.join(str(x) for x in r))


# ---------------------------------------------------------------- the test

def stem(s):
    s = letters(s)
    for suf in SUFFIX:
        if s.endswith(suf) and len(s) - len(suf) >= 4:
            return s[:-len(suf)]
    return s


CAP = 12  # longest printed span searched for the meaning (first test 12; second test 40)


def agrees(meaning, printed):
    """Does the printed span hold the meaning? Case and inflection ignored; OCR tolerated (ratio 0.8)."""
    if not printed or len(printed) > CAP:
        return False
    m = stem(meaning)
    if m and m in letters(' '.join(printed)):
        return True
    k = len(meaning.split())
    for size in (k, k + 1, max(1, k - 1)):
        for j in range(0, len(printed) - size + 1):
            if difflib.SequenceMatcher(None, letters(meaning), letters(' '.join(printed[j:j + size]))).ratio() >= 0.8:
                return True
    return False


def score(matches, key, min_share=0.6):
    """Over the occurrences of the key's code words in held-out telegrams found in print:
    hit = the print has the key's meaning at that place; literal = the print has the same word;
    other = the print has other words, or none. Returns counts."""
    c = collections.Counter()
    detail = []
    for x in matches:
        if not x.get('print') or x['share'] < min_share:
            continue
        for i, w in enumerate(x['words']):
            code = code_of(w, key, x['filling'])
            if not code:
                continue
            kind, printed = x['places'].get(str(i), ('absent', []))
            if kind == 'equal':
                r = 'literal'
            elif agrees(key[code], printed):
                r = 'hit'
            else:
                r = 'other'
            c[r] += 1
            detail.append((r, code[0], code[1], key[code], ' '.join(printed), x['callid'], x['pages'][0], x['date']))
    return c, detail


def cmd_score(matchfile, keyfile, min_tel=1):
    matches = json.load(open(matchfile))
    key_all = load_key(keyfile, min_tel)
    c, detail = score(matches, key_all)
    n = sum(c.values())
    found, total = sum(1 for x in matches if x.get('print') and x['share'] >= 0.6), len(matches)
    print('held-out telegrams: %d, found in print (share >= 0.6): %d' % (total, found))
    print('key entries used (telegrams >= %d): %d' % (min_tel, len(key_all)))
    print('occurrences of key code words in those telegrams: %d' % n)
    print('  hit %d, print has the same word %d, print has other words or none %d' % (c['hit'], c['literal'], c['other']))
    share = c['hit'] / n if n else 0.0
    print('share agreeing: %.3f' % share)
    rnd = random.Random(1862)
    codes, meanings = list(key_all), list(key_all.values())
    best = 0.0
    for _ in range(100):
        shuffled = meanings[:]
        rnd.shuffle(shuffled)
        cs, _d = score(matches, dict(zip(codes, shuffled)))
        ns = sum(cs.values())
        best = max(best, cs['hit'] / ns if ns else 0.0)
    print('best of 100 keys with the meanings shuffled: %.3f' % best)
    print('bar: share >= 0.85 and share - shuffled >= 0.50 ->', 'MET' if share >= 0.85 and share - best >= 0.5 else 'NOT MET')
    print()
    for d in sorted(detail):
        if d[0] != 'hit':
            print('\t'.join(str(x) for x in d))


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'match':
        cmd_match(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5] if len(sys.argv) > 5 else None)
    elif cmd == 'key':
        cmd_key(sys.argv[2:])
    elif cmd == 'score':
        if len(sys.argv) > 5:
            CAP = int(sys.argv[5])
        cmd_score(sys.argv[2], sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else 1)
    else:
        print(__doc__)
