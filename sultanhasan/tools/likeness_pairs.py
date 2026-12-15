"""Write likeness/pairs/<id>_pair.png (reference crop | model render, same height) for every view in tools/likeness_views.json."""
import json
from PIL import Image
V = json.load(open('tools/likeness_views.json'))['views']
for v in V:
    ref = Image.open(v['ref']).convert('RGB').crop(tuple(v['crop'])); mod = Image.open(f"likeness/pairs/{v['id']}_model.png").convert('RGB')
    H = 700; ref = ref.resize((round(ref.width * H / ref.height), H)); mod = mod.resize((round(mod.width * H / mod.height), H))
    ref.save(f"likeness/pairs/{v['id']}_ref.png")
    out = Image.new('RGB', (ref.width + mod.width + 10, H), (90, 90, 90)); out.paste(ref, (0, 0)); out.paste(mod, (ref.width + 10, 0))
    out.save(f"likeness/pairs/{v['id']}_pair.png"); print('wrote', v['id'] + '_pair.png')
