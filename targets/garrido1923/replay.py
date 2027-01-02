"""Replay garrido1923 keys against p. 5 (O-Y-Y-A) and pp. 21-24 (O-Y-Y-Y)."""
from __future__ import annotations

import pathlib

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY: dict[str, list[str]] = {}
SOURCES = {
    "key": "key.tsv",
    "key_oyyy": "key_oyyy.tsv",
    "transcription": "transcription.txt",
    "transcription_pp21_24": "transcription_pp21_24.txt",
    "reading": "reading.md",
    "reading_pp21_24": "reading_pp21_24.md",
}

S1 = "02-49-59-84-01-29-47-59-61-07-46-81-98-66-17-32-33-68-99-72-01-83-88-17-12-58-21-55-47-03-07-33-58-28-46-13-44-79-31-63-34-21-81-13-58-29-72-17-35-87-43-68-50-33-72-13-81-96-49-12"
S2 = "72-33-56-83-66-37-69-42-19-07-29-32-58-66-75-94-59-47-55-26-31-36-17-28-42-01-04-33-76-63-47-98-59-35-72-79-50-17-58-79-16"


def load_key(name: str = "key.tsv") -> dict[str, str]:
    km: dict[str, str] = {}
    for ln in (HERE / name).read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        code, letter = ln.split("\t")[:2]
        km[code] = letter
    return km


def load_pp21_24_tokens() -> list[str]:
    toks: list[str] = []
    for ln in (HERE / "transcription_pp21_24.txt").read_text(encoding="utf-8").splitlines():
        s = ln.strip()
        if not s or s.startswith("#"):
            continue
        toks.extend(s.split("-"))
    return toks


def mechanical() -> list[tuple[str, list[list[tuple[str | None, str | None]]]]]:
    km_p5 = load_key("key.tsv")
    w5: list[list[tuple[str | None, str | None]]] = []
    for w in "Enterado suyo cifrado hoy".split():
        w5.append([(None, w)])
    w5.append([(c, km_p5.get(c)) for c in S1.split("-")])
    w5.append([(None, "pues")])
    w5.append([(c, km_p5.get(c)) for c in S2.split("-")])
    for w in "Afectuosamente GRAL P ELIAS CALLES".split():
        w5.append([(None, w)])

    km_21 = load_key("key_oyyy.tsv")
    toks_21 = load_pp21_24_tokens()
    w21: list[list[tuple[str | None, str | None]]] = [[(c, km_21.get(c)) for c in toks_21]]

    return [("p5", w5), ("pp21_24", w21)]


def reading() -> dict[str, str]:
    r5 = (HERE / "reading.md").read_text(encoding="utf-8").split("## p5", 1)[1].strip()
    r21 = (HERE / "reading_pp21_24.md").read_text(encoding="utf-8").split("## pp21_24", 1)[1].strip()
    return {
        "p5": r5.replace("{", "").replace("}", ""),
        "pp21_24": r21.replace("{", "").replace("}", ""),
    }
