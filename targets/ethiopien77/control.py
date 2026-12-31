"""Scan the Beta masaheft manuscript records for runs of Hebrew letter names (3 or more in a row).
Runs in the Psalm 118 order (alef, bet, gimel ...) are counted apart from runs out of order."""
import os, re, sys, glob
sys.stdout.reconfigure(encoding='utf-8')
root = sys.argv[1]
NAMES = 'አሌፍ ቤት ጋሜል ዳሌጥ ሄ ዋው ዛይ ሔት ጤት ዮድ ካፍ ላሜድ ሜም ኖን ሳምኬት ዔ ፌ ጻዴ ቆፍ ሬስ ሳን ታው'.split()
VAR = {'ጋሜል': ['ገሜል', 'ጋሚል'], 'ዳሌጥ': ['ዳሌት', 'ዳሌዝ'], 'ሬስ': ['ሬሽ', 'ሬሴ'], 'ሳን': ['ሣን', 'ሺን'], 'ቆፍ': ['ቆፋ'], 'ዮድ': ['ዩድ'], 'ሜም': ['ሚም'], 'ኖን': ['ኑን'], 'ሳምኬት': ['ሳምኬክ'], 'ጻዴ': ['ፃዴ', 'ጸዴ'], 'ታው': ['ታዉ'], 'ዋው': ['ዋዉ', 'ዋዌ'], 'ሔት': ['ሄት', 'ኼት'], 'ጤት': ['ቴት'], 'ካፍ': ['ካፌ'], 'ላሜድ': ['ላሚድ', 'ሳሜድ']}
idx = {}
for i, n in enumerate(NAMES):
    idx[n] = i
    for v in VAR.get(n, []):
        idx[v] = i
tok = re.compile(r'[\u1200-\u135A]+')
hits = []
for f in glob.glob(os.path.join(root, '**', '*.xml'), recursive=True):
    try:
        t = open(f, encoding='utf-8').read()
    except Exception:
        continue
    words = tok.findall(re.sub(r'<[^>]+>', ' ', t))
    run = []
    for w in words + ['#']:
        if w in idx:
            run.append(w)
            continue
        if len(run) >= 3:
            seq = [idx[x] for x in run]
            inorder = all(b == a + 1 for a, b in zip(seq, seq[1:]))
            if not inorder:
                hits.append((os.path.basename(f), ' '.join(run)))
        run = []
for h in hits:
    print(*h, sep='\t')
print('runs out of order, 3+ names:', len(hits), file=sys.stderr)
