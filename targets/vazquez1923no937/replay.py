"""Replay vazquez1923no937 key.tsv against transcription.txt and reading.md."""
from __future__ import annotations

import pathlib

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY: dict[str, list[str]] = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}

SEGMENTS = [
    ("c", "Señor"),
    ("x", "58-98-97-91-58-99-50-55-96-91-52"),
    ("c", "acompañado Ingeniero"),
    ("x", "33-98-97-92-59-45-92-97-50-58-45-92-31-94-92-58-92-58-91"),
    ("c", "estuvo hoy este Comité manifestando nombre"),
    ("x", "58-91-90-91-92-55-59-98-92-35-50"),
    ("c", "que desea significar usted su resolución de ayudarlo"),
    ("x", "56-91-55-91-97-91-53-56-91-52-91-56-50-55-98-35-98-97-91-35-91-59-35-50-56-92-58-31-50-59-91-55-97-50-53-50-56-92-97-37-59-98-91-58-98-91-53-92-59-35-92"),
    ("c", "si usted dispone"),
    ("x", "91-97-92-56-35-91-58"),
    ("c", "xxxxxx"),
    ("x", "91-53-95-91-31-50-90-92-58-35-91-31"),
    ("c", "de Señor"),
    ("x", "59-98-92-35-50"),
    ("c", "agradecerele ponerme mensaje"),
    ("x", "58-92-99-91-97-35-91-99-50-92-59-35-91-55-90-58-53-91-54-92-55-91"),
    ("x", "97-50-57-98-31-98-50-59-99-92-94-91-97-98-92-59-99-91"),
    ("c", "pueda aprovechar bondadosa intención que"),
    ("x", "91-32-37-99-91-58-91-59-50-31-98-59-53-92-55-31-91-53-92-59-35-92"),
    ("c", "a"),
    ("x", "31-50-55-33-92-59-35-91-58"),
    ("c", "urgentes"),
    ("x", "97-50-53-56-58-50-53-98-31-50-31-56-92-59-99-98-92-59-35-92-31"),
    ("c", "Resptte Diputado Genaro V Vázquez"),
]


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
    for kind, val in SEGMENTS:
        if kind == "c":
            for w in val.split():
                words.append([(None, w)])
        else:
            words.append([(c, km.get(c)) for c in val.split("-")])
    return [("no937", words)]


def reading() -> dict[str, str]:
    txt = (HERE / "reading.md").read_text(encoding="utf-8")
    sec = txt.split("## no937", 1)[1].strip()
    # Remove clear-text braces so _replay.py matches plain letters inside clear anchors
    sec = sec.replace("{", "").replace("}", "")
    return {"no937": sec}
