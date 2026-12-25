"""POST HOC (non décisif, après la mesure) : sensibilité au dictionnaire. K1' + ancien dictionnaire de Daniel (mesure/sorties/dictionnaire.txt) sur P0007 ;
dictionnaire propre sans les entrées tronquées par une coupure de fin de ligne n'est PAS recalculé (ce serait régler après coup)."""
import sys, json
sys.path.insert(0, '/Users/bdudout/Documents/cypher/dechiffrements-europe/malcolm-1810-ior-ps-9-67-88/replication-P0007/scripts')
import mlib
K1p = {int(k): v for k, v in json.load(open(mlib.REP + '/sorties/K1prime.json'))['map'].items()}
K1 = {int(k): v for k, v in json.load(open(mlib.MES + '/sorties/K1.json'))['map'].items()}
Dold = mlib.load_dict(mlib.MES + '/sorties/dictionnaire.txt')
Dnew = mlib.load_dict()
for r in 'AB':
    ws = [w for w, l in mlib.cipher_words('P0007', r)]
    for kn, k in (("K1'", K1p), ('K1 (premier agent, appris AVEC P0007)', K1)):
        for dn, D in (('dico propre', Dnew), ('ancien dico Daniel', Dold)):
            h, n, det = mlib.score_words(ws, k, D)
            print(r, kn, dn, '%.3f (%d/%d)' % (h / n, h, n))
