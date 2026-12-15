"""Apply key.md's sign values to a sign-coded transcription, sign by sign, nothing corrected.
Usage: python decrypt.py <transcription> > <decryption>"""
import sys, re
K = dict(m='а', L='б', N='д', E='е', U='г', f='и', Q='л', x='м', X='н', P='п', T='р', l='у', u='у', z='х',
         h='ц', W='ш', w='ы', Y='ю', c='я', **{'6': 'в', 'b': 'в', '@': 'ж', '3': 'з', '7': 'к', '8': 'о',
         ')': 'с', '+': 'т', '?': '?', '#': '#'})
sys.stdout.reconfigure(encoding='utf-8')
print('# Decryption: key.md applied sign by sign to', sys.argv[1], '(raised signs in parentheses; ? = sign not made out; # = blot)')
for line in open(sys.argv[1], encoding='utf-8'):
    if line.startswith('#') or not line.strip(): continue
    out = []
    for tok in re.findall(r'\^.|.', line.rstrip('\n')):
        out.append(' ' if tok == ' ' else ('(' + K[tok[1]] + ')' if tok[0] == '^' else K[tok]))
    print(''.join(out))
