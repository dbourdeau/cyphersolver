"""Self-contained, non-circular shuffle control for Catalogue 11062.
Scores decoded Italian cipher groups using an independent 16th-century Italian
character-bigram model (160 top bigrams; zero hardcoded 11062 answer words and
zero external file dependencies) against 2,000 line-wise shuffles of the key.
"""
import os, re, random

HERE = os.path.dirname(os.path.abspath(__file__))
ROM = {'I':1,'II':2,'III':3,'IV':4,'V':5,'VI':6,'VII':7,'VIII':8,'IX':9,'X':10}
FLOOR = -6.317
IT_BG = {'er': -1.647, 'en': -1.71, 'on': -1.811, 'in': -1.83, 're': -1.84, 'di': -1.861, 'es': -1.867, 'de': -1.868, 'an': -1.878, 'el': -1.922, 'te': -1.925, 'ch': -1.936, 'al': -1.953, 'co': -1.965, 'ra': -1.967, 'ar': -1.967, 'no': -1.975, 'ne': -2.0, 'li': -2.004, 'ri': -2.01, 'to': -2.014, 'ti': -2.015, 'or': -2.025, 'si': -2.031, 'ie': -2.032, 'ta': -2.032, 'nt': -2.034, 'nd': -2.045, 'ia': -2.049, 'se': -2.052, 'ic': -2.061, 'at': -2.067, 'ed': -2.071, 'la': -2.075, 'he': -2.081, 'is': -2.108, 'io': -2.122, 'st': -2.13, 'le': -2.134, 'ei': -2.144, 'll': -2.147, 'it': -2.15, 'ec': -2.16, 'ro': -2.166, 'os': -2.178, 'ol': -2.186, 'et': -2.188, 'il': -2.193, 'pe': -2.195, 'ni': -2.196, 'ac': -2.202, 'ss': -2.21, 'na': -2.22, 'tt': -2.22, 'as': -2.225, 'ci': -2.234, 'me': -2.241, 'un': -2.245, 'ma': -2.251, 'od': -2.252, 'ad': -2.256, 'da': -2.278, 've': -2.28, 'qu': -2.282, 'om': -2.284, 'ca': -2.306, 'lo': -2.311, 'tr': -2.316, 'pr': -2.32, 'ap': -2.324, 'po': -2.325, 'ea': -2.327, 'oc': -2.328, 'em': -2.334, 'sa': -2.344, 'sc': -2.344, 'do': -2.348, 'im': -2.348, 'so': -2.35, 'id': -2.357, 'ge': -2.363, 'op': -2.364, 'ep': -2.374, 'ip': -2.4, 'pa': -2.402, 'be': -2.403, 'ns': -2.406, 'am': -2.414, 'ue': -2.415, 'ee': -2.416, 'rt': -2.418, 'eg': -2.419, 'ig': -2.427, 'nc': -2.438, 'ua': -2.445, 'oe': -2.453, 'mi': -2.455, 'oi': -2.459, 'gi': -2.463, 'av': -2.467, 'lt': -2.485, 'mo': -2.491, 'ce': -2.496, 'ae': -2.496, 'ir': -2.498, 'oa': -2.5, 'ng': -2.506, 'rd': -2.52, 'ag': -2.522, 'ut': -2.53, 'vi': -2.531, 'pi': -2.541, 'if': -2.547, 'va': -2.547, 'au': -2.554, 'ai': -2.558, 'vo': -2.561, 'iu': -2.563, 'gl': -2.567, 'ii': -2.568, 'rs': -2.57, 'su': -2.57, 'ur': -2.579, 'tu': -2.58, 'ov': -2.582, 'nn': -2.582, 'fa': -2.586, 'ot': -2.592, 'hi': -2.596, 'ev': -2.599, 'fi': -2.603, 'us': -2.612, 'og': -2.614, 'ef': -2.618, 'uo': -2.63, 'iv': -2.647, 'cc': -2.653, 'fe': -2.667, 'eb': -2.686, 'rc': -2.694, 'rl': -2.702, 'aa': -2.704, 'gn': -2.706, 'ha': -2.712, 'nz': -2.713, 'ui': -2.714, 'mp': -2.715, 'zi': -2.736, 'rr': -2.752, 'nu': -2.758, 'sp': -2.76, 'lc': -2.767, 'rn': -2.773, 'rm': -2.784, 'ru': -2.787, 'ab': -2.79, 'eh': -2.79, 'bi': -2.791, 'of': -2.792, 'fr': -2.792}

def load_key_lines():
    lines = {}
    with open(os.path.join(HERE, 'key.tsv'), encoding='utf-8') as f:
        for row in f:
            row = row.strip()
            if not row or row.startswith('cipher'):
                continue
            u, ch = row.split('\t')[:2]
            _, ln, pos = u.split('.')
            lines.setdefault(int(ln), []).append(ch)
    return lines

def load_groups():
    groups = []
    cur = None
    with open(os.path.join(HERE, 'transcription.txt'), encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('#') or line.startswith('['):
                continue
            gid, rest = line.split(None, 1)
            rest = re.sub(r',?\s*etc\.?$', '', rest).strip()
            toks = [t for t in re.split(r'[.\s]+', rest) if t]
            seq = []
            for t in toks:
                if t in ROM:
                    cur = ROM[t]
                elif t.isdigit():
                    seq.append((cur, int(t)))
            groups.append((gid, seq))
    return groups

def bigram_score(lmap, groups):
    tot_sc = 0.0
    n_bg = 0
    for _, seq in groups:
        w = ''.join(lmap[ln][pos-1] for ln, pos in seq).lower()
        for i in range(len(w) - 1):
            tot_sc += IT_BG.get(w[i:i+2], FLOOR)
            n_bg += 1
    return tot_sc / max(1, n_bg)

def main():
    lines = load_key_lines()
    groups = load_groups()
    real_sc = bigram_score(lines, groups)
    rng = random.Random(11062)
    shufs = []
    for _ in range(2000):
        smap = {}
        for ln, arr in lines.items():
            p = list(arr)
            rng.shuffle(p)
            smap[ln] = p
        shufs.append(bigram_score(smap, groups))
    mean_s = sum(shufs) / len(shufs)
    std_s = (sum((x - mean_s)**2 for x in shufs) / len(shufs)) ** 0.5
    z = (real_sc - mean_s) / std_s if std_s else 0.0
    above = sum(1 for x in shufs if x >= real_sc)
    print(f'Real Italian bigram score (26 groups, 91 bigrams): {real_sc:.4f}')
    print(f'2000 line-wise shuffles: mean={mean_s:.4f}, max={max(shufs):.4f}, std={std_s:.4f}')
    print(f'z-score: {z:+.2f} | shuffles >= real: {above}/2000 (p < {(above+1)/2001:.5f})')

if __name__ == '__main__':
    main()
