#!/usr/bin/env python3
"""Verifiering av R5451-paketet (inklistrat 2026-12-30):
1. Mekanisk avkodning: nyckeltabell + avskrift parsas ur den inklistrade filen,
   nyckeln appliceras tecken for tecken, jamfors med paketets 'Decryption'.
2. Rakning: antal chiffertecken, distinkta typer, fordelning bokstav/ord/namn.
3. Hashforsok: SHA-256 over rimliga serialiseringar av avskriften.
Skriver decode_my.txt och skriver en sammanfattning till stdout.
"""
import hashlib
import re
import sys
from collections import Counter

# Maintainers, 1 Jan 2027: local paths replaced. Input = the text of issue #5439, saved as a file.
# Run: python verify_decode.py <file>
SRC = sys.argv[1]
OUT = __file__.replace("verify_decode.py", "decode_my.txt")
TARGET_HASH = "9147c4d0ef08ca93478240ef32bec579016fba796a0abfaee640290502f017e5"

text = open(SRC, encoding="utf-8").read()

# ---------- 1. Parsa nyckeltabellen ----------
key = {}          # tecken -> varde (bokstav eller ord/namn i parentesform)
sign_class = {}   # tecken -> 'letter' | 'word' | 'name'
in_key_section = False
for line in text.splitlines():
    if line.startswith("### Key"):
        in_key_section = True
        continue
    if in_key_section and line.startswith("### "):
        break
    if in_key_section and line.startswith("|") and "---" not in line and "value" not in line:
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) != 2:
            continue
        value, signs = cells
        for s in [x.strip() for x in signs.split(",")]:
            if value.startswith("Comes Urbini"):
                key[s] = "(Comes Urbini)"; sign_class[s] = "name"
            elif value.startswith("Rex Ferdinandus"):
                key[s] = "(Rex Ferdinandus)"; sign_class[s] = "name"
            elif value.split(" ")[0] in ("che", "como", "qua", "si"):
                key[s] = f"({value.split(' ')[0]})"; sign_class[s] = "word"
            else:
                key[s] = value; sign_class[s] = "letter"

print(f"Nyckeltabell: {len(key)} distinkta tecken i tabellen")
cls = Counter(sign_class.values())
print(f"  klasser i tabellen: {dict(cls)}")

# Kollisioner: tecken som forekommer under tva varden kan inte uppsta har
# (dict skriver over) -- kontrollera i stallet raa tabellraderna.
raw_pairs = []
in_key_section = False
for line in text.splitlines():
    if line.startswith("### Key"):
        in_key_section = True
        continue
    if in_key_section and line.startswith("### "):
        break
    if in_key_section and line.startswith("|") and "---" not in line and "value" not in line:
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 2:
            for s in [x.strip() for x in cells[1].split(",")]:
                raw_pairs.append((s.strip(), cells[0]))
seen = {}
collisions = []
for s, v in raw_pairs:
    if s in seen and seen[s] != v:
        collisions.append((s, seen[s], v))
    seen[s] = v
print(f"  tecken listade totalt i tabellraderna (med ev. dubbletter): {len(raw_pairs)}")
print(f"  tecken med tva olika varden i tabellen: {collisions if collisions else 'inga'}")
values = sorted(set(v for v in key.values() if len(v) == 1))
print(f"  bokstavsvarden i tabellen: {values} ({len(values)} st)")

# ---------- 2. Parsa avskriften ----------
def extract_block(start_marker, end_marker=None):
    i = text.index(start_marker) + len(start_marker)
    if end_marker:
        j = text.index(end_marker, i)
        return text[i:j]
    return text[i:]

trans_raw = extract_block("Transcription, all rows.", "Decryption, unedited output")
decr_raw = extract_block("Decryption, unedited output", "### Reading")

def code_lines(raw):
    m = re.search(r"```(.*?)```", raw, re.S)
    lines = []
    for ln in m.group(1).strip("\n").splitlines():
        ln = ln.rstrip()
        if ln.strip():
            lines.append(ln)
    return lines

