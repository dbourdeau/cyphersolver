"""Word-pattern solver for P.Vindob. A.P. 11016 secret lines.
Groups are sign-class sequences (right-to-left reading order). A group flagged
'partial' may have lost signs at its start (broken right edge): it must match the END of a word.
Monoalphabetic: one class -> one letter. Distinct classes may share a letter (homophones) with a penalty.
"""
import re, sys, math, collections, itertools
sys.stdout.reconfigure(encoding='utf-8')
D = 'corp/'  # quran.txt (Tanzil simple-clean) and ar50k.txt (hermitdave FrequencyWords 2018); not committed

def norm(w):
    w = re.sub('[\u064B-\u065F\u0670\u0640]', '', w)
    w = re.sub('[أإآٱ]', 'ا', w)
    w = w.replace('ة', 'ه').replace('ى', 'ي').replace('ؤ', 'و').replace('ئ', 'ي').replace('ء', '')
    return w

freq = collections.Counter()
for line in open(D + 'ar50k.txt', encoding='utf-8'):
    p = line.split()
    if len(p) == 2 and re.fullmatch('[\u0621-\u064A]+', p[0]):
        freq[norm(p[0])] += int(p[1]) / 50.0
q = collections.Counter()
for line in open(D + 'quran.txt', encoding='utf-8'):
    parts = line.strip().split('|')
    if len(parts) == 3:
        for w in parts[2].split():
            q[norm(w)] += 1
for w, c in q.items():
    freq[w] += c * 200
FORMULAS = """بسم الله الرحمن الرحيم اكرمك الله وابقاك اطال الله بقاءك وادام عزك وكرامتك واتم نعمته عليك
جعلت فداك كتبت اليك عافاك الله حفظك الله والسلام عليك ورحمة الله وبركاته اما بعد فاني احمد اليك الله الذي لا اله الا هو
واساله ان يصلي على محمد عبده ورسوله اعزك الله وامتع بك ابقاك الله اكرمك اسعدك الله ورحمه الله كتابي اليك
وانا ومن قبلي في عافيه والحمد لله رب العالمين فرايك في ذلك موفقا ان شاء الله وصلى الله على محمد النبي وسلم
تسليما سالتك ان تعلمني خبرك وحالك وما تحتاج اليه فاني احب ذلك ان شاء الله تعالى وقد بلغني كتابك فسررت به
فانظر في امري ارسل الي القمح والشعير والدنانير الدينار الثمن العشر الخراج الجزيه الفدان الارض الزرع زروعك تلاك
وانت بحمد الله في خير وعافيه"""
for w in FORMULAS.split():
    freq[norm(w)] += 300000

words = [w for w, c in freq.items() if c >= 3 and 1 <= len(w) <= 10]
logf = {w: math.log(freq[w]) for w in words}
by_len = collections.defaultdict(list)
for w in words:
    by_len[len(w)].append(w)
# suffix index for partial groups: any word with len >= group len
print('vocab', len(words), file=sys.stderr)

def pattern_ok(g, w, mp, inv, homo):
    m = dict(mp)
    newh = 0
    for s, ch in zip(g, w):
        if s == '*':
            continue
        if s in m:
            if m[s] != ch:
                return None
        else:
            m[s] = ch
    # homophone count
    rev = collections.defaultdict(set)
    for s, ch in m.items():
        rev[ch].add(s)
    h = sum(len(v) - 1 for v in rev.values())
    if h > homo:
        return None
    return m, h

def candidates(g, partial):
    L = len(g)
    if not partial:
        return [(w, w) for w in by_len[L]]
    out = []
    for n in range(L, min(L + 4, 11)):
        for w in by_len[n]:
            out.append((w, w[-L:]))
    return out

def solve(groups, fixed=None, homo=2, beam=4000, top=15):
    fixed = fixed or {}
    # order: longest/most constrained first
    order = sorted(range(len(groups)), key=lambda i: -len(groups[i][0]))
    states = [(0.0, dict(fixed), {})]
    cand_cache = {}
    for i in order:
        g, partial = groups[i]
        if i not in cand_cache:
            cand_cache[i] = candidates(g, partial)
        new = []
        for sc, mp, ass in states:
            for w, tail in cand_cache[i]:
                r = pattern_ok(g, tail, mp, None, homo)
                if r is None:
                    continue
                m2, h = r
                a2 = dict(ass); a2[i] = w
                new.append((sc + logf[w] - 4.0 * h - (2.0 if partial and len(w) > len(g) else 0), m2, a2))
        # dedupe by mapping
        new.sort(key=lambda x: -x[0])
        seen = set(); st = []
        for x in new:
            k = tuple(sorted(x[1].items()))
            if k in seen:
                continue
            seen.add(k); st.append(x)
            if len(st) >= beam:
                break
        states = st
        if not states:
            print('dead at group', i, groups[i], file=sys.stderr)
            return []
    return states[:top]

if __name__ == '__main__':
    pass
