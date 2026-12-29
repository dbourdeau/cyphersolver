"""Mechanical replay for obregon1914no65 (catalogue #13047)."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "ciphertext.txt",
    "reading": "reading.md",
}

READINGS = {
    "P155_R01": "nunca",
    "P155_R02": "ni creo",
    "P155_R03": "salir desde",
    "P155_R04": "de",
    "P155_R05": "fatales",
    "P155_R06": "secuencias",
    "P155_R07": "seria",
    "P155_R08": "la al enemigo",
    "P155_R09": "gral villa",
    "P155_R10": "sus",
    "P155_R11": "apoderarse",
    "P155_R12": "ella",
    "P155_R13": "campana",
    "P155_R14": "flancos",
    "P155_R15": "le",
    "P155_R16": "apoderarse",
    "P155_R17": "frontera",
    "P155_R18": "esta pl",
    "P155_R19": "aza",
    "P155_R20": "reforzarse",
    "P155_R21": "o cinco mil hombres gral gonzalez",
    "P155_R22": "retro",
    "P155_R23": "contacto",
    "P155_R24": "enemigo y destru",
    "P155_R25": "de via",
    "P155_R26": "destruir",
    "P155_R27": "cien",
    "P155_R28": "kilometros",
    "P155_R29": "el peligro",
    "P155_R30": "emprendieran",
    "P155_R31": "campana",
    "P155_R32": "flancos",
    "P155_R33": "repa[r]aciones",
    "P155_R34": "movimientos",
    "P155_R35": "entrar villa",
    "P155_R36": "capital",
    "P155_R37": "[c]uarenta dias",
    "P155_R38": "me",
    "P155_R39": "mis elementos",
    "P155_R40": "salina cruz",
    "P155_R41": "manzanillo a guadalajara",
    "P155_R42": "retaguardia de villa",
    "P156_R01": "gonzalez",
    "P156_R02": "villa",
    "P156_R03": "la evacuaria",
    "P156_R04": "ndose a puebla",
    "P156_R05": "usted",
    "P156_R06": "punto obj[et]ivo de villa gral villarreal",
    "P156_R07": "el flanco izquierdo enemigo",
    "P156_R08": "cuarenta dias",
    "P156_R09": "se y municionarse",
    "P156_R10": "ya su avance",
    "P156_R11": "conmigo",
    "P156_R12": "villa",
    "P156_R13": "posesionado",
    "P156_R14": "capital gral iturbe",
    "P156_R15": "invadido",
    "P156_R16": "sur",
    "P156_R17": "estado de sonora",
    "P156_R18": "gral hill avan[z]ar",
    "P156_R19": "norte",
    "P156_R20": "maytorena",
    "P156_R21": "iturbe",
    "P156_R22": "maytorena",
    "P156_R23": "maytorenismo",
    "P156_R24": "esta capital",
    "P156_R25": "tri[n]idad",
    "P156_R26": "traidores angeles villa y zapata",
    "P156_R27": "angeles",
    "P156_R28": "reaccion",
    "P156_R29": "ex federales",
    "P156_R30": "tificos y clericales",
    "P156_R31": "libertinaje",
    "P156_R32": "villa y zapata",
    "P156_R33": "honrados",
    "P156_R34": "primeros",
    "P156_R35": "busca nuestra",
    "P156_R36": "villa y zapata",
    "P156_R37": "angeles",
    "P156_R38": "reaccion",
    "P157_R01": "villa angeles",
    "P157_R02": "perversos",
    "P157_R03": "inteligentes",
    "P157_R04": "hombres honrados",
    "P157_R05": "villa",
    "P157_R06": "falso prestigi[o]",
    "P157_R07": "la prensa subvencionada",
    "P157_R08": "triunfado moralmente",
    "P157_R09": "material",
    "P157_R10": "combates",
    "P157_R11": "lance un manifiesto a la nacion",
    "P157_R12": "nuevo plan",
    "P157_R13": "garantia para la revolucion"
}


def load_key():
    mp = {}
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        parts = ln.split("\t")
        if len(parts) >= 2 and parts[0].strip():
            mp[parts[0].strip()] = parts[1].strip()
    return mp


def mechanical():
    mp = load_key()
    for ln in (HERE / "ciphertext.txt").read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        rid, ct = ln.split("\t", 1)
        pairs = [(t, mp.get(t, None)) for t in ct.split()]
        yield rid.strip(), [pairs]


def reading():
    return dict(READINGS)


if __name__ == "__main__":
    n_tot, n_map = 0, 0
    for _, runs in mechanical():
        for pairs in runs:
            for _, p in pairs:
                n_tot += 1
                if p is not None:
                    n_map += 1
    print(f"Replayed {n_tot} cipher numbers ({n_map} mapped, {n_tot - n_map} unmapped).")
