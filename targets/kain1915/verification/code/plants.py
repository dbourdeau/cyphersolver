"""Plant generator for the Kain tool: German text -> random keyed 3x9 grid (rows 1-3, columns 1-9; 26 letters + one
blank cell), cell written row-then-column (small coordinate first), the digit stream split into 5-figure groups with a
random 5-figure indicator group in front and one random digit inserted at a random place (a telegraph garble).
Optionally the coordinates are written column-then-row (small coordinate second), to test the orientation finder."""
import random
import polysolve as P

TELEGRAMS = [
    "ANKOMMENHEUTEINBIRDSCHANDALLEGESUNDKAMELEERSCHOEPFTENGLISCHEPATROUILLENANDERGRENZEGESEHENWIRMARSCHIEREN"
    "MORGENNACHNORDENWEITERBITTEGELDUEBERHERATSENDENNIEDERMAYERUNDHENTIGGRUESSEN",
    "TELEGRAMMERHALTENDANKDERPERSISCHEGOUVERNEURISTFREUNDLICHABERFURCHTSAMDIERUSSENHALTENDIESTRASSENACHMESCHED"
    "BESETZTWIRWARTENAUFNACHRICHTENAUSKABULUNDBITTENUMWEISUNGFUERDIEWEITERREISE",
    "DIEEXPEDITIONHATDIEWUESTEOHNEVERLUSTEDURCHQUERTWASSERWARKNAPPDREITIERESINDGEFALLENDIEAFGHANISCHEGRENZE"
    "WIRDINACHTTAGENERREICHTDIESTIMMUNGDERLEUTEISTGUTUNDDIEPFERDESINDFRISCH",
    "BITTEDEMGESANDTENINTEHERANMELDENDASSWIRINKAINEINGETROFFENSINDDERENGLISCHEKONSULVERSUCHTUNSAUFZUHALTEN"
    "WIRHABENZWEIFUEHRERGEWONNENUNDREISENNACHTSWEITERRICHTUNGAFGHANISCHEGRENZE",
    "VORSICHTAGENTENDESFEINDESBEOBACHTENDIETELEGRAPHENSTATIONDIEKOFFERMITDENGESCHENKENFUERDENEMIRSINDIN"
    "SICHERHEITHENTIGFOLGTMITDERZWEITENABTEILUNGZWEITAGESPAETERNACHDEMSUEDEN",
    "INISFAHANUNDSCHIRASISTALLESRUHIGDIEGENDARMERIESTEHTAUFUNSERERSEITEWIRBRAUCHENWAFFENUNDMUNITIONDRINGEND"
    "ANTWORTENSIEUEBERDENKONSULINKERMANDERDIEBOTENKENNTUNDDASGELDVERWAHRT",
]


def random_grid(rnd):
    cells = [(r, c) for r in (1, 2, 3) for c in range(1, 10)]
    rnd.shuffle(cells)
    return {L: cells[i] for i, L in enumerate(P.A)}  # 26 letters, one cell left blank


def encipher(plain, rnd, small_first=True, insert=True):
    g = random_grid(rnd)
    digits = "".join((f"{g[L][0]}{g[L][1]}" if small_first else f"{g[L][1]}{g[L][0]}") for L in plain)
    ins_at = None
    if insert:
        ins_at = rnd.randrange(10, len(digits) - 10)
        digits = digits[:ins_at] + str(rnd.randint(1, 8)) + digits[ins_at:]
    header = "".join(str(rnd.randint(1, 9)) for _ in range(5))
    digits = header + digits
    digits = digits[: len(digits) - len(digits) % 5]  # the page has whole groups only
    return digits, g, ins_at


def held_out_passages(path, n, length, rnd):
    txt = P.clean(open(path, encoding="utf-8", errors="ignore").read(), "de")
    out = []
    for _ in range(n):
        s = rnd.randrange(5000, len(txt) - 5000)
        out.append(txt[s:s + length])
    return out


def letters_right(truth, got):
    """Share of truth letters recovered, aligned with difflib (robust to a one-pair slip at the garble)."""
    import difflib
    sm = difflib.SequenceMatcher(None, truth, got, autojunk=False)
    return sum(b.size for b in sm.get_matching_blocks()) / len(truth)
