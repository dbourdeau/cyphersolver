# After the comparison with 00157R-00158L: 157L too has a period gloss elsewhere, so rule 1 leaves it out as well. Same code, same seed.
src=open('measure_run.py').read().split("run('PRIMARY")[0]
exec(src)
g=[]
for k in('142R','152R'): g+=P[k]+['|']
run('142R+152R, lexicon_v2',g,'lexicon_v2.txt'); run('142R+152R, old lexicon',g,'lexicon_sv_v1.txt')
json.dump(out,open('RESULT_without_157L.json','x'),indent=1); print(out)
