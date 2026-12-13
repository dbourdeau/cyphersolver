"""Check the title before Bellièvre against the f. 24 clear text and all filed sq labels."""
from pathlib import Path
import sys

from page_turn import ROOT, record, table


def sheet(folder):
    from PIL import Image, ImageDraw
    out = Image.new("L", (724, 8*82), 255)
    draw = ImageDraw.Draw(out)
    for i, (label, name, x, y) in enumerate([
        ("24 clear 9", "plain", 310, 785),
        ("24 L10.34", "mat", 1490, 1024),
        ("24 L11", "mat", 355, 1085),
        ("151 R17.7", "r151", 672, 1719),
        ("151 V02.4", "v151", 840, 727),
        ("151 R03.43", "r151", 1509, 779),
        ("151 V13.18", "v151", 1255, 1504),
        ("151 R17.42", "r151", 1715, 1719),
    ]):
        draw.text((6, 82*i+32), label, fill=0)
        with Image.open(folder / (name + ".jpg")) as im:
            out.paste(im.crop((x, y-39, min(x+630, im.width), y+39)), (90, 82*i))
    out.save(folder / "square.png")


def main():
    kv = ROOT / "contributor_tydverk"
    text = ROOT / "texts" / "transcription.txt"
    f24 = ROOT / "f24" / "transcription.txt"
    rows = {line.split(':')[0]: line.split('#')[0].split()[1:]
            for path in (text, f24) for line in path.read_text().splitlines()
            if line.startswith(("R", "V", "L"))}
    sites = {(r, i): tokens[i-1:i+10] for r, tokens in rows.items()
             for i, token in enumerate(tokens, 1) if token == "sq"}
    assert set(sites) == {("L10", 34), ("R17", 7), ("V02", 4),
                          ("R03", 43), ("V13", 18), ("R17", 42)}
    for pos, tokens in sites.items():
        print(pos, *tokens)
    assert record(ROOT / "texts/r_pass2.txt", "R17:")[-2:] == ["?", "M"]
    key = table(ROOT / "key.tsv")
    other = table(kv / "key.tsv")
    clear = record(kv / "f24_clear.txt", "L09:")
    print("clear", *clear)
    assert "M.r de Bellieure et moy" in " ".join(clear)
    assert rows["L10"][33:] + rows["L11"][:2] == "sq D e rho e Pr 7 e z R C".split()
    assert sites["R03", 43][:3] == ["sq", "D", "e"]
    alt = record(kv / "transcription.txt", "f151_L03")
    assert alt[-9:] == "N40 DIA EPS CAPOM HSH D7 DOT3 FF CAPOM".split()
    assert rows["R03"][45] == "3"
    tail = rows["R03"][43:45] + rows["R03"][46:] + rows["R04"][:6]
    saint = "".join(other["DBL"] if x == "±" else key[x] for x in tail)
    assert saint == "desaintsuplice"
    print("R03–04 after square, omitting R03.46", saint)
    assert sites["V13", 18][1] == "th"
    assert sites["R17", 7][:3] == sites["V02", 4][:3] == ["sq", "D", "e"]
    r = "".join(key[s] for s in rows["R17"][7:22])
    print("R17 after square", r)
    assert r == "debelieureetpoy"
    assert rows["R17"][19] == "6"
    assert r[:12] + "m" + r[13:] == "debelieureetmoy"
    f = record(kv / "transcription.txt", "f24_L10")
    g = record(kv / "transcription.txt", "f24_L11")
    assert f[-10:-8] == ["DIA", "DIA"]
    assert "".join(other[s] for s in f[-8:] + g[:5]) == "belieureetmoy"
    v = record(kv / "transcription_f151v.txt", "f151v_V02")
    assert v[1] == "UNK"
    assert "".join(other[s] for s in v[2:12]) == r[:10]
    assert rows["V02"][6] == "Y" and key["Y"] == "f"
    print("V02 after UNK (Kvant)", "".join(other[s] for s in v[2:17]))
    if len(sys.argv) > 1:
        sheet(Path(sys.argv[1]))


if __name__ == "__main__":
    main()
