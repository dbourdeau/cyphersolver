"""Rerun the strict count (and the shuffle control) from the frozen files with the word list wherever it is.
  python3 -I count.py <allwords.txt>            -> decode/variants.py on blind/frozen/merged2.tsv with decode/run6_key.json
  python3 -I count.py <allwords.txt> shuffle    -> decode/solve.py shuffle, 200 permuted keys
The word list (data/allwords.txt of github.com/JorgeDuenasLerin/diccionario-espanol-txt, 93,937 lines, 1,002,776 bytes,
sha256 36c3ad154954b5fcd8e8bff9d29babd0d7cab29adf5bea17438da266edc45ee0) is not committed. The tier-1 lines of the output
are the strict count (148 of 211); its tier-2 'variant spelling' figure was withdrawn after the cold check (COLDCHECK.md)."""
import sys, os, runpy
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, 'decode'))
import solve
solve.LEX = os.path.abspath(sys.argv[1])
T = os.path.join(H, 'blind', 'frozen', 'merged2.tsv'); K = os.path.join(H, 'decode', 'run6_key.json')
if len(sys.argv) > 2 and sys.argv[2] == 'shuffle':
    solve.cmd_shuffle(T, K, 200)
else:
    sys.argv = ['variants.py', T, K]
    runpy.run_path(os.path.join(H, 'decode', 'variants.py'), run_name='__main__')
