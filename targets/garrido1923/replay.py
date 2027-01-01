"""Replay garrido1923 key.tsv (O-Y-Y-A) against transcription.txt and reading.md."""
from __future__ import annotations

import pathlib

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY: dict[str, list[str]] = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}

S1 = "02-49-59-84-01-29-47-59-61-07-46-81-98-66-17-32-33-68-99-72-01-83-88-17-12-58-21-55-47-03-07-33-58-28-46-13-44-79-31-63-34-21-81-13-58-29-72-17-35-87-43-68-50-33-72-13-81-96-49-12"
S2 = "72-33-56-83-66-37-69-42-19-07-29-32-58-66-75-94-59-47-55-26-31-36-17-28-42-01-04-33-76-63-47-98-59-35-72-79-50-17-58-79-16"


def load_key() -> dict[str, str]:
    km: dict[str, str] = {}
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        code, letter = ln.split("\t")[:2]
        km[code] = letter
    return km


def mechanical() -> list[tuple[str, list[list[tuple[str | None, str | None]]]]]:
    km = load_key()
    words: list[list[tuple[str | None, str | None]]] = []
    for w in "Enterado suyo cifrado hoy".split():
        words.append([(None, w)])
    words.append([(c, km.get(c)) for c in S1.split("-")])
    words.append([(None, "pues")])
    words.append([(c, km.get(c)) for c in S2.split("-")])
    for w in "Afectuosamente GRAL P ELIAS CALLES".split():
        words.append([(None, w)])
    return [("p5", words)]


def reading() -> dict[str, str]:
    txt = (HERE / "reading.md").read_text(encoding="utf-8")
    sec = txt.split("## p5", 1)[1].strip()
    return {"p5": sec.replace("{", "").replace("}", "")}
