"""Decode transcription.txt with the rule of the cipher. Usage: python decode.py"""
import pathlib, sys
sys.stdout.reconfigure(encoding='utf-8')
A = 'abcdefghiklmnopqrstvwxyz'                 # 24 letters, v = u/v, y = ij/y
def letter(k, n, alpha=A):
    """Setting k (1-24): the k-th letter has 28, 29, 30, the next one 31, 32, 33 ... round to 97, 98, 99."""
    return alpha[(k - 1 + (n - 28) // 3) % 24] if 28 <= n <= 99 else '#'
if __name__ == '__main__':
    for line in (pathlib.Path(__file__).parent / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if line.startswith('#') or not line.strip(): continue
        g, k, *ns = line.split()
        print(g, ''.join(letter(int(k), int(n.rstrip('?'))) + ('?' if n.endswith('?') else '') for n in ns))
