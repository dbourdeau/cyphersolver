"""Addendum of 2 Dec 2026 (decision by Daniel Bourdeau): WAINUT's reading of images 255-260 rebuilt with Prabal
Gupta's six value corrections (PR #1142: 1601, 1624, 1462, 1021, 1529, 1173; plus 1143 = pri, which the 1462
correction implies). WAINUT's files in the target folder are not changed.

    python rebuild.py      (from this folder or anywhere; standard library only)

1. writes key_corrected.tsv = ../key.tsv with the corrections below;
2. copies WAINUT's inputs and scripts (decode.py, make_reading.py, check_marks.py) to a temporary folder, puts
   key_corrected.tsv there as key.tsv, runs the three scripts unchanged, and copies decryption_<doc>.txt and
   reading_<doc>.md back here;
3. prints check_marks.py's word counts (also written to counts.txt).
"""
import pathlib, shutil, subprocess, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
TARGET = HERE.parent
EXT = 'external: Swedish glosses (Prabal Gupta, PR #1142)'
FIX = {
    '1021': ['f', '2', '2', 'confirmed', 'corrected 2 Dec 2026 from WAINUT hand-set "fensive" (Prabal Gupta, PR #1142: f on the Swedish pages); 257 r38 de-f(ensive), 260 h04 def:'],
    '1143': ['pri', '2', '2', 'confirmed', 'corrected 2 Dec 2026 from "p", with 1462 = nce (Prabal Gupta, PR #1142; WAINUT 261 r09 surprise = 1690 1701 1143 1352); 260 h08, h10 Pri-nce'],
    '1462': ['nce', '3', '3', 'confirmed', 'corrected 2 Dec 2026 from "rince" (Prabal Gupta, PR #1142); 256 r29 Puissa-nce-s, 260 h08 and h10 Pri-nce'],
    '1601': ['stra', '2', '0', EXT, 'corrected 2 Dec 2026 from "s": stra on the Swedish pages (strängel:, straf); both French places (255 r06 tems, 260 h11 pas 1601?) depart; Prabal Gupta reads them as 1501 misread, not checked on the images'],
    '1624': ['ku', '2', '0', EXT, 'corrected 2 Dec 2026 from "ble": ku on the Swedish pages (kunde, kunna); both French places (255 r07 honorable, 256 r32 redoutable 1624?) depart; Prabal Gupta reads them as 1524 misread, not checked on the images'],
    '1529': ['b', '0', '0', EXT, 'corrected 2 Dec 2026 from the speaker tag "[B]": b on the Swedish pages (Am-b:, B: Sinclair); a marginal tag, not in the runs'],
}
ADD = {'1173': ['ny', '0', '0', EXT, 'added 2 Dec 2026: ny in nyttan (Prabal Gupta, PR #1142, glossed twin p035R); not in images 255-260']}
DOCS = ['dialogue_dec1739', 'enc2_dec1739', 'img260_1740', 'ps_img263']
INPUTS = ['pairs.tsv', 'heldout.tsv', 'bare_263.tsv', 'translations.tsv']


def corrected_key():
    out, done = ['# Addendum of 2 Dec 2026: WAINUT\'s key.tsv (3 Nov 2026) with Prabal Gupta\'s corrections (PR #1142); '
                 'made by rebuild.py. Decision by Daniel Bourdeau, 2 Dec 2026. ../key.tsv is unchanged.'], set()
    rows = [r for r in (TARGET / 'key.tsv').read_text(encoding='utf-8').splitlines()]
    pending = dict(ADD)
    for r in rows:
        g = r.split('\t')[0]
        for a in sorted(pending):
            if g[:4].isdigit() and int(g) > int(a):
                out.append('\t'.join([a] + pending.pop(a)))
        if g in FIX:
            out.append('\t'.join([g] + FIX[g])); done.add(g)
        else:
            out.append(r)
    assert done == set(FIX) and not pending, (done, pending)
    return '\n'.join(out) + '\n'


def main():
    key = corrected_key()
    (HERE / 'key_corrected.tsv').write_text(key, encoding='utf-8')
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        shutil.copytree(TARGET / 'scripts', tmp / 'scripts')
        shutil.copytree(TARGET / 'contexts', tmp / 'contexts')
        for f in INPUTS:
            shutil.copy(TARGET / f, tmp / f)
        (tmp / 'key.tsv').write_text(key, encoding='utf-8')
        for s in ('decode.py', 'make_reading.py'):
            subprocess.run([sys.executable, str(tmp / 'scripts' / s)], check=True, capture_output=True)
        res = subprocess.run([sys.executable, str(tmp / 'scripts' / 'check_marks.py')], check=True,
                             capture_output=True, text=True)
        for d in DOCS:
            shutil.copy(tmp / f'decryption_{d}.txt', HERE / f'decryption_{d}.txt')
            shutil.copy(tmp / f'reading_{d}.md', HERE / f'reading_{d}.md')
    (HERE / 'counts.txt').write_text(res.stdout, encoding='utf-8')
    print(res.stdout, end='')


if __name__ == '__main__':
    main()
