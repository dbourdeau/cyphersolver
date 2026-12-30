"""Mechanical replay for novoa1918_undecima (catalogue #12991)."""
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
    "P023": "al ll[e]gar a esta plaza proced[e]nte de esa capital tuve conocimiento que dur[a]nte la noche se llevaban [a] efecto juntas de conspiracion contra el gobiern[o] constitucional segun pormen[o]",
    "P024": "[r]es de l[o]s cuales t[i]ene conocimiento la secretaria de gue[rr]a y ma[r]ina asi co[m]o este cuart[el] de que [...] lograr [s]or[pr]ende[r] [a] l[o]s conspi[r]ad[o]res dicte las medidas del caso habiendo sid[o] [com]isionados p[a]ra la captura de estos al c gral fernando vizcayno y c",
    "P025": "oronel j n[a]tivida[d] sanch[e]z quienes log[rar]on en el tran[s]curso de [l]a [no]che y de [l]a [m]adrugada de ho[y] a[pr]ehender en esta plaza a los que [c]a[p]itaneaban las e[x]pr[e]sad[a]s juntas y que son los sigu[i]entes [g]eneral leocadio pa[rr]a cap prime[r]o arnul[f]",
    "P026": "o galleg[o]s cap pri[m]ero martiniano ruiz subtenientes rigo[b]erto garc[ia] [e]duardo martinez ramo[n] del toro y paisanos al[fo]n[s]o villasenor carlos hernandez asi co[m]o el [c]oronel hermogenes vazquez que fue apre[h]endido en lerma a donde se",
    "P027": "fue despues de te[r]mina[d]a la j[u]nta [i]gualm[e]nte fue[r]on a[pre]hendi[d]os [p]or el subscrito hoy [en] la manana en jajalpa los sigu[ien]tes ofici[a]les que pert[en]eciero[n] al e[j]e[rcito] j[ef]es y [o]ficiales de la decima [bri]g[a]da los cuales habian sido puestos a disposicion de ese cuartel gral de ope[r]acion[es] en los dias pasados y s",
    "P028": "on los si[g]uientes tt[es] [e]ustogio leonides buitron manuel uribe jose nunez y subte secu[n]dino moya adv[i]ert[o] a ud que estos of[ic]iales venian con el fin de incorporarse a los conspira[d]ores para dar un cuarte[l]azo en esta plaza e[l] que tendria verificativo",
    "P029": "la mad[r]ugada de ma[nan]a procedo con toda energia a hacer la averiguacion previa c[or]respo[n]di[e]nte pa[r]a que en su op[o]rtunidad se [celebre] en consej[o] de gue[rr]a e[x]traordinario el proceso [respectivo]"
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
