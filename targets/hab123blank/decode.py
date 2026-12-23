"""Deterministic decoder for HAB Cod. Guelf. 123 Blank. System 2 cipher (catalogue #3807).

Reads key_extended.tsv (cipher -> plain) and decodes transcription_59v.txt and transcription_98_100.txt
into unedited decryption_59v.txt and decryption_98_100.txt. Clear Latin/German context enclosed
in {...} is passed through unchanged; comment lines (#) and blank lines are preserved.

Stdlib only. Run from targets/hab123blank/:
    python -I decode.py
    python -I decode.py --check
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CLEAR_RE = re.compile(r'(\{[^}]*\}|\[[^\]]*\])')


def load_key(path: Path) -> dict[str, str]:
    key: dict[str, str] = {}
    lines = path.read_text(encoding='utf-8').splitlines()
    for row in lines[1:]:
        if not row.strip() or row.startswith('#'):
            continue
        parts = row.split('\t')
        if len(parts) >= 2:
            key[parts[0]] = parts[1]
    return key


def decode_line(line: str, key: dict[str, str]) -> str:
    if not line.strip() or line.startswith('#'):
        return line
    out: list[str] = []
    pos = 0
    for m in CLEAR_RE.finditer(line):
        seg = line[pos:m.start()]
        out.append(''.join(key.get(ch, ch) for ch in seg))
        out.append(m.group(0))
        pos = m.end()
    out.append(''.join(key.get(ch, ch) for ch in line[pos:]))
    return ''.join(out)


def decode_file(in_name: str, out_name: str, key: dict[str, str], check: bool) -> bool:
    src = HERE / in_name
    dst = HERE / out_name
    lines = src.read_text(encoding='utf-8').splitlines()
    rendered = '\n'.join(decode_line(l, key) for l in lines) + '\n'
    if check:
        existing = dst.read_text(encoding='utf-8') if dst.exists() else None
        ok = (existing == rendered)
        print(f'{out_name}: {"MATCH" if ok else "DIFF"}')
        return ok
    dst.write_text(rendered, encoding='utf-8', newline='\n')
    n_tok = sum(
        len(CLEAR_RE.sub(' ', l).split())
        for l in lines if l.strip() and not l.startswith('#')
    )
    print(f'wrote {out_name} ({n_tok} cipher tokens across {len(lines)} lines)')
    return True


def main() -> int:
    check = '--check' in sys.argv
    key = load_key(HERE / 'key_extended.tsv')
    ok1 = decode_file('transcription_59v.txt', 'decryption_59v.txt', key, check)
    ok2 = decode_file('transcription_98_100.txt', 'decryption_98_100.txt', key, check)
    return 0 if (ok1 and ok2) else 1


if __name__ == '__main__':
    raise SystemExit(main())
