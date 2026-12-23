"""Strict count of reading_maastricht.md -> COUNTS.json. A word is a hole if it has a bracket.
Key alone: words carrying a code word (marked with a degree sign) are also holes, since only the register's clear copy gives them."""
import json
import replay
W = [w for t in replay.reading().values() for w in t.split()]
holes = [w for w in W if '[' in w]; coded = [w for w in W if w.startswith('\u00b0') and '[' not in w]
n = len(W)
out = {'maastricht': {'cipher_words': n, 'code_words': len(coded), 'slips': len(holes),
       'read_with_clear_copy': n - len(holes), 'share_with_clear_copy': round((n - len(holes)) / n, 3),
       'read_by_key_alone': n - len(holes) - len(coded), 'share_by_key_alone': round((n - len(holes) - len(coded)) / n, 3),
       'hole_words': holes, 'code_words_list': coded}}
open(replay.HERE / 'COUNTS.json', 'w', encoding='utf-8', newline='\n').write(json.dumps(out, ensure_ascii=False, indent=1) + '\n')
print(json.dumps(out, ensure_ascii=False, indent=1))
