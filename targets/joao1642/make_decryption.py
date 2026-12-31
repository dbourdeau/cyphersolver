"""Write the decryption files: key.py applied to the transcriptions sign by sign, nothing edited (README Conventions,
16 Nov 2026). Alphabet A shows every value of a homophone as (x/y); alphabet B shows second values from KEY_B_ALT.
Clear text in [brackets] and line labels are copied through. Run from this folder: python make_decryption.py"""
import re
from key import decode, decode_b_all

def lines_of(path, pick):
    for line in open(path, encoding='utf8'):
        line = line.rstrip('\n')
        m = pick(line)
        if m: yield m

def run(src, dst, pick, dec, head):
    out = [f'# {head}', f'# Source: {src}; key: key.py ({dec.__name__}); unedited output, one line per transcription line.']
    for label, text in lines_of(src, pick):
        toks = []
        for t in text.split():
            toks.append(t if t.startswith('[') or t in ('ft', '(+)', '⊕', '|') else dec(t.strip('|?,.;')))
        out.append(f'{label}: ' + ' '.join(toks))
    open(dst, 'w', encoding='utf8', newline='\n').write('\n'.join(out) + '\n')
    print(dst, len(out) - 2, 'lines')

def tagged(line):   # 'L<n>:' lines (letters 44, 49, 56, 153)
    m = re.match(r'^\s*(L\d+b?):\s*(.*)$', line)
    return (m.group(1), m.group(2)) if m else None

run('cipher_l09.txt', 'decryption_l09.txt', lambda l: None if l.startswith('#') or not l.strip() else ('N', l),
    decode, 'Letter 9 (m0020): decryption of the NORMALISED cipher word lists')
# letter 13 (31 Dec 2026): one line per manuscript line; ? (doubtful) dropped, an unread sign (.) shown as *
run('cipher_l13.txt', 'decryption_l13.txt', lambda l: (lambda m: (m.group(1), m.group(2).replace('?', '').replace('.', '*')) if m else None)(
    re.match(r'^([ABCD]\d\d): (.*)$', l)), decode, 'Letter 13 (m0024-m0025): lines A01-C14 and D01-D23')
run('transcription_l44.txt', 'decryption_l44.txt', tagged, decode, 'Letter 44 (m0066)')
run('transcription_l49.txt', 'decryption_l49.txt', tagged, decode, 'Letter 49 (m0068)')
run('transcription_l56.txt', 'decryption_l56.txt', tagged, decode_b_all, 'Letter 56 (m0085), alphabet B')
run('l153_cipher.txt', 'decryption_l153.txt', tagged, decode_b_all, 'Letter 153 (m0157), alphabet B')
