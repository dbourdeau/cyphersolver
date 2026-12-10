"""Rerun the frozen decode.py on any machine and check that it reproduces decode_v1.txt.

decode.py was run once, unchanged, on 9 Dec 2026 on a Mac whose /usr/share/dict/words is Webster's Second
(web2, 235,976 entries, SHA-256 be41ad97...bab9). That list differs by machine and is absent on many Linux
systems, so the item 95 word-coverage figures would not reproduce elsewhere. The coverage measure only ever
asks whether a substring of a decoded string is in the list, so the 1,281 entries it actually found in that run
(words_used.txt, made by recording every successful lookup) give exactly the same figures.
This script leaves decode.py untouched: it checks its SHA-256, reads its text, points the one word-list path
at words_used.txt, runs it in memory and compares the output with decode_v1.txt byte for byte.

Run from any directory: python3 replay_decode.py"""
import hashlib, io, contextlib
from pathlib import Path
HERE = Path(__file__).resolve().parent
DECODE_SHA256 = '51b0e5538dabf0bbd1a1fad2133005fa3ca40ca6b3ac872cb7dba08183ce3cd4'
src_bytes = (HERE / 'decode.py').read_bytes()
assert hashlib.sha256(src_bytes).hexdigest() == DECODE_SHA256, 'decode.py is not the file that was run'
src = src_bytes.decode('utf-8')
old = "Path('/usr/share/dict/words')"
assert src.count(old) == 1
src = src.replace(old, "Path(%r)" % (HERE / 'words_used.txt').as_posix())
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    exec(compile(src, 'decode.py', 'exec'), {'__file__': str(HERE / 'decode.py'), '__name__': '__main__'})
stored = (HERE / 'decode_v1.txt').read_text(encoding='utf-8')
print('decode.py replayed with words_used.txt:', 'identical to decode_v1.txt' if buf.getvalue() == stored else 'DIFFERS')
assert buf.getvalue() == stored
