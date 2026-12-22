"""Strict count over the words of the reading; a word with a bracket is a hole. Writes COUNTS.json."""
import json, re, replay
w = [x for p in ('P3', 'P1') for x in replay.reading()[p].split()]
kind = lambda x: 'sure' if '[' not in x else 'unresolved' if x in ('[?eais]', '[?on]') else 'probable' if x.startswith('[?') else 'code word without a value' if re.search(r'\[\d+\]', x) else 'letter not given by the key, or key value used once'
c = {}
for x in w: c[kind(x)] = c.get(kind(x), 0) + 1
n = len(w); code = c['code word without a value']; own = sum(x.strip('.,;:').lower() in ('az', 'azt', 'hogy') for x in w)
o = {'words': n, **c, 'holes': n - c['sure'], 'read_share': round(c['sure'] / n, 3), 'sure_words_resting_on_codes_32_and_38': own,
     'words_written_in_letters': n - code - own, 'sure_among_them': c['sure'] - own}
(replay.HERE / 'COUNTS.json').write_text(json.dumps(o, ensure_ascii=False, indent=1) + '\n', encoding='utf-8'); print(o)
