"""v4 (09/12 soir) : paires (mot de glose, suite de signes sous lui).
Rattachement mot->rangée = mesure_v2 (inchangé). Dans une rangée, chaque jeton couvert (mesure_v2.covered) va au mot rattaché le plus proche
en x (distance 0 si dans [x0,x1]). Sortie TSV : lettre page cote_rangee mot_norm mot_brut conf accord_v2 x0 x1 jetons.
usage : python3 -I tools/pairs_v4.py [GLOSE_DIR] > cle/v4/PAIRES.tsv"""
import sys, os, glob, csv, collections
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE); import mesure_v2 as M
ALIAS = {'pbar': 'rho', 'k': 'R'}
LETTERS = {'L1': ['v409', 'v410'], 'L2': ['v411', 'v412'], 'L3': ['v415', 'v416'], 'L5': ['v421', 'v422', 'v423'], 'L6': ['v424', 'v425']}
P2L = {p: L for L, ps in LETTERS.items() for p in ps}

def accord_map():
    A = {}
    f = ROOT + '/cle/v3/COMPARE-FABLE-V2.tsv'
    for r in csv.DictReader(open(f), delimiter='\t'):
        A[(r['vue'], int(float(r['x0'])), int(float(r['x1'])))] = (r['accord'], r['conf'], r['conf_v2'])
    return A

def pairs(gd):
    C = sorted(glob.glob(ROOT + '/cle/v2/chiffre/*.tsv')); G = sorted(glob.glob(gd + '/*.tsv'))
    rows = M.load_rows(C, ALIAS)
    # garder le mot brut et conf
    W = []
    for f in G:
        for r in csv.DictReader(open(f), delimiter='\t'):
            if r['type'].strip() != 'glose': continue
            w = M.norm_word(r['mot'])
            if not w: continue
            x0, x1 = sorted((float(r['x_debut']), float(r['x_fin'])))
            W.append({'page': r['page'], 'side': M.side((x0 + x1) / 2), 'x0': x0, 'x1': x1, 'y': float(r['y_centre']), 'w': w,
                      'raw': r['mot'], 'conf': r.get('conf', '')})
    M.assign(rows, W)
    A = accord_map()
    out = []
    for R in rows:
        if not R['words']: continue
        ws = sorted(R['words'], key=lambda w: w['x0'])
        buck = collections.defaultdict(list)
        for t in M.covered(R):
            d = [(0 if w['x0'] <= t[0] <= w['x1'] else min(abs(t[0] - w['x0']), abs(t[0] - w['x1'])), i) for i, w in enumerate(ws)]
            buck[min(d)[1]].append(t)
        for i, w in enumerate(ws):
            acc = A.get((w['page'], int(w['x0']), int(w['x1'])), ('', '', ''))
            out.append((P2L.get(w['page'], '?'), w['page'], f"{R['side']}{R['id']}@{int(R['y'])}", w['w'], w['raw'], w['conf'], acc[0],
                        int(w['x0']), int(w['x1']), ' '.join(t[2] for t in sorted(buck[i]))))
    return out

if __name__ == '__main__':
    gd = sys.argv[1] if len(sys.argv) > 1 else ROOT + '/cle/v3/glose'
    print('lettre\tpage\trangee\tmot\tbrut\tconf\taccord_v2\tx0\tx1\tjetons')
    for p in pairs(gd): print('\t'.join(map(str, p)))
