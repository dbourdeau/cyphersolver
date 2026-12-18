set -eu
cd "$(dirname "$0")"
python3 alphabet.py
python3 readback.py
python3 ledger.py
python3 motifs.py
python3 margins.py
python3 calendar_fields.py
python3 certificate.py
(cd ../structure && python3 model.py)
sh compile.sh
python3 solver.py 19 18 18000 blind
python3 assess.py blind
python3 records.py
python3 trits.py
python3 pairs.py
python3 imprint.py
python3 stability.py
python3 verify.py
