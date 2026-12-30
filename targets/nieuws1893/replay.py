"""Adapter for docs/_replay.py: key.tsv (ij-preserving word reversal) on all notices."""
import importlib.util
import os
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = True
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription_*.txt",
    "reading": "reading_*.md",
}

_spec = importlib.util.spec_from_file_location("target_decode", str(HERE / "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def _doc_ids():
    return [p.stem[len("transcription_"):] for p in sorted(HERE.glob("transcription_*.txt"))]


def mechanical():
    rule = _d.load_rule()
    preserve_ij = rule.get("digraph_preserved", "") == "ij"
    out = []
    for doc_id in _doc_ids():
        items = _d.parse_transcription(HERE / f"transcription_{doc_id}.txt")
        words = []
        for it in items:
            if it[0] == "clear":
                continue
            _, _raw, q = it
            words.append([(q, _d.reverse_word(q, preserve_ij=preserve_ij))])
        out.append((doc_id, words))
    return out


def reading():
    out = {}
    for doc_id in _doc_ids():
        txt = (HERE / f"reading_{doc_id}.md").read_text(encoding="utf-8")
        # Extract the reading block (lines after first heading, excluding clear-text quotes in blockquotes/notes)
        lines = []
        for ln in txt.splitlines():
            s = ln.strip()
            if not s or s.startswith("#") or s.startswith(">") or s.startswith("<!--"):
                continue
            if s.startswith("Clear ") or s.startswith("Note:"):
                continue
            lines.append(s)
        out[doc_id] = " ".join(lines)
    return out
