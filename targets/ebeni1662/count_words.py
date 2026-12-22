"""Strict count: cipher words (from the transcriptions) and holes (words of the reading with a bracket). Writes COUNTS.json."""
import json, re
import replay
rd = replay.reading(); tot = [0, 0]; out = {}
for r in replay.RECS:
    n = len(replay.words(r)); h = [w for w in rd[r].split() if '[' in w]
    out[r] = {'cipher_signs': sum(len(w) for w in replay.words(r)), 'cipher_words': n, 'holes': len(h), 'read_share': round(1 - len(h) / n, 3), 'hole_words': h}
    tot[0] += n; tot[1] += len(h)
out['all'] = {'cipher_words': tot[0], 'holes': tot[1], 'read_share': round(1 - tot[1] / tot[0], 3)}
open('COUNTS.json', 'w', encoding='utf-8').write(json.dumps(out, ensure_ascii=False, indent=1) + '\n'); print(json.dumps(out, ensure_ascii=False, indent=1))
