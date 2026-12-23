# After the run: 134 repeats the glossed leaves 00136L-R and 152L repeats the glossed 00150R (rule 1). Same code, same seed, without them.
src=open('measure_run.py').read().split("run('PRIMARY")[0]
exec(src)
g=[]
for k in('142R','152R','157L'): g+=P[k]+['|']
run('142R+152R+157L, lexicon_v2',g,'lexicon_v2.txt'); run('142R+152R+157L, old lexicon',g,'lexicon_sv_v1.txt')
json.dump(out,open('RESULT_without_duplicates.json','x'),indent=1); print(out)
