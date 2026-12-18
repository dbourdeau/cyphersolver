"""Optional. Supply a directory containing the five unmodified IA OCR files.
Accept either the original basename or or014901.txt, etc. No network access.
"""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import re
import sys

from audit import COME, vig, distance, omit

VOLUMES = {
    '014702': 'f2669a8d02a3509b776206d5f71ba3e039b4c26e4b6f851d665ed8f32f1f5777',
    '014703': '8364a0c88067c7dd6c87f8f66c1a5a16c72da0f357b3b50585c8a7d24e1fe7bb',
    '014901': 'e764dc4e64831a164469241997490d2733685ffa144c404aa1c072d508332bbc',
    '014902': '834848aeeda9eb159e451a457434c7eab1029e96d26a2e37de8b016285fea24c',
    '015202': 'a39b10244986081d31fc799431e83bc92272067cc84ccffd6d34bab13fd0fc45',
}


def load(folder):
    counts, pairs = Counter(), Counter()
    for code, digest in VOLUMES.items():
        item = f'warofrebellion{code}rootrich'
        source = folder / f'{item}_djvu.txt'
        if not source.exists():
            source = folder / f'or{code}.txt'
        if not source.exists():
            raise FileNotFoundError(f'https://archive.org/download/{item}/{item}_djvu.txt')
        data = source.read_bytes()
        if sha256(data).hexdigest() != digest:
            raise ValueError(f'Check edition or file version for {code}')
        text = re.sub(r'-\s+(?=[a-z])', '', data.decode('utf-8')).upper()
        words = re.findall('[A-Z]+', text)
        counts.update(words)
        pairs.update((a, b) for a, b in zip(words, words[1:]) if len(a) == 6 and len(b) == 4)
        normalized = ' '.join(text.split())
        for phrase in ('EITHER HIM OR THE TRAIN', 'FURLOUGHED BY ORGANIZATIONS', 'ELZEY REPORTS',
                       'ALL THE TROOPS ORDERED EAST', 'BATTERIES FOR STEWART', 'CIPHER OF YESTERDAY ABOUT'):
            print(code, phrase, normalized.count(phrase))
    return counts, pairs


def compare(counts, pairs):
    print(len(counts), 'distinct strings,', len(pairs), 'distinct 6+4 pairs')
    # Test every ten-letter token and every missing letter, independent of geography.
    matches = []
    for w in counts:
        if len(w) == 10:
            ct = vig(w, COME, True, 70)
            for i in range(10):
                if omit(ct, i) == 'GHVHTQAVP':
                    matches.append((w, counts[w], i+1, ct[i]))
    print('17 Mar, one missing cipher sign at fixed offset, all matches', matches)
    for raw in ['EAET', 'PQACE', 'UNLY', 'WWO', 'BATTHRHES', 'MOQTGUMERK', 'PMSHWD', 'LROM',
                'THEJE', 'WIVL', 'CLOQK', 'TQOOPS', 'SHOUKD', 'PORTIRN']:
        scores = sorted((distance(raw, w), -n, w) for w, n in counts.items() if len(raw) == len(w))
        print(raw, 'up to 5 nearest (mismatches, count, text)', [(d, -n, w) for d, n, w in scores[:5]])
    raw = 'STORDSBLTO'
    rows = [(distance(raw, a+b), max(abs(ord(x)-ord(y)) for x,y in zip(raw,a+b)), n, a, b)
            for (a,b),n in pairs.items()]
    print('10 Apr. Differences, largest alphabet step, count, pair')
    print('At most 3 differences', sorted(x for x in rows if x[0] <= 3))
    print('All steps at most 1', sorted(x for x in rows if x[1] <= 1))


def segmentation(counts):
    from audit import COMPLETE, PHASES
    print('Ten-letter types', sum(len(w) == 10 for w in counts))
    # One or two tokens, including one-character OCR tokens.
    for raw in ('JKRGOYQZEMW', 'JKRGOYQZFMW', 'TLGAIIOKGS', 'TIGAIIOKGS', 'TIGHIIOKGS', 'TLGHIIOKGS'):
        print(raw)
        for idx in (range(len(raw)) if len(raw) == 11 else [None]):
            for phase in PHASES:
                w = vig(omit(raw, idx) if idx is not None else raw, COMPLETE, offset=phase)
                for j in range(1, len(w)+1):
                    parts = [w[:j], w[j:]] if j < len(w) else [w]
                    if all(part in counts for part in parts):
                        print('delete', idx+1 if idx is not None else '-', 'phase', phase,
                              [(part, counts[part]) for part in parts])


if __name__ == '__main__':
    counts, pairs = load(Path(sys.argv[1]))
    compare(counts, pairs)
    segmentation(counts)
