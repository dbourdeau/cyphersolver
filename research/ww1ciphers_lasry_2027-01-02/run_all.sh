# Applies everything from a clean main. Order matters.
set -e
cd "$(dirname "$0")"
export PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
python new_docs.py --write | grep "^slater\|^kodst"
python apply_catalogue.py
python raise_docs.py > raise.log; grep -v KEPT raise.log || true; rm raise.log
python apply_targets.py
python settle.py
python ledger.py | head -1
python renew_sums.py | tail -1
