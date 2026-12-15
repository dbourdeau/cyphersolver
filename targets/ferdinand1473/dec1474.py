"""Apply the working 1474 key to the cipher lines (Knn ...) of transcription/d73_transcription.md (first ``` block)."""
import argparse
import re
from pathlib import Path

K = dict(pair.split("=") for pair in """/.=e oo=e 4={a|r} -o-=s 9.=o -+-=s d=a ro=i 6=n q={i|t} lp=m y°=r 2=c +=a tt=m A= o-=t :.=d
3=b 2f:=o 3°=p me=qu A.=l o#=y e=h l=f 7=n 2:=c 7:=n ::=d 4:=l x.=f e~={u|v} o-o=e""".split())

def dec(line, key=K):
    out = []
    for tok in re.findall(r'"[^"]*"|\S+', line):
        if tok.startswith('"'):
            out.append(' ' + tok.strip('"').upper() + ' ')
        elif tok in ('/', '//') and tok not in key:
            out.append(' ')
        else:
            out.append(key.get(tok, '[' + tok + ']'))
    return ''.join(out)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("transcription", type=Path)
    parser.add_argument("--print-test", action="store_true",
                        help="Test // as o and A as l throughout, including counterexamples (see decryption/print_1914.md)")
    args = parser.parse_args()
    key = K | {"//": "o", "A": "l"} if args.print_test else K
    block = re.search(r'```(.*?)```', args.transcription.read_text(), re.S).group(1)
    for line in block.splitlines():
        match = re.match(r'(K\d\d) (.*)', line)
        if match:
            decoded = dec(match.group(2), key)
            print(match.group(1), decoded.rstrip() if args.print_test else decoded)
