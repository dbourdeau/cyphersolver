"""Strict count per letter: cipher words of the transcription, and holes (words of the reading with a bracket). Writes COUNTS.json."""
import json
import replay
out = {}
for d in replay.DOCS:
    W = replay.words(d); h = [x for x in replay.reading()[d].split() if '[' in x]
    out[d] = {'cipher_letters': sum(len(s) for w in W for s, _ in w), 'cipher_words': len(W), 'holes': len(h), 'read': len(W) - len(h), 'read_share': round(1 - len(h) / len(W), 3), 'hole_words': h}
with open(replay.HERE / 'COUNTS.json', 'w', encoding='utf-8', newline='\n') as f: f.write(json.dumps(out, ensure_ascii=False, indent=1) + '\n')
print(json.dumps({d: {k: v for k, v in o.items() if k != 'hole_words'} for d, o in out.items()}, ensure_ascii=False))
