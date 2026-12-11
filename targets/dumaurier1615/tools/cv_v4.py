"""CV v4 (09/12 soir) : laisser-une-lettre-dehors, 3 scores :
 - FIXE  = tools/mesure_v2.py tel quel (règle protocolaire, glose triée par y brut de chaque mot) ;
 - LIGNE = même LCS/décodé mais glose remise en ordre de lecture (mots regroupés en lignes à ±25 px, puis x) — INDICATIF ;
 - LOCAL = LCS rangée par rangée (jetons couverts vs mots rattachés à la rangée) — INDICATIF.
Témoins : 200 permutations (mesure_v2.witnesses) pour FIXE et LIGNE.
usage : python3 -I tools/cv_v4.py v3|v4"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import mesure_v2 as M, align_v4 as A4


def gl_lines(words, pages, tol=25):
    po = {p: i for i, p in enumerate(pages)}
    ws = sorted(words, key=lambda w: (po[w['page']], 0 if w['side'] == 'G' else 1, w['y']))
    lines, cur = [], []
    for w in ws:
        if cur and (w['page'], w['side']) == (cur[-1]['page'], cur[-1]['side']) and abs(w['y'] - sum(c['y'] for c in cur) / len(cur)) <= tol:
            cur.append(w)
        else:
            if cur: lines.append(cur)
            cur = [w]
    if cur: lines.append(cur)
    return ''.join(w['w'] for l in lines for w in sorted(l, key=lambda w: w['x0']))


def local(K, B):
    tl = td = 0
    for R in B['rows']:
        d = ''.join(K.get(t[2], '') for t in M.covered(R))
        g = ''.join(w['w'] for w in sorted(R['words'], key=lambda w: w['x0']))
        tl += M.lcs(d, g); td += len(d)
    return tl / max(td, 1)


def trainer(which):
    if which == 'v3':
        import align_v3, align_v2 as A2
        A2.ALIAS.update({'pbar': 'rho', 'k': 'R'})
        return lambda pages_list: A2.key_of(A2.train([r for p in pages_list for r in A2.rows_of(p)[0]]))
    return lambda pages_list: A4.key_of(A4.train([r for p in pages_list for r in A4.rows_of(p)]))


def run(which, out=sys.stdout):
    T = trainer(which); agg = {'F': [0, 0], 'L': [0, 0]}
    for L, pages in A4.LETTERS.items():
        K = T([p for L2, p in A4.LETTERS.items() if L2 != L])
        B = A4.build(pages); g2 = gl_lines(B['words'], pages)
        sF, _, nd = M.score(K, B['toks'], B['gl']); WF = M.witnesses(K, B['toks'], B['gl'])
        sL, _, _ = M.score(K, B['toks'], g2); WL = M.witnesses(K, B['toks'], g2)
        agg['F'][0] += sF * nd; agg['L'][0] += sL * nd; agg['F'][1] += nd; agg['L'][1] += nd
        print(f'{which} {L}: car_dec={nd} car_glose={len(B["gl"])} | FIXE S={sF:.3f} tém.max={max(WF):.3f} marge={sF-max(WF):+.3f} '
              f'| LIGNE S={sL:.3f} tém.max={max(WL):.3f} marge={sL-max(WL):+.3f} | LOCAL {local(K, B):.3f} | clé={len(K)}', file=out)
    print(f'{which} poolée : FIXE {agg["F"][0]/agg["F"][1]:.3f} · LIGNE {agg["L"][0]/agg["L"][1]:.3f}', file=out)


if __name__ == '__main__':
    run(sys.argv[1] if len(sys.argv) > 1 else 'v4')