def split_row(line):
    """Returnerar (radnr, postlista) dar post = ('clear', text) | ('note', text) | ('sign', token).
    Returnerar None for rader som inte borjar med radnummer (t.ex. 'Note, darker ink:')."""
    m = re.match(r"^(\d+)\s+(.*)$", line)
    if not m:
        return None
    nr, rest = m.group(1), m.group(2)
    items = []
    buf = ""
    i = 0
    while i < len(rest):
        c = rest[i]
        if c == "{":
            for tok in buf.split():
                items.append(("sign", tok))
            buf = ""
            j = rest.index("}", i)
            items.append(("clear", rest[i + 1:j]))
            i = j + 1
        elif c == "[":
            for tok in buf.split():
                items.append(("sign", tok))
            buf = ""
            j = rest.index("]", i)
            items.append(("note", rest[i + 1:j]))
            i = j + 1
        else:
            buf += c
            i += 1
    for tok in buf.split():
        items.append(("sign", tok))
    return nr, items

trans_rows = []
skipped_lines = []
for ln in code_lines(trans_raw):
    r = split_row(ln)
    if r is None:
        skipped_lines.append(ln)
    else:
        trans_rows.append(r)
print(f"\nAvskrift: {len(trans_rows)} rader parsade; overhoppade icke-nummerader i blocket: {skipped_lines}")

# ---------- 3. Rakning ----------
all_signs = []
per_row_counts = {}
for nr, items in trans_rows:
    signs = [tok for kind, tok in items if kind == "sign"]
    per_row_counts[nr] = len(signs)
    all_signs.extend(signs)
cnt = Counter(all_signs)
print(f"Chiffertecken totalt: {len(all_signs)}")
print(f"Distinkta typer i avskriften: {len(cnt)}")
by_class = Counter()
unknown = []
for tok, n in cnt.items():
    if tok in sign_class:
        by_class[sign_class[tok]] += n
    else:
        unknown.append(tok)
n_types_by_class = Counter(sign_class.get(tok, "UNKNOWN") for tok in cnt)
print(f"  per klass (forekomster): {dict(by_class)}")
print(f"  per klass (typer): {dict(n_types_by_class)}")
print(f"  tecken i avskriften som SAKNAS i nyckeltabellen: {unknown if unknown else 'inga'}")
unused = [s for s in key if s not in cnt]
print(f"  nyckeltecken som aldrig anvands i avskriften: {unused if unused else 'inga'}")
print(f"  per rad: {per_row_counts}")

# ---------- 4. Mekanisk avkodning ----------
def decode_row(items):
    """Returnerar lista av segment: ('clear', text) eller ('run', text) dar
    run ar bokstaver och/eller (ord)-poster i foljd."""
    segs = []
    run = ""
    for kind, tok in items:
        if kind == "sign":
            run += key.get(tok, f"<OKAND:{tok}>")
        elif kind == "clear":
            if run:
                segs.append(("run", run)); run = ""
            segs.append(("clear", tok))
        # 'note' (overstruket/marginal) ignoreras i avkodningen
    if run:
        segs.append(("run", run))
    return segs

def parse_decr_row(line):
    m = re.match(r"^(\d+)\s+(.*)$", line)
    nr, rest = m.group(1), m.group(2)
    items = []
    buf = ""
    i = 0
    while i < len(rest):
        c = rest[i]
        if c == "{":
            if buf.strip():
                items.append(("run", buf.strip()))
            buf = ""
            j = rest.index("}", i)
            items.append(("clear", rest[i + 1:j]))
            i = j + 1
        elif c == "(":
            if buf.strip():
                items.append(("run", buf.strip()))
            buf = ""
            j = rest.index(")", i)
            items.append(("run", rest[i:j + 1]))
            i = j + 1
        else:
            buf += c
            i += 1
    if buf.strip():
        items.append(("run", buf.strip()))
    return nr, items

decr_rows = {nr: items for nr, items in (parse_decr_row(ln) for ln in code_lines(decr_raw))}

