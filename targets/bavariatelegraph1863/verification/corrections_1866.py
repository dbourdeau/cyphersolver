"""Published tests again with the three key values corrected from pieces of 1866 (1949 z, 1453 demande, 1917 trouve) and their two consequences:
1258 loses its value (it held 'demandez', now spelt 1453 1949) and 3247 is 'prie' (it held 'priez', now 3247 1949).
Same scripts, same seeds; table.json is not changed."""
import runpy
import mesure
g = {k: v['g'].split() for k, v in mesure.T.items()}
FIX = {'1949': 'z', '1453': 'demande', '1917': 'trouve', '3247': 'prie'}
for x in list(FIX) + ['1951', '1258']:
    print(x, 'frozen:', mesure.tab.get(x, '(no value)'), '| now:', FIX.get(x, {'1951': 'comte'}.get(x, '(no value)')), '| occurs in', {k: s.count(x) for k, s in g.items() if x in s})
mesure.tab.update(FIX)
del mesure.tab['1258']
print('values', len(mesure.tab), '| groups with a value:', {k: sum(x in mesure.tab for x in s) for k, s in g.items()})
p = mesure.T['1704_v404']
print('v404 with the corrected key: %d of %d' % mesure.score(p['g'].split(), mesure.tab, mesure.n(p['clair'])))
runpy.run_path('controles2.py', run_name='__main__')
