"""Adapter for docs/_replay.py: key.txt applied to transcription.txt, against reading.md, section by section.

The decode rule is decrypt.py's (its parse() is used as it stands): Vigenère over a=1 ... z=26, period 6, plain =
cipher - shift, the key running through the letters and starting again at the first place at the head of each section
(img1.A, img1.B, img1.C, img2). The shifts are read from key.txt. [om] (a letter Burr left out) moves the key and gives
nothing; [key -1] moves it back one place; a number written with '?' is deciphered as transcribed. The runs follow
reading.md: "1" = img1.A, "2" = img1.B then img1.C, "3" = img2. In reading.md `word[?]` is the file's own mark for a
word read against a number that disagrees with the key (taken as a marked word), [x] a marked letter, {..} the unread
group (a hole for each of its numbers). The cipher divides words, so words are counted over cipher words.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.txt', 'transcription': 'transcription.txt', 'reading': 'reading.md'}
RUN = {'img1.A': '1', 'img1.B': '2', 'img1.C': '2', 'img2': '3'}


def _shifts():
    for line in open(os.path.join(HERE, 'key.txt'), encoding='utf8'):
        m = re.match(r'# shift\s+([\d\s]+)$', line)
        if m:
            return [int(x) for x in m.group(1).split()]
    raise ValueError('no shift line in key.txt')


def _parse():
    sys.path.insert(0, HERE)
    try:
        import importlib.util
        spec = importlib.util.spec_from_file_location('burr1808_decrypt', os.path.join(HERE, 'decrypt.py'))
        mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    finally:
        sys.path.remove(HERE)
    return mod.parse()


def mechanical():
    shifts, out = _shifts(), []
    for sec, lines in _parse().items():
        k, words = 0, []
        for _, ws in lines:
            for w in ws:
                if w == 'K-1':
                    k -= 1; continue
                word = []
                for n in w:
                    if n is not None:
                        word.append((str(n), chr(97 + (n - 1 - shifts[k % len(shifts)]) % 26)))
                    k += 1
                words.append(word)
        if out and out[-1][0] == RUN[sec]:
            out[-1][1].extend(words)
        else:
            out.append((RUN[sec], words))
    return out


def reading():
    out, label = {}, None
    for line in open(os.path.join(HERE, 'reading.md'), encoding='utf8'):
        line = line.rstrip('\r\n')
        m = re.match(r'## (\d)\.', line)
        if m:
            label = m.group(1); continue
        if line.startswith('---'):
            break
        if label is None:
            continue
        line = re.sub(r'\{([^}]*)\}', lambda x: ' ' + '#' * len(re.findall(r'\d+', x.group(1))) + ' ', line)
        line = re.sub(r"([\w']+)\[\?\]", r'[\1]', line)
        out[label] = out.get(label, '') + ' ' + line
    return out
