"""Read the telegram of image 556 with key.tsv and book_places.tsv.

The ciphertext is George Lasry's transcription; it is not copied here (INPUTS.md). Paste the figures into a text file.

    python decrypt.py <file>            write decryption.txt
    python decrypt.py <file> --check    compare with decryption.txt
"""
import hashlib, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
UNITS, SHA = 56, 'b83176dcc2c1d5916889b5fd9112d7225bb1dd03098805f643318bf23187d376'
rows = lambda f: [l.split('\t') for l in (HERE / f).read_text(encoding='utf-8').splitlines()[1:]]
page = {r[0]: r[1] for r in rows('key.tsv')}
book = {(r[1], r[2]): r[3] for r in rows('book_places.tsv')}
s = re.sub(r'\D', '', pathlib.Path(sys.argv[1]).read_text())
units = [s[i:i + 4] for i in range(0, len(s), 4)]
if (len(units), hashlib.sha256(' '.join(units).encode()).hexdigest()) != (UNITS, SHA):
    sys.exit('the figures differ from the text used here')
words = [book[page[u[:2]], u[2:]] for u in units]
text = '# Image 556: unedited output of the key, one book entry per unit\n' + '\n'.join(' | '.join(words[i:i + 6]) for i in range(0, UNITS, 6)) + '\n'
out = HERE / 'decryption.txt'
if '--check' in sys.argv:
    same = out.read_text(encoding='utf-8') == text
    print('same' if same else 'DIFFERENT'); sys.exit(not same)
out.write_text(text, encoding='utf-8')
