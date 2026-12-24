"""Decrypt targets/sloan1883/transcription.txt using targets/sloan1883/key.tsv."""
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent


def load_key(path: Path) -> dict[str, str]:
    key = {}
    for line in path.read_text(encoding='utf-8').splitlines()[1:]:
        if not line.strip():
            continue
        parts = line.split('\t')
        key[parts[0]] = parts[1]
    return key


def load_words(path: Path) -> list[tuple[str, list[str]]]:
    words = []
    for line in path.read_text(encoding='utf-8').splitlines():
        if line.startswith('W') and ':' in line:
            label, rhs = line.split(':', 1)
            words.append((label.strip(), rhs.strip().split()))
    return words


def main() -> None:
    key = load_key(HERE / 'key.tsv')
    words = load_words(HERE / 'transcription.txt')
    total_signs = 0
    for label, toks in words:
        plain = ''.join(key[t] for t in toks)
        total_signs += len(toks)
        print(f'{label}: {" ".join(toks)} -> {plain}')
    print(f'\nSummary: {len(words)}/{len(words)} words, {total_signs}/{total_signs} signs decoded.')


if __name__ == '__main__':
    main()
