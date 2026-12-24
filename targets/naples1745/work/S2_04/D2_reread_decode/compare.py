# compare.py KEY TRANSCRIPTION -> mechanical per-letter measures under a key (no eye judgment):
# units, in_key, not_in_key, flagged lone digits (d!), illegible (??), units inside words that are fully in key AND found in the corpus vocabulary (auto whole-word).
import sys,importlib.util,json
spec=importlib.util.spec_from_file_location('d',sys.argv[4] if len(sys.argv)>4 else 'decode_v1.0.py'); d=importlib.util.module_from_spec(spec); spec.loader.exec_module(d)
spec2=importlib.util.spec_from_file_location('v','vocab_help.py'); v=importlib.util.module_from_spec(spec2); spec2.loader.exec_module(v)
res={}
for h,u in d.parse(sys.argv[2]):
    rec=h[1:6]; n=k=fl=ill=ww=0
    for x in d.words(u):
        if x[0]!='w': continue
        w=x[1]; n+=len(w); k+=sum(1 for c in w if c[1] in d.key); fl+=sum(1 for c in w if '!' in c[1]); ill+=sum(1 for c in w if c[1]=='??')
        if all(c[1] in d.key for c in w) and v.invocab(d.dec(w)): ww+=len(w)
    res[rec]=dict(units=n,in_key=k,not_in_key=n-k,lone=fl,illegible=ill,auto_word=ww)
    print('%s units=%d in_key=%d (%.1f%%) not_in_key=%d [lone d! %d, illegible %d, other %d] auto whole-word=%d (%.1f%%) | lone digits as marks: in_key %d/%d=%.1f%%'%(rec,n,k,100*k/n,n-k,fl,ill,n-k-fl-ill,ww,100*ww/n,k,n-fl,100*k/(n-fl)))
json.dump(res,open(sys.argv[3],'w'),indent=1)
