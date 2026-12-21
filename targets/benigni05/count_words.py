"""Strict count over the cipher words of the reading (the cipher has no word division). Writes COUNTS.json."""
import json, re, replay
w = [x for t in replay.reading().values() for x in t.split() if re.search(r'[a-zöü]', x.lower())]
h = [x for x in w if '[' in x]
o = {'cipher_signs': sum(len(r) for p in 'HG' for r in replay.runs(p)), 'cipher_words': len(w), 'holes': len(h), 'read_share': round(1 - len(h) / len(w), 3), 'hole_words': h}
open('COUNTS.json', 'w', encoding='utf-8').write(json.dumps(o, ensure_ascii=False, indent=1) + '\n'); print(o)
