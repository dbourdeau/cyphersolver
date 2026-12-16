set -eu
for lang in de en fr; do
 python3 keyed.py "$lang" &
done
wait
