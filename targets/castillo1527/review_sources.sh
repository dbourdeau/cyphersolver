#!/usr/bin/env bash
# Run from targets/castillo1527. Keep all downloads outside the checkout.
set -euo pipefail
python -c "import cv2, numpy, PIL"
work=${1:-$(mktemp -d)}
mkdir -p "$work"
work=$(cd "$work" && pwd)
echo "Source and output directory: $work"
fetch() {
    local url=$1 dest="$work/$2"
    if [[ ! -s "$dest" ]]; then
        curl -fLsS --retry 2 --connect-timeout 15 --max-time 180 "$url" -o "$dest.part"
        mv "$dest.part" "$dest"
    fi
    (cd "$work" && sha256sum "$2") >> "$work/downloads.sha256"
}
run_check() {
    echo "Checking $1"
    python "$@" > "$work/${1%.py}.log"
}
: > "$work/downloads.sha256"
base=https://hdiecan.org/wp-content/uploads/tainacan-items/5
title=GALVAN-1990-Protocolos-de-Bernardino-Justiniano-1526-1527-tomo
fetch "$base/6240/$title-I.pdf" I.pdf
fetch "$base/6274/$title-II.pdf" II.pdf
fetch https://www.gutenberg.org/cache/epub/56452/pg56452.txt pg56452.txt
pdftotext -layout -f 64 -l 515 "$work/I.pdf" "$work/acts1.txt"
pdftotext -layout -f 6 -l 398 "$work/II.pdf" "$work/acts2.txt"
run_check unit_boundary.py "$work"/{acts1,acts2,pg56452}.txt
run_check phrase_join.py "$work"/{acts1,acts2,pg56452}.txt

base=https://sajurin.enriquebolanos.org/docs/AVB-CS-T1-DOCUMENTO%20
somozadoc() {
    fetch "$base$1.pdf" "$1.pdf"
    pdftotext -layout "$work/$1.pdf" "$work/cc$1.txt"
}
for n in 46 47 54 68; do somozadoc "$n"; done
run_check founder_words.py "$work"/cc{46,47,54,68}.txt

base2=https://raw.githubusercontent.com/PSIG-EHESS/TopUrbiProject/66d84d15213953563603e69f0506f35106b318b2
fetch "$base2/input/entry-meta.csv" entry-meta.csv
for n in 1 2 3 4 5; do fetch "$base2/TEI/Alcedo_vol_$n.xml" "vol$n.xml"; done
run_check naming_scan.py "$work/entry-meta.csv" --volumes "$work"/vol[1-5].xml

fetch https://carmenmena.es/wp-content/uploads/2024/11/ARTICULO-CARTAS-PRIVADAS-DE-CONQUISTADORES.pdf mena.pdf
fetch https://www.archivonacional.go.cr/web/educativo/catalogo_pacifico.pdf catalogue.pdf
pdfimages -png -f 33 -l 34 "$work/mena.pdf" "$work/scan"
pdfimages -j -f 60 -l 60 "$work/catalogue.pdf" "$work/embedded"
for check in stem_scan loop_tail cape_shapes double_bar; do
    run_check "$check.py" "$work"/scan-00{0,1}.png
done
for check in numeral_loops month_shape; do
    run_check "$check.py" "$work/scan-000.png" "$work/embedded-006.jpg"
done
run_check final_three.py "$work/embedded-006.jpg" "$work/threes.png"

for n in {01..25}; do somozadoc "$n"; done
python - "$work" <<'PY'
import hashlib
import re
import sys
from pathlib import Path

folder = Path(sys.argv[1])
raw = ''.join((folder / f'cc{n:02}.txt').read_text() for n in range(1, 26))


def restore_hasta(match):
    if re.match(r'\.\s+A visión|\s+para tan\b', raw[match.end():], re.I):
        return match.group()
    return 'hasta'


corrected = re.sub(r'\bbasta\b', restore_hasta, raw, flags=re.I)
if hashlib.sha256(corrected.encode()).hexdigest() != "e1a78cc49e80d9227e03ff8cc30bd71a96647912f9426a35ece3e811d65164d7":
    raise ValueError('Regional text differs from regional_trial.md. Check Poppler and source versions.')
(folder / 'corrected.txt').write_text(corrected)
PY
(cd ../.. && python -m lang.corpora es-quijote es-vasto-memorias)
run_check plume_scan.py "$work/corrected.txt" ../../lang/corpora/es-{quijote,vasto-memorias}.txt

here=$PWD
(cd "$work" && sha256sum -c "$here/review_inputs.sha256" && sha256sum -c "$here/review_outputs.sha256")
