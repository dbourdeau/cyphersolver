"""Apply key.tsv to transcription.txt (times1874kate): Vigenere, key KIDNABUDJA, restarted at each sentence.

Usage: python targets/times1874kate/decode.py
Written for this repository in the PR review of #2564 (17 Dec 2026), from the issue text. Prints the unedited output, the
contributor's proposed English and the letters that differ. Whether to restart at line breaks (no) and at which full stops
(all of them, "Bt." included) is the contributor's rule. Sentences 1-3 have 20, 20 and 30 letters, multiples of the key length, so a restart
there cannot be tested; without any restart the key fails after sentence 4 (21 letters), so the restarts after "safe." and after "discretion." are needed.
"""
import pathlib, re
here = pathlib.Path(__file__).parent
KEY = 'KIDNABUDJA'
PROPOSED = ("I wrote you to Pump Court. Want very much to see you. Please write to twenty Sth Molton St. "
            "Letter will be quite safe. You may trust my discretion. Give me some Address.")


def decode(text, restart=True):
    out, i = [], 0
    for ch in text:
        if ch.isalpha():
            out.append(chr((ord(ch.upper()) - 65 - (ord(KEY[i % len(KEY)]) - 65)) % 26 + 65).lower())
            i += 1
        else:
            out.append(ch)
            if ch == '.' and restart:
                i = 0
    return ''.join(out)


lines = [l.split(None, 1)[1] for l in (here / 'transcription.txt').read_text(encoding='utf-8').splitlines()
         if re.match(r'\d\s', l)]
cipher = ' '.join(lines).replace('- ', '')          # join the hyphenated break (qitwun- / tswq)
plain = decode(cipher)
print(plain)
a = re.sub(r'[^a-z]', '', plain)
b = re.sub(r'[^a-z]', '', PROPOSED.lower())
diff = [(i + 1, x, y) for i, (x, y) in enumerate(zip(a, b)) if x != y]
print(len(a), 'letters;', len(a) - len(diff), 'equal to the proposed English;', 'differ (position, output, proposed):', diff)
print('no restarts:', decode(cipher, restart=False))