out_lines = []
mismatch_rows = []
for nr, items in trans_rows:
    segs = decode_row(items)
    rendered = "  ".join(t if k == "run" else "{" + t + "}" for k, t in segs)
    out_lines.append(f"{nr}  {rendered}")
    if nr in decr_rows:
        my_runs = [t for k, t in segs if k == "run"]
        their_items = decr_rows[nr]
        their_runs = [t for k, t in their_items if k == "run"]
        my_clear = [t for k, t in segs if k == "clear"]
        their_clear = [t for k, t in their_items if k == "clear"]
        # Paketets Decryption skriver mellanslag mellan (ordtecken) och foljande
        # bokstavslop; jamfor darfor sammanfogade strangar.
        if "".join(my_runs) != "".join(their_runs):
            mismatch_rows.append((nr, "RUN", "".join(my_runs), "".join(their_runs)))
        if my_clear != their_clear:
            mismatch_rows.append((nr, "CLEAR", my_clear, their_clear))
    else:
        if any(k == "sign" for k, _ in items):
            mismatch_rows.append((nr, "SAKNAS_I_DECRYPTION", None, None))

open(OUT, "w", encoding="utf-8").write("\n".join(out_lines) + "\n")
print(f"\nMin avkodning skriven till {OUT}")
print(f"Rader i paketets Decryption-block: {sorted(decr_rows.keys())}")
if mismatch_rows:
    print("AVVIKELSER mot paketets Decryption:")
    for nr, kind, mine, theirs in mismatch_rows:
        print(f"  rad {nr} [{kind}]")
        print(f"    min:   {mine}")
        print(f"    paket: {theirs}")
else:
    print("Inga avvikelser (varken i teckenavkodning eller klartextblock).")

# ---------- 5. Hashforsok ----------
trans_lines = code_lines(trans_raw)
def sha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()

variants = {}
variants["A: rader exakt som inklistrade, LF, ingen slut-LF"] = "\n".join(trans_lines)
variants["B: som A + slut-LF"] = "\n".join(trans_lines) + "\n"
stripped = [re.sub(r"^\d+\s+", "", ln) for ln in trans_lines]
variants["C: utan radnummer, LF, ingen slut-LF"] = "\n".join(stripped)
variants["D: utan radnummer + slut-LF"] = "\n".join(stripped) + "\n"
sign_rows = []
for nr, items in trans_rows:
    signs = [tok for kind, tok in items if kind == "sign"]
    if signs:
        sign_rows.append(" ".join(signs))
variants["E: endast chiffertecken, radvis, LF"] = "\n".join(sign_rows)
variants["F: som E + slut-LF"] = "\n".join(sign_rows) + "\n"
variants["G: endast chiffertecken, en enda rad, mellanslag"] = " ".join(all_signs)
variants["H: som G + slut-LF"] = " ".join(all_signs) + "\n"
variants["I: endast chiffertecken, ett per rad"] = "\n".join(all_signs) + "\n"
sign_rows_nr = []
for nr, items in trans_rows:
    signs = [tok for kind, tok in items if kind == "sign"]
    if signs:
        sign_rows_nr.append(nr + "  " + " ".join(signs))
variants["J: chiffertecken med radnummer, LF"] = "\n".join(sign_rows_nr)
variants["K: som J + slut-LF"] = "\n".join(sign_rows_nr) + "\n"
variants["L: rader exakt som inklistrade, CRLF"] = "\r\n".join(trans_lines) + "\r\n"
# klartext utan klamrar, allt som token
plain_rows = []
for nr, items in trans_rows:
    toks = []
    for kind, tok in items:
        if kind == "sign":
            toks.append(tok)
        elif kind == "clear":
            toks.extend(tok.split())
    plain_rows.append(" ".join(toks))
variants["M: klartext utan klamrar (ord som token), radvis"] = "\n".join(plain_rows)
variants["N: som M + slut-LF"] = "\n".join(plain_rows) + "\n"

print(f"\nHashforsok (mal: {TARGET_HASH}):")
hit = False
for name, s in variants.items():
    h = sha(s)
    mark = "  <== TRAFF" if h == TARGET_HASH else ""
    if mark:
        hit = True
    print(f"  {name}: {h}{mark}")
if not hit:
    print("  Ingen variant traffade malhashen.")
