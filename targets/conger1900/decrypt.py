"""Apply key.tsv (Vigenere, five letters, never restarted) to the telegram of image 262.

The ciphertext is George Lasry's transcription; it is not copied here (INPUTS.md). Paste the 33 groups into a text file.

    python decrypt.py <file>            write decryption.txt
    python decrypt.py <file> --check    compare with decryption.txt
    python decrypt.py <file> --half     find the key on letters 1-82 only and apply it to letters 83-164
"""
import hashlib, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
LETTERS, SHA = 164, 'fa05c0dd7e5df77ce9f1bfdc360b8a4e6f681f5b7d6dda3fe31ae2e538df1470'
KEY = [int(l.split('\t')[2]) for l in (HERE / 'key.tsv').read_text().splitlines()[1:]]
# general English letter frequencies, per cent, a to z
EN = [8.2,1.5,2.8,4.3,12.7,2.2,2.0,6.1,7.0,.15,.77,4.0,2.4,6.7,7.5,1.9,.1,6.0,6.3,9.1,2.8,.98,2.4,.15,2.0,.07]

def plain(c, key):
    return ''.join(chr(97 + (ord(x) - 65 - key[i % 5]) % 26) for i, x in enumerate(c))

def main():
    c = re.sub('[^A-Z]', '', pathlib.Path(sys.argv[1]).read_text())
    if (len(c), hashlib.sha256(c.encode()).hexdigest()) != (LETTERS, SHA):
        sys.exit('the letters differ from the text used here')
    if '--half' in sys.argv:
        key = []
        for j in range(5):
            col = [ord(x) - 65 for x in c[:82][j::5]]
            chi = lambda s: sum((sum((x - s) % 26 == a for x in col) - len(col) * f / 100) ** 2 / (len(col) * f / 100) for a, f in enumerate(EN))
            key.append(min(range(26), key=chi))
        print('key from letters 1-82:', ''.join(chr(65 + k) for k in key))
        print('letters 83-164:', plain(c, key)[82:])
        return
    p = plain(c, KEY)
    text = '# Image 262: unedited output of the key, in groups of five\n' + '\n'.join(' '.join(p[i:i + 5] for i in range(k, min(k + 40, len(p)), 5)) for k in range(0, len(p), 40)) + '\n'
    out = HERE / 'decryption.txt'
    if '--check' in sys.argv:
        same = out.read_text() == text
        print('same' if same else 'DIFFERENT'); sys.exit(not same)
    out.write_text(text)

if __name__ == '__main__':
    main()
