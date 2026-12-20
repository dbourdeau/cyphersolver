# Reader (a): the Bern model as downloaded, line by line. kurrent_exam, Claude Opus 5.5, 18 Dec 2026.
import sys, os, json, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import trocr_common as T
from PIL import Image
lines_dir, out = sys.argv[1], sys.argv[2]
proc, model, dev = T.load()
res = {}
for f in sorted(glob.glob(os.path.join(lines_dir, '*.png'))):
    k = os.path.basename(f)[:-4]
    res[k] = T.read_lines(proc, model, dev, [Image.open(f)])[0]
    print(k, res[k][0][0], flush=True)
json.dump(res, open(out, 'w'), ensure_ascii=False, indent=1)
print(T.mem_report())
