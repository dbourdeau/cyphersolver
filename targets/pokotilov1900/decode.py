#!/usr/bin/env python3
"""Deterministic decoder for Dmitri Pokotilov's Russo-Chinese Bank Figure Code A (Peking, 1900).

Reads even_day_table.tsv, key.tsv, and the 23 transcriptions in transcriptions/imgNNN.txt,
applies the Julian even/odd-day two-digit prefix bijection, separates grammatical prefixes,
and outputs the mechanical Russian reading for each telegram.
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))

TELEGRAMS = [
    ("img293", 12517, "28 May 1900", False),
    ("img296", 12518, "28 May 1900", False),
    ("img300", 12521, "29 May 1900", True),
    ("img305", 12522, "30 May 1900", False),
    ("img307", 12523, "30 May 1900", False),
    ("img315", 12527, "31 May 1900", True),
    ("img320", 12528, "31 May 1900", True),
    ("img326", 12529, "3 June 1900", False),
    ("img328", 12530, "4 June 1900", True),
    ("img330", 12531, "4 June 1900", True),
    ("img342", 12532, "5 June 1900", False),
    ("img345", 12533, "6 June 1900", True),
    ("img348", 12534, "6 June 1900", True),
    ("img350", 12535, "7 June 1900", False),
    ("img353", 12536, "7 June 1900", False),
    ("img356", 12537, "8 June 1900", True),
    ("img361", 12538, "9 June 1900", False),
    ("img363", 12539, "9 June 1900", False),
    ("img367", 12540, "9 June 1900", False),
    ("img373", 12541, "9 June 1900", False),
    ("img374", 12542, "10 June 1900", True),
    ("img375", 12543, "10 June 1900", True),
    ("img377", 12544, "12 June 1900", True),
]

OPEN_CODEWORDS = ['abnormous', 'absolutely', 'adage', 'additions', 'adultness', 'aftergrass', 'airbuiltom', 'allays', 'allegorizom', 'almsdeed', 'antolysisi', 'balcony', 'bamlitee', 'bandpulley', 'basyle', 'bedecks', 'billhooks', 'bloodswoln', 'blurtom', 'carronades', 'cephalopod', 'cessation', 'chlorops', 'chylifying', 'm', 'melkkubel', 'p', 'probemehl', 'schaftform', 'verleitet', 'warmteleer']


def load_tables():
    even_to_odd = {}
    with open(os.path.join(HERE, "even_day_table.tsv"), encoding="utf-8") as f:
        next(f)
        for ln in f:
            ev, od = ln.strip().split("\t")
            even_to_odd[ev] = od

    key_4d, key_3d, key_cw, key_lt = {}, {}, {}, {}
    with open(os.path.join(HERE, "key.tsv"), encoding="utf-8") as f:
        next(f)
        for ln in f:
            t, odd_c, ev_c, ru, en, src = ln.rstrip("\n").split("\t")
            if t == "4digit":
                key_4d[odd_c] = ru
            elif t == "3digit":
                key_3d[odd_c] = ru
            elif t == "codeword":
                key_cw[odd_c.lower()] = ru
            elif t == "letter":
                key_lt[odd_c] = ru
    return even_to_odd, key_4d, key_3d, key_cw, key_lt


def parse_tokens(img_id):
    path = os.path.join(HERE, "transcriptions", f"{img_id}.txt")
    with open(path, encoding="utf-8") as f:
        lines = [ln.strip() for ln in f if ln.strip()]
    body = [ln for ln in lines if not ln.startswith("#")]
    toks = []
    for ln in body:
        toks.extend(ln.split())
    return toks


def decode_telegram(img_id, is_even, tables=None):
    if tables is None:
        tables = load_tables()
    even_to_odd, key_4d, key_3d, key_cw, key_lt = tables
    open_cw = set(OPEN_CODEWORDS)
    toks = parse_tokens(img_id)
    out = []
    for raw in toks:
        clean = raw.strip(".,;:()")
        if not clean:
            continue
        if re.fullmatch(r"\d{4,6}", clean):
            root = clean[-4:]
            odd_root = (even_to_odd[root[:2]] + root[2:]) if is_even else root
            if odd_root in key_4d:
                out.append((clean, key_4d[odd_root], "decoded_4d"))
            else:
                out.append((clean, None, "open_4d"))
        elif re.fullmatch(r"\d{3}", clean):
            if clean in key_3d:
                out.append((clean, key_3d[clean], "decoded_3d"))
            elif 365 <= int(clean) <= 395:
                out.append((None, clean, "clear"))
            else:
                out.append((clean, None, "open_3d"))
        elif clean.lower() in key_cw:
            out.append((clean, key_cw[clean.lower()], "decoded_cw"))
        elif clean in key_lt:
            out.append((clean, key_lt[clean], "decoded_lt"))
        elif clean.lower() in open_cw:
            out.append((clean, None, "open_cw"))
        else:
            out.append((None, clean, "clear"))
    return out


def main():
    tables = load_tables()
    tot_c = tot_d = tot_u = 0
    for img_id, cid, date, is_even in TELEGRAMS:
        dec = decode_telegram(img_id, is_even, tables)
        c = sum(1 for u, v, k in dec if u is not None)
        d = sum(1 for u, v, k in dec if u is not None and v is not None)
        u = c - d
        tot_c += c
        tot_d += d
        tot_u += u
        rendered = " ".join(v if v is not None else f"[{unit}]" for unit, v, k in dec)
        print(f"=== {img_id} (#{cid}, {date}, {'even' if is_even else 'odd'}) [{d}/{c} = {100*d/c:.1f}%] ===")
        print(rendered)
        print()
    print(f"TOTAL: {tot_d}/{tot_c} cipher units decoded ({100*tot_d/tot_c:.2f}%), {tot_u} open")


if __name__ == "__main__":
    main()
