"""Apply key.tsv to the five telegrams.

The ciphertexts, transcription_<image>.txt, are George Lasry's transcriptions (sources in INPUTS.md).
decryption_<image>.txt is the unedited output of the key.

Rule: plain letter = the letter 1, 7, 3, 8 places (in turn) before the cipher letter in the order of key.tsv, cyclically.
The turn starts again after each run of clear words. SKIPS: in image 650 the turn jumps ahead at three letters
(counted from 1); no letter of the text is missing there.

    python decrypt.py            check each transcription against its fingerprint and write decryption_<image>.txt
    python decrypt.py --check    compare with the files in the folder instead
"""
import hashlib, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
ROWS = [l.split('\t') for l in (HERE / 'key.tsv').read_text(encoding='utf-8').split('\n')[1:] if l]
PLAIN = ''.join(r[0] for r in ROWS)
CIPHER = ''.join(r[1] for r in ROWS)
SHIFTS = (1, 7, 3, 8)
SKIPS = {'650': {16: 1, 71: 1, 181: 2}}          # letter number: places the turn jumps ahead before it
IMAGES = ('627', '650', '669', '675', '684')
# letters of each telegram, and the SHA-256 of these letters run together with one | where clear words stand between them
FINGERPRINTS = {
    '627': (196, '9092b4a8b29ddae54d3f8d536bd3b6df2e3dfed7bf3304e608fcb90b9c4c71b3'),
    '650': (258, 'befa66eba99a41310b4f209c0528b1395fb5d7da0394a99e3b77cb1b0fb7d4af'),
    '669': (349, '8a58bc6a9df5649759ec1978dd63890d5ca8332b667b095fde0db2eb95dc6465'),
    '675': (359, 'dc408fd45140da8f070770f5cf52f8b6583d4fa29779d5e3b52888f7d5a8f679'),
    '684': (222, 'f8b0d37c8d0712dc50883e7407e58fdabfac92c39b5aea470324fdeaba5e2ec8'),
}


def runs(image):
    """Lines of the transcription as lists of ('clear', words) and ('cipher', group)."""
    for line in (HERE / f'transcription_{image}.txt').read_text(encoding='utf-8').splitlines():
        if line.startswith('#'): continue
        yield [('clear', m.group(1)) if m.group(1) else ('cipher', m.group(2))
               for m in re.finditer(r'«([^»]*)»|([a-z]+)', line)]


def matches(image):
    """Does the transcription have the expected letters, with the clear words in the right places?"""
    text = ''.join('|' if kind == 'clear' else t for line in runs(image) for kind, t in line)
    text = re.sub(r'\|+', '|', text).strip('|')
    return (len(text.replace('|', '')), hashlib.sha256(text.encode()).hexdigest()) == FINGERPRINTS[image]


def decrypt(image, shifts=SHIFTS, skips=True):
    """Same lines, cipher groups replaced by the key's output."""
    turn = n = 0
    skip = SKIPS.get(image, {}) if skips else {}
    out = []
    for line in runs(image):
        row = []
        for kind, text in line:
            if kind == 'clear':
                turn = 0
                row.append('«' + text + '»')
                continue
            plain = ''
            for c in text:
                n += 1
                turn += skip.get(n, 0)
                plain += PLAIN[(CIPHER.index(c) - shifts[turn % 4]) % 26]
                turn += 1
            row.append(plain)
        out.append(' '.join(row))
    return out


def main():
    bad = 0
    for image in IMAGES:
        if not matches(image):
            print(image, 'the transcription differs from the text used here'); bad += 1; continue
        text = f'# Image {image}: unedited output of the key, line by line against transcription_{image}.txt\n' + '\n'.join(decrypt(image)) + '\n'
        path = HERE / f'decryption_{image}.txt'
        if '--check' in sys.argv:
            same = path.read_text(encoding='utf-8') == text
            bad += not same
            print(image, 'same' if same else 'DIFFERENT')
        else:
            path.write_text(text, encoding='utf-8')
    sys.exit(bool(bad))


if __name__ == '__main__':
    main()
