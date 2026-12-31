#!/usr/bin/env python3
"""Build or verify the bundled Classical Armenian (Grabar) reference corpus.

Source: Agathangelos, *Patmutiwn Hayots* (*History of the Armenians*, 5th c.,
critical edition by G. Ter-Mkrtchyan & S. Kanayants, Tiflis, 1909 — public domain),
hosted on Armenian Wikisource (https://hy.wikisource.org/wiki/Պատմութիւն_Հայոց_(Ագաթանգեղոս)).
Completely disjoint from Matenadaran MS 10853 (1786-1788 Ghunkianos Ashtaraketsi cipher) and Manukyan & Harutyunyan 2018.

Usage:
  python3 build_corpus.py --check      # verify bundled corpus_grabar.txt.gz SHA-256 & stats
  python3 build_corpus.py              # fetch from hy.wikisource.org API and rebuild corpus_grabar.txt.gz
"""
import gzip
import hashlib
import json
import pathlib
import re
import sys
import urllib.parse
import urllib.request

sys.stdout.reconfigure(encoding="utf-8")
H = pathlib.Path(__file__).resolve().parent
OUT = H / "corpus_grabar.txt.gz"

WIKISOURCE_PAGES = [
    "Պատմութիւն Հայոց (Ագաթանգեղոս)/Նախաբան",
    "Պատմութիւն Հայոց (Ագաթանգեղոս)/Վարք եւ պատմութիւն Սրբոյն Գրիգորի",
    "Պատմութիւն Հայոց (Ագաթանգեղոս)/Վարդապետութիւն Սրբոյն Գրիգորի",
    "Պատմութիւն Հայոց (Ագաթանգեղոս)/Դարձ փրկութեան աշխարհիս Հայաստան ընդ ձեռն առն սրբոյ նահատակի",
]

# SHA-256 of the normalized UTF-8 plaintext inside corpus_grabar.txt.gz (populated after build)
EXPECTED_TEXT_SHA256 = "c4a0b84630fcc050a74bf6e6f016940603d83a05142e9932602e898e1062be18"


def clean_wikitext(raw: str) -> str:
    t = re.sub(r"<ref[^>]*>.*?</ref>", " ", raw, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    for _ in range(4):
        t = re.sub(r"\{\{[^{}]*\}\}", " ", t)
    t = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]+)\]\]", r"\1", t)
    t = re.sub(r"[^\u0531-\u0556\u0561-\u0587]+", " ", t)
    t = re.sub(r"\s+", " ", t).strip().lower()
    return t.replace("և", "եւ")


def extract_from_api_json(data: dict) -> str:
    pages = data["query"]["pages"]
    by_title = {}
    for p in pages.values():
        revs = p.get("revisions", [])
        if revs:
            raw = revs[0].get("slots", {}).get("main", {}).get("*", "")
            by_title[p["title"]] = clean_wikitext(raw)
    ordered = [by_title[title] for title in WIKISOURCE_PAGES if title in by_title]
    if len(ordered) != len(WIKISOURCE_PAGES):
        missing = [t for t in WIKISOURCE_PAGES if t not in by_title]
        raise RuntimeError(f"Missing Wikisource pages: {missing}")
    return "\n".join(ordered) + "\n"


def fetch_api_json() -> dict:
    params = urllib.parse.urlencode({
        "action": "query",
        "prop": "revisions",
        "rvprop": "content",
        "rvslots": "main",
        "format": "json",
        "titles": "|".join(WIKISOURCE_PAGES),
    })
    url = f"https://hy.wikisource.org/w/api.php?{params}"
    req = urllib.request.Request(url, headers={"User-Agent": "cyphersolver-ghunkianos1786/1.0 (research)"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))


def write_corpus(text: str) -> str:
    data = text.encode("utf-8")
    digest = hashlib.sha256(data).hexdigest()
    # Deterministic gzip (mtime=0) so rebuilds are byte-reproducible
    with open(OUT, "wb") as raw_fh:
        with gzip.GzipFile(filename="corpus_grabar.txt", mode="wb", fileobj=raw_fh, compresslevel=9, mtime=0) as gz:
            gz.write(data)
    return digest


def check_corpus() -> None:
    if not OUT.exists():
        print(f"ERROR: {OUT} not found; run 'python3 build_corpus.py' to fetch it.", file=sys.stderr)
        sys.exit(1)
    text = gzip.open(OUT, "rt", encoding="utf-8").read()
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    words = len(text.split())
    print(f"corpus_grabar.txt.gz: {len(text)} chars, {words} words, {OUT.stat().st_size} bytes gzipped")
    print(f"plaintext SHA-256: {digest}")
    if EXPECTED_TEXT_SHA256 and digest != EXPECTED_TEXT_SHA256:
        print(f"ERROR: expected SHA-256 {EXPECTED_TEXT_SHA256}, got {digest}", file=sys.stderr)
        sys.exit(1)
    print("CHECK OK: bundled Classical Armenian (Agathangelos) reference corpus verified.")


def main():
    if "--check" in sys.argv:
        check_corpus()
        return
    if "--from-json" in sys.argv:
        idx = sys.argv.index("--from-json")
        data = json.loads(pathlib.Path(sys.argv[idx + 1]).read_text(encoding="utf-8"))
    else:
        data = fetch_api_json()
    text = extract_from_api_json(data)
    digest = write_corpus(text)
    print(f"Wrote {OUT} ({OUT.stat().st_size} bytes): {len(text)} chars, {len(text.split())} words")
    print(f"plaintext SHA-256: {digest}")


if __name__ == "__main__":
    main()
