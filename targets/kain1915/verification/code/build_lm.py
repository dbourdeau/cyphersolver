"""Build the German and French 4-gram models. usage: python3 -E build_lm.py <raw_root> <out_dir>"""
import sys, glob, os, numpy as np
import polysolve as P
raw, out = sys.argv[1], sys.argv[2]
de = sorted(glob.glob(os.path.join(raw, "persia1915_2026-12-12/corpus_de/pg*.txt")))
de = [f for f in de if not f.endswith("pg53662.txt")]  # Hedin, Ein Volk in Waffen: held out for plants
de += [os.path.join(raw, "india_nai_2026-12-12/corpora", f) for f in ("pg2229.txt", "pg22367.txt", "pg6498.txt")]
lm, n = P.build_lm(de, "de"); np.save(os.path.join(out, "lm_de.npy"), lm)
print("de letters", n, [os.path.basename(f) for f in de])
fr = [os.path.join(raw, "india_nai_2026-12-12/corpora/pg17489.txt")]
lm, n = P.build_lm(fr, "fr"); np.save(os.path.join(out, "lm_fr.npy"), lm)
print("fr letters", n)
