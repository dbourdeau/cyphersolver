"""Shared path and orthographic normalization for the reading replay."""
import pathlib, re, unicodedata

ROOT = pathlib.Path(__file__).resolve().parent.parent

def norm(s):
    s = unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z]", "", s.replace("&", "et")).translate(str.maketrans("vjy", "uii"))
